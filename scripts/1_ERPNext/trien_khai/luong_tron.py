"""Luồng trọn: một đơn gấp 100 tủ LOCKER-6N MỚI đi qua K1 → K2 → K4 → K3 → K6 → K1 → K7 → K8 → K9 bằng chứng từ thật.

Mỗi bước đăng nhập đúng user vai trò (như người thật bấm); Administrator chỉ đọc đối chiếu số kỳ vọng độc lập và dọn ô thử của K9.
Chạy lại không nhân đôi: tên chứng từ đã tạo lưu ở luong_tron_trang_thai.json; phần đo số luôn chạy lại.
Kết quả từng bước (khối, user, chứng từ, số chính, kỳ vọng, thực tế, khớp) ở luong_tron_ket_qua.json.
Cần chạy trước: K1–K9 đã dựng (k*_cau_hinh.py, k*_du_lieu.py).
    python -X utf8 scripts/1_ERPNext/trien_khai/luong_tron.py [k1 | k2 | k4 | k3 | k6 | ban | k7 | k8 | k9]   (không đối số = chạy hết)

Ngày: kịch bản Đơn 3 dài 16 ngày (17/11 → 03/12). Sổ kho đã có chứng từ đến 05/12 và hôm nay là 10/12, nên nén vào 07–10/12
(thứ tự các bước giữ nguyên; lùi ngày kho thì ERPNext tính lại giá tồn). 07/12 thứ Hai, xưởng nghỉ Chủ nhật 06/12.
"""

import json
import sys
import urllib.parse
import urllib.request
import io
import os
from datetime import date
from pathlib import Path

import _moi_truong

_moi_truong.nap_env()

import openpyxl  # noqa: E402
from du_lieu_xuong import CONG_TY  # noqa: E402
from erp_client import ERPNext, LoiERP  # noqa: E402

TT_FILE = Path(__file__).with_name("luong_tron_trang_thai.json")
KQ_FILE = Path(__file__).with_name("luong_tron_ket_qua.json")
MAU = Path(__file__).resolve().parents[3] / "docs" / "3-module" / "K9-dong-bo-misa" / "mau"

CTY = CONG_TY["ten"]
VT = CONG_TY["viet_tat"]
KHO_TP = f"Kho thành phẩm - {VT}"
KHO_NVL = f"Kho nguyên vật liệu - {VT}"
KHO_BTP = f"Kho bán thành phẩm - {VT}"
THUE_BAN = f"CKKLT VAT 10% - {VT}"
MAU_COC = "Cọc 30% – 70% sau nghiệm thu"
MA = "LOCKER-6N"
PHU_PHI = "PHU-PHI-DON-GAP"
KHACH = "Bệnh viện D"
NCC_PK = "NCC Phụ kiện B"
NCC_XE = "Hãng xe thuê (mẫu)"
SL = 100
PO_NO = "HĐ-26/140/BVD"
NHAN = "Luồng trọn"
CA_TC = "Ca 1 tăng ca"
GUI_TC, DUYET_TC = "CKKLT Gửi giám đốc duyệt tăng ca", "CKKLT Duyệt tăng ca"

# ngày của luồng (nén từ kịch bản Đơn 3: 17/11 → 03/12)
N_BAO_GIA = "2026-12-07"      # kịch bản 17/11: báo giá; 18/11: ký hợp đồng, cọc
N_NHAN_VT = "2026-12-08"      # kịch bản 21/11: thép bổ sung về
N_TC_1, N_TC_2 = "2026-12-08", "2026-12-09"   # kịch bản 19/11 (hàn, mài), 20/11 (lắp)
N_GIAO = "2026-12-10"         # kịch bản 01–02/12: giao hai đợt

# gốc: giả định / kịch bản
TANG_CA_GIO = 40            # 10 người × 4 giờ (KichBan_Thang11.md ⑦ "Bước 2")
GIA_GIO_TC = 76000          # K8 (Giả định), hệ số 150%
XE_THUE = 6_000_000         # 2 chuyến × 3.000.000 (K6 kịch bản)
GIA_NIEM_YET = 2_230_000
GIA_DU_AN = 2_007_000       # niêm yết − 10% kênh dự án
GIA_THANH_DAY_DU = 1_939_530.495  # K7 trien-khai mục 3 A1 (Item.ckklt_gia_thanh_day_du của 6N)
GIA_THANH_SX = 1_487_544.495      # BOM-LOCKER-6N-002
PHU_PHI_NGOAI_SX, PHU_PHI_CONG_SUAT = 248_357, 203_629  # K7: 6N

PHIEU_TC = [("NV-022", N_TC_1), ("NV-023", N_TC_1), ("NV-024", N_TC_1), ("NV-025", N_TC_1), ("NV-026", N_TC_1), ("NV-027", N_TC_1),
            ("NV-031", N_TC_2), ("NV-032", N_TC_2), ("NV-033", N_TC_2), ("NV-034", N_TC_2)]

tt = json.loads(TT_FILE.read_text(encoding="utf-8")) if TT_FILE.exists() else {}
ket_qua = []
chu_y = []
_phien = {}


def luu():
    TT_FILE.write_text(json.dumps(tt, ensure_ascii=False, indent=1), encoding="utf-8")


def phien(user):
    if user not in _phien:
        _phien[user] = ERPNext(user=f"{user}@ckklt.local", password=os.environ["CKKLT_USER_PASSWORD"])
    return _phien[user]


def tieu_de(s):
    print(f"\n=== {s} ===")


def buoc(khoi, user, chung_tu, muc, ky_vong, thuc_te, nguon="", dung_sai=0.5):
    """Một dòng của bảng 'khối · user · chứng từ · kỳ vọng · thực tế · khớp'."""
    nums = isinstance(ky_vong, (int, float)) and isinstance(thuc_te, (int, float)) and not isinstance(ky_vong, bool)
    khop = (abs(float(ky_vong) - float(thuc_te)) <= dung_sai) if nums else ky_vong == thuc_te
    ket_qua.append({"khoi": khoi, "user": user, "chung_tu": chung_tu, "muc": muc, "ky_vong": ky_vong, "thuc_te": thuc_te, "nguon": nguon,
                    "khop": bool(khop)})
    mau = "KHỚP" if khop else "LỆCH"
    if nums:
        print(f"    [{mau}] {khoi} · {muc}: kỳ vọng {ky_vong:,.2f} | thực tế {thuc_te:,.2f}  ({chung_tu})")
    else:
        print(f"    [{mau}] {khoi} · {muc}: kỳ vọng {ky_vong} | thực tế {thuc_te}  ({chung_tu})")


def workflow(erp, doctype, ten, hanh_dong):
    doc = erp.lay(doctype, ten)
    print(f"[API] Workflow {doctype} {ten}: '{hanh_dong}' (từ '{doc.get('workflow_state')}')")
    return erp.goi_ham("frappe.model.workflow.apply_workflow", {"doc": json.dumps(doc), "action": hanh_dong})["message"]


def goi_ve(erp, ham, nguon, **them):
    return erp.goi_ham(ham, {"source_name": nguon, **them})["message"]


def tim(adm, doctype, loc, truong=("name",)):
    return adm.danh_sach(doctype, loc=loc, truong=list(truong), gioi_han=500)


def chay_bc(erp, ten, loc=None):
    k = erp.goi_ham("frappe.desk.query_report.run", {"report_name": ten, "filters": json.dumps(loc or {}), "are_default_filters": 0})["message"]
    return k


def tai_excel(erp, ten, loc):
    data = urllib.parse.urlencode({"report_name": ten, "file_format_type": "Excel", "filters": json.dumps(loc)}).encode()
    req = urllib.request.Request(erp.url + "/api/method/frappe.desk.query_report.export_query", data=data, method="POST")
    with erp.opener.open(req) as r:
        b = r.read()
    ws = openpyxl.load_workbook(io.BytesIO(b)).active
    dong = [list(r) for r in ws.iter_rows(values_only=True) if any(v not in (None, "") for v in r)]
    return dong[0], dong[1:], b


def dien_gia(erp, doc, khach):
    doc["selling_price_list"] = "Niêm yết"
    doc["taxes_and_charges"] = THUE_BAN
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
        "master_doctype": "Sales Taxes and Charges Template", "master_name": THUE_BAN})["message"]


def phieu_thu(kt, nguon_dt, nguon, so_tien, ngay, tham_chieu):
    doc = kt.goi_ham("erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry", {"dt": nguon_dt, "dn": nguon})["message"]
    doc.update({"posting_date": ngay, "reference_date": ngay, "reference_no": tham_chieu, "mode_of_payment": "Wire Transfer",
                "paid_amount": so_tien, "received_amount": so_tien, "base_paid_amount": so_tien, "base_received_amount": so_tien})
    doc["references"][0]["allocated_amount"] = so_tien
    ten = kt.tao("Payment Entry", doc, khoa="-")
    kt.xac_nhan("Payment Entry", ten)
    return ten


