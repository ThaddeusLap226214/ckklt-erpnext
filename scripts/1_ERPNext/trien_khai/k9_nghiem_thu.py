"""K9 — nghiệm thu bằng REST, đăng nhập đúng user mẫu (ketoan@ làm các bước kế toán; kho@, kinhdoanh@ kiểm bị chặn).

Dùng chứng từ có sẵn của K1–K4, K7 (không tạo chứng từ mới); đọc số kỳ vọng độc lập bằng Administrator từ chính chứng từ (không qua báo cáo).
  A  xuất vật tư tháng 11: tổng, mã MISA, tải Excel thật, chống xuất trùng, chế độ tổng hợp (K9 mục 5 kịch bản A)
  B  hóa đơn bán Đơn 3 (`ACC-SINV-2026-00007`): báo cáo, Excel, chép số + ngày hóa đơn sau Submit, biến mất khỏi báo cáo (kịch bản B)
  C  hóa đơn mua tháng 11 (C4): báo cáo, Excel, chống xuất trùng
  D  C5: chi phí giờ trạm = Σ `workstation_costs`; quyền sửa của kế toán
Mọi ô đánh dấu / số hóa đơn điền khi thử đều được xóa lại cuối script để Lập tự bấm lại; trạng thái dở dang lưu ở k9_nghiem_thu_trang_thai.json.
Cần chạy trước: k9_cau_hinh.py, k9_du_lieu.py.
    python -X utf8 scripts/1_ERPNext/trien_khai/k9_nghiem_thu.py
"""

import io
import json
import os
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

import _moi_truong

_moi_truong.nap_env()

import k9_du_lieu  # noqa: E402
import openpyxl  # noqa: E402
from erp_client import ERPNext, LoiERP  # noqa: E402

TT_FILE = Path(__file__).with_name("k9_nghiem_thu_trang_thai.json")
KQ_FILE = Path(__file__).with_name("k9_nghiem_thu_ket_qua.json")
MAU = Path(__file__).resolve().parents[3] / "docs" / "3-module" / "K9-dong-bo-misa" / "mau"
HOM_NAY = date.today().isoformat()

BC_VT = "CKKLT Xuất vật tư tháng cho MISA"
BC_BAN = "CKKLT Xuất Excel cho MISA - Hóa đơn bán"
BC_MUA = "CKKLT Xuất Excel cho MISA - Hóa đơn mua"
CHI_TIET, TONG_HOP = "Chi tiết theo phiếu", "Tổng hợp theo vật tư"
CHUA_XUAT, GOM_XUAT = "Chỉ phiếu chưa xuất", "Gồm cả phiếu đã xuất"
CHUA_HD, GOM_HD = "Chỉ hóa đơn chưa xuất", "Gồm cả hóa đơn đã xuất"
CHUA_PH, GOM_PH = "Chỉ hóa đơn chưa có số MISA", "Gồm cả hóa đơn đã có số MISA"
HD_DON3 = "ACC-SINV-2026-00007"

ket_qua = []
ghi_chu = []
tt = json.loads(TT_FILE.read_text(encoding="utf-8")) if TT_FILE.exists() else {"dang_danh_dau": []}


def luu():
    TT_FILE.write_text(json.dumps(tt, ensure_ascii=False, indent=1), encoding="utf-8")


def phien(user):
    return ERPNext(user=f"{user}@ckklt.local", password=os.environ["CKKLT_USER_PASSWORD"])


def tieu_de(s):
    print(f"\n=== {s} ===")


def so(kb, muc, mong, may, chung_tu="", dung_sai=0.5):
    mong = sorted(mong) if isinstance(mong, set) else mong
    may = sorted(may) if isinstance(may, set) else may
    nums = isinstance(mong, (int, float)) and isinstance(may, (int, float)) and not isinstance(mong, bool)
    khop = (abs(float(mong) - float(may)) <= dung_sai) if nums else mong == may
    ket_qua.append({"kb": kb, "muc": muc, "mong_doi": mong, "may_ra": may, "chung_tu": chung_tu, "khop": bool(khop)})
    if nums:
        print(f"    [{'KHỚP' if khop else 'LỆCH'}] {muc}: mong đợi {mong:,.2f} | máy {may:,.2f}")
    else:
        print(f"    [{'KHỚP' if khop else 'LỆCH'}] {muc}: mong đợi {mong} | máy {may}")


