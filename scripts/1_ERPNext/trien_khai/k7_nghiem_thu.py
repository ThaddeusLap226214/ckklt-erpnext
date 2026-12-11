"""K7 — nghiệm thu bằng REST, đăng nhập đúng user mẫu (kinhdoanh@, giamdoc@, ketoan@, quandoc@, kho@).

Phần A dùng báo giá / đơn của K1 (Đơn 3 Bệnh viện D, Đơn 1 THPT B) đọc từ k1_nghiem_thu_trang_thai.json.
  A  giá thành đầy đủ 7 mẫu (tính tay từ DinhMuc_CongDoan_7Mau.md) + lãi dự kiến Đơn 3 (K7 mục 5 kịch bản A)
  B  lãi thực Đơn 3 theo giá vốn xuất kho: phiếu giao, hóa đơn bán, 2 xe thuê, tăng ca; so báo cáo "Lãi đơn" (kịch bản B)
  B2 minh họa bắt phần không lường trước: thêm 1 chuyến xe + 8 giờ tăng ca
  C  làm lại / bảo hành theo đơn (phiếu xuất kho gắn dự án) trên Đơn 1 THPT B
  D  quyền và thông báo: chỉ quản đốc chốt định mức; kế toán chạy BOM Update Tool; báo cáo giá thành, giá và lãi theo kênh
Thay K3.C9 (thủ kho ghi xuất) và K6 (tăng ca) bằng Administrator / chấm giờ tay, ghi rõ ở dòng "thay".
Chạy lại không nhân đôi chứng từ (tên lưu ở k7_nghiem_thu_trang_thai.json); phần đo số luôn chạy lại.
Cần chạy trước: k7_cau_hinh.py, k7_du_lieu.py (và K1, K2 đã dựng).
    python -X utf8 scripts/1_ERPNext/trien_khai/k7_nghiem_thu.py
"""

import json
import os
import time
import urllib.parse
from datetime import datetime, timedelta
from pathlib import Path

import _moi_truong

_moi_truong.nap_env()

import du_lieu_xuong as dl  # noqa: E402
import k2_du_lieu as k2  # noqa: E402
from du_lieu_xuong import CONG_TY  # noqa: E402
from erp_client import ERPNext, LoiERP  # noqa: E402

TT_FILE = Path(__file__).with_name("k7_nghiem_thu_trang_thai.json")
KQ_FILE = Path(__file__).with_name("k7_nghiem_thu_ket_qua.json")
K1_FILE = Path(__file__).with_name("k1_nghiem_thu_trang_thai.json")
CTY = CONG_TY["ten"]
VT = CONG_TY["viet_tat"]
KHO = f"Kho thành phẩm - {VT}"
THUE = f"CKKLT VAT 10% - {VT}"
MA = "LOCKER-6N"
NHAN = "K7"
ACT = "Tăng ca xưởng 76k (K7 thử)"

tt = json.loads(TT_FILE.read_text(encoding="utf-8")) if TT_FILE.exists() else {}
k1 = json.loads(K1_FILE.read_text(encoding="utf-8")) if K1_FILE.exists() else {}
ket_qua = []
ghi_chu = []

# Số tay độc lập với máy: vật tư (DinhMuc_CongDoan_7Mau.md mục 5.1, 6N theo K7 thiết kế mục 2 C2) và phút (mục 3 + k2_du_lieu.MAU)
VAT_TU_TAY = {"LOCKER-6N": 1055554, "LOCKER-4N": 887906, "LOCKER-3N": 804382, "LOCKER-6V": 1055577, "LOCKER-1T": 563074,
              "LOCKER-2K": 812742, "LOCKER-1K": 712685}
PHUT_6N = dict(CAT=2.0, DOT=16.0, CHAN=24.0, HANDIEM=13.0, MIG=21.0, MAI=8.0, PHOSPHAT=5.0, SON=17.0, LO=7.5, LAP=28.0)


def luu():
    TT_FILE.write_text(json.dumps(tt, ensure_ascii=False, indent=1), encoding="utf-8")


def phien(user):
    return ERPNext(user=f"{user}@ckklt.local", password=os.environ["CKKLT_USER_PASSWORD"])


def tieu_de(s):
    print(f"\n=== {s} ===")


