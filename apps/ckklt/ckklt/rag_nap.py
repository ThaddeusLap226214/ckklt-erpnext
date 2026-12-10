"""Nạp tài liệu xưởng vào kho đoạn (K10): job nền của ERPNext, DocType `Tai Lieu Xuong` là nguồn chuẩn duy nhất.

Luồng: lưu / sửa `Tai Lieu Xuong` (đổi tệp, trang_nap, doan_nap, vai trò, khâu, tiêu đề) → `yeu_cau_nap` → job `chay_nap`
(hàng đợi long) → trích chữ, chia đoạn bằng rag_core → vector lấy từ bộ đệm (`Doan Tai Lieu.khoa_cache`) hoặc gọi Gemini
→ ghi / xóa `Doan Tai Lieu` → xóa cache kho trong Redis. Lỗi thì giữ nguyên đoạn cũ và ghi trạng thái Lỗi trên form.
"""

import hashlib
import json
import time
from pathlib import Path

import frappe
from frappe import _
from frappe.utils import now_datetime

from ckklt.rag_api import _khoa_gemini, _them_duong_dan_rag, xoa_cache_kho

TRUONG_DAU_VAO = ("tep_tai_lieu", "trang_nap", "doan_nap", "vai_tro_duoc_xem", "khau", "tieu_de", "ten_file")
SO_LAN_THU_LAI = 3
NGHI_GIUA_LAN_THU_GIAY = 60
KHUC_EMBEDDING = 60


def _dau_vao(ten: str) -> str:
    v = frappe.db.get_value("Tai Lieu Xuong", ten, list(TRUONG_DAU_VAO), as_dict=True)
    return hashlib.sha1(json.dumps(v, ensure_ascii=False, sort_keys=True, default=str).encode()).hexdigest() if v else ""


def _ghi_trang_thai(ten: str, trang_thai: str, thong_bao: str = "", so_doan: int | None = None) -> None:
    gia_tri = {"trang_thai_nap": trang_thai, "thong_bao_nap": thong_bao[:1000]}
    if so_doan is not None:
        gia_tri["so_doan"] = so_doan
    if trang_thai == "Xong":
        gia_tri["nap_luc"] = now_datetime()
    frappe.db.set_value("Tai Lieu Xuong", ten, gia_tri, update_modified=False)
    frappe.db.commit()
    frappe.publish_realtime("k10_nap", {"tai_lieu": ten, "trang_thai": trang_thai}, doctype="Tai Lieu Xuong", docname=ten)


def yeu_cau_nap(ten: str) -> None:
    """Đặt trạng thái Đang nạp và đưa job vào hàng đợi (sau khi giao dịch hiện tại commit)."""
    frappe.db.set_value("Tai Lieu Xuong", ten, {"trang_thai_nap": "Đang nạp", "thong_bao_nap": ""}, update_modified=False)
    frappe.enqueue(
        "ckklt.rag_nap.chay_nap", queue="long", timeout=3600, tai_lieu=ten,
        job_id=f"k10-nap-{frappe.local.site}-{ten}", deduplicate=True, enqueue_after_commit=True,
    )


@frappe.whitelist()
def nap_lai(tai_lieu: str) -> None:
    """Nút "Nạp lại" trên form: người có quyền sửa tài liệu được bấm."""
    frappe.has_permission("Tai Lieu Xuong", "write", tai_lieu, throw=True)
    yeu_cau_nap(tai_lieu)