def bi_chan(ham):
    try:
        ham()
        return False
    except LoiERP:
        return True


def chay_bc(erp, ten, loc):
    kq = erp.goi_ham("frappe.desk.query_report.run", {"report_name": ten, "filters": loc})["message"]
    nhan = [c["label"] for c in kq["columns"]]
    cot = [c["fieldname"] for c in kq["columns"]]
    return nhan, [{n: r[c] for n, c in zip(nhan, cot)} for r in kq["result"]]


QUA_KHO, KHONG_QUA_KHO = "Qua kho", "Không qua kho"


def chay_mua(erp, loc):
    """Hóa đơn mua phải chọn 'Hình thức mua' (mỗi file một loại): trả (nhãn cột, dòng Qua kho, dòng Không qua kho)."""
    nhan, qk = chay_bc(erp, BC_MUA, {**loc, "hinh_thuc": QUA_KHO})
    _, kqk = chay_bc(erp, BC_MUA, {**loc, "hinh_thuc": KHONG_QUA_KHO})
    return nhan, qk, kqk


def tai_excel(erp, ten, loc):
    """Gọi đúng API mà nút Menu → Export → Excel của báo cáo gọi; trả về (tên cột, các dòng) đọc lại từ file .xlsx thật và bytes."""
    data = urllib.parse.urlencode({"report_name": ten, "file_format_type": "Excel", "filters": json.dumps(loc)}).encode()
    req = urllib.request.Request(erp.url + "/api/method/frappe.desk.query_report.export_query", data=data, method="POST")
    with erp.opener.open(req) as r:
        b = r.read()
    ws = openpyxl.load_workbook(io.BytesIO(b)).active
    dong = [list(r) for r in ws.iter_rows(values_only=True) if any(v not in (None, "") for v in r)]
    return dong[0], dong[1:], b


def so_hoc(v):
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v or "0").replace(".", "").replace(",", ".") if str(v or "").count(",") == 1 and str(v).count(".") > 0 else str(v or "0").replace(",", "")
    try:
        return float(s)
    except ValueError:
        return 0.0


def tong(rows, nhan):
    return sum(so_hoc(r[nhan]) for r in rows)


def luu_mau(ten_file, noi_dung):
    MAU.mkdir(parents=True, exist_ok=True)
    (MAU / ten_file).write_bytes(noi_dung)


def danh_dau(erp, doctype, ten, ngay):
    erp._goi("PUT", f"/api/resource/{urllib.parse.quote(doctype)}/{urllib.parse.quote(ten)}", {"ckklt_da_xuat_misa": ngay})


def don_dau(adm):
    """Xóa ô đánh dấu đã điền khi thử (cả lần chạy dở trước đó)."""
    for dt, ten in tt["dang_danh_dau"]:
        adm._goi("PUT", f"/api/resource/{urllib.parse.quote(dt)}/{urllib.parse.quote(ten)}", {"ckklt_da_xuat_misa": None})
    tt["dang_danh_dau"] = []
    luu()


def phieu_ky(adm, doctype, tu, den, loai=None, bo_qua_da_xuat=True):
    loc = [["docstatus", "=", 1], ["posting_date", "between", [tu, den]]]
    if loai:
        loc.append(["stock_entry_type", "in", loai])
    if bo_qua_da_xuat:
        loc.append(["ckklt_da_xuat_misa", "is", "not set"])
    return [adm.lay(doctype, r["name"]) for r in adm.danh_sach(doctype, loc=loc, truong=["name"], gioi_han=500)]


