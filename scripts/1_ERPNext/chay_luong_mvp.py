"""Chạy trọn luồng MVP "đơn gấp 100 tủ LOCKER-6N" trên ERPNext qua REST API (xem docs/4-trien-khai/KICH-BAN-DEMO.md).

Báo giá đơn gấp (kinh doanh) -> giám đốc duyệt (Workflow) -> Sales Order + Project -> Production Plan ->
Material Request -> Purchase Order -> Purchase Receipt -> Work Order (cụm thân, cánh, tủ) -> Job Card ->
Stock Entry lĩnh vật tư + nhập thành phẩm -> Delivery Note -> Sales Invoice -> Payment Entry -> lãi thực (Project).

Trước đó chạy: nap_du_lieu.py, cau_hinh_ckklt.py, cap_nhat_gia_thanh.py.
Chạy lại được: trạng thái lưu ở _trang_thai_mvp.json (không commit); bước đã xong thì bỏ qua, bước dở thì làm tiếp.
Muốn chạy một đơn hoàn toàn mới: thêm --moi (đổi tên mã đơn, vật tư mua thêm theo nhu cầu của đơn mới).

    $env:ERP_PASSWORD = "<ADMIN_PASSWORD>"; $env:CKKLT_USER_PASSWORD = "<USER_MAU_PASSWORD>"
    python -X utf8 scripts/1_ERPNext/chay_luong_mvp.py
"""

import json
import os
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

from du_lieu_xuong import CONG_TY, NHA_CUNG_CAP, VAT_TU
from erp_client import ERPNext, LoiERP

TEN_CTY = CONG_TY["ten"]
KHACH = "Trường học - dự án (mẫu)"  # nhóm khách "Dự án"
MA_TU = "LOCKER-6N"
SO_LUONG = 100
HOM_NAY = date.today()
HAN_GIAO = HOM_NAY + timedelta(days=15)
TIEU_DE = "Đơn gấp 100 tủ LOCKER-6N (MVP)"
TEN_DU_AN = "MVP đơn gấp 100 tủ 6N"
# Chi phí dự kiến trên báo giá (Giả định, cùng tỷ lệ Đơn 3 ở K7 mục 2 C4: tăng ca 38.000 đ/tủ, xe thuê 6 triệu)
CP_DU_KIEN = {"ckklt_cp_tang_ca": 3_800_000, "ckklt_cp_xe_thue": 6_000_000, "ckklt_cp_cuoc_thep": 0}
PHU_PHI_CHON = 12  # % giám đốc chọn (như Đơn 3 K7 C4 bước 5) — Giả định
# Chi phí thực (Giả định, lệch có chủ đích so với dự kiến để báo cáo "chênh" có số): xe thuê thực 6,5 triệu, tăng ca thực 41 giờ x 100.000
XE_THUE_THUC = 6_500_000
TANG_CA_GIO_THUC = 41
TRANG_THAI = Path(__file__).with_name("_trang_thai_mvp.json")
GIA_MUA = {ma: gia for ma, _, _, _, gia, *_ in VAT_TU}
NCC_THEO_NHOM = {nhom: ncc for ncc, nhom in NHA_CUNG_CAP}  # nhà cung cấp phụ trách từng nhóm vật tư


def tieu_de(buoc):
    print(f"\n=== {buoc} ===")


def doc_trang_thai(moi):
    if moi or not TRANG_THAI.exists():
        return {}
    return json.loads(TRANG_THAI.read_text(encoding="utf-8"))


def luu(tt):
    TRANG_THAI.write_text(json.dumps(tt, ensure_ascii=False, indent=1), encoding="utf-8")


def phien(user):
    return ERPNext(user=f"{user}@ckklt.local", password=os.environ["CKKLT_USER_PASSWORD"])


def chay_ham(erp, doctype, ten, ham, tham_so=None):
    return erp.goi_ham("run_doc_method",
                       {"dt": doctype, "dn": ten, "method": ham, "args": json.dumps(tham_so or {})})


