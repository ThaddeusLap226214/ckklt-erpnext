"""K2 — dữ liệu / thiết lập KHÔNG vào fixtures: dựng lại được từ site sạch (chạy lại an toàn, cái đã có thì bỏ qua).

Làm: giờ làm việc trạm theo giờ hiệu dụng (A5) · Operation chia lô theo ngày + công đoạn sửa · Manufacturing Settings ·
BOM 3 cấp của 4N, 3N, 6V, 1T, 2K (số lấy từ DinhMuc_CongDoan_7Mau.md) · BOM 6N bản 002 có lô · vai trò + user Tổ trưởng + quyền.
    python -X utf8 scripts/1_ERPNext/trien_khai/k2_du_lieu.py
"""

import _moi_truong

_moi_truong.nap_env()

import json  # noqa: E402
import os  # noqa: E402

from du_lieu_xuong import CONG_DOAN, CONG_TY, PHUT_CA1, PHUT_CA2, TRAM  # noqa: E402
from erp_client import ERPNext, LoiERP  # noqa: E402

CTY = CONG_TY["ten"]
VT = CONG_TY["viet_tat"]
TEN_TRAM = {t[0]: t[1] for t in TRAM}
TRAM_CD = {ten: TEN_TRAM[ma] for ten, ma in CONG_DOAN}
ROLE_TO_TRUONG = "CKKLT Tổ trưởng"
USER_TO_TRUONG = "totruong@ckklt.local"
CD_SUA = "Mài và sơn lại"
LO_MAC_DINH = 18

# số tủ trạm làm một ngày (Giả định K2-2)
LO_NGAY = {"LOCKER-6N": 18, "LOCKER-4N": 10, "LOCKER-3N": 7, "LOCKER-6V": 4, "LOCKER-1T": 3, "LOCKER-2K": 11}

# Từng mẫu, nguồn DinhMuc_CongDoan_7Mau.md mục 2 (vật tư) và mục 3 (phút):
# so_canh, thep_than, thep_canh, day_han, ban_le/canh, dinh/canh, bot_son, suot_treo, nep_chan, phut{trạm: phút/tủ}
MAU = {
    "LOCKER-4N": dict(stt="02", ten="4 ngăn", canh="350×449", n=4, thep_than=17.078, thep_canh=0.865, day_han=0.023,
                      ban_le=2, dinh=6, bot=1.09, suot=0, nep=47,
                      phut=dict(CAT=1.5, DOT=13.5, CHAN=18.5, HANDIEM=11.0, MIG=15.9, MAI=5.7, PHOSPHAT=5.0, SON=15.5, LO=7.5, LAP=25.0)),
    "LOCKER-3N": dict(stt="03", ten="3 ngăn", canh="350×600", n=3, thep_than=16.103, thep_canh=1.139, day_han=0.019,
                      ban_le=2, dinh=6, bot=1.04, suot=0, nep=38,
                      phut=dict(CAT=1.2, DOT=12.2, CHAN=15.7, HANDIEM=10.0, MIG=13.3, MAI=4.6, PHOSPHAT=5.0, SON=14.7, LO=7.5, LAP=23.5)),
    "LOCKER-6V": dict(stt="04", ten="6 ngăn cánh thoáng", canh="350×298", n=6, thep_than=19.028, thep_canh=0.591, day_han=0.030,
                      ban_le=2, dinh=6, bot=1.20, suot=0, nep=65,
                      phut=dict(CAT=2.0, DOT=28.7, CHAN=24.0, HANDIEM=13.0, MIG=21.0, MAI=8.0, PHOSPHAT=5.0, SON=17.0, LO=7.5, LAP=28.0)),
    "LOCKER-1T": dict(stt="05", ten="thấp 1 khoang", canh="270×1180", n=1, thep_than=12.316, thep_canh=1.799, day_han=0.016,
                      ban_le=3, dinh=8, bot=0.75, suot=1, nep=25,
                      phut=dict(CAT=0.9, DOT=9.8, CHAN=11.7, HANDIEM=9.0, MIG=11.4, MAI=3.7, PHOSPHAT=5.0, SON=10.6, LO=7.5, LAP=20.5)),
    "LOCKER-2K": dict(stt="06", ten="quần áo 2 khoang", canh="350×903", n=2, thep_than=17.269, thep_canh=1.751, day_han=0.023,
                      ban_le=3, dinh=8, bot=1.10, suot=2, nep=39,
                      phut=dict(CAT=1.3, DOT=11.0, CHAN=16.0, HANDIEM=11.0, MIG=16.0, MAI=6.0, PHOSPHAT=5.0, SON=16.0, LO=7.5, LAP=22.0)),
}
CD_THAN = [("Cắt thép", "CAT"), ("Đột lỗ", "DOT"), ("Chấn gấp", "CHAN"), ("Hàn điểm", "HANDIEM"), ("Hàn MIG", "MIG"), ("Mài mối hàn", "MAI")]
CD_CANH = [("Cắt thép", "CAT"), ("Đột lỗ", "DOT"), ("Chấn gấp", "CHAN")]
CD_TU = [("Tẩy dầu phosphat", "PHOSPHAT"), ("Sơn tĩnh điện", "SON"), ("Sấy lò gas", "LO"), ("Lắp ráp đóng gói", "LAP")]
DON_GIA_SUOT = 12000