def kb_a(adm, kt):
    tieu_de("A — xuất vật tư tháng 11 (C1)")
    ky = {"tu_ngay": "2026-11-01", "den_ngay": "2026-11-30"}
    loai = ["Material Transfer for Manufacture", "Material Issue"]
    ds = phieu_ky(adm, "Stock Entry", ky["tu_ngay"], ky["den_ngay"], loai)
    # bán thành phẩm (THAN-01, CANH-01) chuyển giữa kho là nội bộ, không phải xuất vật tư: đã tính ở phiếu lĩnh thép (sửa 10/12, luồng trọn)
    btp = {r["name"] for r in adm.danh_sach("Item", loc=[["item_group", "=", "Bán thành phẩm"]], truong=["name"], gioi_han=500)}
    dong_tay = [(s["name"], d["item_code"], d["uom"], d["qty"], d["amount"]) for s in ds for d in s["items"] if d["item_code"] not in btp]
    tien_tay = sum(x[4] for x in dong_tay)
    so("A", "Số phiếu kho tháng 11 (Transfer for Manufacture + Issue) đã xác nhận", len(ds), len({r[0] for r in dong_tay}), "đếm độc lập từ chứng từ")
    loc = {**ky, "tong_hop": CHI_TIET, "da_xuat": CHUA_XUAT}
    nhan, rows = chay_bc(kt, BC_VT, loc)
    so("A", "(1) Số dòng báo cáo = số dòng vật tư của các phiếu", len(dong_tay), len(rows))
    so("A", "(1) Tổng Thành tiền báo cáo = Σ amount các phiếu (đọc từ chứng từ, không qua báo cáo)", round(tien_tay, 2), round(tong(rows, "Thành tiền"), 2),
       f"{len(ds)} phiếu", dung_sai=1)
    so("A", "(1) Tổng Thành tiền = Σ total_amount phía đầu phiếu (bỏ bán thành phẩm)", round(sum(s["total_amount"] for s in ds) - sum(d["amount"] for s in ds for d in s["items"] if d["item_code"] in btp), 2), round(tong(rows, "Thành tiền"), 2), dung_sai=1)
    so("A", "(2) Số dòng thiếu mã MISA", 0, sum(1 for r in rows if not r["Mã vật tư MISA"]))
    so("A", "(3) Cột báo cáo (cột mẫu 'Xuất kho' — Giả định G-K9-1)",
       ["Ngày hạch toán", "Số phiếu kho", "Mã vật tư MISA", "Mã vật tư", "Tên vật tư", "ĐVT", "Số lượng", "Đơn giá", "Thành tiền", "Mã đơn (dự án)", "Loại phiếu"], nhan)
    dau, dong_xl, b = tai_excel(kt, BC_VT, loc)
    so("A", "(3) Excel tải về: dòng tiêu đề = cột báo cáo", nhan, list(dau))
    so("A", "(3) Excel tải về: số dòng dữ liệu", len(rows), len(dong_xl))
    i_tien = list(dau).index("Thành tiền")
    so("A", "(3) Excel tải về: tổng Thành tiền", round(tien_tay, 2), round(sum(so_hoc(r[i_tien]) for r in dong_xl), 2), dung_sai=1)
    luu_mau("xuat-vat-tu-thang-11.xlsx", b)
    ghi_chu.append(f"Excel xuất vật tư tháng 11: {len(dong_xl)} dòng, {len(b):,} byte, lưu mau/xuat-vat-tu-thang-11.xlsx")
    # tổng hợp
    _, rt = chay_bc(kt, BC_VT, {**ky, "tong_hop": TONG_HOP, "da_xuat": CHUA_XUAT})
    nhom = {}
    for _, ic, uom, q, a in dong_tay:
        nhom[(ic, uom)] = nhom.get((ic, uom), 0) + q
    so("A", "Tổng hợp: số dòng = số cặp (vật tư, ĐVT)", len(nhom), len(rt))
    so("A", "Tổng hợp: tổng Thành tiền không đổi", round(tien_tay, 2), round(tong(rt, "Thành tiền"), 2), dung_sai=1)
    ic0 = max(nhom, key=lambda k: nhom[k])
    so("A", f"Tổng hợp: số lượng {ic0[0]} = Σ các phiếu (tính tay)", round(nhom[ic0], 3), round(so_hoc(next(r for r in rt if r["Mã vật tư"] == ic0[0] and r["ĐVT"] == ic0[1])["Số lượng"]), 3), dung_sai=0.002)
    # chống trùng
    ten = [s["name"] for s in ds]
    for t in ten:
        danh_dau(kt, "Stock Entry", t, HOM_NAY)
        tt["dang_danh_dau"].append(["Stock Entry", t])
    luu()
    _, r0 = chay_bc(kt, BC_VT, loc)
    so("A", "(4) Sau điền ô 'đã xuất': mở lại cùng kỳ → số dòng", 0, len(r0))
    _, r1 = chay_bc(kt, BC_VT, {**loc, "da_xuat": GOM_XUAT})
    so("A", "(4) Chọn 'gồm cả phiếu đã xuất' → quay lại đủ dòng", len(rows), len(r1))
    so("A", "Kế toán sửa trường khác của phiếu đã xác nhận (remarks) bị chặn", True, bi_chan(lambda: kt._goi("PUT", f"/api/resource/Stock%20Entry/{ten[0]}", {"remarks": "K9 thử"})))
    # quyền
    so("A", "Thủ kho (kho@, Stock User) mở báo cáo bị chặn", True, bi_chan(lambda: chay_bc(kt_kho, BC_VT, loc)))
    don_dau(adm)
    _, r2 = chay_bc(kt, BC_VT, loc)
    so("A", "Sau dọn ô thử: báo cáo trở lại đủ dòng để Lập bấm lại", len(rows), len(r2))