def so(kich_ban, muc, mong, may, chung_tu="", dung_sai=0.5):
    nums = isinstance(mong, (int, float)) and isinstance(may, (int, float))
    khop = (abs(float(mong) - float(may)) <= dung_sai) if nums else mong == may
    ket_qua.append({"kb": kich_ban, "muc": muc, "mong_doi": mong, "may_ra": may, "chung_tu": chung_tu, "khop": bool(khop)})
    if nums:
        print(f"    [{'KHỚP' if khop else 'LỆCH'}] {muc}: mong đợi {mong:,.2f} | máy {may:,.2f}")
    else:
        print(f"    [{'KHỚP' if khop else 'LỆCH'}] {muc}: mong đợi {mong} | máy {may}")


def ghi_lai(khoa, ham):
    """Phần tạo chứng từ rồi đo ngay: chạy lần đầu thì ghi kết quả vào trạng thái, lần sau phát lại (số đo gắn với thời điểm lúc đó)."""
    if khoa in tt:
        for r in tt[khoa]["ket_qua"]:
            ket_qua.append(r)
            print(f"    [phát lại từ lần chạy đầu] {'KHỚP' if r['khop'] else 'LỆCH'} · {r['muc']}")
        ghi_chu.extend(tt[khoa]["ghi_chu"])
        return
    n, g = len(ket_qua), len(ghi_chu)
    ham()
    tt[khoa] = {"ket_qua": ket_qua[n:], "ghi_chu": ghi_chu[g:]}
    luu()


def workflow(erp, doctype, ten, hanh_dong):
    doc = erp.lay(doctype, ten)
    print(f"[API] Workflow {doctype} {ten}: '{hanh_dong}' (từ '{doc.get('workflow_state')}')")
    return erp.goi_ham("frappe.model.workflow.apply_workflow", {"doc": doc, "action": hanh_dong})["message"]


def goi_ve(erp, ham, nguon):
    return erp.goi_ham(ham, {"source_name": nguon})["message"]


def chay_bao_cao(erp, ten, loc=None):
    return erp.goi_ham("frappe.desk.query_report.run", {"report_name": ten, "filters": loc or {}})["message"]["result"]


def lai_don(erp, du_an):
    loc = {"company": CTY, "from_date": "2026-01-01", "to_date": "2026-12-31", "project": du_an}
    return chay_bao_cao(erp, "Lãi đơn", loc)[0]


def dien_gia(erp, doc, khach):
    doc["selling_price_list"] = "Niêm yết"
    doc["taxes_and_charges"] = THUE
    for d in doc["items"]:
        kq = erp.goi_ham("erpnext.stock.get_item_details.get_item_details", {"ctx": json.dumps({
            "item_code": d["item_code"], "company": CTY, "doctype": "Quotation", "currency": "VND", "conversion_rate": 1,
            "selling_price_list": "Niêm yết", "price_list_currency": "VND", "plc_conversion_rate": 1,
            "customer": khach, "qty": d["qty"], "transaction_date": doc["transaction_date"], "ignore_pricing_rule": 0})})["message"]
        for k in ("item_name", "description", "uom", "conversion_factor", "price_list_rate", "discount_percentage",
                  "discount_amount", "rate", "pricing_rules", "item_group"):
            if k in kq:
                d[k] = kq[k]
    doc["taxes"] = erp.goi_ham("erpnext.controllers.accounts_controller.get_taxes_and_charges", {
        "master_doctype": "Sales Taxes and Charges Template", "master_name": THUE})["message"]


def bao_gia_thu(kd, khoa, khach, hang, ngay="2026-12-05"):
    if khoa not in tt:
        doc = {"doctype": "Quotation", "quotation_to": "Customer", "party_name": khach, "company": CTY, "order_type": "Sales",
               "transaction_date": ngay, "valid_till": "2026-12-31", "title": f"{NHAN} thử {khoa}",
               "items": [{"item_code": m, "qty": q} for m, q in hang]}
        dien_gia(kd, doc, khach)
        tt[khoa] = kd._goi("POST", "/api/resource/Quotation", doc)["data"]["name"]
        luu()
    return kd.lay("Quotation", tt[khoa])


