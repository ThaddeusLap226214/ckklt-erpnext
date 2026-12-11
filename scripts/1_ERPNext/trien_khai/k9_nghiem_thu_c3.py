"""K9.C3 — nghiệm thu xuất bảng lương tháng 11 sang Excel cho MISA, bằng REST với `ketoan@` (Accounts Manager).

Đọc phiếu lương đã Submit của K6 (3 người, kỳ 01–30/11/2026); không tạo chứng từ mới. Báo cáo "CKKLT Xuất Excel cho MISA - Bảng lương", tải Excel thật,
điền ô `ckklt_da_xuat_misa` để thử chống xuất trùng rồi **xóa** ô thử cuối script. Cột MISA ↔ cột Excel vẫn là Giả định (G-K9-1, G-K9-2).
Cần chạy trước: k9_cau_hinh.py (phần C3), k6_cau_hinh.py, k6_du_lieu.py, k6_nghiem_thu.py (tạo 3 phiếu lương).
    python -X utf8 scripts/1_ERPNext/trien_khai/k9_nghiem_thu_c3.py
"""

import io
import json
import urllib.parse
import urllib.request
from pathlib import Path

import _moi_truong

_moi_truong.nap_env()

import k6_nghiem_thu as k6  # noqa: E402
import openpyxl  # noqa: E402
from erp_client import ERPNext  # noqa: E402

KQ_FILE = Path(__file__).with_name("k9_nghiem_thu_c3_ket_qua.json")
BC_MISA = "CKKLT Xuất Excel cho MISA - Bảng lương"
CHUA_XUAT, GOM_XUAT = "Chỉ phiếu lương chưa xuất", "Gồm cả phiếu lương đã xuất"
so, bi_chan, chay_bc, phien, ur = k6.so, k6.bi_chan, k6.chay_bc, k6.phien, k6.ur
HOM_NAY = k6.HOM_NAY


def tai_excel(erp, ten, loc):
    """Gọi đúng API mà nút Menu → Export → Excel của báo cáo gọi; trả về (tên cột, các dòng) đọc lại từ file .xlsx thật và bytes."""
    data = urllib.parse.urlencode({"report_name": ten, "file_format_type": "Excel", "filters": json.dumps(loc)}).encode()
    req = urllib.request.Request(erp.url + "/api/method/frappe.desk.query_report.export_query", data=data, method="POST")
    with erp.opener.open(req) as r:
        b = r.read()
    ws = openpyxl.load_workbook(io.BytesIO(b)).active
    dong = [list(r) for r in ws.iter_rows(values_only=True) if any(v not in (None, "") for v in r)]
    return dong[0], dong[1:], b


def luu_mau(ten_file, noi_dung):
    k6.MAU.mkdir(parents=True, exist_ok=True)
    (k6.MAU / ten_file).write_bytes(noi_dung)


def kb_c(adm, kt):
    k6.tieu_de("C — K9.C3 xuất bảng lương sang Excel cho MISA")
    loc = {"tu_ngay": "2026-11-01", "den_ngay": "2026-11-30", "da_xuat": CHUA_XUAT}
    ten_ss = {r["employee"]: r["name"] for r in adm.danh_sach("Salary Slip", loc=[["docstatus", "=", 1], ["start_date", ">=", "2026-11-01"], ["end_date", "<=", "2026-11-30"]],
                                                              truong=["name", "employee"])}
    for t in ten_ss.values():
        adm._goi("PUT", ur("Salary Slip", t), {"ckklt_da_xuat_misa": None})
    nhan, dong, _ = chay_bc(kt, BC_MISA, loc)
    so("C3", "Báo cáo 'Xuất Excel cho MISA - Bảng lương' kỳ 01–30/11 (ketoan@): 3 phiếu lương đã Submit", 3, len(dong))
    gross = sum(float(r["Lương gộp"]) for r in dong)
    so("C3", "Σ lương gộp = Σ gross_pay của 3 phiếu (đọc từ chứng từ)", sum(adm.lay("Salary Slip", t)["gross_pay"] for t in ten_ss.values()), gross, dung_sai=1)
    so("C3", "Σ khấu trừ = 1.207.500 + 1.146.600 + 997.500", 3_351_600, sum(float(r["Khấu trừ"]) for r in dong), dung_sai=1)
    so("C3", "Σ thực lĩnh = 29.754.745 (khớp bảng lương B)", 29_754_745, sum(float(r["Thực lĩnh"]) for r in dong), dung_sai=2)
    so("C3", "Mỗi dòng: lương gộp − khấu trừ = thực lĩnh", True, all(abs(float(r["Lương gộp"]) - float(r["Khấu trừ"]) - float(r["Thực lĩnh"])) <= 1 for r in dong))
    so("C3", "Diễn giải mỗi dòng 'Lương tháng 11/2026 - <tên>'", True, all(r["Diễn giải"].startswith("Lương tháng 11/2026 - ") for r in dong))
    cot, hang, b = tai_excel(kt, BC_MISA, loc)
    so("C3", "Tải Excel thật (API của Menu → Export → Excel): đủ 9 cột, 3 dòng", [9, 3], [len(cot), len(hang)])
    luu_mau("bang-luong-thang-11.xlsx", b)
    # chống xuất trùng
    for t in ten_ss.values():
        kt._goi("PUT", ur("Salary Slip", t), {"ckklt_da_xuat_misa": HOM_NAY})
    try:
        so("C3", "Sau khi điền 'Ngày đã xuất sang MISA' trên 3 phiếu, báo cáo cùng kỳ ra 0 dòng", 0, len(chay_bc(kt, BC_MISA, loc)[1]))
        so("C3", "Chọn 'Gồm cả phiếu lương đã xuất' thì 3 dòng trở lại", 3, len(chay_bc(kt, BC_MISA, {**loc, "da_xuat": GOM_XUAT})[1]))
        t0 = next(iter(ten_ss.values()))
        chan = bi_chan(lambda: kt._goi("PUT", ur("Salary Slip", t0), {"employee_name": "Đổi tên thử"}))[0]
        so("C3", "Phiếu đã Submit: sửa trường khác (tên) vẫn bị chặn; chỉ ô đánh dấu đổi được", True, chan)
    finally:
        for t in ten_ss.values():
            adm._goi("PUT", ur("Salary Slip", t), {"ckklt_da_xuat_misa": None})
    so("C3", "Đã xóa ô thử: báo cáo ra lại 3 dòng cho Lập tự bấm", 3, len(chay_bc(kt, BC_MISA, loc)[1]))
    so("C3", "Quyền: kinhdoanh@ không mở được báo cáo bảng lương", True, bi_chan(lambda: chay_bc(phien("kinhdoanh"), BC_MISA, loc))[0])
    so("C3", "Quyền: hanhchinh@ (HR User, không phải kế toán) không mở được báo cáo bảng lương", True, bi_chan(lambda: chay_bc(phien("hanhchinh"), BC_MISA, loc))[0])


def main():
    adm = ERPNext()
    kt = phien("ketoan")
    kb_c(adm, kt)
    khop = sum(r["khop"] for r in k6.ket_qua)
    print(f"\n=== K9.C3: {khop}/{len(k6.ket_qua)} mục khớp ===")
    for r in k6.ket_qua:
        if not r["khop"]:
            print("  LỆCH:", r["muc"], r["mong_doi"], "|", r["may_ra"])
    KQ_FILE.write_text(json.dumps({"ngay": HOM_NAY, "tong": len(k6.ket_qua), "khop": khop, "ket_qua": k6.ket_qua}, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