def kb_b(adm, kt):
    tieu_de("B — hóa đơn bán Đơn 3 (C2)")
    hd = adm.lay("Sales Invoice", HD_DON3)
    ky = {"tu_ngay": "2026-12-01", "den_ngay": "2026-12-09", "da_ph": CHUA_PH}
    nhan, rows = chay_bc(kt, BC_BAN, ky)
    cua_don = [r for r in rows if r["Hóa đơn bán (nội bộ)"] == HD_DON3]
    so("B", "Báo cáo kỳ 01–09/12 chỉ liệt kê hóa đơn chưa có số MISA (hóa đơn MVP 04/12 đã có số thì vắng)", {HD_DON3}, {r["Hóa đơn bán (nội bộ)"] for r in rows})
    so("B", "(1) Số dòng = số dòng hàng của hóa đơn (hàng tủ + dòng phụ phí)", len(hd["items"]), len(cua_don), HD_DON3)
    so("B", "(1) Mỗi dòng có mã khách hàng MISA, mã hàng MISA không trống", 0, sum(1 for r in cua_don if not r["Mã khách hàng"] or not r["Mã hàng"]))
    ma_kh = adm.lay("Customer", hd["customer"]).get("ckklt_ma_misa")
    so("B", "(1) Mã khách hàng MISA = ô Mã MISA của Customer", {ma_kh}, {r["Mã khách hàng"] for r in cua_don}, hd["customer"])
    thue = sum(t["rate"] for t in hd["taxes"] if t["charge_type"] == "On Net Total")
    so("B", "(1) % thuế GTGT mọi dòng = thuế suất của hóa đơn (10)", [thue] * len(cua_don), [float(r["% thuế GTGT"]) for r in cua_don], HD_DON3)
    so("B", "(1) Mỗi dòng 'Kiêm phiếu xuất kho' = update_stock của hóa đơn", {"Có" if hd.get("update_stock") else "Không"}, {r["Kiêm phiếu xuất kho"] for r in cua_don})
    so("B", "(1) Có dòng phụ phí đơn gấp", True, any(r["Mã hàng ERPNext"] == "PHU-PHI-DON-GAP" for r in cua_don))
    so("B", "(1) Dòng tủ 6N: SL", 80.0, float(next(r for r in cua_don if r["Mã hàng ERPNext"] == "LOCKER-6N")["SL"]))
    so("B", "(1) Tổng Thành tiền = net_total hóa đơn", hd["net_total"], tong(cua_don, "Thành tiền"), dung_sai=1)
    so("B", "(1) Tổng Tiền thuế GTGT các dòng = total_taxes_and_charges (chia theo tỷ lệ thành tiền, làm tròn từng dòng)", hd["total_taxes_and_charges"], tong(cua_don, "Tiền thuế GTGT"), dung_sai=len(cua_don))
    ghi_chu.append(f"{HD_DON3} do K7 lập từ Đơn bán (không từ phiếu giao) nên cột Phiếu giao trống ở {sum(1 for r in cua_don if not r['Phiếu giao'])}/{len(cua_don)} dòng; hóa đơn K1 lập từ phiếu giao thì cột này có (kiểm ở kỳ tháng 11 bên dưới)")
    dau, dong_xl, b = tai_excel(kt, BC_BAN, ky)
    so("B", "Excel tải về: số dòng", len(rows), len(dong_xl))
    luu_mau("hoa-don-ban-don-3.xlsx", b)
    ghi_chu.append(f"Excel hóa đơn bán kỳ 01–09/12: {len(dong_xl)} dòng, {len(b):,} byte")
    # giả lập MISA phát hành: chép số + ngày sau Submit
    ket = kt._goi("PUT", f"/api/resource/Sales%20Invoice/{HD_DON3}", {"ckklt_so_hoa_don_misa": "K9-THU-0001", "ckklt_ngay_hoa_don_misa": HOM_NAY})["data"]
    so("B", "(2) Lưu được số hóa đơn MISA sau Submit (docstatus vẫn 1)", [1, "K9-THU-0001", HOM_NAY], [ket["docstatus"], ket["ckklt_so_hoa_don_misa"], ket["ckklt_ngay_hoa_don_misa"]], HD_DON3)
    _, r2 = chay_bc(kt, BC_BAN, ky)
    so("B", "(3) Báo cáo lần sau không còn hóa đơn này", 0, sum(1 for r in r2 if r["Hóa đơn bán (nội bộ)"] == HD_DON3))
    _, r3 = chay_bc(kt, BC_BAN, {**ky, "da_ph": GOM_PH})
    so("B", "Chọn 'gồm cả đã có số' → hóa đơn hiện lại, mang số MISA", "K9-THU-0001", next(r["Số hóa đơn MISA"] for r in r3 if r["Hóa đơn bán (nội bộ)"] == HD_DON3))
    so("B", "Kế toán sửa trường khác của hóa đơn đã Submit (remarks) bị chặn", True, bi_chan(lambda: kt._goi("PUT", f"/api/resource/Sales%20Invoice/{HD_DON3}", {"remarks": "K9 thử"})))
    so("B", "Kinh doanh (kinhdoanh@, Sales User) mở báo cáo bị chặn", True, bi_chan(lambda: chay_bc(kt_kd, BC_BAN, ky)))
    adm._goi("PUT", f"/api/resource/Sales%20Invoice/{HD_DON3}", {"ckklt_so_hoa_don_misa": None, "ckklt_ngay_hoa_don_misa": None})
    _, r4 = chay_bc(kt, BC_BAN, ky)
    so("B", "Sau dọn số thử: hóa đơn Đơn 3 trở lại báo cáo", len(cua_don), sum(1 for r in r4 if r["Hóa đơn bán (nội bộ)"] == HD_DON3))
    # kỳ tháng 11
    _, r11 = chay_bc(kt, BC_BAN, {"tu_ngay": "2026-11-01", "den_ngay": "2026-11-30", "da_ph": CHUA_PH})
    ds = [x["name"] for x in adm.danh_sach("Sales Invoice", loc=[["docstatus", "=", 1], ["posting_date", "between", ["2026-11-01", "2026-11-30"]], ["ckklt_so_hoa_don_misa", "is", "not set"]], truong=["name"])]
    so("B", "Kỳ tháng 11: các hóa đơn chưa có số (BH7)", sorted(ds), sorted({r["Hóa đơn bán (nội bộ)"] for r in r11}))
    thieu_tay = sorted(x for x in ds if any(not i.get("delivery_note") for i in adm.lay("Sales Invoice", x)["items"] if i["item_code"] != "PHU-PHI-DON-GAP"))
    thieu_bc = sorted({r["Hóa đơn bán (nội bộ)"] for r in r11 if r["Mã hàng ERPNext"] != "PHU-PHI-DON-GAP" and not r["Phiếu giao"]})
    so("B", "Cột Phiếu giao phản ánh đúng chứng từ: hóa đơn có dòng hàng không gắn phiếu giao (lập từ Đơn bán) = đúng những hóa đơn báo cáo để trống", thieu_tay, thieu_bc)
    ghi_chu.append(f"Hóa đơn lập từ Đơn bán, không gắn phiếu giao (cột Phiếu giao trống): {', '.join(thieu_tay)}")