def ap_dung_workflow(erp, doctype, ten, hanh_dong):
    doc = erp.lay(doctype, ten)
    print(f"[API] Workflow {doctype} {ten}: '{hanh_dong}' (từ trạng thái '{doc.get('workflow_state')}')")
    return erp.goi_ham("frappe.model.workflow.apply_workflow", {"doc": doc, "action": hanh_dong})["message"]


# ---------------------------------------------------------------- 1. Báo giá đơn gấp
def dien_gia_bao_gia(erp, doc):
    """REST không chạy phần điền giá của form: gọi đúng hàm mà trình duyệt gọi (get_item_details) rồi điền vào dòng hàng."""
    doc["selling_price_list"] = "Niêm yết"
    doc["taxes_and_charges"] = f"CKKLT VAT 10% - {CONG_TY['viet_tat']}"
    for d in doc["items"]:
        kq = erp.goi_ham("erpnext.stock.get_item_details.get_item_details", {"ctx": json.dumps({
            "item_code": d["item_code"], "company": TEN_CTY, "doctype": "Quotation", "currency": "VND",
            "conversion_rate": 1, "selling_price_list": "Niêm yết", "price_list_currency": "VND",
            "plc_conversion_rate": 1, "customer": doc["party_name"], "qty": d["qty"],
            "transaction_date": doc["transaction_date"], "ignore_pricing_rule": 0,
        })})["message"]
        for k in ("item_name", "description", "uom", "conversion_factor", "price_list_rate", "discount_percentage",
                  "discount_amount", "rate", "pricing_rules", "item_group"):
            if k in kq:
                d[k] = kq[k]
        print(f"    {d['item_code']}: giá niêm yết {kq['price_list_rate']:,.0f}, giảm {kq.get('discount_percentage', 0)}% theo nhóm khách")
    doc["taxes"] = erp.goi_ham("erpnext.controllers.accounts_controller.get_taxes_and_charges", {
        "master_doctype": "Sales Taxes and Charges Template", "master_name": doc["taxes_and_charges"]})["message"]


def bao_gia(tt, kd):
    tieu_de("1. Báo giá đơn gấp (kinh doanh lập)")
    if "bao_gia" not in tt:
        doc = {
            "doctype": "Quotation", "title": TIEU_DE, "quotation_to": "Customer", "party_name": KHACH, "company": TEN_CTY,
            "order_type": "Sales", "transaction_date": HOM_NAY.isoformat(),
            "valid_till": (HOM_NAY + timedelta(days=7)).isoformat(),
            "ckklt_don_gap": 1, "ckklt_ngay_giao_hua": HAN_GIAO.isoformat(), **CP_DU_KIEN,
            "items": [{"item_code": MA_TU, "qty": SO_LUONG}],
        }
        dien_gia_bao_gia(kd, doc)
        tt["bao_gia"] = kd._goi("POST", "/api/resource/Quotation", doc)["data"]["name"]
        luu(tt)
    q = kd.lay("Quotation", tt["bao_gia"])
    in_bao_gia(q)
    return q


def in_bao_gia(q):
    print(f"    {q['name']} · trạng thái '{q.get('workflow_state')}' · docstatus {q['docstatus']}")
    print(f"    giá thành đầy đủ x SL {q['ckklt_gia_von_day_du']:,.0f} | lãi theo bảng {q['ckklt_lai_theo_bang']:,.0f}"
          f" | lãi không phụ phí {q['ckklt_lai_khong_phu_phi']:,.0f} | hòa vốn {q['ckklt_hoa_von_pct']}%"
          f" | phụ phí chọn {q['ckklt_phu_phi_pct'] or 0}% | LÃI DỰ KIẾN {q['ckklt_lai_du_kien']:,.0f}")
    print(f"    tổng trước thuế {q['net_total']:,.0f} | thuế {q['total_taxes_and_charges']:,.0f} | cộng {q['grand_total']:,.0f}")