def chay_nap(tai_lieu: str) -> None:
    """Job nền. Nếu tài liệu bị sửa khi đang nạp thì nạp lại (tối đa 3 vòng)."""
    try:
        tep = frappe.db.get_value("Tai Lieu Xuong", tai_lieu, "tep_tai_lieu") or ""
        if Path(tep).suffix.lower() not in (".pdf", ".docx"):
            return _ghi_trang_thai(tai_lieu, "Chưa nạp", "Định dạng không trích được chữ: chỉ làm tệp đính kèm để mở xem.", 0)
        for _vong in range(3):
            dau = _dau_vao(tai_lieu)
            so_doan, so_goi = _nap_mot_tai_lieu(tai_lieu)
            if _dau_vao(tai_lieu) == dau:
                break
        _ghi_trang_thai(tai_lieu, "Xong", f"{so_doan} đoạn: {so_goi} đoạn gọi Gemini, {so_doan - so_goi} đoạn lấy từ bộ đệm", so_doan)
    except Exception as e:
        frappe.db.rollback()
        frappe.log_error(title=f"K10 RAG: nạp {tai_lieu} lỗi", message=frappe.get_traceback())
        _ghi_trang_thai(tai_lieu, "Lỗi", f"{type(e).__name__}: {e}")


def _embedding_co_thu_lai(van_ban: list[str], khoa: str) -> list[list[float]]:
    from rag_core import gemini

    for lan in range(SO_LAN_THU_LAI):
        try:
            return gemini.tao_embedding(van_ban, khoa=khoa, loai="RETRIEVAL_DOCUMENT")
        except gemini.LoiGemini as e:
            if lan == SO_LAN_THU_LAI - 1 or "hết hạn mức" in str(e):  # hết hạn mức ngày: thử lại cũng vô ích
                raise
            time.sleep(NGHI_GIUA_LAN_THU_GIAY)


def _vector_da_co(cac_khoa: list[str]) -> dict[str, list[float]]:
    co_san: dict[str, list[float]] = {}
    for i in range(0, len(cac_khoa), 100):
        for d in frappe.get_all(
            "Doan Tai Lieu", filters={"khoa_cache": ["in", cac_khoa[i : i + 100]]}, fields=["khoa_cache", "vector_json"],
            limit_page_length=0,
        ):
            if d.vector_json:
                co_san[d.khoa_cache] = json.loads(d.vector_json)
    return co_san


def nap_tu_bo_dem_may(duong_dan: str = "du_lieu/cache_vector.json") -> dict:
    """Chạy một lần (bench execute): nạp các tài liệu Chưa nạp / Lỗi bằng vector đã tạo khi nạp trên máy.

    Không gọi Gemini: tài liệu nào có đoạn không khớp khóa bộ đệm thì để nguyên trạng thái và báo ra.
    """
    _them_duong_dan_rag()
    from rag_core import cau_hinh

    tep = Path(duong_dan)
    if not tep.is_absolute():
        tep = cau_hinh.THU_MUC_RAG / tep
    bo_dem = json.loads(tep.read_text(encoding="utf-8"))
    ket_qua = {"xong": [], "thieu_vector": {}, "loi": {}}
    for ten in frappe.get_all("Tai Lieu Xuong", filters={"trang_thai_nap": ["in", ["Chưa nạp", "Lỗi"]]}, pluck="name"):
        tep_tl = frappe.db.get_value("Tai Lieu Xuong", ten, "tep_tai_lieu") or ""
        if Path(tep_tl).suffix.lower() not in (".pdf", ".docx"):
            continue
        try:
            so_doan, thieu = _nap_mot_tai_lieu(ten, bo_dem_ngoai=bo_dem)
            if thieu:
                ket_qua["thieu_vector"][ten] = thieu
                continue
            _ghi_trang_thai(ten, "Xong", f"{so_doan} đoạn: lấy từ bộ đệm khi nạp trên máy, 0 đoạn gọi Gemini", so_doan)
            ket_qua["xong"].append(ten)
        except Exception as e:
            frappe.db.rollback()
            ket_qua["loi"][ten] = f"{type(e).__name__}: {e}"
    print(json.dumps({k: (len(v) if k == "xong" else v) for k, v in ket_qua.items()}, ensure_ascii=False, indent=1))
    return ket_qua