# ====================================================================== K1: báo giá → duyệt → đơn bán → cọc
def k1(adm):
    tieu_de("K1 — báo giá có lãi dự kiến, giám đốc duyệt đơn gấp, đơn bán, Project, cọc")
    kd, gd, kt = phien("kinhdoanh"), phien("giamdoc"), phien("ketoan")
    if "bao_gia" not in tt:
        co = tim(adm, "Quotation", [["title", "=", f"{NHAN}: đơn gấp {SL} tủ 6N"], ["docstatus", "<", 2]])
        if co:
            tt["bao_gia"] = co[0]["name"]
        else:
            doc = {"doctype": "Quotation", "quotation_to": "Customer", "party_name": KHACH, "company": CTY, "order_type": "Sales",
                   "transaction_date": N_BAO_GIA, "valid_till": "2026-12-31", "title": f"{NHAN}: đơn gấp {SL} tủ 6N",
                   "items": [{"item_code": MA, "qty": SL}], "ckklt_don_gap": 1, "ckklt_ngay_giao_hua": N_GIAO,
                   "ckklt_cp_tang_ca": TANG_CA_GIO * GIA_GIO_TC, "ckklt_cp_xe_thue": XE_THUE, "ckklt_cp_cuoc_thep": 0}
            dien_gia(kd, doc, KHACH)
            tt["bao_gia"] = kd._goi("POST", "/api/resource/Quotation", doc)["data"]["name"]
        luu()
    ten = tt["bao_gia"]
    q = kd.lay("Quotation", ten)
    hang = next(d for d in q["items"] if d["item_code"] == MA)
    tien_hang = GIA_DU_AN * SL
    gia_von = GIA_THANH_DAY_DU * SL
    lai_bang = tien_hang - gia_von
    phat_sinh = TANG_CA_GIO * GIA_GIO_TC + XE_THUE
    lai_khong_pp = lai_bang - phat_sinh
    phu_phi = round(tien_hang * 0.12)
    S = "KichBan_Thang11.md ⑦ + K7 thiết kế mục 2 C4 (công thức) + K1 nghiệm thu A, nhân từ 80 lên 100 tủ"
    buoc("K1", "kinhdoanh@", ten, "Đơn giá sau giảm kênh dự án (niêm yết 2.230.000 − 10%)", GIA_DU_AN, hang["rate"], S)
    buoc("K1", "kinhdoanh@", ten, "Tiền hàng trước phụ phí (100 × 2.007.000)", tien_hang, sum(d["amount"] for d in q["items"] if d["item_code"] == MA), S)
    buoc("K1", "kinhdoanh@", ten, "Giá thành đầy đủ × SL (100 × 1.939.530,495)", gia_von, q["ckklt_gia_von_day_du"], "K7 trien-khai A1", dung_sai=1)
    buoc("K1", "kinhdoanh@", ten, "Lãi theo bảng = doanh thu − giá thành đầy đủ", lai_bang, q["ckklt_lai_theo_bang"], S, dung_sai=1)
    buoc("K1", "kinhdoanh@", ten, "Lãi không phụ phí = lãi bảng − tăng ca 3.040.000 − xe 6.000.000", lai_khong_pp, q["ckklt_lai_khong_phu_phi"], S, dung_sai=1)
    buoc("K1", "kinhdoanh@", ten, "Phụ phí hòa vốn (%) = lỗ ÷ doanh thu", round(-lai_khong_pp / tien_hang * 100, 2), q["ckklt_hoa_von_pct"], S, dung_sai=0.01)
    if q["workflow_state"] == "CKKLT Nháp":
        workflow(kd, "Quotation", ten, "CKKLT Gửi giám đốc duyệt")
        q = gd.lay("Quotation", ten)
    if q["workflow_state"] == "CKKLT Chờ GĐ duyệt":
        gd.cap_nhat("Quotation", ten, {"ckklt_phu_phi_pct": 12})
        workflow(gd, "Quotation", ten, "CKKLT Giám đốc duyệt")
        q = gd.lay("Quotation", ten)
    buoc("K1", "giamdoc@", ten, "Trạng thái báo giá sau Workflow giám đốc duyệt", "CKKLT Đã duyệt", q["workflow_state"], "K1 thiết kế (Workflow duyệt đơn gấp)")
    buoc("K1", "giamdoc@", ten, "Dòng phụ phí 12% = 12% × 200.700.000", phu_phi, next(d for d in q["items"] if d["item_code"] == PHU_PHI)["amount"], S)
    buoc("K1", "giamdoc@", ten, "Lãi dự kiến cuối = lãi không phụ phí + phụ phí", round(lai_khong_pp + phu_phi, 2), q["ckklt_lai_du_kien"], S, dung_sai=1)
    buoc("K1", "giamdoc@", ten, "Tổng cộng báo giá có VAT 10% (= đơn MVP 100 tủ cùng giá)", 247_262_400, q["grand_total"], "BAO-CAO-LuongMVP.md (SAL-ORD-2026-00002)")
    tt["lai_du_kien"] = q["ckklt_lai_du_kien"]

    if "don" not in tt:
        co = tim(adm, "Sales Order", [["po_no", "=", PO_NO], ["docstatus", "<", 2]])
        if co:
            tt["don"] = co[0]["name"]
        else:
            doc = goi_ve(kd, "erpnext.selling.doctype.quotation.quotation.make_sales_order", ten)
            doc.update({"transaction_date": N_BAO_GIA, "delivery_date": N_GIAO, "po_no": PO_NO, "po_date": N_BAO_GIA,
                        "payment_terms_template": MAU_COC, "ckklt_phat_tre_pct_ngay": 0.1, "ckklt_phat_tre_tran_pct": 5})
            for d in doc["items"]:
                d["delivery_date"] = N_GIAO
                if d["item_code"] == MA:
                    d["warehouse"] = KHO_TP
            tt["don"] = kd.tao("Sales Order", doc, khoa="-")
        luu()
    don = tt["don"]
    if kd.lay("Sales Order", don)["docstatus"] == 0:
        kd.xac_nhan("Sales Order", don)
    d = kd.lay("Sales Order", don)
    S2 = "K1 nghiệm thu A (mẫu thanh toán Cọc 30% – 70%)"
    buoc("K1", "kinhdoanh@", don, "Tổng đơn bán", 247_262_400, d["grand_total"], S2)
    buoc("K1", "kinhdoanh@", don, "Cọc 30% (dòng 1 lịch thanh toán)", 74_178_720, d["payment_schedule"][0]["payment_amount"], S2)
    buoc("K1", "kinhdoanh@", don, "Hồ sơ lãi đơn (Project) tự mở khi Submit", "có", "có" if d.get("project") else "không", "K1/K7 `du_an.tu_tao_project`")
    tt["project"] = d["project"]
    luu()
    if "coc" not in tt:
        co = tim(adm, "Payment Entry", [["reference_no", "=", f"BVD cọc {PO_NO}"], ["docstatus", "=", 1]])
        tt["coc"] = co[0]["name"] if co else phieu_thu(kt, "Sales Order", don, 74_178_720, N_BAO_GIA, f"BVD cọc {PO_NO}")
        luu()
    buoc("K1", "ketoan@", tt["coc"], "advance_paid của đơn sau thu cọc", 74_178_720, kt.lay("Sales Order", don)["advance_paid"], S2)


# ====================================================================== K2: kế hoạch → lệnh 3 cấp
def phieu_kho_lenh(erp, wo, muc_dich, so_luong, ngay, gio):
    doc = erp.goi_ham("erpnext.manufacturing.doctype.work_order.work_order.make_stock_entry",
                      {"work_order_id": wo, "purpose": muc_dich, "qty": so_luong})["message"]
    doc.update({"docstatus": 0, "posting_date": ngay, "set_posting_time": 1, "posting_time": gio})
    return doc