def duyet_bao_gia(tt, kd, gd):
    tieu_de("2. Giám đốc duyệt báo giá (Workflow)")
    q = gd.lay("Quotation", tt["bao_gia"])
    if q["workflow_state"] == "CKKLT Nháp":
        ap_dung_workflow(kd, "Quotation", q["name"], "CKKLT Gửi giám đốc duyệt")
        q = gd.lay("Quotation", q["name"])
    if q["workflow_state"] == "CKKLT Chờ GĐ duyệt":
        # Kiểm quy tắc K7: phụ phí thấp hơn hòa vốn mà không ghi lý do thì không duyệt được
        gd.cap_nhat("Quotation", q["name"], {"ckklt_phu_phi_pct": 0.5})
        try:
            ap_dung_workflow(gd, "Quotation", q["name"], "CKKLT Giám đốc duyệt")
            print("    !! KHÔNG ĐẠT: duyệt được dù phụ phí 0,5% < hòa vốn")
        except LoiERP as e:
            ly_do = "hòa vốn" if "hòa vốn" in str(e) else str(e)[:120]
            print(f"    ĐẠT: phụ phí 0,5% bị chặn khi duyệt ({ly_do})")
        gd.cap_nhat("Quotation", q["name"], {"ckklt_phu_phi_pct": PHU_PHI_CHON})
        ap_dung_workflow(gd, "Quotation", q["name"], "CKKLT Giám đốc duyệt")
        q = gd.lay("Quotation", q["name"])
    in_bao_gia(q)
    return q


def bao_gia_don_thuong(tt, kd):
    """Đối chứng: đơn thường (không tick đơn gấp) KHÔNG phải qua giám đốc — Workflow `condition` chặn / cho đi thẳng."""
    tieu_de("2b. Đối chứng: báo giá đơn thường (3 tủ, khách lẻ) không bắt giám đốc duyệt")
    if "bao_gia_thuong" not in tt:
        doc = {"doctype": "Quotation", "title": "Báo giá thường 3 tủ LOCKER-6N (đối chứng)", "quotation_to": "Customer",
               "party_name": "Khách lẻ (mẫu)", "company": TEN_CTY, "order_type": "Sales",
               "transaction_date": HOM_NAY.isoformat(), "valid_till": (HOM_NAY + timedelta(days=14)).isoformat(),
               "items": [{"item_code": MA_TU, "qty": 3}]}
        dien_gia_bao_gia(kd, doc)
        tt["bao_gia_thuong"] = kd._goi("POST", "/api/resource/Quotation", doc)["data"]["name"]
        luu(tt)
    q = kd.lay("Quotation", tt["bao_gia_thuong"])
    if q["workflow_state"] == "CKKLT Nháp":
        try:
            ap_dung_workflow(kd, "Quotation", q["name"], "CKKLT Gửi giám đốc duyệt")
            print("    !! KHÔNG ĐẠT: đơn thường vẫn gửi được lên giám đốc")
        except LoiERP:
            print("    ĐẠT: đơn thường không có bước 'Gửi giám đốc duyệt' (condition chặn)")
        ap_dung_workflow(kd, "Quotation", q["name"], "CKKLT Duyệt (đơn thường)")
        q = kd.lay("Quotation", q["name"])
    print(f"    {q['name']} · '{q['workflow_state']}' · tổng trước thuế {q['net_total']:,.0f} (khách lẻ giảm 4%)")


# ---------------------------------------------------------------- 3. Project + Sales Order
def don_ban(tt, erp, q):
    tieu_de("3. Project + Sales Order (đơn bán)")
    viet_tat = CONG_TY["viet_tat"]
    if "du_an" not in tt:
        tt["du_an"] = erp.tao("Project", {
            "doctype": "Project", "project_name": TEN_DU_AN, "company": TEN_CTY, "customer": KHACH,
            "expected_end_date": HAN_GIAO.isoformat(), "status": "Open", "is_active": "Yes",
            "cost_center": f"Main - {viet_tat}",
            "estimated_costing": q["ckklt_gia_von_day_du"] + q["ckklt_cp_tang_ca"] + q["ckklt_cp_xe_thue"] + q["ckklt_cp_cuoc_thep"],
        }, khoa=TEN_DU_AN)
        luu(tt)
    if "don_ban" not in tt:
        doc = erp.goi_ham("erpnext.selling.doctype.quotation.quotation.make_sales_order", {"source_name": q["name"]})["message"]
        doc["delivery_date"] = HAN_GIAO.isoformat()
        doc["project"] = tt["du_an"]
        doc["set_warehouse"] = f"Kho thành phẩm - {viet_tat}"
        for d in doc["items"]:
            d["delivery_date"] = HAN_GIAO.isoformat()
            if d["item_code"] == MA_TU:
                d["warehouse"] = f"Kho thành phẩm - {viet_tat}"
        tt["don_ban"] = erp.tao("Sales Order", doc, khoa="-")
        erp.xac_nhan("Sales Order", tt["don_ban"])
        luu(tt)
    erp.cap_nhat("Project", tt["du_an"], {"sales_order": tt["don_ban"]})
    so = erp.lay("Sales Order", tt["don_ban"])
    print(f"    {so['name']}: {so['net_total']:,.0f} trước thuế, {so['grand_total']:,.0f} sau thuế, project {so['project']}")
    return so