def gio_hieu_dung(erp):
    """A5: giờ làm việc trạm = giờ hiệu dụng (391 phút/máy/ca 1; trạm chạy ca 2 thêm 263,5 phút), không phải giờ treo tường."""
    for t in TRAM:
        ten, co_ca2 = t[1], t[3]
        phut = PHUT_CA1 + (PHUT_CA2 if co_ca2 else 0)
        giay = int(round(phut * 60))
        tong = 7 * 3600 + 30 * 60 + giay
        ket_thuc = f"{tong // 3600:02d}:{tong % 3600 // 60:02d}:{tong % 60:02d}"
        ws = erp.lay("Workstation", ten)
        da_dung = [(r["start_time"], r["end_time"]) for r in ws.get("working_hours", [])]
        if da_dung and da_dung[0][1].zfill(8) == ket_thuc and len(da_dung) == 1:
            print(f"[API] Workstation '{ten}' đã theo giờ hiệu dụng ({phut:g} phút), bỏ qua")
            continue
        erp.cap_nhat("Workstation", ten, {"working_hours": [{"start_time": "07:30:00", "end_time": ket_thuc}]})


def cong_doan(erp):
    for ten, _ma in CONG_DOAN:
        erp.cap_nhat("Operation", ten, {"create_job_card_based_on_batch_size": 1, "batch_size": LO_MAC_DINH})
    erp.tao("Operation", {"name": CD_SUA, "is_corrective_operation": 1, "workstation": TEN_TRAM["SON"],
                          "description": "Công đoạn sửa: mài và sơn lại tủ rỗ sơn (K2 C7)"}, khoa=CD_SUA)


def cai_dat_san_xuat(erp):
    erp.cap_nhat("Manufacturing Settings", "Manufacturing Settings", {
        "disable_capacity_planning": 0, "capacity_planning_for_days": 30, "allow_overtime": 0,
        "enforce_time_logs": 0, "add_corrective_operation_cost_in_finished_good_valuation": 0,
    })


def vat_tu_moi(erp):
    erp.tao("Item", {"item_code": "NVL-SUOTTREO", "item_name": "Suốt treo áo", "item_group": "Phụ kiện", "stock_uom": "Cái",
                     "is_stock_item": 1, "include_item_in_manufacturing": 1, "is_purchase_item": 1, "is_sales_item": 0,
                     "valuation_rate": DON_GIA_SUOT, "default_material_request_type": "Purchase"}, khoa="NVL-SUOTTREO")
    for ma, m in MAU.items():
        for tien_to, ten in (("THAN", f"Cụm thân tủ locker {m['ten']} (hàn liền)"), ("CANH", f"Cánh cửa tủ locker {m['ten']} {m['canh']}")):
            ma_bt = f"{tien_to}-{m['stt']}"
            erp.tao("Item", {"item_code": ma_bt, "item_name": ten, "item_group": "Bán thành phẩm", "stock_uom": "Cái",
                             "is_stock_item": 1, "include_item_in_manufacturing": 1, "is_purchase_item": 0, "is_sales_item": 0,
                             "default_material_request_type": "Manufacture"}, khoa=ma_bt)