# ---------------------------------------------------------------- A
def kich_ban_a(kd, gd, adm):
    tieu_de("A1 — Giá thành đầy đủ 7 mẫu (số tay từ DinhMuc_CongDoan_7Mau.md)")
    tong_sx = sum(sum(v["thang_tr"].values()) for v in dl.chi_phi_gio_tram().values()) * 1e6 / dl.SO_TU_THANG_NANG_LUC
    ngoai = sum(dl.CHI_PHI_NGOAI_SX_TR.values()) * 1e6 / dl.SO_TU_THANG_NANG_LUC
    phut = {"LOCKER-6N": sum(PHUT_6N.values())}
    for ma, m in k2.MAU.items():
        phut[ma] = sum(m["phut"].values())
    phut["LOCKER-1K"] = sum(dict(CAT=1.0, DOT=9.8, CHAN=13.2, HANDIEM=10.0, MIG=13.4, MAI=4.6, PHOSPHAT=5.0, SON=14.9, LO=7.5,
                                 LAP=20.5).values())
    so("A1", "Số mẫu có định mức mặc định (7)", 7, len([m for m in VAT_TU_TAY if gd.lay("Item", m).get("default_bom")]), "7 Item")
    for ma in VAT_TU_TAY:
        it = gd.lay("Item", ma)
        h = phut[ma] / phut["LOCKER-6N"]
        mong = VAT_TU_TAY[ma] + h * (tong_sx + ngoai)
        so("A1", f"{ma} giá thành đầy đủ = vật tư + hệ số phút {h:.3f} × (chi phí trạm + ngoài SX)/1300", round(mong, 2),
           it["ckklt_gia_thanh_day_du"], it["default_bom"], dung_sai=5)
    so("A1", "LOCKER-6N giá thành đầy đủ (số đã dùng ở K1)", 1939530.495, gd.lay("Item", "LOCKER-6N")["ckklt_gia_thanh_day_du"],
       "LOCKER-6N", dung_sai=1)
    so("A1", "LOCKER-6N giá thành sản xuất (giá tồn kho, BOM)", 1487544.495, gd.lay("Item", "LOCKER-6N")["ckklt_gia_thanh_san_xuat"],
       "BOM-LOCKER-6N-002", dung_sai=1)

    tieu_de("A2 — Báo giá nhiều mẫu: lãi theo bảng dùng giá thành đầy đủ của từng mẫu (kênh dự án −10%)")
    ma7 = list(VAT_TU_TAY)
    q = bao_gia_thu(kd, "A2_bao_gia", "Bệnh viện D", [(m, 10) for m in ma7])
    gv = sum(10 * gd.lay("Item", m)["ckklt_gia_thanh_day_du"] for m in ma7)
    doanh_thu = sum(10 * round(adm.danh_sach("Item Price", loc=[["item_code", "=", m], ["price_list", "=", "Niêm yết"]],
                                             truong=["price_list_rate"])[0]["price_list_rate"] * 0.9) for m in ma7)
    so("A2", "Doanh thu 7 mẫu × 10 tủ, giảm dự án 10%", doanh_thu, sum(r["amount"] for r in q["items"]), q["name"])
    so("A2", "Giá thành đầy đủ × SL (Σ 7 mẫu)", round(gv, 2), q["ckklt_gia_von_day_du"], q["name"], dung_sai=5)
    so("A2", "Lãi theo bảng = doanh thu − giá thành", round(doanh_thu - gv, 2), q["ckklt_lai_theo_bang"], q["name"], dung_sai=5)

    tieu_de("A3 — Kịch bản A của K7 mục 5: Đơn 3 (báo giá của K1) đọc lại bằng giamdoc@")
    if "A_bao_gia" not in k1:
        print("!! Thiếu k1_nghiem_thu_trang_thai.json: chạy k1_nghiem_thu.py trước")
        raise SystemExit(1)
    ten = k1["A_bao_gia"]
    q = gd.lay("Quotation", ten)
    hang = next(d for d in q["items"] if d["item_code"] == MA)
    so("A3", "Đơn giá sau giảm dự án", 2007000, hang["rate"], ten)
    so("A3", "Giá thành đầy đủ × SL", 155162400, q["ckklt_gia_von_day_du"], ten, dung_sai=100)
    so("A3", "Lãi theo bảng", 5397600, q["ckklt_lai_theo_bang"], ten, dung_sai=100)
    so("A3", "Lãi không phụ phí", -3642400, q["ckklt_lai_khong_phu_phi"], ten, dung_sai=100)
    so("A3", "Phụ phí hòa vốn (%)", 2.27, q["ckklt_hoa_von_pct"], ten)
    so("A3", "Phụ phí 12%", 19267200, next(d for d in q["items"] if d["item_code"] == "PHU-PHI-DON-GAP")["amount"], ten)
    so("A3", "Lãi dự kiến cuối", 15624800, q["ckklt_lai_du_kien"], ten, dung_sai=100)
    so("A3", "Báo giá ở trạng thái đã duyệt (K1 đã thử chặn phụ phí 0,5%)", "CKKLT Đã duyệt", q["workflow_state"], ten)