# ---------------------------------------------------------------- 4. Production Plan
def ke_hoach(tt, erp, so):
    tieu_de("4. Production Plan (kế hoạch sản xuất)")
    viet_tat = CONG_TY["viet_tat"]
    if "ke_hoach" not in tt:
        dong_so = next(d for d in so["items"] if d["item_code"] == MA_TU)
        bom = erp.danh_sach("BOM", loc=[["item", "=", MA_TU], ["is_default", "=", 1]], truong=["name"])[0]["name"]
        pp = erp.tao("Production Plan", {
            "company": TEN_CTY, "posting_date": HOM_NAY.isoformat(), "get_items_from": "Sales Order",
            "sub_assembly_warehouse": f"Kho bán thành phẩm - {viet_tat}",
            "sales_orders": [{"sales_order": so["name"]}],
            "po_items": [{
                "item_code": MA_TU, "bom_no": bom, "planned_qty": SO_LUONG, "stock_uom": "Cái",
                "planned_start_date": f"{HOM_NAY.isoformat()} 08:00:00", "warehouse": f"Kho thành phẩm - {viet_tat}",
                "sales_order": so["name"], "sales_order_item": dong_so["name"],
            }],
        }, khoa="-")
        kq = chay_ham(erp, "Production Plan", pp, "get_sub_assembly_items")
        dong = (kq.get("docs") or [{}])[0].get("sub_assembly_items", [])
        for r in dong:
            print(f"    Bán thành phẩm cần làm: {r['production_item']} x {r['qty']}")
        if dong:
            erp.cap_nhat("Production Plan", pp, {
                "sub_assembly_items": [{k: v for k, v in r.items() if not k.startswith("__")} for r in dong]})
        # Nút "Get Raw Materials for Purchase": tính vật tư cần mua cho cả đơn (đã trừ tồn kho)
        pp_doc = erp.lay("Production Plan", pp)
        mr = erp.goi_ham("erpnext.manufacturing.doctype.production_plan.production_plan.get_items_for_material_requests",
                         {"doc": pp_doc})["message"]
        erp.cap_nhat("Production Plan", pp, {"mr_items": [
            {**{k: v for k, v in r.items() if k not in ("name", "doctype") and not k.startswith("__")},
             "warehouse": f"Kho nguyên vật liệu - {viet_tat}"} for r in mr]})
        erp.xac_nhan("Production Plan", pp)
        tt["ke_hoach"] = pp
        luu(tt)
    print(f"    {tt['ke_hoach']}")
    return tt["ke_hoach"]