def _bom_da_co_lo(erp, item):
    for b in erp.danh_sach("BOM", loc=[["item", "=", item], ["docstatus", "=", 1], ["is_active", "=", 1]], truong=["name"]):
        ops = erp.lay("BOM", b["name"]).get("operations", [])
        if ops and all((o.get("batch_size") or 1) > 1 for o in ops):
            return b["name"]
    return None


def _ops(ds_cd, phut, lo, he_so=1.0):
    """Phút BOM = phút/tủ × lô: khi bật chia lô, ERPNext hiểu phút BOM là phút của MỘT lô (work_order.py:1495-1497)."""
    return [{"operation": cd, "workstation": TEN_TRAM[ma], "time_in_mins": round(phut[ma] * he_so * lo, 4),
             "batch_size": lo, "set_cost_based_on_bom_qty": 1} for cd, ma in ds_cd]


def _tao_bom(erp, item, vat_tu, ops):
    if (b := _bom_da_co_lo(erp, item)):
        print(f"[API] BOM {b} của {item} đã có lô, bỏ qua")
        return b
    uom = erp.lay("Item", item)["stock_uom"]
    ten = erp.tao("BOM", {
        "item": item, "company": CTY, "quantity": 1, "uom": uom, "currency": "VND", "rm_cost_as_per": "Valuation Rate",
        "with_operations": 1, "is_active": 1, "is_default": 1,
        "items": [{"item_code": m, "qty": sl} for m, sl in vat_tu], "operations": ops}, khoa="-")
    erp.xac_nhan("BOM", ten)
    return ten


def bom_nam_mau(erp):
    for ma, m in MAU.items():
        lo, n, stt = LO_NGAY[ma], m["n"], m["stt"]
        tong_thep = m["thep_than"] + n * m["thep_canh"]
        ty_le_cat_dot = n * m["thep_canh"] / tong_thep
        ty_le_chan = 4 * n / m["nep"]
        phut_canh = {ma_t: m["phut"][ma_t] * (ty_le_chan if ma_t == "CHAN" else ty_le_cat_dot) / n for ma_t in ("CAT", "DOT", "CHAN")}
        phut_than = {ma_t: m["phut"][ma_t] for ma_t in m["phut"]}
        for ma_t in ("CAT", "DOT", "CHAN"):
            phut_than[ma_t] = m["phut"][ma_t] * (1 - (ty_le_chan if ma_t == "CHAN" else ty_le_cat_dot))
        _tao_bom(erp, f"CANH-{stt}",
                 [("NVL-THEP-06", m["thep_canh"]), ("NVL-KHOA", 1), ("NVL-BANLE", m["ban_le"]), ("NVL-TAIKHOA", 1),
                  ("NVL-DINHRUT", m["dinh"]), ("NVL-NHAN", 1)],
                 _ops(CD_CANH, phut_canh, lo * n))
        _tao_bom(erp, f"THAN-{stt}", [("NVL-THEP-06", m["thep_than"]), ("NVL-DAYHAN", m["day_han"])],
                 _ops(CD_THAN, phut_than, lo))
        vt = [(f"THAN-{stt}", 1), (f"CANH-{stt}", n), ("NVL-CHANDE", 4), ("NVL-BOTSON", m["bot"]), ("NVL-THUNG", 1),
              ("NVL-XOP", 1), ("NVL-TEM", 1), ("NVL-TIEUHAO", 1)]
        if m["suot"]:
            vt.append(("NVL-SUOTTREO", m["suot"]))
        _tao_bom(erp, ma, vt, _ops(CD_TU, m["phut"], lo))


def bom_6n_co_lo(erp):
    """BOM 6N bản có lô: thân, cánh, tủ — cùng phút/tủ với bản 001 (MVP), chỉ thêm lô và nhân phút theo lô."""
    lo = LO_NGAY["LOCKER-6N"]
    for item in ("CANH-01", "THAN-01", "LOCKER-6N"):
        if _bom_da_co_lo(erp, item):
            print(f"[API] BOM của {item} đã có lô, bỏ qua")
            continue
        cu = next(b for b in erp.danh_sach("BOM", loc=[["item", "=", item], ["docstatus", "=", 1], ["is_default", "=", 1]], truong=["name"]))
        goc = erp.lay("BOM", cu["name"])
        he_so_lo = lo * 6 if item == "CANH-01" else lo
        ops = [{"operation": o["operation"], "workstation": o["workstation"], "time_in_mins": round(o["time_in_mins"] * he_so_lo, 4),
                "batch_size": he_so_lo, "set_cost_based_on_bom_qty": 1} for o in goc["operations"]]
        _tao_bom(erp, item, [(i["item_code"], i["qty"]) for i in goc["items"]], ops)