def kb_c(adm, kt):
    tieu_de("C — hóa đơn mua tháng 11 (C4)")
    ky = {"tu_ngay": "2026-11-01", "den_ngay": "2026-11-30"}
    loc = {**ky, "da_xuat": CHUA_HD}
    ds = phieu_ky(adm, "Purchase Invoice", ky["tu_ngay"], ky["den_ngay"])
    nhan, qk, kqk = chay_mua(kt, loc)
    rows = qk + kqk
    so("C", "Số hóa đơn mua tháng 11 (hai phần gộp lại)", len(ds), len({r["Chứng từ nội bộ"] for r in rows}), ", ".join(d["name"] for d in ds))
    so("C", "Số dòng hàng = Σ dòng của các hóa đơn", sum(len(d["items"]) for d in ds), len(rows))
    so("C", "Tổng Thành tiền = Σ net_total", round(sum(d["net_total"] for d in ds), 2), round(tong(rows, "Thành tiền"), 2), dung_sai=1)
    so("C", "Tổng Tiền thuế GTGT = Σ total_taxes_and_charges", round(sum(d["total_taxes_and_charges"] for d in ds), 2), round(tong(rows, "Tiền thuế GTGT"), 2), dung_sai=len(rows))
    so("C", "Số hóa đơn NCC của các hóa đơn tháng 11 đều có mặt", sorted(d["bill_no"] for d in ds), sorted({r["Số hóa đơn NCC"] for r in rows}))
    so("C", "Số dòng thiếu mã hàng MISA", 0, sum(1 for r in rows if not r["Mã hàng"]))
    so("C", "Số dòng thiếu mã nhà cung cấp MISA", 0, sum(1 for r in rows if not r["Mã nhà cung cấp"]))
    so("C", "% thuế GTGT mỗi dòng = Σ rate các dòng thuế 'On Net Total' của hóa đơn (hóa đơn không có dòng thuế → 0)",
       True, all(abs(so_hoc(r["% thuế GTGT"]) - sum(t["rate"] for t in next(d for d in ds if d["name"] == r["Chứng từ nội bộ"])["taxes"] if t["charge_type"] == "On Net Total")) < 0.001 for r in rows))
    so("C", "Tách Qua kho / Không qua kho: hai phần không trùng dòng", 0, len({(r["Chứng từ nội bộ"], r["Mã hàng ERPNext"]) for r in qk} & {(r["Chứng từ nội bộ"], r["Mã hàng ERPNext"]) for r in kqk}))
    so("C", "Tách: mọi dòng ở phần Qua kho có 'Hình thức MISA' = Qua kho, phần kia = Không qua kho", True,
       all(r["Hình thức MISA"] == QUA_KHO for r in qk) and all(r["Hình thức MISA"] == KHONG_QUA_KHO for r in kqk))
    so("C", "Tách: tổng Thành tiền hai phần = Σ net_total (không mất, không thừa)", round(sum(d["net_total"] for d in ds), 2), round(tong(qk, "Thành tiền") + tong(kqk, "Thành tiền"), 2), dung_sai=1)
    so("C", "Tách: số dòng hai phần = số dòng tổng", len(rows), len(qk) + len(kqk))
    so("C", "Phụ tùng sửa máy ACC-PINV-2026-00010 nằm ở phần Không qua kho", True, any(r["Chứng từ nội bộ"] == "ACC-PINV-2026-00010" for r in kqk))
    so("C", "Báo cáo không có cột 'đã trả' (K4.C6 ghi Payment Entry ngay trong ERPNext)", 0, sum(1 for n in nhan if "trả" in n.lower()))
    for tenf, ht, phan in (("hoa-don-mua-thang-11-qua-kho.xlsx", QUA_KHO, qk), ("hoa-don-mua-thang-11-khong-qua-kho.xlsx", KHONG_QUA_KHO, kqk)):
        dau, dong_xl, b = tai_excel(kt, BC_MUA, {**loc, "hinh_thuc": ht})
        so("C", f"Excel {ht}: số dòng và cột", [len(phan), len(nhan)], [len(dong_xl), len(dau)])
        luu_mau(tenf, b)
        ghi_chu.append(f"Excel hóa đơn mua tháng 11 ({ht}): {len(dong_xl)} dòng, {len(b):,} byte")
    for d in ds:
        danh_dau(kt, "Purchase Invoice", d["name"], HOM_NAY)
        tt["dang_danh_dau"].append(["Purchase Invoice", d["name"]])
    luu()
    _, a0, b0 = chay_mua(kt, loc)
    so("C", "Sau điền ô 'đã xuất': mở lại cùng kỳ → số dòng (cả hai phần)", 0, len(a0) + len(b0))
    don_dau(adm)
    _, a2, b2 = chay_mua(kt, loc)
    so("C", "Sau dọn ô thử: trở lại đủ dòng", len(rows), len(a2) + len(b2))
    _, a12, b12 = chay_mua(kt, {"tu_ngay": "2026-12-01", "den_ngay": "2026-12-09", "da_xuat": CHUA_HD})
    so("C", "Kỳ 01–09/12: dòng cước xe thuê chỉ ở phần 'Không qua kho'", [True, False], [any(r["Mã hàng ERPNext"] == "DV-XE-THUE" for r in b12), any(r["Mã hàng ERPNext"] == "DV-XE-THUE" for r in a12)])