def _nap_mot_tai_lieu(ten: str, bo_dem_ngoai: dict | None = None) -> tuple[int, int]:
    _them_duong_dan_rag()
    from rag_core import nap

    tl = frappe.get_doc("Tai Lieu Xuong", ten)
    if not tl.tep_tai_lieu:
        frappe.throw(_("Tài liệu chưa có tệp đính kèm."))
    duong_dan = Path(frappe.get_doc("File", {"file_url": tl.tep_tai_lieu}).get_full_path())
    ten_file = tl.ten_file or duong_dan.name
    vai_tro = [v for v in tl.vai_tro_duoc_xem.split(";") if v]
    doan = nap.doan_tu_tep(duong_dan, ten_file, tl.khau or "", vai_tro, tl.tieu_de, tl.trang_nap or "", tl.doan_nap or "")
    if not doan:
        frappe.throw(_("Không trích được đoạn nào (kiểm tra trang_nap / doan_nap và định dạng tệp)."))
    van_ban_nhung = nap.gan_khoa_cache(doan)

    vector = _vector_da_co([d["khoa_cache"] for d in doan])
    can_tao = [i for i, d in enumerate(doan) if d["khoa_cache"] not in vector]
    if bo_dem_ngoai is not None:
        for i in can_tao:
            if doan[i]["khoa_cache"] in bo_dem_ngoai:
                vector[doan[i]["khoa_cache"]] = bo_dem_ngoai[doan[i]["khoa_cache"]]
        thieu = [i for i in can_tao if doan[i]["khoa_cache"] not in vector]
        if thieu:
            return len(doan), len(thieu)
        can_tao = []
    if can_tao:
        khoa = _khoa_gemini()
        for bat_dau in range(0, len(can_tao), KHUC_EMBEDDING):
            khuc = can_tao[bat_dau : bat_dau + KHUC_EMBEDDING]
            for i, vec in zip(khuc, _embedding_co_thu_lai([van_ban_nhung[i] for i in khuc], khoa)):
                vector[doan[i]["khoa_cache"]] = vec
    # chỉ ghi sau khi đã có đủ vector: lỗi giữa chừng thì đoạn cũ còn nguyên

    vai_tro_chuoi = ";".join(vai_tro)
    ma_moi = set()
    for d in doan:
        ma_moi.add(d["id"])
        dau = hashlib.sha1(
            json.dumps([ten, d["trang"], d["khau"], vai_tro_chuoi, d["van_ban"], d["khoa_cache"]], ensure_ascii=False).encode()
        ).hexdigest()
        gia_tri = {
            "tai_lieu": ten, "trang": d["trang"], "khau": d["khau"], "vai_tro_duoc_xem": vai_tro_chuoi,
            "van_ban": d["van_ban"], "khoa_cache": d["khoa_cache"], "vector_json": json.dumps(vector[d["khoa_cache"]]),
            "dau_van_tay": dau,
        }
        if frappe.db.exists("Doan Tai Lieu", d["id"]):
            if frappe.db.get_value("Doan Tai Lieu", d["id"], "dau_van_tay") != dau:
                frappe.get_doc("Doan Tai Lieu", d["id"]).update(gia_tri).save(ignore_permissions=True)
        else:
            frappe.get_doc({"doctype": "Doan Tai Lieu", "ma_doan": d["id"], **gia_tri}).insert(ignore_permissions=True)
    for cu in frappe.get_all("Doan Tai Lieu", filters={"tai_lieu": ten}, pluck="name"):
        if cu not in ma_moi:
            frappe.delete_doc("Doan Tai Lieu", cu, ignore_permissions=True, force=True)
    frappe.db.commit()
    xoa_cache_kho()
    return len(doan), len(can_tao)


def xoa_doan_cua(ten: str) -> None:
    """Gọi khi xóa Tai Lieu Xuong: xóa đoạn của nó (nếu không, liên kết chặn việc xóa)."""
    for cu in frappe.get_all("Doan Tai Lieu", filters={"tai_lieu": ten}, pluck="name"):
        frappe.delete_doc("Doan Tai Lieu", cu, ignore_permissions=True, force=True)
    xoa_cache_kho()