# ---------------------------------------------------------------- B
def phieu_giao(kd, kt, adm, khoa, don, so_luong, ngay):
    if khoa not in tt:
        doc = goi_ve(kd, "erpnext.selling.doctype.sales_order.sales_order.make_delivery_note", don)
        doc.update({"posting_date": ngay, "set_posting_time": 1, "posting_time": "09:00:00"})
        doc["items"] = [d for d in doc["items"] if d["item_code"] == MA]  # dòng phụ phí là dịch vụ, không giao
        for d in doc["items"]:
            d["qty"] = so_luong
            d["warehouse"] = KHO
        tt[khoa] = kd.tao("Delivery Note", doc, khoa="-")
        luu()
    ten = tt[khoa]
    dn = kd.lay("Delivery Note", ten)
    if dn["workflow_state"] == "CKKLT Phiếu nháp":
        workflow(kd, "Delivery Note", ten, "CKKLT Gửi yêu cầu xuất")
        dn = kt.lay("Delivery Note", ten)
    if dn["workflow_state"] == "CKKLT Chờ kế toán xác nhận":
        workflow(kt, "Delivery Note", ten, "CKKLT Xác nhận đủ điều kiện xuất")
        dn = kt.lay("Delivery Note", ten)
    if dn["workflow_state"] == "CKKLT Đã xác nhận xuất":
        workflow(adm, "Delivery Note", ten, "CKKLT Ghi xuất kho")  # THAY K3.C9: thủ kho ghi xuất
    return adm.lay("Delivery Note", ten)


def hoa_don_ban(kt, khoa, don, ngay):
    if khoa not in tt:
        doc = goi_ve(kt, "erpnext.selling.doctype.sales_order.sales_order.make_sales_invoice", don)
        doc.update({"posting_date": ngay, "set_posting_time": 1, "payment_schedule": [], "remarks": f"{NHAN}: hóa đơn Đơn 3 thử lãi thực"})
        doc.pop("due_date", None)
        tt[khoa] = kt.tao("Sales Invoice", doc, khoa="-")
        kt.xac_nhan("Sales Invoice", tt[khoa])
        luu()
    return kt.lay("Sales Invoice", tt[khoa])


def hoa_don_xe(kt, khoa, du_an, so_hd, ngay):
    if khoa not in tt:
        doc = {"doctype": "Purchase Invoice", "supplier": "Hãng xe thuê (mẫu)", "company": CTY, "currency": "VND", "conversion_rate": 1,
               "posting_date": ngay, "set_posting_time": 1, "bill_no": so_hd, "bill_date": ngay, "project": du_an,
               "remarks": f"{NHAN}: chuyến xe thuê thử (thay K4)",
               "items": [{"item_code": "DV-XE-THUE", "qty": 1, "rate": 3000000, "project": du_an}]}
        tt[khoa] = kt.tao("Purchase Invoice", doc, khoa="-")
        kt.xac_nhan("Purchase Invoice", tt[khoa])
        luu()
    return tt[khoa]


def tang_ca(kt, khoa, du_an, gio, ngay):
    if khoa not in tt:
        bd = datetime.strptime(ngay, "%Y-%m-%d").replace(hour=17)
        tt[khoa] = kt.tao("Timesheet", {
            "doctype": "Timesheet", "company": CTY, "note": f"{NHAN}: tăng ca thử (thay K6)", "time_logs": [{
                "activity_type": ACT, "project": du_an, "hours": gio, "is_billable": 0, "description": f"{NHAN} tăng ca thử",
                "from_time": bd.strftime("%Y-%m-%d %H:%M:%S"), "to_time": (bd + timedelta(hours=gio)).strftime("%Y-%m-%d %H:%M:%S")}]},
            khoa="-")
        kt.xac_nhan("Timesheet", tt[khoa])
        luu()
    return tt[khoa]