def kb_d(adm, kt):
    tieu_de("D — C5 chi phí chung vào chi phí giờ trạm")
    sai = []
    for w in adm.danh_sach("Workstation", truong=["name"], gioi_han=100):
        d = adm.lay("Workstation", w["name"])
        s = sum(c["operating_cost"] for c in d.get("workstation_costs", []))
        if abs(s - d["hour_rate"]) > 0.5:
            sai.append((w["name"], s, d["hour_rate"]))
    so("D", "Mọi trạm: chi phí giờ (hour_rate) = Σ dòng chi phí (khấu hao, điện, thuê…) ở bảng workstation_costs", [], sai, "Workstation")
    ws = adm.danh_sach("Workstation", truong=["name"], gioi_han=1)[0]["name"]
    co = kt.goi_ham("frappe.client.has_permission", {"doctype": "Workstation", "docname": ws, "perm_type": "write"}).get("message")
    so("D", "Kế toán (ketoan@, Accounts Manager) sửa được chi phí trạm (nhập chi phí chung đầu quý)", True, bool(co), ws)
    so("D", "K8 đọc từ chi phí giờ trạm: Accounts User đọc được Workstation", True, bool(kt.goi_ham("frappe.client.has_permission", {"doctype": "Workstation", "docname": ws, "perm_type": "read"}).get("message")))


kt_kho = kt_kd = None


def main():
    global kt_kho, kt_kd
    adm = ERPNext()
    k9_du_lieu.main()
    kt = phien("ketoan")
    kt_kho = phien("kho")
    kt_kd = phien("kinhdoanh")
    don_dau(adm)
    for ham in (kb_a, kb_b, kb_c, kb_d):
        ham(adm, kt)
    don_dau(adm)
    khop = sum(1 for r in ket_qua if r["khop"])
    print(f"\n=== TỔNG: {khop}/{len(ket_qua)} mục khớp ===")
    for r in ket_qua:
        if not r["khop"]:
            print("  LỆCH:", r["kb"], r["muc"], r["mong_doi"], "|", r["may_ra"])
    KQ_FILE.write_text(json.dumps({"ngay": HOM_NAY, "tong": len(ket_qua), "khop": khop, "ket_qua": ket_qua, "ghi_chu": ghi_chu}, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