# ---------------------------------------------------------------- 5. Material Request -> PO -> Purchase Receipt
def mua_vat_tu(tt, erp):
    tieu_de("5. Material Request -> Purchase Order -> Purchase Receipt")
    viet_tat = CONG_TY["viet_tat"]
    kho_nvl = f"Kho nguyên vật liệu - {viet_tat}"
    if "yeu_cau_mua" not in tt:
        chay_ham(erp, "Production Plan", tt["ke_hoach"], "make_material_request")
        ds = erp.danh_sach("Material Request", loc=[["Material Request Item", "production_plan", "=", tt["ke_hoach"]]],
                           truong=["name", "docstatus"])
        ds = list({mr["name"]: mr for mr in ds}.values())  # lọc theo dòng con nên một MR hiện nhiều lần
        for mr in ds:
            if mr["docstatus"] == 0:
                erp.xac_nhan("Material Request", mr["name"])
        tt["yeu_cau_mua"] = [mr["name"] for mr in ds]
        luu(tt)
    print(f"    Material Request: {', '.join(tt['yeu_cau_mua'])}")
    if not tt.get("don_mua"):
        theo_ncc = {}
        nhom_vat_tu = {i["name"]: i["item_group"] for i in erp.danh_sach("Item", truong=["name", "item_group"], gioi_han=200)}
        for ten_mr in tt["yeu_cau_mua"]:
            for dong in erp.lay("Material Request", ten_mr)["items"]:
                theo_ncc.setdefault(NCC_THEO_NHOM[nhom_vat_tu[dong["item_code"]]], []).append((ten_mr, dong))
        ngay_nhan = (HOM_NAY + timedelta(days=3)).isoformat()
        tt["don_mua"] = []
        for ncc, dong_hang in theo_ncc.items():
            po = erp.tao("Purchase Order", {
                "supplier": ncc, "company": TEN_CTY, "currency": "VND", "conversion_rate": 1,
                "transaction_date": HOM_NAY.isoformat(), "schedule_date": ngay_nhan,
                "items": [{
                    "item_code": d["item_code"], "qty": d["qty"], "uom": d["uom"],
                    "conversion_factor": d.get("conversion_factor", 1),
                    "rate": GIA_MUA[d["item_code"]] * d.get("conversion_factor", 1), "schedule_date": ngay_nhan,
                    "warehouse": kho_nvl, "material_request": ten_mr, "material_request_item": d["name"],
                    "project": d.get("project"),
                } for ten_mr, d in dong_hang],
            }, khoa="-")
            erp.xac_nhan("Purchase Order", po)
            tt["don_mua"].append(po)
        luu(tt)
    if not tt.get("phieu_nhap"):
        tt["phieu_nhap"] = []
        for po_ten in tt["don_mua"]:
            po = erp.lay("Purchase Order", po_ten)
            pr = erp.tao("Purchase Receipt", {
                "supplier": po["supplier"], "company": TEN_CTY, "currency": "VND", "conversion_rate": 1,
                "posting_date": HOM_NAY.isoformat(),
                "items": [{
                    "item_code": d["item_code"], "qty": d["qty"], "uom": d["uom"],
                    "conversion_factor": d["conversion_factor"], "rate": d["rate"], "warehouse": kho_nvl,
                    "purchase_order": po_ten, "purchase_order_item": d["name"], "project": d.get("project"),
                } for d in po["items"]],
            }, khoa="-")
            erp.xac_nhan("Purchase Receipt", pr)
            tt["phieu_nhap"].append(pr)
        luu(tt)
    tong = sum(erp.lay("Purchase Order", p)["grand_total"] for p in tt["don_mua"])
    print(f"    Purchase Order: {len(tt['don_mua'])} đơn, tổng {tong:,.0f} đ · Purchase Receipt: {', '.join(tt['phieu_nhap'])}")


# ---------------------------------------------------------------- 6. Work Order, Job Card, Stock Entry
def phieu_kho(erp, ten_wo, muc_dich, so_luong, kho_nguon):
    """Phiếu kho của lệnh sản xuất: gọi đúng hàm mà nút "Start" / "Finish" trên Work Order gọi (make_stock_entry)."""
    doc = erp.goi_ham("erpnext.manufacturing.doctype.work_order.work_order.make_stock_entry",
                      {"work_order_id": ten_wo, "purpose": muc_dich, "qty": so_luong})["message"]
    if not doc.get("items"):
        print(f"    (không còn gì để {muc_dich.lower()} — đã làm ở lần chạy trước)")
        return None
    doc["docstatus"] = 0
    # Hàm sinh phiếu lấy kho mặc định "Stores"; vật tư lấy đúng kho của nó
    for d in doc["items"]:
        if d.get("s_warehouse"):
            d["s_warehouse"] = kho_nguon(d["item_code"]) if callable(kho_nguon) else kho_nguon
    if not callable(kho_nguon):
        doc["from_warehouse"] = kho_nguon
    ten = erp.tao("Stock Entry", doc, khoa="-")
    erp.xac_nhan("Stock Entry", ten)
    return ten