def lenh_khong_cong_vat_tu_vao_du_an(erp):
    """Lệnh, phiếu lĩnh không đưa vật tư vào Project.total_consumed_material_cost (bỏ hai hook gắn dự án, K7 mục 6):
    lãi thực lấy vật tư qua giá vốn xuất kho, cộng thêm ở Project thì tính hai lần."""
    ten = "Work Order-update_consumed_material_cost_in_project-default"
    erp.tao("Property Setter", {"doctype": "Property Setter", "name": ten, "doc_type": "Work Order",
                                "doctype_or_field": "DocField", "field_name": "update_consumed_material_cost_in_project", "property": "default",
                                "property_type": "Text", "value": "0", "module": "CKKLT"}, khoa=ten)


def tai_khoan_chi_phi_gia_cong(erp):
    """Phiếu nhập thành phẩm cộng chi phí giờ trạm theo định mức khi Job Card không ghi giờ (Lập 09/12: chỉ ghi số lượng):
    ERPNext rơi về một dòng 'Operating Cost as per Work Order / BOM' lấy tài khoản từ Company.default_operating_cost_account."""
    ten = f"Expenses Included In Valuation - {VT}"
    if erp.lay("Company", CTY).get("default_operating_cost_account") == ten:
        print("[API] default_operating_cost_account đã đặt, bỏ qua")
        return
    erp.cap_nhat("Company", CTY, {"default_operating_cost_account": ten})


VAI_TRO_SX = ["Manufacturing User", "Manufacturing Manager", "Stock User", "System Manager"]


def _bao_cao_job_card(erp, ten, loc, cot, sap_xep):
    cot_json = [[c, "Job Card"] for c in cot]
    noi_dung = json.dumps({"filters": loc, "fields": cot_json, "order_by": sap_xep, "add_totals_row": 0, "page_length": 100,
                           "column_widths": {}, "group_by": None}, ensure_ascii=False)
    if erp.co_ton_tai("Report", ten):
        erp.cap_nhat("Report", ten, {"json": noi_dung})
        return
    erp.tao("Report", {
        "doctype": "Report", "report_name": ten, "ref_doctype": "Job Card", "report_type": "Report Builder",
        "is_standard": "No", "module": "CKKLT", "json": noi_dung,
        "roles": [{"role": r} for r in VAI_TRO_SX + [ROLE_TO_TRUONG]]}, khoa=ten)


def bao_cao_job_card(erp):
    """C3.1 'Việc ngày' (thay bảng trắng) và C5.3 'Giao ca' (việc dở kèm ghi chú) — Report view lưu sẵn trên Job Card."""
    _bao_cao_job_card(
        erp, "CKKLT Việc ngày theo trạm",
        [["Job Card", "expected_start_date", "Timespan", "today"], ["Job Card", "docstatus", "<", 2]],
        ["workstation", "operation", "work_order", "production_item", "for_quantity", "total_completed_qty", "status", "name"],
        "`tabJob Card`.`workstation` asc, `tabJob Card`.`expected_start_date` asc")
    _bao_cao_job_card(
        erp, "CKKLT Giao ca - việc dở",
        [["Job Card", "status", "in", ["Open", "Work In Progress", "On Hold"]], ["Job Card", "docstatus", "=", 0], ["Job Card", "remarks", "is", "set"]],
        ["workstation", "operation", "work_order", "production_item", "for_quantity", "total_completed_qty", "remarks", "modified", "name"],
        "`tabJob Card`.`modified` desc")


