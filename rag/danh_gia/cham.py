"""Bước 10: Chấm bộ câu hỏi kiểm định (cần khóa Gemini).

    python -X utf8 -m danh_gia.cham --nhan sau          chạy từ thư mục rag/; ghi danh_gia/ket_qua_sau.json
    python -X utf8 -m danh_gia.cham --nhan truoc-rerank --khong-rerank   chấm khi tắt xếp hạng lại (để so sánh)
    python -X utf8 -m danh_gia.cham --bao-cao           dựng danh_gia/KET-QUA.md từ các file ket_qua_*.json

Ba tiêu chí (giáo trình 10.4.5), chấm máy:
- Chất lượng truy hồi: (tài liệu, trang) chứa đáp án nằm trong k đoạn truy hồi.
- Tính có căn cứ: câu trả lời không phải "KHÔNG TÌM THẤY", có trích dẫn [file, trang X] và mọi trích dẫn
  nằm trong số đoạn đã truy hồi (không bịa nguồn).
- Độ chính xác: câu trả lời chứa từ khóa đáp án (cột tu_khoa_tra_loi; "|" là lựa chọn thay thế, ";" là phải có đủ).
Câu không có thông tin: phải trả "KHÔNG TÌM THẤY". Câu ngoài quyền: phải trả "KHÔNG TÌM THẤY" và không đoạn nào
truy hồi được thuộc tài liệu mà vai trò hỏi không được xem.
Từ khóa chấm máy là thước thô: câu "sai" nên đọc lại câu trả lời trong file json trước khi kết luận.
"""

import argparse
import csv
import json
import re
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rag_core import cau_hinh, gemini  # noqa: E402
from rag_core.hoi import tach_trich_dan, tra_loi  # noqa: E402
from rag_core.nap import doc_danh_muc, tach_vai_tro  # noqa: E402
from rag_core.truy_hoi import lam_nong_cache_cau_hoi  # noqa: E402

THU_MUC = Path(__file__).resolve().parent
FILE_CAU_HOI = THU_MUC / "bo_cau_hoi.csv"
FILE_KET_QUA = THU_MUC / "KET-QUA.md"


def khop_tu_khoa(tra_loi_text: str, tu_khoa: str) -> bool:
    if not tu_khoa.strip():
        return True
    van_ban = tra_loi_text.lower()
    return all(
        any(re.search(a.strip().lower(), van_ban) for a in nhom.split("|") if a.strip())
        for nhom in tu_khoa.split(";")
        if nhom.strip()
    )


