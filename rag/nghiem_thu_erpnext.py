"""Nghiệm thu K10 trên ERPNext bằng REST (user mẫu của dev/.env). In từng kiểm tra: ĐẠT / KHÔNG ĐẠT / BỎ QUA.

Phần hỏi đáp cần khóa Gemini đã đặt vào site (bench set-config gemini_api_key) và kho đoạn đã nạp bằng
nap_vao_erpnext.py; chưa có thì các mục đó ghi BỎ QUA.

    python -X utf8 nghiem_thu_erpnext.py
"""

import os
import re
import sys
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nap_vao_erpnext import ERPNext, doc_env_dev  # noqa: E402

ENV = doc_env_dev()
GOC = os.getenv("ERP_URL", f"http://127.0.0.1:{ENV.get('WEB_PORT', '8100')}")
HOST = f"{ENV.get('SITE_NAME', 'ckklt.localhost')}:{ENV.get('WEB_PORT', '8100')}"
MAT_KHAU = os.getenv("USER_MAU_PASSWORD") or ENV.get("USER_MAU_PASSWORD")
ket_qua = []


def dang_nhap(user: str) -> requests.Session:
    s = requests.Session()
    s.headers["Host"] = HOST
    r = s.post(f"{GOC}/api/method/login", data={"usr": f"{user}@ckklt.local", "pwd": MAT_KHAU}, timeout=60)
    r.raise_for_status()
    return s


def ghi(ten: str, dat: bool | None, chi_tiet: str = "") -> None:
    nhan = "BỎ QUA" if dat is None else ("ĐẠT" if dat else "KHÔNG ĐẠT")
    ket_qua.append(dat)
    print(f"[{nhan}] {ten}" + (f" — {chi_tiet}" if chi_tiet else ""))


def hoi(s, cau_hoi):
    r = s.post(f"{GOC}/api/method/ckklt.rag_api.hoi_tai_lieu", json={"cau_hoi": cau_hoi}, timeout=300)
    return r.status_code, (r.json() if r.headers.get("content-type", "").startswith("application/json") else {})


TAI_LIEU_THU = "Manual_Cat_Baileigh-SH12010.pdf"
TRANG_BO_BOT = 21


def doi_nap_xong(erp: ERPNext, ten: str, toi_da_giay: int = 900) -> dict:
    han = time.time() + toi_da_giay
    while time.time() < han:
        d = erp.lay_mot("Tai Lieu Xuong", ten)
        if d["trang_thai_nap"] != "Đang nạp":
            return d
        time.sleep(5)
    return d


def so_goi(d: dict) -> int | None:
    m = re.search(r"(\d+) đoạn gọi Gemini", d.get("thong_bao_nap") or "")
    return int(m[1]) if m else None