def k2(adm):
    tieu_de("K2 — kế hoạch theo đơn, Production Plan, Work Order 3 cấp")
    qd = phien("quandoc")
    don = tt["don"]
    if "ke_hoach" not in tt:
        co = tim(adm, "Production Plan", [["posting_date", "=", N_BAO_GIA], ["docstatus", "<", 2]], ("name",))
        so_don = adm.lay("Sales Order", don)
        dong_tu = next(d["name"] for d in so_don["items"] if d["item_code"] == MA)
        bom = adm.danh_sach("BOM", loc=[["item", "=", MA], ["is_default", "=", 1], ["docstatus", "=", 1]], truong=["name"])[0]["name"]
        doc = {"doctype": "Production Plan", "company": CTY, "posting_date": N_BAO_GIA, "get_items_from": "Sales Order",
               "sub_assembly_warehouse": KHO_BTP, "sales_orders": [{"sales_order": don}],
               "po_items": [{"item_code": MA, "bom_no": bom, "planned_qty": SL, "stock_uom": "Cái", "planned_start_date": f"{N_BAO_GIA} 08:00:00",
                             "warehouse": KHO_TP, "sales_order": don, "sales_order_item": dong_tu}]}
        tt["ke_hoach"] = qd.tao("Production Plan", doc, khoa="-")
        luu()
    kh = tt["ke_hoach"]
    if qd.lay("Production Plan", kh)["docstatus"] == 0:
        kq = qd.goi_ham("run_doc_method", {"dt": "Production Plan", "dn": kh, "method": "get_sub_assembly_items", "args": "{}"})
        dong_bt = (kq.get("docs") or [{}])[0].get("sub_assembly_items", [])
        if dong_bt:
            qd.cap_nhat("Production Plan", kh, {"sub_assembly_items": [{k: v for k, v in r.items() if not k.startswith("__")} for r in dong_bt]})
        qd.xac_nhan("Production Plan", kh)
    p = qd.lay("Production Plan", kh)
    buoc("K2", "quandoc@", kh, "Kế hoạch gắn đơn bán: số dòng sản phẩm · số dòng bán thành phẩm (thân, cánh)", [1, 2],
         [len(p["po_items"]), len(p.get("sub_assembly_items", []))], "K2 thiết kế (kế hoạch theo đơn)")
    if any(r.get("ordered_qty") for r in p["po_items"]) or tim(adm, "Work Order", [["production_plan", "=", kh], ["docstatus", "<", 2]]):
        print(f"    {kh}: đã có lệnh")
    else:
        qd.goi_ham("run_doc_method", {"dt": "Production Plan", "dn": kh, "method": "make_work_order", "args": "{}"})
    for w in tim(adm, "Work Order", [["production_plan", "=", kh], ["docstatus", "=", 0]]):
        qd.xac_nhan("Work Order", w["name"])
    lenh = adm.danh_sach("Work Order", loc=[["production_plan", "=", kh], ["docstatus", "<", 2]],
                         truong=["name", "production_item", "qty", "status", "project", "sales_order", "fg_warehouse", "wip_warehouse"], gioi_han=20)
    tt["lenh"] = {w["production_item"]: w["name"] for w in lenh}
    luu()
    S = "BOM 3 cấp: 6N = THAN-01 × 1 + CANH-01 × 6 + phụ kiện (CLAUDE.md, K2 thiết kế)"
    for ma, sl in (("THAN-01", SL), ("CANH-01", 6 * SL), (MA, SL)):
        w = next((x for x in lenh if x["production_item"] == ma), None)
        buoc("K2", "quandoc@", w["name"] if w else "-", f"Work Order {ma}: số lượng", sl, w["qty"] if w else 0, S)
    buoc("K2", "quandoc@", kh, "Lệnh sản xuất gắn Project của đơn (để chi phí dồn về một hồ sơ)", tt["project"],
         lenh[0].get("project") if lenh else None, "K7 thiết kế C5 (Project gắn đơn)")
    # Job Card chia lô
    for ma, w in tt["lenh"].items():
        n = len(adm.danh_sach("Job Card", loc=[["work_order", "=", w], ["docstatus", "<", 2]], truong=["name"], gioi_han=500))
        print(f"    {w} ({ma}): {n} Job Card")


# ====================================================================== K4: đề nghị mua → đơn mua → nhận → hóa đơn (+ xe thuê)
def dien_thue_mua(erp, doc):
    mau = erp.danh_sach("Purchase Taxes and Charges Template", loc=[["is_default", "=", 1], ["company", "=", CTY]], truong=["name"])[0]["name"]
    doc["taxes_and_charges"] = mau
    doc["taxes"] = erp.goi_ham("erpnext.controllers.accounts_controller.get_taxes_and_charges", {
        "master_doctype": "Purchase Taxes and Charges Template", "master_name": mau})["message"]