def hoan_thanh_job_card(erp, ten_wo, so_luong, lich_may):
    """Thợ bấm bắt đầu / kết thúc trên tablet: ghi giờ máy = đúng phút định mức của lệnh (Giả định: làm đúng định mức),
    xếp nối tiếp trên từng trạm vì một máy không chạy hai phiếu cùng lúc."""
    phut = {o["name"]: o["time_in_mins"] for o in erp.lay("Work Order", ten_wo)["operations"]}
    ds = erp.danh_sach("Job Card", loc=[["work_order", "=", ten_wo], ["docstatus", "=", 0]],
                       truong=["name", "operation_id", "operation", "workstation", "expected_start_date"], gioi_han=50)
    for jc in sorted(ds, key=lambda x: x["expected_start_date"]):
        tram = jc["workstation"]
        bat_dau = max(datetime.fromisoformat(jc["expected_start_date"]), lich_may.get(tram, datetime.min))
        ket_thuc = bat_dau + timedelta(minutes=phut[jc["operation_id"]])
        lich_may[tram] = ket_thuc + timedelta(minutes=10)
        erp.cap_nhat("Job Card", jc["name"], {"time_logs": [{
            "from_time": bat_dau.strftime("%Y-%m-%d %H:%M:%S"), "to_time": ket_thuc.strftime("%Y-%m-%d %H:%M:%S"),
            "completed_qty": so_luong}]})
        erp.xac_nhan("Job Card", jc["name"])
        print(f"    Xong {jc['operation']} trên {tram}: {phut[jc['operation_id']]:,.0f} phút")


def san_xuat(tt, erp):
    tieu_de("6. Work Order -> Job Card -> Stock Entry (lĩnh vật tư, nhập thành phẩm)")
    viet_tat = CONG_TY["viet_tat"]
    kho_nvl, kho_btp, kho_wip = (f"Kho nguyên vật liệu - {viet_tat}", f"Kho bán thành phẩm - {viet_tat}",
                                 f"Kho sản phẩm dở dang - {viet_tat}")
    if "lenh_sx" not in tt:
        chay_ham(erp, "Production Plan", tt["ke_hoach"], "make_work_order")
        ds = erp.danh_sach("Work Order", loc=[["production_plan", "=", tt["ke_hoach"]]],
                           truong=["name", "production_item", "qty", "docstatus", "project"])
        for w in ds:
            if w["docstatus"] == 0:
                erp.xac_nhan("Work Order", w["name"])
        tt["lenh_sx"] = {w["production_item"]: w["name"] for w in ds}
        luu(tt)
    for ma, ten in tt["lenh_sx"].items():
        w = erp.lay("Work Order", ten)
        print(f"    Work Order {ten}: {ma} x {w['qty']:g} · project {w.get('project')} · {w['status']}")

    lich_may = {}
    # Mốc rảnh của trạm: sau mọi giờ đã ghi và sau mọi lịch dự kiến của phiếu còn mở
    for jc in erp.danh_sach("Job Card", truong=["workstation", "expected_end_date", "actual_end_date"], gioi_han=500):
        for moc in (jc["expected_end_date"], jc.get("actual_end_date")):
            if moc:
                ket = datetime.fromisoformat(moc) + timedelta(minutes=10)
                if ket > lich_may.get(jc["workstation"], datetime.min):
                    lich_may[jc["workstation"]] = ket
    for ma in ["CANH-01", "THAN-01", MA_TU]:
        ten = tt["lenh_sx"][ma]
        w = erp.lay("Work Order", ten)
        con_lai = w["qty"] - w["produced_qty"]
        if con_lai <= 0:
            print(f"    {ma}: đã làm đủ {w['qty']:g}, bỏ qua")
            continue
        kho_xuat = (lambda mv: kho_btp if mv in ("THAN-01", "CANH-01") else kho_nvl) if ma == MA_TU else kho_nvl
        print(f"\n  -- {ma}: lệnh {ten}, làm {con_lai:g} --")
        print("  Lĩnh vật tư (Material Transfer for Manufacture)")
        phieu_kho(erp, ten, "Material Transfer for Manufacture", con_lai, kho_xuat)
        print("  Hoàn thành Job Card")
        hoan_thanh_job_card(erp, ten, con_lai, lich_may)
        print("  Nhập thành phẩm (Manufacture)")
        ten_se = phieu_kho(erp, ten, "Manufacture", con_lai, kho_wip)
        if ten_se:
            se = erp.lay("Stock Entry", ten_se)
            tp = next(d for d in se["items"] if d.get("t_warehouse"))
            print(f"    {ten_se}: giá trị thành phẩm {tp['amount']:,.0f} đ ({tp['basic_rate']:,.0f} đ/cái), project {se.get('project')}")