def thong_bao_ke_hoach(erp):
    """C1.8 thay việc gửi file kế hoạch vào nhóm Zalo: nộp Production Plan thì báo KD, thủ kho, kế toán trong hệ thống."""
    ten = "CKKLT Kế hoạch sản xuất đã nộp"
    erp.tao("Notification", {
        "doctype": "Notification", "name": ten, "enabled": 1, "module": "CKKLT", "channel": "System Notification",
        "send_system_notification": 1, "document_type": "Production Plan", "event": "Submit",
        "subject": "Kế hoạch sản xuất {{ doc.name }} đã nộp",
        "message_type": "Markdown",
        "message": "Quản đốc đã nộp kế hoạch **{{ doc.name }}**. Xem phần năng lực còn trống trước khi hứa ngày giao.",
        "recipients": [{"receiver_by_role": r} for r in ("Sales User", "Stock User", "Accounts User")]}, khoa=ten)


def vai_tro_va_quyen(erp):
    erp.tao("Role", {"doctype": "Role", "role_name": ROLE_TO_TRUONG, "desk_access": 1}, khoa=ROLE_TO_TRUONG)
    quyen = {"Job Card": ["read", "write", "submit", "report", "print"], "Work Order": ["read", "write", "submit", "report"],  # Job Card Submit gọi wo.save() (job_card.py:1094): sửa lệnh đã nộp đòi quyền write và submit; không create, cancel
             "Workstation": ["read"], "Downtime Entry": ["read"]}
    for dt, ptypes in quyen.items():
        da_co = erp.danh_sach("Custom DocPerm", loc=[["parent", "=", dt], ["role", "=", ROLE_TO_TRUONG]], truong=["name"])
        if not da_co:
            # hàm của Permission Manager: lần đầu chép toàn bộ quyền chuẩn của DocType sang Custom DocPerm rồi thêm dòng vai trò mới
            erp.goi_ham("frappe.core.page.permission_manager.permission_manager.add",
                        {"parent": dt, "role": ROLE_TO_TRUONG, "permlevel": 0})
        for p in ptypes:
            erp.goi_ham("frappe.core.page.permission_manager.permission_manager.update",
                        {"doctype": dt, "role": ROLE_TO_TRUONG, "permlevel": 0, "ptype": p, "value": 1})
        print(f"[API] Custom DocPerm {dt} / {ROLE_TO_TRUONG}: {', '.join(ptypes)}")


def user_to_truong(erp):
    mat_khau = os.environ.get("CKKLT_USER_PASSWORD")
    if not mat_khau:
        raise SystemExit("Thiếu CKKLT_USER_PASSWORD (USER_MAU_PASSWORD trong dev/.env)")
    erp.tao("User", {"doctype": "User", "email": USER_TO_TRUONG, "first_name": "Tổ trưởng (mẫu)", "send_welcome_email": 0,
                     "enabled": 1, "user_type": "System User", "new_password": mat_khau,
                     "roles": [{"role": ROLE_TO_TRUONG}]}, khoa=USER_TO_TRUONG)


def main():
    erp = ERPNext()
    for ten, ham in [
        ("Giờ làm việc trạm theo giờ hiệu dụng (A5)", gio_hieu_dung),
        ("Công đoạn chia lô + công đoạn sửa (C3.2, C7.1)", cong_doan),
        ("Manufacturing Settings (C2.4, C7.2)", cai_dat_san_xuat),
        ("Lệnh sản xuất không cộng vật tư vào Project", lenh_khong_cong_vat_tu_vao_du_an),
        ("Tài khoản chi phí giờ trạm khi nhập kho theo định mức", tai_khoan_chi_phi_gia_cong),
        ("Vật tư mới: suốt treo, bán thành phẩm 5 mẫu", vat_tu_moi),
        ("BOM 6N có lô", bom_6n_co_lo),
        ("BOM 5 mẫu còn lại có lô", bom_nam_mau),
        ("Vai trò và quyền Tổ trưởng (A4)", vai_tro_va_quyen),
        ("User Tổ trưởng mẫu", user_to_truong),
        ("Báo cáo lưu sẵn trên Job Card (C3.1, C5.3)", bao_cao_job_card),
        ("Thông báo nộp kế hoạch (C1.8)", thong_bao_ke_hoach),
    ]:
        print(f"\n=== {ten} ===")
        try:
            ham(erp)
        except LoiERP as e:
            print(f"!! Lỗi ở '{ten}':\n{e}")
            raise SystemExit(1)
    print("\nXong K2 dữ liệu.")


if __name__ == "__main__":
    main()