def nghiem_thu_nap(tt) -> None:
    """Nạp tự động trong ERPNext: sửa trang_nap → job chạy → số đoạn đổi đúng, đoạn không đổi không gọi lại Gemini."""
    erp = ERPNext()
    ten = erp.lay("Tai Lieu Xuong", filters=f'[["ten_file","=","{TAI_LIEU_THU}"]]', fields='["name"]')[0]["name"]
    d0 = doi_nap_xong(erp, ten)
    n0, trang0 = d0["so_doan"], d0["trang_nap"]
    ghi(f"{TAI_LIEU_THU}: đã nạp xong, có đoạn", d0["trang_thai_nap"] == "Xong" and n0 > 0, f"{d0['trang_thai_nap']}, {n0} đoạn; {d0['thong_bao_nap']}")

    moi = trang0.replace("18-21", "18-20")
    erp.sua("Tai Lieu Xuong", ten, {"trang_nap": moi})
    d1 = doi_nap_xong(erp, ten)
    ghi("Bỏ trang 21 khỏi trang_nap → job tự chạy, số đoạn giảm", d1["trang_thai_nap"] == "Xong" and d1["so_doan"] < n0, f"{n0} → {d1['so_doan']} đoạn")
    ghi("Các đoạn không đổi KHÔNG gọi lại Gemini", so_goi(d1) == 0, d1["thong_bao_nap"])
    so_doan_db = len(erp.lay("Doan Tai Lieu", filters=f'[["tai_lieu","=","{ten}"]]', fields='["name"]', limit_page_length=0))
    ghi("Số Doan Tai Lieu trong CSDL khớp số đoạn trên form", so_doan_db == d1["so_doan"], f"{so_doan_db} bản ghi")

    code, d = hoi(tt, "Theo manual máy cắt thủy lực SH-12010, khe hở lưỡi cắt nên bằng bao nhiêu phần trăm độ dày vật liệu?")
    if code == 200:
        m = d["message"]
        ghi("Hỏi đáp vẫn đúng sau khi nạp lại (SH-12010 tr.18)", (not m["khong_tim_thay"]) and any(n["trang"] == 18 for n in m["nguon"]) and "7" in m["tra_loi"],
            f"nguồn {[(n['tai_lieu'], n['trang']) for n in m['nguon']]}; {m['tra_loi'][:80]}")
    else:
        ghi("Hỏi đáp vẫn đúng sau khi nạp lại", None, f"HTTP {code}")

    erp.sua("Tai Lieu Xuong", ten, {"trang_nap": trang0})
    d2 = doi_nap_xong(erp, ten)
    if d2["trang_thai_nap"] == "Lỗi" and "429" in (d2["thong_bao_nap"] or ""):
        # hết hạn mức Gemini: job phải báo Lỗi và KHÔNG làm hỏng đoạn cũ
        so_doan_sau = len(erp.lay("Doan Tai Lieu", filters=f'[["tai_lieu","=","{ten}"]]', fields='["name"]', limit_page_length=0))
        ghi("Hết hạn mức Gemini → trạng thái Lỗi, đoạn cũ còn nguyên", so_doan_sau == d1["so_doan"], f"{so_doan_sau} đoạn; {d2['thong_bao_nap'][:90]}")
        ghi("Khôi phục trang_nap → số đoạn về như cũ", None, "chưa kiểm: cần embedding 3 đoạn, hạn mức ngày Gemini đã cạn")
    else:
        ghi("Khôi phục trang_nap → số đoạn về như cũ", d2["trang_thai_nap"] == "Xong" and d2["so_doan"] == n0, f"{d2['so_doan']} đoạn; {d2['thong_bao_nap']}")
        # 0 lượt gọi cũng đúng: vector của trang này có thể còn trong bộ đệm ghi theo lô của lần nạp trước
        g = so_goi(d2)
        ghi("Thêm lại trang: chỉ đoạn của trang đó được gọi Gemini", g is not None and g <= n0 - d1["so_doan"], d2["thong_bao_nap"])

    r = erp.s.post(f"{erp.goc}/api/method/ckklt.rag_nap.nap_lai", json={"tai_lieu": ten}, timeout=60)
    d3 = doi_nap_xong(erp, ten)
    ghi('Nút "Nạp lại" chạy job, không gọi Gemini (đoạn không đổi)', r.status_code == 200 and d3["trang_thai_nap"] == "Xong" and so_goi(d3) == 0, d3["thong_bao_nap"])
    r = tt.post(f"{GOC}/api/method/ckklt.rag_nap.nap_lai", json={"tai_lieu": ten}, timeout=60)
    ghi('Tổ trưởng KHÔNG bấm được "Nạp lại"', r.status_code == 403, f"HTTP {r.status_code}")