# ---------------------------------------------------------------- 7. Giao hàng, hóa đơn, thu tiền
def giao_hang(tt, erp, so):
    tieu_de("7. Delivery Note -> Sales Invoice -> Payment Entry")
    viet_tat = CONG_TY["viet_tat"]
    if "phieu_giao" not in tt:
        doc = erp.goi_ham("erpnext.selling.doctype.sales_order.sales_order.make_delivery_note", {"source_name": so["name"]})["message"]
        for d in doc["items"]:
            d["warehouse"] = f"Kho thành phẩm - {viet_tat}"
        doc["set_warehouse"] = f"Kho thành phẩm - {viet_tat}"
        tt["phieu_giao"] = erp.tao("Delivery Note", doc, khoa="-")
        erp.xac_nhan("Delivery Note", tt["phieu_giao"])
        luu(tt)
    if "hoa_don" not in tt:
        doc = erp.goi_ham("erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice",
                          {"source_name": tt["phieu_giao"]})["message"]
        tt["hoa_don"] = erp.tao("Sales Invoice", doc, khoa="-")
        erp.xac_nhan("Sales Invoice", tt["hoa_don"])
        luu(tt)
    si = erp.lay("Sales Invoice", tt["hoa_don"])
    print(f"    {tt['phieu_giao']} -> {si['name']}: {si['net_total']:,.0f} trước thuế, thuế {si['total_taxes_and_charges']:,.0f}, "
          f"phải thu {si['grand_total']:,.0f}, project {si.get('project')}")
    return si


def ghi_so_misa(tt, kt):
    tieu_de("8. Kế toán chép số hóa đơn MISA vào hóa đơn bán (H4)")
    # Số này là số MẪU để demo; thật thì kế toán chép số hóa đơn điện tử do MISA phát hành
    kt.cap_nhat("Sales Invoice", tt["hoa_don"], {"ckklt_so_hoa_don_misa": "MISA-MAU-0001",
                                                 "ckklt_ngay_hoa_don_misa": HOM_NAY.isoformat()})


def thu_tien(tt, erp):
    if "thu_tien" not in tt:
        doc = erp.goi_ham("erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry",
                          {"dt": "Sales Invoice", "dn": tt["hoa_don"]})["message"]
        doc["mode_of_payment"] = "Cash"
        doc["reference_no"] = "THU-MAU-0001"
        doc["reference_date"] = HOM_NAY.isoformat()
        tt["thu_tien"] = erp.tao("Payment Entry", doc, khoa="-")
        erp.xac_nhan("Payment Entry", tt["thu_tien"])
        luu(tt)
    pe = erp.lay("Payment Entry", tt["thu_tien"])
    print(f"    {pe['name']}: thu {pe['paid_amount']:,.0f} đ vào {pe['paid_to']}")