def kich_ban_b(kd, gd, kt, adm):
    tieu_de("B — Lãi thực Đơn 3 (80 tủ 6N, dự án Bệnh viện D) theo giá vốn xuất kho")
    don = k1["A_don"]
    du_an = adm.lay("Sales Order", don)["project"]
    adm.tao("Activity Type", {"doctype": "Activity Type", "activity_type": ACT, "costing_rate": 76000, "billing_rate": 0}, khoa=ACT)
    def phan_chinh():
        if "B_dn" in tt and adm.lay("Delivery Note", tt["B_dn"])["docstatus"] == 2:
            del tt["B_dn"]  # phiếu cũ đã hủy (giao thừa dòng phụ phí); tạo lại
            luu()
        dn = phieu_giao(kd, kt, adm, "B_dn", don, 80, "2026-12-05")
        so("B", "Phiếu giao 80 tủ đã ghi xuất", 80, sum(r["qty"] for r in dn["items"]), dn["name"])
        so("B", "Phiếu giao mang dự án của đơn", du_an, dn.get("project"), dn["name"])
        si = hoa_don_ban(kt, "B_hd", don, "2026-12-06")
        so("B", "Doanh thu chưa thuế (160.560.000 + phụ phí 19.267.200)", 179827200, si["net_total"], si["name"], dung_sai=1)
        so("B", "Hóa đơn mang dự án", du_an, si.get("project"), si["name"])
        q = urllib.parse.urlencode({"parent": "Purchase Invoice", "limit_page_length": 100, "fields": json.dumps(["parent", "base_net_amount"]),
                                    "filters": json.dumps([["project", "=", du_an], ["docstatus", "=", 1]])})
        da_co = adm._goi("GET", f"/api/resource/Purchase%20Invoice%20Item?{q}")["data"]
        ten_xe = sorted({r["parent"] for r in da_co})
        thieu = max(0, 6000000 - sum(r["base_net_amount"] for r in da_co if r["parent"] != tt.get("B2_xe3")))
        for i in range(-(-int(thieu) // 3000000)):
            ten_xe.append(hoa_don_xe(kt, f"B_xe_bu{i}", du_an, f"{NHAN}-XE-000{i + 1}", "2026-12-05"))
        tc = tang_ca(kt, "B_tangca", du_an, 40, "2026-12-05")
        print(f"    xe thuê {', '.join(ten_xe)} · tăng ca {tc}")
        ghi_chu.append("B: 2 chuyến xe thuê của Đơn 3 là hóa đơn mua do nghiệm thu K4 tạo (hóa đơn gắn dự án); K7 chỉ bù khi thiếu")

        r = lai_don(kt, du_an)
        ct = f"{du_an} / {don}"
        so("B", "Báo cáo Lãi đơn: doanh thu", 179827200, r["doanh_thu"], ct, dung_sai=1)
        so("B", "Giá vốn xuất kho thật = 80 × 1.487.544 (phụ phí không có giá vốn)", 119003520, r["gia_von"], ct, dung_sai=100)
        so("B", "Gross Profit có sẵn = doanh thu − giá vốn", 60823680, r["doanh_thu"] - r["gia_von"], ct, dung_sai=100)
        so("B", "Xe thuê 2 × 3.000.000", 6000000, r["xe_thue"], ct, dung_sai=1)
        so("B", "Tăng ca 40 giờ × 76.000", 3040000, r["tang_ca"], ct, dung_sai=1)
        so("B", "Làm lại, bảo hành", 0, r["lam_lai"], ct)
        so("B", "Phụ phí ngoài SX 80 × 248.357", 19868560, r["ngoai_sx"], ct, dung_sai=1)
        so("B", "Phụ phí công suất chưa dùng 80 × 203.629", 16290320, r["cong_suat"], ct, dung_sai=1)
        so("B", "Lãi thực", 15624800, r["lai_thuc"], ct, dung_sai=100)
        so("B", "Lãi thực (% doanh thu)", 8.69, round(r["lai_thuc_pct"], 2), ct, dung_sai=0.01)
        so("B", "Chênh so lãi dự kiến cuối của báo giá", 0, r["chenh"], ct, dung_sai=100)
        ghi_chu.append(f"B: báo giá nguồn ghi lãi dự kiến {r['lai_du_kien']:,.1f} (giá thành máy 1.939.530,495/tủ; thiết kế làm tròn 1.939.530)")

        r2 = chay_bao_cao(gd, "Lãi đơn", {"company": CTY, "from_date": "2026-01-01", "to_date": "2026-12-31", "project": du_an})
        so("B", "giamdoc@ mở được báo cáo Lãi đơn", 1, len(r2), "giamdoc@")
        bi_chan = False
        try:
            chay_bao_cao(kd, "Lãi đơn", {"company": CTY, "from_date": "2026-01-01", "to_date": "2026-12-31"})
        except LoiERP as e:
            bi_chan = "ermission" in str(e) or "403" in str(e)
        so("B", "kinhdoanh@ không mở được báo cáo Lãi đơn", "Bị chặn", "Bị chặn" if bi_chan else "Mở được", "kinhdoanh@")

    ghi_lai("B_kq", phan_chinh)

    tieu_de("B2 — Minh họa bắt phần không lường trước: thêm 1 chuyến xe 3.000.000 và 8 giờ tăng ca")
    ct = f"{du_an} / {don}"
    hoa_don_xe(kt, "B2_xe3", du_an, f"{NHAN}-XE-0003", "2026-12-06")
    tang_ca(kt, "B2_tangca", du_an, 8, "2026-12-06")
    r = lai_don(kt, du_an)
    so("B2", "Lãi thực = 15.624.800 − 3.000.000 − 8 × 76.000", 12016800, r["lai_thuc"], ct, dung_sai=100)
    so("B2", "Chênh so lãi dự kiến", -3608000, r["chenh"], ct, dung_sai=100)


# ---------------------------------------------------------------- C
def kich_ban_c(kt, kho, adm):
    tieu_de("C — Làm lại / bảo hành theo đơn: phiếu xuất kho gắn dự án (Đơn 1 THPT B)")
    don = k1["C_don"]
    du_an = adm.lay("Sales Order", don)["project"]
    if "C_truoc" not in tt:
        tt["C_truoc"] = lai_don(kt, du_an)
        luu()
    truoc = tt["C_truoc"]
    if "C_xuat" not in tt:
        tt["C_xuat"] = kho.tao("Stock Entry", {
            "doctype": "Stock Entry", "stock_entry_type": "Material Issue", "purpose": "Material Issue", "company": CTY,
            "posting_date": "2026-12-05", "set_posting_time": 1, "posting_time": "10:00:00", "project": du_an,
            "remarks": f"{NHAN}: đổi 1 tủ bảo hành theo đơn THPT B (thay K3)",
            "items": [{"item_code": MA, "qty": 1, "s_warehouse": KHO}]}, khoa="-")
        kho.xac_nhan("Stock Entry", tt["C_xuat"])
        luu()
    se = adm.lay("Stock Entry", tt["C_xuat"])
    r = lai_don(kt, du_an)
    ct = f"{du_an} / {tt['C_xuat']}"
    so("C", "Phiếu xuất kho (Material Issue) mang dự án của đơn", du_an, se["project"], tt["C_xuat"])
    so("C", "Làm lại, bảo hành = giá trị xuất của phiếu (1 tủ × giá tồn)", se["total_outgoing_value"], r["lam_lai"], ct, dung_sai=1)
    so("C", "Giá trị xuất ≈ giá thành sản xuất 6N", 1487544, se["total_outgoing_value"], tt["C_xuat"], dung_sai=2)
    so("C", "Lãi thực giảm đúng bằng khoản làm lại", round(truoc["lai_thuc"] - se["total_outgoing_value"], 2), r["lai_thuc"], ct, dung_sai=1)
    so("C", "Doanh thu và giá vốn của đơn không đổi", truoc["doanh_thu"] + truoc["gia_von"], r["doanh_thu"] + r["gia_von"], ct, dung_sai=1)


# ---------------------------------------------------------------- D
def tim_thong_bao(adm, ten_ct, user, lan=12):
    for _ in range(lan):
        tb = adm.danh_sach("Notification Log", loc=[["document_name", "=", ten_ct], ["for_user", "=", user]], truong=["name"])
        if tb:
            return True
        time.sleep(2)
    return False


def kiem_quyen_va_bao_cao(gd, kd, kt, qd, kho, adm):
    tieu_de("D1 — Chỉ quản đốc chốt định mức (C1 #6, #7)")
    def d1():
        if "D_bom" not in tt:
            goc = adm.lay("BOM", "BOM-CANH-07-001")
            doc = {"doctype": "BOM", "item": "CANH-07", "company": CTY, "quantity": 1, "uom": goc["uom"], "currency": "VND",
                   "rm_cost_as_per": "Valuation Rate", "with_operations": 0, "is_active": 1, "is_default": 0,
                   "items": [{"item_code": i["item_code"], "qty": i["qty"]} for i in goc["items"]]}
            tt["D_bom"] = gd.tao("BOM", doc, khoa="-")  # giamdoc@ có Manufacturing User: viết nháp được
            luu()
        ten = tt["D_bom"]
        b = adm.lay("BOM", ten)
        if b["docstatus"] == 0:
            bi_chan = False
            try:
                gd.xac_nhan("BOM", ten)
            except LoiERP as e:
                bi_chan = "ermission" in str(e) or "403" in str(e)
            so("D1", "Manufacturing User (giamdoc@) bấm Gửi BOM: bị chặn", "Bị chặn", "Bị chặn" if bi_chan else "Gửi được", ten)
            qd.xac_nhan("BOM", ten)
            b = adm.lay("BOM", ten)
        so("D1", "Quản đốc (Manufacturing Manager) Gửi BOM được", 1, b["docstatus"], ten)
        for user in ("ketoan", "kho", "kinhdoanh", "quandoc"):
            so("D1", f"Notification 'Định mức mới' tới {user}@", "có", "có" if tim_thong_bao(adm, ten, f"{user}@ckklt.local") else "không", ten)
        if b["docstatus"] == 1:
            qd.goi_ham("frappe.client.cancel", {"doctype": "BOM", "name": ten})
            so("D1", "Quản đốc hủy được BOM thử (dọn dẹp)", 2, adm.lay("BOM", ten)["docstatus"], ten)

    ghi_lai("D1_kq", d1)

    tieu_de("D2 — Kế toán giá thành chạy BOM Update Tool (C2 #5)")
    ham = "erpnext.manufacturing.doctype.bom_update_tool.bom_update_tool.enqueue_update_cost"
    def co_quyen(erp):
        tool = erp.goi_ham("frappe.client.has_permission", {"doctype": "BOM Update Tool", "docname": "BOM Update Tool", "perm_type": "write"})["message"]
        try:
            erp.danh_sach("BOM Update Log", truong=["name"], gioi_han=1)
            log = True
        except LoiERP:
            log = False
        tool = tool.get("has_permission") if isinstance(tool, dict) else tool
        return "có" if tool and log else "không"

    so("D2", "Quyền ghi BOM Update Tool + đọc BOM Update Log: kinhdoanh@ · ketoan@", "không · có", f"{co_quyen(kd)} · {co_quyen(kt)}", "BOM Update Tool")
    if "D2_log" not in tt:
        truoc = {m: adm.lay("Item", m)["ckklt_gia_thanh_san_xuat"] for m in VAT_TU_TAY}
        bi_chan = False
        try:
            kd.goi_ham(ham)
        except LoiERP as e:
            bi_chan = "ermission" in str(e) or "403" in str(e)
        so("D2", "kinhdoanh@ chạy BOM Update Tool: bị chặn", "Bị chặn", "Bị chặn" if bi_chan else "Chạy được", "kinhdoanh@")
        log = kt.goi_ham(ham)["message"]
        tt["D2_log"] = log["name"] if isinstance(log, dict) else log
        tt["D2_truoc"] = truoc
        luu()
    ten_log = tt["D2_log"]
    lg = adm.lay("BOM Update Log", ten_log)
    so("D2", "Nhật ký cập nhật giá thành do ketoan@ tạo được (chạy nền)", "ketoan@ckklt.local", lg["owner"], ten_log)
    for _ in range(5):
        lg = adm.lay("BOM Update Log", ten_log)
        if lg["status"] in ("Completed", "Failed"):
            break
        time.sleep(2)
    if lg["status"] == "Completed":
        so("D2", "Nhật ký cập nhật giá thành chạy xong", "Completed", lg["status"], ten_log)
        kt.goi_ham("ckklt.gia_thanh.cap_nhat_tat_ca")
        for m in VAT_TU_TAY:
            it = adm.lay("Item", m)
            so("D2", f"{m}: ô giá thành sản xuất trên Item = BOM.total_cost sau cap_nhat_tat_ca", adm.lay("BOM", it["default_bom"])["total_cost"],
               it["ckklt_gia_thanh_san_xuat"], it["default_bom"], dung_sai=0.01)
        ghi_chu.append(f"D2: {ten_log} đã chạy xong. Lần đầu nó đẩy giá thành 6N từ 1.487.544 xuống 1.022.243 (7 mẫu giảm 31–40%): ERPNext tính "
                       "vật tư theo trung bình stock_value ÷ actual_qty của mọi Bin trong công ty (bom.py get_valuation_rate), lúc đó thép có Bin lệch "
                       "(kho nguyên vật liệu 13.027 kg, stock_value 0) và Repost Item Valuation đang chờ từ nghiệm thu K3. Đã dựng lại giá thành về "
                       "giá tồn của Item (script một lần, không đưa vào repo); xem trien-khai.md L13")
    else:
        ghi_chu.append(f"D2: nhật ký {ten_log} đang '{lg['status']}': ERPNext chạy từng tầng định mức (thân, cánh rồi tủ), mỗi tầng chờ lịch 15 phút "
                       "→ chạy lại script sau ~30 phút để kiểm giá thành sau cập nhật")

    tieu_de("D3 — Báo cáo giá thành 7 mẫu; giá và lãi theo kênh (C2 #6, C3 #2, #3)")
    r = chay_bao_cao(gd, "CKKLT Giá thành 7 mẫu")
    so("D3", "Báo cáo giá thành: số mẫu", 7, len(r), "CKKLT Giá thành 7 mẫu")
    so("D3", "Báo cáo giá thành: tổng 7 giá thành đầy đủ = Σ Item", round(sum(adm.lay("Item", m)["ckklt_gia_thanh_day_du"] for m in VAT_TU_TAY), 2),
       round(sum(x["giá_thành_đầy_đủ_(báo_giá,_lãi)"] for x in r), 2), "CKKLT Giá thành 7 mẫu", dung_sai=1)
    r = {x["mẫu_tủ"]: x for x in chay_bao_cao(gd, "CKKLT Giá và lãi theo kênh")}
    so("D3", "6N giá lẻ từ 5 tủ = niêm yết × 0,96", 2140800, r["LOCKER-6N"]["giá_lẻ_từ_5_tủ"], "CKKLT Giá và lãi theo kênh")
    so("D3", "6N lãi/tủ đại lý (thiết kế C3 #4: 1.873.200 − 1.939.284 = −66.084)", -66084, r["LOCKER-6N"]["lãi/tủ_đại_lý"],
       "CKKLT Giá và lãi theo kênh", dung_sai=300)
    so("D3", "6N lãi/tủ dự án (thiết kế: 2.007.000 − 1.939.284 = +67.716)", 67716, r["LOCKER-6N"]["lãi/tủ_dự_án"], "CKKLT Giá và lãi theo kênh", dung_sai=300)
    q4 = bao_gia_thu(kd, "D3_le4", "Khách lẻ (mẫu)", [(MA, 4)])
    q5 = bao_gia_thu(kd, "D3_le5", "Khách lẻ (mẫu)", [(MA, 5)])
    so("D3", "Khách lẻ 4 tủ: giá niêm yết (không giảm)", 2230000, q4["items"][0]["rate"], q4["name"])
    so("D3", "Khách lẻ 5 tủ: giảm 4%", 2140800, q5["items"][0]["rate"], q5["name"])

    tieu_de("D4 — Quy cách mẫu tủ trên Item (C1 #2)")
    it = gd.lay("Item", "LOCKER-2K")
    so("D4", "2K kích thước · hình thức", "378×457×1830 · Theo đơn", f"{it['ckklt_kich_thuoc']} · {it['ckklt_hinh_thuc_sx']}", "LOCKER-2K")
    it = gd.lay("Item", "LOCKER-6N")
    so("D4", "6N kích thước · hình thức · dày", "378×450×1830 · Làm sẵn · 0.6", f"{it['ckklt_kich_thuoc']} · {it['ckklt_hinh_thuc_sx']} · {it['ckklt_do_day_thep']}", "LOCKER-6N")


def main():
    adm = ERPNext()
    kd, gd, kt, qd, kho = phien("kinhdoanh"), phien("giamdoc"), phien("ketoan"), phien("quandoc"), phien("kho")
    kich_ban_a(kd, gd, adm)
    kich_ban_b(kd, gd, kt, adm)
    kich_ban_c(kt, kho, adm)
    kiem_quyen_va_bao_cao(gd, kd, kt, qd, kho, adm)
    KQ_FILE.write_text(json.dumps({"ket_qua": ket_qua, "ghi_chu": ghi_chu}, ensure_ascii=False, indent=1), encoding="utf-8")
    lech = [r for r in ket_qua if not r["khop"]]
    print(f"\n=== TỔNG KẾT: {len(ket_qua) - len(lech)}/{len(ket_qua)} khớp ===")
    for r in lech:
        print(f"  LỆCH {r['kb']} · {r['muc']}: mong đợi {r['mong_doi']} | máy {r['may_ra']} ({r['chung_tu']})")
    for g in ghi_chu:
        print("  ghi chú:", g)


if __name__ == "__main__":
    main()