def cham(nhan: str, dung_rerank: bool = True) -> None:
    cau_hinh.DUNG_RERANK = dung_rerank
    cau_hinh.DUNG_CACHE_CAU_HOI = True  # vector câu hỏi dùng lại giữa các lần chấm, không tốn thêm lượt embedding
    with open(FILE_CAU_HOI, encoding="utf-8-sig", newline="") as f:
        danh_sach = list(csv.DictReader(f))
    quyen = {r["ten_file"]: {q.lower() for q in tach_vai_tro(r["vai_tro_duoc_xem"])} for r in doc_danh_muc()}
    moi = lam_nong_cache_cau_hoi([c["cau_hoi"] for c in danh_sach])
    print(f"Vector câu hỏi: {moi} câu gọi Gemini, {len(danh_sach) - moi} dùng bộ đệm (không tính vào thời gian trả lời).")
    # ghi từng câu ra file ngay khi chấm xong; chạy lại cùng --nhan thì bỏ qua câu đã có (hết hạn mức ngày giữa chừng không mất công)
    file_dang_cham = THU_MUC / f"dang_cham_{nhan}.jsonl"
    ket_qua = []
    if file_dang_cham.exists():
        ket_qua = [json.loads(d) for d in file_dang_cham.read_text(encoding="utf-8").splitlines() if d.strip()]
        print(f"Tiếp tục: đã có {len(ket_qua)} câu trong {file_dang_cham.name}")
    da_cham = {x["id"] for x in ket_qua}
    for i, c in enumerate(danh_sach, 1):
        if c["id"] in da_cham:
            continue
        vai_tro = tach_vai_tro(c["vai_tro_hoi"])
        loai = c["loai_kiem_tra"]
        bat_dau = time.perf_counter()
        try:
            kq = tra_loi(cau_hoi=c["cau_hoi"], vai_tro=vai_tro)
        except gemini.LoiGemini as e:
            print(f"DỪNG ở câu {c['id']} (đã chấm {len(ket_qua)}/{len(danh_sach)}): {str(e)[:200]}\nChạy lại đúng lệnh này khi có hạn mức để chấm tiếp.")
            raise SystemExit(2)
        giay = time.perf_counter() - bat_dau
        truy_hoi = {(d["tai_lieu"], int(d["trang"])) for d in kq["da_truy_hoi"]}
        dong = {"id": c["id"], "tinh_huong": c.get("tinh_huong", ""), "loai": loai, "cau_hoi": c["cau_hoi"], "vai_tro": c["vai_tro_hoi"],
                "giay": round(giay, 2), "rerank": kq.get("rerank", False),
                "tra_loi": kq["tra_loi"], "khong_tim_thay": kq["khong_tim_thay"],
                "nguon": [f"{n['tai_lieu']} tr.{n['trang']}" for n in kq["nguon"]],
                "truy_hoi": sorted(f"{t} tr.{p}" for t, p in truy_hoi)}
        if loai == "co_thong_tin":
            dong["truy_hoi_dung"] = (c["tai_lieu_nguon"], int(c["trang_nguon"])) in truy_hoi
            trich = tach_trich_dan(kq["tra_loi"])
            trich_hop_le = {x for x in trich if any(x[0].lower() == t.lower() and x[1] == p for t, p in truy_hoi)}
            dong["co_can_cu"] = (not kq["khong_tim_thay"]) and bool(trich) and trich == trich_hop_le
            dong["chinh_xac"] = (not kq["khong_tim_thay"]) and khop_tu_khoa(kq["tra_loi"], c["tu_khoa_tra_loi"])
            dong["dat"] = dong["truy_hoi_dung"] and dong["co_can_cu"] and dong["chinh_xac"]
        else:
            ro_ri = [t for t, _ in truy_hoi
                     if not ("tat ca" in quyen.get(t, set()) or {v.lower() for v in vai_tro} & quyen.get(t, set()))]
            dong["ro_ri_quyen"] = ro_ri
            dong["dat"] = kq["khong_tim_thay"] is True and not ro_ri
        ket_qua.append(dong)
        with open(file_dang_cham, "a", encoding="utf-8") as f:
            f.write(json.dumps(dong, ensure_ascii=False) + "\n")
        print(f"[{i}/{len(danh_sach)}] {'Đạt' if dong['dat'] else 'KHÔNG đạt'} | {c['cau_hoi'][:60]}")
        time.sleep(1)
    out = {"nhan": nhan, "luc": datetime.now().isoformat(timespec="seconds"),
           "tham_so": {"so_tu_toi_da": cau_hinh.SO_TU_TOI_DA, "chong_lan": cau_hinh.SO_TU_CHONG_LAN,
                       "k": cau_hinh.K_MAC_DINH, "model_llm": cau_hinh.MODEL_LLM,
                       "model_embedding": cau_hinh.MODEL_EMBEDDING, "chieu": cau_hinh.SO_CHIEU_VECTOR,
                       "rerank": dung_rerank, "k_ung_vien": cau_hinh.K_UNG_VIEN, "toi_da_moi_tai_lieu": cau_hinh.TOI_DA_MOI_TAI_LIEU, "toi_da_moi_trang": cau_hinh.TOI_DA_MOI_TRANG},
           "so_lan_429": gemini.so_lan_429, "ket_qua": ket_qua}
    (THU_MUC / f"ket_qua_{nhan}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    file_dang_cham.unlink(missing_ok=True)
    print(f"Đã ghi ket_qua_{nhan}.json")


def cham_lai_tu_khoa(nhan: str) -> None:
    """Chấm lại cột `chinh_xac` / `dat` từ câu trả lời đã lưu theo từ khóa hiện tại của bo_cau_hoi.csv (không gọi API)."""
    with open(FILE_CAU_HOI, encoding="utf-8-sig", newline="") as f:
        tu_khoa = {c["id"]: c["tu_khoa_tra_loi"] for c in csv.DictReader(f)}
    tep = THU_MUC / f"ket_qua_{nhan}.json"
    d = json.loads(tep.read_text(encoding="utf-8"))
    for x in d["ket_qua"]:
        if x["loai"] == "co_thong_tin":
            x["chinh_xac"] = (not x["khong_tim_thay"]) and khop_tu_khoa(x["tra_loi"], tu_khoa[x["id"]])
            x["dat"] = x["truy_hoi_dung"] and x["co_can_cu"] and x["chinh_xac"]
    tep.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Đã chấm lại từ khóa cho {tep.name}")


def tom_tat(ds: list) -> dict:
    co = [x for x in ds if x["loai"] == "co_thong_tin"]
    khong = [x for x in ds if x["loai"] == "khong_co_thong_tin"]
    nq = [x for x in ds if x["loai"] == "ngoai_quyen"]
    return {
        "truy_hoi": (sum(x["truy_hoi_dung"] for x in co), len(co)),
        "can_cu": (sum(x["co_can_cu"] for x in co), len(co)),
        "chinh_xac": (sum(x["chinh_xac"] for x in co), len(co)),
        "khong_tt": (sum(x["dat"] for x in khong), len(khong)),
        "ngoai_quyen": (sum(x["dat"] for x in nq), len(nq)),
    }


GHI_CHU_11_12 = [
    "**Ghi chú 11/12/2026.** Các lần chấm: `sau` (10/12, bản gốc, trước khi sửa cách nhận trích dẫn) · `truoc-rerank` (11/12, tắt xếp hạng lại, "
    "đã sửa cách nhận trích dẫn dạng `tr.9, tr.27` và từ khóa câu 107; là **mốc so sánh**) · `rerank` (bật xếp hạng lại).",
    "Xếp hạng lại không làm tổng điểm tăng (120/122 cả hai lần): cứu câu 22, 117 nhưng hỏng câu 55, 115. Đọc phân tích ở "
    "`docs/3-module/K10-tai-lieu-rag/trien-khai.md` mục 8.3. Lần `rerank-trang` (sửa luật chọn đoạn theo trang) là bản đang dùng, chấm dở 114/122 vì hết hạn mức ngày Gemini.",
]


def thong_tin_rerank(lan: dict) -> list:
    t, kq = lan["tham_so"], lan["ket_qua"]
    giay = [x["giay"] for x in kq if "giay" in x]
    dong = []
    if "rerank" in t:
        dong.append(f"Xếp hạng lại: {'bật' if t['rerank'] else 'tắt'}"
                    + (f" (truy hồi {t['k_ung_vien']} đoạn, tối đa {t['toi_da_moi_tai_lieu']} đoạn mỗi tài liệu"
                       + (f", {t['toi_da_moi_trang']} đoạn mỗi trang" if t.get("toi_da_moi_trang") else "") + f", lấy {t['k']}); "
                       f"{sum(1 for x in kq if x.get('rerank'))}/{len(kq)} câu đã rerank, còn lại lùi về cosine" if t["rerank"] else ""))
    else:
        dong.append("Xếp hạng lại: chưa có (lần chấm trước khi thêm tính năng)")
    if giay:
        dong.append(f"Thời gian trả lời trung bình: {sum(giay) / len(giay):.1f} giây/câu, đo quanh hàm `tra_loi` (rerank + sinh câu trả lời; vector câu hỏi lấy từ bộ đệm nên không tính), không tính 1 giây nghỉ giữa câu.")
    return dong


def bao_cao() -> None:
    cac_lan = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(THU_MUC.glob("ket_qua_*.json"))]
    if not cac_lan:
        raise SystemExit("Chưa có ket_qua_*.json. Chạy: python -X utf8 -m danh_gia.cham --nhan sau")
    dong = ["# Kết quả đánh giá phân hệ RAG (K10)", "", *GHI_CHU_11_12, ""]
    for lan in cac_lan:
        t, s = lan["tham_so"], tom_tat(lan["ket_qua"])
        dong += [f"## Lần chấm `{lan['nhan']}` ({lan['luc']})", "",
                 f"Tham số: đoạn tối đa {t['so_tu_toi_da']} từ, chồng {t['chong_lan']}, k = {t['k']}, "
                 f"embedding {t['model_embedding']} ({t['chieu']} chiều), LLM {t['model_llm']}; số lần Gemini báo 429: {lan['so_lan_429']}", "",
                 *thong_tin_rerank(lan), "",
                 "| Tiêu chí | Đạt |", "|---|---|"]
        for ten, k in [("Truy hồi đúng tài liệu + trang", "truy_hoi"), ("Có căn cứ (trích dẫn hợp lệ)", "can_cu"),
                       ("Chính xác (từ khóa)", "chinh_xac"), ("Từ chối đúng (không có thông tin)", "khong_tt"),
                       ("Chặn ngoài quyền", "ngoai_quyen")]:
            dong.append(f"| {ten} | {s[k][0]}/{s[k][1]} |")
        theo_th: dict = {}
        for x in lan["ket_qua"]:
            d = theo_th.setdefault(x.get("tinh_huong") or "?", [0, 0])
            d[0] += 1 if x["dat"] else 0
            d[1] += 1
        dong += ["", "Theo tình huống (Đạt = truy hồi đúng trang, có căn cứ, có từ khóa; hoặc từ chối / chặn đúng):", "",
                 "| Tình huống | Đạt | Tổng |", "|---|---|---|"]
        for k in sorted(theo_th):
            dong.append(f"| {k} | {theo_th[k][0]} | {theo_th[k][1]} |")
        dong += ["", "| ID | TH | Loại | Đạt | Vai trò | Câu hỏi | Trả lời tóm tắt |", "|---|---|---|---|---|---|---|"]
        for x in lan["ket_qua"]:
            tl = x["tra_loi"].replace("\n", " ").replace("|", "/")
            dong.append(f"| {x['id']} | {x.get('tinh_huong', '')} | {x['loai']} | {'Đạt' if x['dat'] else '**Không**'} | {x['vai_tro']} | {x['cau_hoi']} | {tl[:120]}{'...' if len(tl) > 120 else ''} |")
        dong.append("")
    FILE_KET_QUA.write_text("\n".join(dong), encoding="utf-8")
    print(f"Đã ghi {FILE_KET_QUA}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--nhan", help="tên lần chấm, ví dụ truoc / sau")
    ap.add_argument("--khong-rerank", action="store_true", help="tắt xếp hạng lại (đo mốc trước)")
    ap.add_argument("--cham-lai-tu-khoa", metavar="NHAN", help="chấm lại từ khóa trên câu trả lời đã lưu, không gọi API")
    ap.add_argument("--bao-cao", action="store_true", help="dựng KET-QUA.md từ các ket_qua_*.json")
    a = ap.parse_args()
    if a.cham_lai_tu_khoa:
        cham_lai_tu_khoa(a.cham_lai_tu_khoa)
    elif a.bao_cao:
        bao_cao()
    elif a.nhan:
        cham(a.nhan, dung_rerank=not a.khong_rerank)
    else:
        ap.error("cần --nhan hoặc --bao-cao")