def main() -> None:
    if not MAT_KHAU:
        sys.exit("Thiếu USER_MAU_PASSWORD trong dev/.env")
    kd, tt, qd = dang_nhap("kinhdoanh"), dang_nhap("totruong"), dang_nhap("quandoc")

    # 1. Quyền DocType: chỉ vai trò cần mới đọc được
    for ten, s in (("kinhdoanh@ (Sales User)", kd), ("totruong@ (CKKLT Tổ trưởng)", tt)):
        for doctype in ("Doan Tai Lieu", "Tai Lieu Xuong"):
            r = s.get(f"{GOC}/api/resource/{doctype}", params={"limit_page_length": 1})
            ghi(f"{ten} KHÔNG đọc được danh sách {doctype}", r.status_code == 403, f"HTTP {r.status_code}")
    r = qd.get(f"{GOC}/api/resource/Tai Lieu Xuong", params={"limit_page_length": 0})
    ghi("quandoc@ (Manufacturing Manager) đọc được danh sách Tai Lieu Xuong", r.status_code == 200 and len(r.json()["data"]) >= 20,
        f"{len(r.json().get('data', []))} tài liệu" if r.status_code == 200 else f"HTTP {r.status_code}")
    r = qd.get(f"{GOC}/api/resource/Doan Tai Lieu", params={"limit_page_length": 1})
    ghi("quandoc@ KHÔNG đọc được Doan Tai Lieu (chỉ System Manager)", r.status_code == 403, f"HTTP {r.status_code}")

    # 2. Mở tệp nguồn theo vai trò
    url = f"{GOC}/api/method/ckklt.rag_api.tai_tep"
    r = tt.get(url, params={"tai_lieu": "Manual_ChanCNC_Baileigh-BP3305CNC.pdf"})
    ghi("totruong@ mở được manual máy chấn", r.status_code == 200 and r.content[:4] == b"%PDF", f"HTTP {r.status_code}, {len(r.content)} byte")
    r = kd.get(url, params={"tai_lieu": "Manual_ChanCNC_Baileigh-BP3305CNC.pdf"})
    ghi("kinhdoanh@ KHÔNG mở được manual máy chấn", r.status_code == 403, f"HTTP {r.status_code}")
    r = kd.get(url, params={"tai_lieu": "SDS_XuLyBeMat_MicrolokMZN.pdf"})
    ghi("kinhdoanh@ mở được SDS (tài liệu Tat ca)", r.status_code == 200 and r.content[:4] == b"%PDF", f"HTTP {r.status_code}")
    r = requests.get(url, params={"tai_lieu": "SDS_XuLyBeMat_MicrolokMZN.pdf"}, headers={"Host": HOST})
    ghi("Khách chưa đăng nhập KHÔNG mở được tệp", r.status_code in (401, 403), f"HTTP {r.status_code}")

    # 2b. Trang Tra cứu tài liệu mở được (REST lấy định nghĩa trang như giao diện làm)
    r = tt.get(f"{GOC}/api/method/frappe.desk.desk_page.getpage", params={"name": "tra-cuu-tai-lieu"})
    ghi("totruong@ mở được trang Tra cứu tài liệu", r.status_code == 200 and "tra-cuu-tai-lieu" in r.text, f"HTTP {r.status_code}, {len(r.content)} byte")

    # 3. Hỏi đáp (cần khóa)
    code, d = hoi(tt, "Vành chắn bảo vệ của máy mài góc cầm tay có bắt buộc phải lắp không?")
    if code != 200:
        thong_bao = d.get("exc_type", "") + str(d.get("_server_messages", ""))[:160]
        ghi("totruong@ hỏi có thông tin → có nguồn", None, f"HTTP {code}: {thong_bao}")
        ghi("kinhdoanh@ hỏi ngoài quyền → bị chặn", None, "chưa có khóa Gemini / kho đoạn")
    else:
        m = d["message"]
        ghi("totruong@ hỏi có thông tin → có nguồn", (not m["khong_tim_thay"]) and bool(m["nguon"]),
            f"nguồn: {[(n['tai_lieu'], n['trang']) for n in m['nguon']]}")
        code, d = hoi(kd, "Tăng ca vào ngày thường được trả ít nhất bao nhiêu phần trăm lương?")
        m = d.get("message", {})
        ghi("kinhdoanh@ hỏi luật lao động (tài liệu Tat ca) → có nguồn", code == 200 and (not m.get("khong_tim_thay")) and bool(m.get("nguon")),
            f"nguồn: {[(n['tai_lieu'], n['trang']) for n in m.get('nguon', [])]}; trả lời: {str(m.get('tra_loi', ''))[:90]}")
        code, d = hoi(kd, "Theo manual máy chấn thủy lực BP-3305CNC, áp suất thủy lực tối đa của máy là bao nhiêu?")
        m = d.get("message", {})
        ghi("kinhdoanh@ hỏi manual máy chấn (ngoài quyền) → bị chặn", code == 200 and m.get("khong_tim_thay") is True and not m.get("nguon"),
            f"khong_tim_thay={m.get('khong_tim_thay')}, nguồn={m.get('nguon')}")
    # 4. Nạp tự động trong ERPNext (job nền)
    nghiem_thu_nap(tt)
    thieu = sum(1 for x in ket_qua if x is False)
    print(f"Tổng: {sum(1 for x in ket_qua if x)} đạt, {thieu} không đạt, {sum(1 for x in ket_qua if x is None)} bỏ qua")
    sys.exit(1 if thieu else 0)


if __name__ == "__main__":
    main()