def thieu_vat_tu(adm):
    """Vật tư thiếu cho 100 tủ so với Kho nguyên vật liệu, từ chính BOM (nút 'Get Raw Materials for Purchase' của Production Plan)."""
    bom = adm.danh_sach("BOM", loc=[["item", "=", MA], ["is_default", "=", 1], ["docstatus", "=", 1]], truong=["name"])[0]["name"]
    mr = adm.goi_ham("erpnext.manufacturing.doctype.production_plan.production_plan.get_items_for_material_requests", {"doc": json.dumps({
        "company": CTY, "po_items": [{"item_code": MA, "bom_no": bom, "planned_qty": SL, "include_exploded_items": 1, "warehouse": KHO_TP}],
        "ignore_existing_ordered_qty": 0, "for_warehouse": KHO_NVL})})["message"]
    thieu = []
    for r in mr:
        ton = adm.danh_sach("Bin", loc=[["item_code", "=", r["item_code"]], ["warehouse", "=", KHO_NVL]], truong=["actual_qty"])
        co = ton[0]["actual_qty"] if ton else 0
        can = r["required_bom_qty"]
        if can > co:
            thieu.append((r["item_code"], can, co, -(-(can - co) // 1)))  # làm tròn lên số nguyên
    return thieu


def k4(adm):
    tieu_de("K4 — đề nghị mua vật tư thiếu → đơn mua → nhận hàng → hóa đơn mua; xe thuê giao hàng")
    kho_, kt, gd = phien("kho"), phien("ketoan"), phien("giamdoc")
    don = tt["don"]
    if "mr" not in tt:
        co = tim(adm, "Material Request", [["transaction_date", "=", N_BAO_GIA], ["material_request_type", "=", "Purchase"], ["docstatus", "<", 2]])
        if co:
            tt["mr"] = co[0]["name"]
        else:
            thieu = thieu_vat_tu(adm)
            tt["thieu"] = [[i, c, t, k] for i, c, t, k in thieu]
            doc = {"doctype": "Material Request", "material_request_type": "Purchase", "company": CTY, "transaction_date": N_BAO_GIA,
                   "schedule_date": N_NHAN_VT, "set_warehouse": KHO_NVL, "remarks": f"{NHAN}: vật tư thiếu cho {SL} tủ 6N đơn {don}",
                   "items": [{"item_code": i, "qty": k, "uom": adm.lay("Item", i)["stock_uom"], "schedule_date": N_NHAN_VT, "warehouse": KHO_NVL}
                             for i, c, t, k in thieu]}
            tt["mr"] = kho_.tao("Material Request", doc, khoa="-")
        luu()
    if kho_.lay("Material Request", tt["mr"])["docstatus"] == 0:
        kho_.xac_nhan("Material Request", tt["mr"])
    mr = kho_.lay("Material Request", tt["mr"])
    S = "BOM 6N × 100 − tồn Kho nguyên vật liệu (nút Get Raw Materials for Purchase của Production Plan)"
    buoc("K4", "kho@", tt["mr"], "Đề nghị mua: số mặt hàng thiếu (thép đủ tồn nên không mua)", 12, len(mr["items"]), S)
    buoc("K4", "kho@", tt["mr"], "Đề nghị mua không có dòng thép (tồn 13.027 kg ≥ nhu cầu 2.257 kg)", False,
         any(d["item_code"] == "NVL-THEP-06" for d in mr["items"]), S)

    if "po" not in tt:
        doc = goi_ve(kt, "erpnext.stock.doctype.material_request.material_request.make_purchase_order", tt["mr"])
        doc.update({"supplier": NCC_PK, "transaction_date": N_BAO_GIA, "schedule_date": N_NHAN_VT})
        dien_thue_mua(kt, doc)
        for d in doc["items"]:
            d["schedule_date"] = N_NHAN_VT
        tt["po"] = kt.tao("Purchase Order", doc, khoa="-")
        luu()
    po = kt.lay("Purchase Order", tt["po"])
    if po["docstatus"] == 0 and po.get("workflow_state") in (None, "", "CKKLT Đơn mua nháp"):
        workflow(kt, "Purchase Order", tt["po"], "CKKLT Gửi giám đốc duyệt đơn mua")
    if kt.lay("Purchase Order", tt["po"])["docstatus"] == 0:
        workflow(gd, "Purchase Order", tt["po"], "CKKLT Duyệt đơn mua")
    po = kt.lay("Purchase Order", tt["po"])
    gia = {p["item_code"]: p["price_list_rate"] for p in adm.danh_sach("Item Price", loc=[["price_list", "=", "Standard Buying"]],
                                                                        truong=["item_code", "price_list_rate"], gioi_han=100)}
    tien_tay = sum(d["qty"] * gia[d["item_code"]] for d in po["items"])
    buoc("K4", "ketoan@", tt["po"], "Đơn mua: thành tiền = Σ SL × giá bảng 'Standard Buying'", round(tien_tay, 2), po["total"], "K4 thiết kế (giá mua)", dung_sai=1)
    buoc("K4", "giamdoc@", tt["po"], "Đơn mua đã qua giám đốc duyệt (docstatus 1)", 1, po["docstatus"], "K4 Workflow 'CKKLT Duyệt đơn mua'")

    if "pr" not in tt:
        doc = goi_ve(kho_, "erpnext.buying.doctype.purchase_order.purchase_order.make_purchase_receipt", tt["po"])
        doc.update({"posting_date": N_NHAN_VT, "set_posting_time": 1, "posting_time": "07:30:00", "supplier_delivery_note": "PGH-B-LT-01"})
        tt["pr"] = kho_.tao("Purchase Receipt", doc, khoa="-")
        kho_.xac_nhan("Purchase Receipt", tt["pr"])
        luu()
    pr = kho_.lay("Purchase Receipt", tt["pr"])
    buoc("K4", "kho@", tt["pr"], "Phiếu nhập vật tư: giá trị = đơn mua", po["total"], pr["total"], "K4 (nhận đủ theo đơn)", dung_sai=1)
    if "pi" not in tt:
        doc = goi_ve(kt, "erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_invoice", tt["pr"])
        doc.update({"posting_date": N_NHAN_VT, "set_posting_time": 1, "bill_no": "HD-B-LT-0100", "bill_date": N_NHAN_VT,
                    "remarks": f"{NHAN}: hóa đơn NCC HD-B-LT-0100"})
        doc.pop("due_date", None)
        doc.pop("payment_schedule", None)
        tt["pi"] = kt.tao("Purchase Invoice", doc, khoa="-")
        kt.xac_nhan("Purchase Invoice", tt["pi"])
        luu()
    pi = kt.lay("Purchase Invoice", tt["pi"])
    buoc("K4", "ketoan@", tt["pi"], "Hóa đơn mua vật tư: thành tiền = phiếu nhập", pr["total"], pi["total"], "K4", dung_sai=1)
    buoc("K4", "ketoan@", tt["pi"], "Hóa đơn vật tư không gắn Project (chi phí vật tư đi qua giá vốn xuất kho, không cộng hai lần)", None,
         pi["items"][0].get("project"), "K7 thiết kế C5 (vật tư tính một lần, qua giá vốn)")

    if "pi_xe" not in tt:
        co = tim(adm, "Purchase Invoice", [["bill_no", "=", "HD-X-LT-0100"], ["docstatus", "<", 2]])
        if co:
            tt["pi_xe"] = co[0]["name"]
        else:
            tt["pi_xe"] = kt.tao("Purchase Invoice", {
                "doctype": "Purchase Invoice", "supplier": NCC_XE, "company": CTY, "posting_date": N_GIAO, "set_posting_time": 1,
                "bill_no": "HD-X-LT-0100", "bill_date": N_GIAO, "update_stock": 0,
                "remarks": f"{NHAN}: xe thuê 2 chuyến giao đợt 2 đơn {don}, 2 × 3.000.000",
                "items": [{"item_code": "DV-XE-THUE", "qty": 2, "rate": 3_000_000, "project": tt["project"]}]}, khoa="-")
            kt.xac_nhan("Purchase Invoice", tt["pi_xe"])
        luu()
    xe = kt.lay("Purchase Invoice", tt["pi_xe"])
    buoc("K4", "ketoan@", tt["pi_xe"], "Hóa đơn xe thuê (không qua đơn mua), gắn Project: thành tiền", XE_THUE, xe["total"], "K6 kịch bản (2 × 3.000.000)", dung_sai=1)
    buoc("K4", "ketoan@", tt["pi_xe"], "Project của đơn: total_purchase_cost = tiền xe", XE_THUE, adm.lay("Project", tt["project"])["total_purchase_cost"], "K4 trien-khai (Project nhận hóa đơn mua có project)", dung_sai=1)


# ====================================================================== K2/K3/K5: lĩnh vật tư → Job Card → nhập kho
def the_job_card(adm, wo):
    ds = adm.danh_sach("Job Card", loc=[["work_order", "=", wo], ["docstatus", "<", 2]],
                       truong=["name", "operation", "for_quantity", "sequence_id", "workstation", "docstatus", "total_completed_qty"], gioi_han=500)
    return sorted(ds, key=lambda x: (x.get("sequence_id") or 0, x["name"]))


def ghi_san_luong(tt_user, ten_the):
    the = tt_user.lay("Job Card", ten_the)
    if the["docstatus"] == 1:
        return the
    dong = [{"name": r["name"], "completed_qty": r["completed_qty"]} for r in the.get("time_logs", [])]
    them = the["for_quantity"] - sum(r["completed_qty"] for r in dong)
    if them > 0:
        tt_user.cap_nhat("Job Card", ten_the, {"time_logs": dong + [{"completed_qty": them}]})
    tt_user.xac_nhan("Job Card", ten_the)
    return tt_user.lay("Job Card", ten_the)


def lenh_phieu(qd, kho_, khoa, wo, muc_dich, sl, ngay, gio, sua_kho=None):
    if khoa not in tt:
        co = tim(kho_, "Stock Entry", [["work_order", "=", wo], ["purpose", "=", muc_dich], ["docstatus", "<", 2]])
        if co:
            tt[khoa] = co[0]["name"]
        else:
            doc = phieu_kho_lenh(qd, wo, muc_dich, sl, ngay, gio)
            if sua_kho:
                sua_kho(doc)
            tt[khoa] = qd.tao("Stock Entry", {"doctype": "Stock Entry", "company": CTY, **doc}, khoa="-")
        luu()
    if kho_.lay("Stock Entry", tt[khoa])["docstatus"] == 0:
        kho_.xac_nhan("Stock Entry", tt[khoa])
    return kho_.lay("Stock Entry", tt[khoa])


def sua_kho_nvl(doc):
    for d in doc["items"]:
        if d.get("s_warehouse"):
            d["s_warehouse"] = KHO_BTP if d["item_code"].startswith(("THAN-", "CANH-")) else KHO_NVL


def k3_san_xuat(adm, giai_doan):
    """giai_doan 'btp' = lĩnh vật tư, ghi Job Card thân và cánh, nhập bán thành phẩm; 'tu' = lĩnh, Job Card tủ, nhập thành phẩm."""
    qd, kho_, tt_u = phien("quandoc"), phien("kho"), phien("totruong")
    L = tt["lenh"]
    if giai_doan == "btp":
        tieu_de("K3 + K2 + K5 — lĩnh vật tư theo lệnh, tổ trưởng ghi Job Card thân và cánh, nhập bán thành phẩm")
        for ma, sl in (("THAN-01", SL), ("CANH-01", 6 * SL)):
            s = lenh_phieu(qd, kho_, f"linh_{ma}", L[ma], "Material Transfer for Manufacture", sl, N_TC_1, "08:30:00", sua_kho_nvl)
            buoc("K3", "kho@", s["name"], f"Lĩnh vật tư cho lệnh {ma}: phiếu {s['stock_entry_type']} đã nộp (docstatus 1)", 1, s["docstatus"], "K3 thiết kế (lĩnh theo lệnh)")
            tt.setdefault("so_linh", {})[ma] = {i["item_code"]: round(i["qty"], 3) for i in s["items"]}
        luu()
        for ma in ("THAN-01", "CANH-01"):
            the = the_job_card(adm, L[ma])
            for c in the:
                if c["docstatus"] == 0:
                    ghi_san_luong(tt_u, c["name"])
            the = the_job_card(adm, L[ma])
            tong = {}
            for c in the:
                tong[c["operation"]] = tong.get(c["operation"], 0) + c["for_quantity"]
            buoc("K2", "totruong@", L[ma], f"Job Card {ma}: tất cả đã nộp ({len(the)} thẻ, {len(tong)} công đoạn × SL lệnh)", True,
                 all(c["docstatus"] == 1 for c in the) and all(v == (SL if ma == "THAN-01" else 6 * SL) for v in tong.values()), "K2 thiết kế C3 (Job Card chia lô)")
            buoc("K5", "totruong@", L[ma], f"Job Card {ma}: mọi thẻ có trạm (Workstation) từ K5", True, all(c.get("workstation") for c in the), "K5 trien-khai (Workstation)")
        for ma, sl in (("THAN-01", SL), ("CANH-01", 6 * SL)):
            s = lenh_phieu(qd, kho_, f"nhap_{ma}", L[ma], "Manufacture", sl, N_TC_1, "20:45:00")
            ct = adm.lay("Work Order", L[ma])
            buoc("K3", "kho@", s["name"], f"Nhập bán thành phẩm {ma}: lệnh produced_qty", sl, ct["produced_qty"], "K3 thiết kế (nhập BTP theo lệnh)")
    else:
        tieu_de("K3 + K2 + K5 — lĩnh bán thành phẩm + phụ kiện, Job Card tủ, nhập thành phẩm 100 tủ")
        ma = MA
        s = lenh_phieu(qd, kho_, f"linh_{ma}", L[ma], "Material Transfer for Manufacture", SL, N_TC_2, "08:00:00", sua_kho_nvl)
        buoc("K3", "kho@", s["name"], "Lĩnh thân + cánh + phụ kiện cho lệnh tủ: phiếu đã nộp", 1, s["docstatus"], "K3 thiết kế")
        the = the_job_card(adm, L[ma])
        for c in the:
            if c["docstatus"] == 0:
                ghi_san_luong(tt_u, c["name"])
        the = the_job_card(adm, L[ma])
        buoc("K2", "totruong@", L[ma], f"Job Card tủ: tất cả đã nộp ({len(the)} thẻ)", True, all(c["docstatus"] == 1 for c in the), "K2 thiết kế C3")
        buoc("K5", "totruong@", L[ma], "Job Card tủ: mọi thẻ có trạm", True, all(c.get("workstation") for c in the), "K5 trien-khai")
        s = lenh_phieu(qd, kho_, f"nhap_{ma}", L[ma], "Manufacture", SL, N_TC_2, "20:45:00")
        ct = adm.lay("Work Order", L[ma])
        buoc("K3", "kho@", s["name"], "Nhập kho thành phẩm 100 tủ 6N: produced_qty", SL, ct["produced_qty"], "K3 thiết kế (nhập kho theo lệnh)")
        buoc("K3", "kho@", s["name"], "Lệnh tủ ở trạng thái Completed", "Completed", ct["status"], "ERPNext Work Order")
        gia = next(r for r in s["items"] if r.get("t_warehouse"))["valuation_rate"]
        tt["gia_nhap_tu"] = gia
        luu()
        buoc("K3", "kho@", s["name"], "Giá nhập kho 1 tủ (FIFO + giờ trạm theo BOM) so giá thành BOM 1.487.544,5", GIA_THANH_SX, gia,
             "K2 nghiệm thu KB-2 (giá nhập = giá thành BOM); lệch nếu lớp tồn thép/vật tư có giá khác bảng giá", dung_sai=200)


# ====================================================================== K6: tăng ca
def phieu_tang_ca(ma, ngay, du_an, gio=4):
    return {"doctype": "Shift Assignment", "employee": ma, "shift_type": CA_TC, "start_date": ngay, "end_date": ngay, "company": CTY,
            "status": "Active", "ckklt_gio_tang_ca_du_kien": gio, "ckklt_project": du_an}


def hanh_dong_hr(erp, doc, action):
    return erp._goi("POST", "/api/method/frappe.model.workflow.apply_workflow", {"doc": json.dumps(doc), "action": action})["message"]


def tim_phieu(adm, ma, ngay):
    r = adm.danh_sach("Shift Assignment", loc=[["employee", "=", ma], ["start_date", "=", ngay], ["shift_type", "=", CA_TC], ["docstatus", "<", 2]],
                      truong=["name", "docstatus", "workflow_state", "ckklt_project", "ckklt_gio_tang_ca_du_kien"])
    return r[0] if r else None


def cham_luot(adm, ma, ngay, vao, ra):
    for gio in (vao, ra):
        t = f"{ngay} {gio}"
        if not adm.danh_sach("Employee Checkin", loc=[["employee", "=", ma], ["time", "=", t]], truong=["name"]):
            adm.tao("Employee Checkin", {"doctype": "Employee Checkin", "employee": ma, "time": t, "device_id": "May-VanTay-01"}, khoa="-")


def k6(adm):
    tieu_de("K6 — phiếu tăng ca (Shift Assignment) + Workflow duyệt → chấm công → Timesheet vào chi phí của Project")
    hc, gd, qd = phien("hanhchinh"), phien("giamdoc"), phien("quandoc")
    du_an = tt["project"]
    moi = 0
    for ma, ngay in PHIEU_TC:
        if not tim_phieu(adm, ma, ngay):
            hc.tao("Shift Assignment", phieu_tang_ca(ma, ngay, du_an), khoa="-")
            moi += 1
    for ma, ngay in PHIEU_TC:
        p = tim_phieu(adm, ma, ngay)
        if p["workflow_state"] == "CKKLT Tăng ca nháp":
            hanh_dong_hr(hc, hc.lay("Shift Assignment", p["name"]), GUI_TC)
            p = tim_phieu(adm, ma, ngay)
        if p["workflow_state"] == "CKKLT Tăng ca chờ giám đốc":
            hanh_dong_hr(gd, gd.lay("Shift Assignment", p["name"]), DUYET_TC)
    cac = [tim_phieu(adm, ma, ngay) for ma, ngay in PHIEU_TC]
    S = "KichBan_Thang11.md ⑦ Bước 2 (10 người × 4 giờ), K6 thiết kế C5"
    buoc("K6", "hanhchinh@ + giamdoc@", "10 Shift Assignment", "10 phiếu đã duyệt (docstatus 1), gắn Project của đơn", 10,
         len([p for p in cac if p["docstatus"] == 1 and p["ckklt_project"] == du_an]), S)
    buoc("K6", "quandoc@", "10 Shift Assignment", "K2: quản đốc lọc được phiếu đã duyệt của đơn = 40 giờ-người", TANG_CA_GIO,
         sum(r["ckklt_gio_tang_ca_du_kien"] for r in qd.danh_sach("Shift Assignment", loc=[["shift_type", "=", CA_TC], ["docstatus", "=", 1], ["ckklt_project", "=", du_an]],
                                                                  truong=["ckklt_gio_tang_ca_du_kien"])), S)
    for ma, ngay in PHIEU_TC:
        cham_luot(adm, ma, ngay, "07:30:00", "20:30:00")
    cu = adm.lay("Shift Type", CA_TC)["last_sync_of_checkin"]
    if str(cu).startswith(N_GIAO):
        cu = "2026-11-30 23:59:00"  # giá trị K6 nghiệm thu đặt
    try:
        adm.cap_nhat("Shift Type", CA_TC, {"last_sync_of_checkin": f"{N_GIAO} 09:30:00"})
        doc = adm.lay("Shift Type", CA_TC)
        adm._goi("POST", "/api/method/run_doc_method", {"docs": json.dumps(doc), "method": "process_auto_attendance", "args": json.dumps({"is_manually_triggered": 1})})
    finally:
        adm.cap_nhat("Shift Type", CA_TC, {"last_sync_of_checkin": cu})
    at = {}
    for ma, ngay in PHIEU_TC:
        r = adm.danh_sach("Attendance", loc=[["employee", "=", ma], ["attendance_date", "=", ngay], ["docstatus", "=", 1]],
                          truong=["name", "working_hours", "actual_overtime_duration"])
        at[ma] = r[0] if r else None
    buoc("K6", "hệ thống (máy chấm công)", "Attendance", "10 người có giờ tăng ca thực = 4 (13 giờ làm − 9 giờ chuẩn)", [4.0] * 10,
         [round(at[ma]["actual_overtime_duration"], 1) if at[ma] else None for ma, _ in PHIEU_TC], "K6 nghiệm thu A (H3)")
    ct = adm.goi_ham("frappe.client.get_list", {"doctype": "Timesheet Detail", "parent": "Timesheet", "fields": json.dumps(["parent"]),
                                                "filters": json.dumps([["project", "=", du_an]]), "limit_page_length": 100})["message"]
    cha = sorted({r["parent"] for r in ct})
    tong = sum(adm.lay("Timesheet", t)["total_costing_amount"] for t in cha)
    buoc("K6", "hệ thống (server script K6)", f"{cha[0]} … {cha[-1]}" if cha else "-", "Timesheet vào Project: 10 Timesheet (mỗi người một)", 10, len(cha), "K6 H3")
    buoc("K6", "hệ thống", "Timesheet", "Chi phí tăng ca của Project = 40 giờ × 76.000", TANG_CA_GIO * GIA_GIO_TC, tong, "K8 (76.000 đ/giờ, Giả định)", dung_sai=1)
    buoc("K6", "hệ thống", du_an, "Project.total_costing_amount = tăng ca", TANG_CA_GIO * GIA_GIO_TC, adm.lay("Project", du_an)["total_costing_amount"],
         "K6 H3 (kiểm Project)", dung_sai=1)


# ====================================================================== K3: giao hàng (2 đợt) → K1: hóa đơn bán, thu tiền
def phieu_giao(kd, kt, kho_, khoa, don, so_luong, gio):
    if khoa not in tt:
        doc = goi_ve(kd, "erpnext.selling.doctype.sales_order.sales_order.make_delivery_note", don)
        doc.update({"posting_date": N_GIAO, "set_posting_time": 1, "posting_time": gio})
        # dòng phụ phí (dịch vụ) nằm lại ở đợt 1 như đơn MVP: bỏ dòng này thì đơn bán kẹt "To Deliver" 99% mãi (đợt 2 máy tự bỏ dòng đã giao đủ)
        for d in doc["items"]:
            if d["item_code"] == MA:
                d["qty"] = so_luong
                d["warehouse"] = KHO_TP
        tt[khoa] = kd.tao("Delivery Note", doc, khoa="-")
        luu()
    ten = tt[khoa]
    dn = kd.lay("Delivery Note", ten)
    if dn["workflow_state"] == "CKKLT Phiếu nháp":
        workflow(kd, "Delivery Note", ten, "CKKLT Gửi yêu cầu xuất")
        dn = kt.lay("Delivery Note", ten)
    if dn["workflow_state"] == "CKKLT Chờ kế toán xác nhận":
        workflow(kt, "Delivery Note", ten, "CKKLT Xác nhận đủ điều kiện xuất")
        dn = kho_.lay("Delivery Note", ten)
    if dn["workflow_state"] == "CKKLT Đã xác nhận xuất":
        workflow(kho_, "Delivery Note", ten, "CKKLT Ghi xuất kho")
    return kho_.lay("Delivery Note", ten)


def giao_hang(adm):
    tieu_de("K3 — giao hàng 2 đợt theo Workflow xuất hàng (KD gửi → kế toán xác nhận → thủ kho ghi xuất)")
    kd, kt, kho_ = phien("kinhdoanh"), phien("ketoan"), phien("kho")
    don = tt["don"]
    d1 = phieu_giao(kd, kt, kho_, "dn1", don, 60, "08:00:00")
    d2 = phieu_giao(kd, kt, kho_, "dn2", don, 40, "08:30:00")
    S = "K3 thiết kế C9 (thủ kho ghi xuất); KichBan ⑦: 3 chuyến xe công ty + 2 chuyến xe thuê"
    buoc("K3", "kinhdoanh@ → ketoan@ → kho@", d1["name"], "Đợt 1 (60 tủ, xe công ty): trạng thái sau 'Ghi xuất kho'", "CKKLT Đã ghi xuất", d1["workflow_state"], S)
    buoc("K3", "kinhdoanh@ → ketoan@ → kho@", d2["name"], "Đợt 2 (40 tủ, xe thuê): trạng thái sau 'Ghi xuất kho'", "CKKLT Đã ghi xuất", d2["workflow_state"], S)
    buoc("K3", "kho@", f"{d1['name']}, {d2['name']}", "Tổng tủ giao = 100 (dòng phụ phí là dịch vụ, không ra kho)", SL,
         sum(r["qty"] for x in (d1, d2) for r in x["items"] if r["item_code"] == MA), S)
    so_don = adm.lay("Sales Order", don)
    buoc("K3", "hệ thống", don, "Đơn bán sau giao đủ 2 đợt: trạng thái Completed (phụ phí nằm ở phiếu đợt 1)", "Completed", so_don["status"], "ERPNext Sales Order; sửa 10/12 (K7 L7)")
    gv = 0.0
    for x in (d1, d2):
        for r in adm.danh_sach("Stock Ledger Entry", loc=[["voucher_no", "=", x["name"]], ["is_cancelled", "=", 0]], truong=["stock_value_difference"]):
            gv += -r["stock_value_difference"]
    tt["gia_von_phieu_giao"] = gv
    luu()
    buoc("K3", "hệ thống", f"{d1['name']}, {d2['name']}", "Giá vốn xuất kho 100 tủ (sổ kho) so BOM 100 × 1.487.544,5", round(SL * GIA_THANH_SX, 2), round(gv, 2),
         "K2 giá thành BOM; lệch = giá FIFO thực của lớp tồn 6N", dung_sai=20000)


def ban_hang(adm):
    tieu_de("K1 — hóa đơn bán, thu tiền 70% còn lại")
    kt = phien("ketoan")
    don = tt["don"]
    if "hd_ban" not in tt:
        co = tim(adm, "Sales Invoice", [["po_no", "=", PO_NO], ["docstatus", "<", 2]])
        if co:
            tt["hd_ban"] = co[0]["name"]
        else:
            doc = goi_ve(kt, "erpnext.selling.doctype.sales_order.sales_order.make_sales_invoice", don)
            doc.update({"posting_date": N_GIAO, "set_posting_time": 1, "payment_schedule": []})
            doc.pop("due_date", None)
            tt["hd_ban"] = kt.tao("Sales Invoice", doc, khoa="-")
        luu()
    if kt.lay("Sales Invoice", tt["hd_ban"])["docstatus"] == 0:
        kt.xac_nhan("Sales Invoice", tt["hd_ban"])
    si = kt.lay("Sales Invoice", tt["hd_ban"])
    S = "K1 nghiệm thu A/C"
    buoc("K1", "ketoan@", si["name"], "Hóa đơn bán: tổng có VAT", 247_262_400, si["grand_total"], S)
    buoc("K1", "ketoan@", si["name"], "Cọc 30% tự trừ (total_advance)", 74_178_720, si["total_advance"], S)
    con_lai = si["grand_total"] - si["total_advance"]
    if "thu_70" not in tt:
        co = tim(adm, "Payment Entry", [["reference_no", "=", f"BVD thanh toán 70% {PO_NO}"], ["docstatus", "=", 1]])
        tt["thu_70"] = co[0]["name"] if co else phieu_thu(kt, "Sales Invoice", si["name"], con_lai, N_GIAO, f"BVD thanh toán 70% {PO_NO}")
        luu()
    si = kt.lay("Sales Invoice", tt["hd_ban"])
    buoc("K1", "ketoan@", tt["thu_70"], "Thu 70% (sau nghiệm thu): còn nợ của hóa đơn", 0, si["outstanding_amount"], S)
    buoc("K1", "ketoan@", tt["thu_70"], "Trạng thái hóa đơn bán", "Paid", si["status"], S)
    buoc("K1", "ketoan@", tt["thu_70"], "Số 70% thu = tổng − cọc", 173_083_680, con_lai, S, dung_sai=1)


# ====================================================================== K7: lãi thực
def lai_don(erp):
    loc = {"company": CTY, "from_date": "2026-01-01", "to_date": "2026-12-31", "project": tt["project"]}
    k = erp.goi_ham("frappe.desk.query_report.run", {"report_name": "Lãi đơn", "filters": json.dumps(loc), "are_default_filters": 0})["message"]
    return [r for r in k["result"] if isinstance(r, dict)][0]


def k7(adm):
    tieu_de("K7 — báo cáo 'Lãi đơn' của Project: lãi thực so lãi dự kiến")
    kt, gd, kd = phien("ketoan"), phien("giamdoc"), phien("kinhdoanh")
    r = lai_don(gd)
    pj = tt["project"]
    S = "K7 thiết kế C5 #7 + trien-khai mục 3 B"
    gv_thuc = tt.get("gia_von_phieu_giao")
    xe = adm.lay("Purchase Invoice", tt["pi_xe"])["total"]
    tc = TANG_CA_GIO * GIA_GIO_TC
    ngoai = SL * PHU_PHI_NGOAI_SX
    cs = SL * PHU_PHI_CONG_SUAT
    buoc("K7", "giamdoc@", pj, "Doanh thu = 200.700.000 + phụ phí 24.084.000", 224_784_000, r["doanh_thu"], S, dung_sai=1)
    buoc("K7", "giamdoc@", pj, "Giá vốn xuất kho = giá vốn trong sổ kho của 2 phiếu giao (đối chiếu độc lập; Gross Profit làm tròn từng dòng)", round(gv_thuc, 2), r["gia_von"], S, dung_sai=10)
    buoc("K7", "giamdoc@", pj, "Xe thuê = hóa đơn mua có project", xe, r["xe_thue"], S, dung_sai=1)
    buoc("K7", "giamdoc@", pj, "Tăng ca = 40 giờ × 76.000 (Timesheet từ K6)", tc, r["tang_ca"], S, dung_sai=1)
    buoc("K7", "giamdoc@", pj, "Làm lại, bảo hành = 0", 0, r["lam_lai"], S)
    buoc("K7", "giamdoc@", pj, "Phụ phí ngoài SX = 100 × 248.357", ngoai, r["ngoai_sx"], S, dung_sai=1)
    buoc("K7", "giamdoc@", pj, "Phụ phí công suất = 100 × 203.629", cs, r["cong_suat"], S, dung_sai=1)
    lai_tay = 224_784_000 - gv_thuc - xe - tc - ngoai - cs
    buoc("K7", "giamdoc@", pj, "Lãi thực = doanh thu − giá vốn − xe − tăng ca − 2 phụ phí (tính tay từ các chứng từ)", round(lai_tay, 2), r["lai_thuc"], S, dung_sai=10)
    buoc("K7", "giamdoc@", pj, "Lãi dự kiến của báo giá (K1) hiển thị trong báo cáo", round(tt["lai_du_kien"], 2), r["lai_du_kien"], S, dung_sai=1)
    # lãi thực theo thiết kế (giá vốn BOM) = lãi dự kiến
    ky_vong = tt["lai_du_kien"]
    chenh = r["lai_thuc"] - r["lai_du_kien"]
    ghi = "chênh = (giá vốn BOM − giá vốn FIFO thực) × SL" if abs(chenh) > 100 else "lệch làm tròn"
    buoc("K7", "giamdoc@", pj, f"Chênh lãi thực − lãi dự kiến ≈ 0 khi giá vốn thực = giá thành BOM ({ghi})", 0, round(chenh, 2),
         "K7 trien-khai mục 3 B (+39,97 do làm tròn)", dung_sai=max(100, abs(SL * GIA_THANH_SX - gv_thuc) + 100))
    tt["lai_thuc"] = r["lai_thuc"]
    tt["chenh"] = chenh
    luu()
    buoc("K7", "kinhdoanh@", pj, "kinhdoanh@ mở 'Lãi đơn' bị chặn (chỉ giám đốc, kế toán)", True,
         _bi_chan(lambda: lai_don(kd)), "K7 thiết kế (quyền)")


def _bi_chan(ham):
    try:
        ham()
        return False
    except LoiERP:
        return True


# ====================================================================== K8: thẻ số, báo cáo họp tuần
def the_so(erp, adm, ten):
    nc = adm.lay("Number Card", ten)
    return erp.goi_ham("frappe.desk.doctype.number_card.number_card.get_result", {"doc": json.dumps(nc), "filters": nc["filters_json"]})["message"]


def k8(adm):
    tieu_de("K8 — thẻ số và báo cáo họp tuần thấy đơn này")
    gd, kt = phien("giamdoc"), phien("ketoan")
    don = tt["don"]
    dau_quy = "2026-10-01"
    dau_thang = "2026-12-01"
    S = "K8 trien-khai C2/C3 (thẻ số = tổng độc lập từ chứng từ)"
    sos = adm.danh_sach("Sales Order", loc=[["docstatus", "=", 1], ["transaction_date", ">=", dau_quy]], truong=["name", "base_net_total"], gioi_han=5000)
    buoc("K8", "giamdoc@", "CKKLT Số đơn bán trong quý", "Thẻ 'Số đơn bán trong quý' = số đơn đã Submit từ 01/10", len(sos), int(the_so(gd, adm, "CKKLT Số đơn bán trong quý")), S)
    hds = adm.danh_sach("Sales Invoice", loc=[["docstatus", "=", 1], ["posting_date", ">=", dau_quy]], truong=["name", "base_net_total"], gioi_han=5000)
    buoc("K8", "giamdoc@", "CKKLT Doanh thu bán trong quý", "Thẻ doanh thu quý = Σ base_net_total hóa đơn bán từ 01/10 (có hóa đơn 224.784.000 của đơn)", round(sum(x["base_net_total"] for x in hds), 2),
         round(the_so(gd, adm, "CKKLT Doanh thu bán trong quý"), 2), S, dung_sai=1)
    buoc("K8", "giamdoc@", tt["hd_ban"], "Hóa đơn của đơn nằm trong tổng của thẻ doanh thu quý", True, any(x["name"] == tt["hd_ban"] and abs(x["base_net_total"] - 224_784_000) < 1 for x in hds), S)
    ds_thu = adm.danh_sach("Payment Entry", loc=[["docstatus", "=", 1], ["payment_type", "=", "Receive"], ["posting_date", ">=", dau_thang]],
                           truong=["base_received_amount"], gioi_han=5000)
    buoc("K8", "giamdoc@", "CKKLT Tiền thu trong tháng", "Thẻ tiền thu tháng 12 = Σ phiếu thu (gồm cọc và 70% của đơn)", round(sum(x["base_received_amount"] for x in ds_thu), 2),
         round(the_so(gd, adm, "CKKLT Tiền thu trong tháng"), 2), S, dung_sai=1)
    thu_don = sum(x["paid_amount"] for x in adm.danh_sach("Payment Entry", loc=[["name", "in", [tt["coc"], tt["thu_70"]]]], truong=["paid_amount"]))
    buoc("K8", "giamdoc@", f"{tt['coc']}, {tt['thu_70']}", "Hai phiếu thu của đơn đã nằm trong thẻ tiền thu tháng (cọc + 70%)", 247_262_400, thu_don, S, dung_sai=1)
    lenh = adm.danh_sach("Work Order", loc=[["docstatus", "=", 1], ["status", "in", ["Not Started", "In Process"]]], truong=["name"], gioi_han=5000)
    buoc("K8", "giamdoc@", "CKKLT Lệnh sản xuất đang chạy", "Thẻ lệnh đang chạy = số lệnh chưa xong (3 lệnh của đơn đã Completed nên không tính)", len(lenh),
         int(the_so(gd, adm, "CKKLT Lệnh sản xuất đang chạy")), S)
    tt_lenh = [adm.lay("Work Order", w)["status"] for w in tt["lenh"].values()]
    buoc("K8", "giamdoc@", ", ".join(tt["lenh"].values()), "3 lệnh của đơn đều Completed (không còn trong thẻ 'đang chạy')", ["Completed"] * 3, tt_lenh, S)
    # công nợ khách tóm tắt (họp tuần)
    k = gd.goi_ham("frappe.desk.query_report.run", {"report_name": "CKKLT Công nợ khách tóm tắt", "filters": json.dumps(
        {"company": CTY, "report_date": N_GIAO, "ageing_based_on": "Due Date", "range": "30, 60, 90, 120"}), "are_default_filters": 0})["message"]
    cot = {c["label"]: c["fieldname"] for c in k["columns"]}
    dong = [r for r in k["result"] if isinstance(r, dict)]
    bv = next((x for x in dong if x.get("party") == KHACH), None)
    hd_khach = adm.danh_sach("Sales Invoice", loc=[["docstatus", "=", 1], ["customer", "=", KHACH]], truong=["name", "outstanding_amount"], gioi_han=500)
    no_khac = round(sum(x["outstanding_amount"] for x in hd_khach if x["name"] != tt["hd_ban"]), 2)
    buoc("K8", "giamdoc@", "CKKLT Công nợ khách tóm tắt", f"Công nợ {KHACH} ngày {N_GIAO} = Σ còn nợ các hóa đơn của khách; hóa đơn của đơn mới đã thu đủ nên không góp nợ (nợ còn là 70% Đơn 3 cũ)",
         no_khac, round(bv.get("outstanding", 0), 2) if bv else 0, S, dung_sai=1)
    # Số đơn của khách trong sổ thanh toán
    hd = adm.lay("Sales Invoice", tt["hd_ban"])
    buoc("K8", "ketoan@", tt["hd_ban"], "Hóa đơn bán của đơn: tuổi nợ — đã thanh toán đủ, không còn trong công nợ", 0, hd["outstanding_amount"], S)
    # báo cáo họp tuần: Lãi đơn thấy đơn
    r = lai_don(gd)
    buoc("K8", "giamdoc@", "Workspace 'CKKLT Tổng kết quý' → Lãi đơn", "Báo cáo Lãi đơn (liên kết trong workspace quý) liệt kê Project của đơn", tt["project"], r["du_an"], S)
    ws = gd.goi_ham("frappe.desk.desktop.get_desktop_page", {"page": json.dumps({"name": "CKKLT Tổng kết quý", "title": "CKKLT Tổng kết quý"})})["message"]
    nhan = [x["label"] for x in ws["shortcuts"]["items"]]
    buoc("K8", "giamdoc@", "Workspace 'CKKLT Tổng kết quý'", "Có liên kết 'Lãi đơn' (giám đốc mở thấy)", True, any("Lãi đơn" in x for x in nhan), S)


# ====================================================================== K9: xuất Excel cho MISA, chống xuất trùng
BC_VT = "CKKLT Xuất vật tư tháng cho MISA"
BC_BAN = "CKKLT Xuất Excel cho MISA - Hóa đơn bán"
BC_MUA = "CKKLT Xuất Excel cho MISA - Hóa đơn mua"


def so_hoc(v):
    if isinstance(v, (int, float)):
        return float(v)
    try:
        return float(str(v or "0").replace(",", ""))
    except ValueError:
        return 0.0


def bc_dong(erp, ten, loc):
    k = erp.goi_ham("frappe.desk.query_report.run", {"report_name": ten, "filters": json.dumps(loc), "are_default_filters": 0})["message"]
    nhan = [c["label"] for c in k["columns"]]
    cot = [c["fieldname"] for c in k["columns"]]
    return nhan, [{n: r[c] for n, c in zip(nhan, cot)} for r in k["result"] if isinstance(r, dict)]


def bc_mua(erp, loc):
    """Báo cáo hóa đơn mua có bộ lọc 'Hình thức mua' (mỗi file một loại): gộp cả hai để đối chiếu tổng."""
    r = []
    for ht in ("Qua kho", "Không qua kho"):
        nhan, rows = bc_dong(erp, BC_MUA, {**loc, "hinh_thuc": ht})
        r += rows
    return nhan, r


def luu_mau(ten, b):
    MAU.mkdir(parents=True, exist_ok=True)
    (MAU / ten).write_bytes(b)


def k9(adm):
    tieu_de("K9 — xuất Excel cho MISA đúng đơn này (hóa đơn bán, vật tư, hóa đơn mua), chống xuất trùng")
    kt = phien("ketoan")
    ky = {"tu_ngay": N_BAO_GIA, "den_ngay": N_GIAO}
    S = "K9 thiết kế (báo cáo xuất Excel, ô 'đã xuất')"
    # --- hóa đơn bán
    hd = adm.lay("Sales Invoice", tt["hd_ban"])
    loc = {**ky, "da_ph": "Chỉ hóa đơn chưa có số MISA"}
    nhan, rows = bc_dong(kt, BC_BAN, loc)
    cua = [r for r in rows if r["Hóa đơn bán (nội bộ)"] == hd["name"]]
    buoc("K9", "ketoan@", hd["name"], "Hóa đơn bán: số dòng = số dòng hàng (tủ + phụ phí)", len(hd["items"]), len(cua), S)
    buoc("K9", "ketoan@", hd["name"], "Hóa đơn bán: Σ Thành tiền = net_total 224.784.000", round(hd["net_total"], 2), round(sum(so_hoc(r["Thành tiền"]) for r in cua), 2), S, dung_sai=1)
    buoc("K9", "ketoan@", hd["name"], "Hóa đơn bán: Σ Thuế GTGT = 22.478.400", round(hd["total_taxes_and_charges"], 2), round(sum(so_hoc(r["Tiền thuế GTGT"]) for r in cua), 2), S, dung_sai=len(cua))
    dau, dong_xl, b = tai_excel(kt, BC_BAN, loc)
    buoc("K9", "ketoan@", hd["name"], "Excel hóa đơn bán tải về: số dòng khớp báo cáo", len(rows), len(dong_xl), S)
    luu_mau("luong-tron-hoa-don-ban.xlsx", b)
    try:
        kt._goi("PUT", f"/api/resource/Sales%20Invoice/{hd['name']}", {"ckklt_so_hoa_don_misa": "LT-THU-0001", "ckklt_ngay_hoa_don_misa": N_GIAO})
        _, r2 = bc_dong(kt, BC_BAN, loc)
        buoc("K9", "ketoan@", hd["name"], "Chống xuất trùng: sau khi chép số hóa đơn MISA, báo cáo không còn hóa đơn này", 0,
             sum(1 for r in r2 if r["Hóa đơn bán (nội bộ)"] == hd["name"]), S)
    finally:
        adm._goi("PUT", f"/api/resource/Sales%20Invoice/{hd['name']}", {"ckklt_so_hoa_don_misa": None, "ckklt_ngay_hoa_don_misa": None})
    _, r3 = bc_dong(kt, BC_BAN, loc)
    buoc("K9", "ketoan@", hd["name"], "Sau dọn số thử: hóa đơn trở lại báo cáo (để Lập tự bấm khi demo)", len(cua), sum(1 for r in r3 if r["Hóa đơn bán (nội bộ)"] == hd["name"]), S)

    # --- xuất vật tư
    loc = {**ky, "tong_hop": "Chi tiết theo phiếu", "da_xuat": "Chỉ phiếu chưa xuất"}
    nhan, rows = bc_dong(kt, BC_VT, loc)
    ten_phieu = [tt[k] for k in ("linh_THAN-01", "linh_CANH-01", f"linh_{MA}")]
    cua = [r for r in rows if r["Số phiếu kho"] in ten_phieu]
    btp = {r["name"] for r in adm.danh_sach("Item", loc=[["item_group", "=", "Bán thành phẩm"]], truong=["name"], gioi_han=500)}
    tien_tay = 0.0
    n_dong = 0
    for p in ten_phieu:
        for d in adm.lay("Stock Entry", p)["items"]:
            if d["item_code"] in btp:  # thân, cánh chuyển kho là nội bộ, giá trị đã nằm trong phiếu lĩnh thép (sửa 10/12)
                continue
            tien_tay += d["amount"]
            n_dong += 1
    buoc("K9", "ketoan@", ", ".join(ten_phieu), "Xuất vật tư: số dòng = số dòng nguyên vật liệu của 3 phiếu lĩnh theo lệnh (bỏ thân, cánh)", n_dong, len(cua), S)
    buoc("K9", "ketoan@", ", ".join(ten_phieu), "Xuất vật tư: Σ Thành tiền = Σ amount các phiếu (đọc từ chứng từ)", round(tien_tay, 2),
         round(sum(so_hoc(r["Thành tiền"]) for r in cua), 2), S, dung_sai=2)
    buoc("K9", "ketoan@", ", ".join(ten_phieu), "Xuất vật tư: Σ nguyên vật liệu = 100 tủ × vật tư 1.055.554 (K7 A1, tài liệu DinhMuc_CongDoan_7Mau mục 5.1), không đếm thân, cánh hai lần",
         100 * 1_055_554, round(sum(so_hoc(r["Thành tiền"]) for r in cua), 2), "K7 trien-khai A1", dung_sai=1500)
    buoc("K9", "ketoan@", ", ".join(ten_phieu), "Xuất vật tư: không dòng nào thiếu mã vật tư MISA", 0, sum(1 for r in cua if not r["Mã vật tư MISA"]), S)
    dau, dong_xl, b = tai_excel(kt, BC_VT, loc)
    buoc("K9", "ketoan@", "Excel xuất vật tư", "Excel xuất vật tư tải về: số dòng khớp báo cáo", len(rows), len(dong_xl), S)
    luu_mau("luong-tron-xuat-vat-tu.xlsx", b)
    try:
        for p in ten_phieu:
            adm._goi("PUT", f"/api/resource/Stock%20Entry/{urllib.parse.quote(p)}", {"ckklt_da_xuat_misa": N_GIAO})
        _, r2 = bc_dong(kt, BC_VT, loc)
        buoc("K9", "ketoan@", ", ".join(ten_phieu), "Chống xuất trùng: sau điền ô 'đã xuất', báo cáo không còn 3 phiếu này", 0, sum(1 for r in r2 if r["Số phiếu kho"] in ten_phieu), S)
    finally:
        for p in ten_phieu:
            adm._goi("PUT", f"/api/resource/Stock%20Entry/{urllib.parse.quote(p)}", {"ckklt_da_xuat_misa": None})

    # --- hóa đơn mua (vật tư + xe thuê)
    loc = {**ky, "da_xuat": "Chỉ hóa đơn chưa xuất"}
    nhan, rows = bc_mua(kt, loc)
    hd_mua = [tt["pi"], tt["pi_xe"]]
    cua = [r for r in rows if r["Chứng từ nội bộ"] in hd_mua]
    pis = [adm.lay("Purchase Invoice", p) for p in hd_mua]
    buoc("K9", "ketoan@", ", ".join(hd_mua), "Hóa đơn mua: số dòng = Σ dòng hàng của 2 hóa đơn (vật tư, xe thuê)", sum(len(p["items"]) for p in pis), len(cua), S)
    buoc("K9", "ketoan@", ", ".join(hd_mua), "Hóa đơn mua: Σ Thành tiền = Σ net_total", round(sum(p["net_total"] for p in pis), 2),
         round(sum(so_hoc(r["Thành tiền"]) for r in cua), 2), S, dung_sai=1)
    buoc("K9", "ketoan@", tt["pi_xe"], "Cước xe thuê xếp 'Không qua kho' (mẫu MISA mua hàng không qua kho)", True,
         any(r["Hình thức MISA"] == "Không qua kho" for r in cua if r["Chứng từ nội bộ"] == tt["pi_xe"]), S)
    dau, dong_xl, b = tai_excel(kt, BC_MUA, {**loc, "hinh_thuc": "Qua kho"})
    luu_mau("luong-tron-hoa-don-mua.xlsx", b)
    try:
        for p in hd_mua:
            adm._goi("PUT", f"/api/resource/Purchase%20Invoice/{urllib.parse.quote(p)}", {"ckklt_da_xuat_misa": N_GIAO})
        _, r2 = bc_mua(kt, loc)
        buoc("K9", "ketoan@", ", ".join(hd_mua), "Chống xuất trùng: sau điền ô 'đã xuất', báo cáo không còn hóa đơn mua của đơn", 0,
             sum(1 for r in r2 if r["Chứng từ nội bộ"] in hd_mua), S)
    finally:
        for p in hd_mua:
            adm._goi("PUT", f"/api/resource/Purchase%20Invoice/{urllib.parse.quote(p)}", {"ckklt_da_xuat_misa": None})
    ghi = "Bảng lương: tăng ca của đơn vào lương tháng 12 (kỳ lương 12 chưa chạy, K9.C3 chạy theo tháng); không có dòng nào để xuất lúc này"
    chu_y.append(ghi)


CAC_BUOC = [("k1", k1), ("k2", k2), ("k4", k4), ("k3", lambda a: k3_san_xuat(a, "btp")), ("k6", k6),
            ("k3b", lambda a: k3_san_xuat(a, "tu")), ("giao", giao_hang), ("ban", ban_hang), ("k7", k7), ("k8", k8), ("k9", k9)]


def main():
    chon = sys.argv[1:]
    adm = ERPNext()
    for ten, ham in CAC_BUOC:
        if chon and ten not in chon:
            continue
        ham(adm)
    khop = sum(1 for r in ket_qua if r["khop"])
    print(f"\n=== TỔNG: {khop}/{len(ket_qua)} bước khớp ===")
    for r in ket_qua:
        if not r["khop"]:
            print("  LỆCH:", r["khoi"], r["muc"], "|", r["ky_vong"], "|", r["thuc_te"])
    KQ_FILE.write_text(json.dumps({"ngay": date.today().isoformat(), "tong": len(ket_qua), "khop": khop, "ket_qua": ket_qua, "chu_y": chu_y,
                                   "trang_thai": tt}, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