# ---------------------------------------------------------------- chi phí thực gắn đơn: xe thuê (mua), tăng ca (Timesheet)
def chi_phi_thuc(tt, erp):
    tieu_de("Chi phí thực gắn đơn: xe thuê (Purchase Invoice) và tăng ca (Timesheet)")
    if "hoa_don_xe" not in tt:
        doc = {
            "doctype": "Purchase Invoice", "supplier": "Hãng xe thuê (mẫu)", "company": TEN_CTY, "currency": "VND",
            "conversion_rate": 1, "posting_date": HOM_NAY.isoformat(), "bill_no": "XE-MAU-0001",
            "project": tt["du_an"],
            "items": [{"item_code": "DV-XE-THUE", "qty": 1, "rate": XE_THUE_THUC, "project": tt["du_an"]}],
        }
        tt["hoa_don_xe"] = erp.tao("Purchase Invoice", doc, khoa="-")
        erp.xac_nhan("Purchase Invoice", tt["hoa_don_xe"])
        luu(tt)
    if "tang_ca" not in tt:
        bd = datetime.combine(HOM_NAY, datetime.min.time()).replace(hour=17)
        tt["tang_ca"] = erp.tao("Timesheet", {
            "doctype": "Timesheet", "company": TEN_CTY, "time_logs": [{
                "activity_type": "Tăng ca xưởng", "project": tt["du_an"], "hours": TANG_CA_GIO_THUC,
                "from_time": bd.strftime("%Y-%m-%d %H:%M:%S"),
                "to_time": (bd + timedelta(hours=TANG_CA_GIO_THUC)).strftime("%Y-%m-%d %H:%M:%S"),
                "is_billable": 0}],
        }, khoa="-")
        erp.xac_nhan("Timesheet", tt["tang_ca"])
        luu(tt)
    print(f"    {tt['hoa_don_xe']} (xe thuê {XE_THUE_THUC:,} đ) · {tt['tang_ca']} (tăng ca {TANG_CA_GIO_THUC} giờ)")


def lai_thuc(tt, erp, q):
    tieu_de("9. Lãi thực của đơn (Project) so với lãi dự kiến trên báo giá")
    erp.goi_ham("erpnext.projects.doctype.project.project.update_costing_and_billing", {"project": tt["du_an"]})
    p = erp.lay("Project", tt["du_an"])
    for k, nhan in [("total_sales_amount", "Doanh thu theo đơn bán"), ("total_billed_amount", "Doanh thu đã xuất hóa đơn"),
                    ("total_consumed_material_cost", "Vật tư + chuyển đổi xưởng (phiếu kho gắn dự án)"),
                    ("total_purchase_cost", "Chi phí mua gắn dự án (xe thuê)"),
                    ("total_costing_amount", "Chi phí giờ công (Timesheet: tăng ca)"),
                    ("gross_margin", "Lãi gộp ERPNext"), ("per_gross_margin", "% lãi gộp ERPNext")]:
        print(f"    {nhan:<52} {p[k]:>16,.2f}")
    print(f"    {'Lãi dự kiến trên báo giá':<52} {q['ckklt_lai_du_kien']:>16,.0f}")
    r = erp.goi_ham("frappe.desk.query_report.run", {"report_name": "Lãi đơn", "filters": {}})["message"]
    print("    Báo cáo 'Lãi đơn' (Report > Lãi đơn):")
    for dong in r["result"]:
        for c in r["columns"]:
            v = dong.get(c["fieldname"])
            print(f"      {c['label']:<42} {v:>16,.2f}" if isinstance(v, (int, float)) else f"      {c['label']:<42} {v}")


def main():
    moi = "--moi" in sys.argv
    tt = doc_trang_thai(moi)
    admin = ERPNext()
    kd, gd, kt = phien("kinhdoanh"), phien("giamdoc"), phien("ketoan")
    q = bao_gia(tt, kd)
    q = duyet_bao_gia(tt, kd, gd)
    bao_gia_don_thuong(tt, kd)
    so = don_ban(tt, admin, q)
    ke_hoach(tt, admin, so)
    mua_vat_tu(tt, admin)
    san_xuat(tt, admin)
    giao_hang(tt, admin, so)
    ghi_so_misa(tt, kt)
    thu_tien(tt, admin)
    chi_phi_thuc(tt, admin)
    lai_thuc(tt, admin, q)
    print("\nXong. Mở: " + f"{admin.url}/desk/project/{tt['du_an']}")


if __name__ == "__main__":
    main()
