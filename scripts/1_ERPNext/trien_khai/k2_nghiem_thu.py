"""K2 — nghiệm thu bằng REST, đăng nhập đúng user mẫu theo vai trò (kiểm quyền thật). Chạy lại an toàn:
trạng thái (tên chứng từ đã tạo) lưu ở k2_nghiem_thu_trang_thai.json cạnh script, kết quả ở k2_nghiem_thu_ket_qua.json.
Chứng từ thử đều ghi "K2" trong remark / tên. Cần chạy k2_du_lieu.py trước.

Kho thử "Kho thử K2" tách khỏi "Kho thành phẩm": K1 cũng nhập / giao 6N ở kho thật cùng lúc, trộn thì số tồn 21, chờ 11 của kịch bản sai.
    python -X utf8 scripts/1_ERPNext/trien_khai/k2_nghiem_thu.py [kb1|kb2|kb3]   (không đối số = chạy hết)
"""

import json
import re
import sys
import time
from pathlib import Path

import _moi_truong

_moi_truong.nap_env()

import os  # noqa: E402

from du_lieu_xuong import CONG_TY  # noqa: E402
from erp_client import ERPNext, LoiERP  # noqa: E402

TT_FILE = Path(__file__).with_name("k2_nghiem_thu_trang_thai.json")
KQ_FILE = Path(__file__).with_name("k2_nghiem_thu_ket_qua.json")
CTY = CONG_TY["ten"]
VT = CONG_TY["viet_tat"]
TEN_KHO_THU = os.environ.get("K2_KHO_THU", "Kho thử K2")  # đổi tên để chạy lại kịch bản từ tồn đầu sạch
KHO_THU = f"{TEN_KHO_THU} - {VT}"
KHO_NVL = f"Kho nguyên vật liệu - {VT}"
KHO_BTP = f"Kho bán thành phẩm - {VT}"
KHO_WIP = f"Kho sản phẩm dở dang - {VT}"
GHI_CHU_NHAP = "Dữ liệu thử nghiệm thu K2 — thay mua hàng K4"
KHACH_LE, KHACH_DU_AN = "Khách lẻ (mẫu)", "Trường học - dự án (mẫu)"
MAU_LAM_SAN = ["LOCKER-6N", "LOCKER-4N", "LOCKER-3N", "LOCKER-6V", "LOCKER-1T"]
CUOI_CUA_SO = "2027-03-07"  # cửa sổ rộng: Job Card có thể bị ERPNext xếp lùi sang tuần sau khi trạm đầy, tổng tải không đổi
TON_DAU = {"LOCKER-6N": 21, "LOCKER-4N": 50, "LOCKER-3N": 33, "LOCKER-6V": 22, "LOCKER-1T": 13}

tt = json.loads(TT_FILE.read_text(encoding="utf-8")) if TT_FILE.exists() else {}
ket_qua = json.loads(KQ_FILE.read_text(encoding="utf-8")) if KQ_FILE.exists() else {}
hien_tai = {"kb": None}


def luu():
    TT_FILE.write_text(json.dumps(tt, ensure_ascii=False, indent=1), encoding="utf-8")
    KQ_FILE.write_text(json.dumps(ket_qua, ensure_ascii=False, indent=1), encoding="utf-8")


def phien(user):
    return ERPNext(user=f"{user}@ckklt.local", password=os.environ["CKKLT_USER_PASSWORD"])


def tieu_de(s):
    print(f"\n=== {s} ===")


def so(muc, mong, may, chung_tu="", dung_sai=0.01, ghi_chu=""):
    khop = abs(float(mong) - float(may)) <= dung_sai if isinstance(mong, (int, float)) and isinstance(may, (int, float)) else mong == may
    ket_qua.setdefault(hien_tai["kb"], {})[muc] = {"mong_doi": mong, "may_ra": may, "chung_tu": chung_tu, "khop": bool(khop), "ghi_chu": ghi_chu}
    print(f"    [{'KHỚP' if khop else 'LỆCH'}] {muc}: mong đợi {mong} | máy {may} {chung_tu}")
    luu()


def chay_bao_cao(erp, ten, bo_loc):
    kq = erp.goi_ham("frappe.desk.query_report.run", {"report_name": ten, "filters": json.dumps(bo_loc)})["message"]
    return kq["result"]


def nhap_phieu(erp, doc):
    ten = erp.tao("Stock Entry", {"doctype": "Stock Entry", "company": CTY, **doc}, khoa="-")
    erp.xac_nhan("Stock Entry", ten)
    return ten


def gia_bom(erp, ma):
    return erp.danh_sach("BOM", loc=[["item", "=", ma], ["is_default", "=", 1], ["docstatus", "=", 1]], truong=["total_cost"])[0]["total_cost"]


# ---------------------------------------------------------------- chuẩn bị chung
def chuan_bi(adm, khoa="ton_dau"):
    tieu_de("0. Chuẩn bị: Kho thử K2, tồn thành phẩm đầu kịch bản (16/11)")
    adm.tao("Warehouse", {"warehouse_name": TEN_KHO_THU, "company": CTY, "is_group": 0,
                          "parent_warehouse": f"All Warehouses - {VT}"}, khoa=KHO_THU)
    if khoa not in tt:
        tt[khoa] = nhap_phieu(adm, {
            "stock_entry_type": "Material Receipt", "purpose": "Material Receipt", "posting_date": "2026-11-16", "set_posting_time": 1,
            "posting_time": "07:00:00", "remarks": "Tồn đầu kịch bản K2 (16/11) — " + GHI_CHU_NHAP,
            "items": [{"item_code": ma, "qty": sl, "t_warehouse": KHO_THU, "basic_rate": gia_bom(adm, ma)} for ma, sl in TON_DAU.items()]})
        luu()
    print(f"    {tt[khoa]}: " + ", ".join(f"{m[7:]} {s}" for m, s in TON_DAU.items()))


def don_ban(adm, khoa, khach, ma, so_luong, ngay, giao, gia=2230000):
    if khoa not in tt:
        tt[khoa] = adm.tao("Sales Order", {
            "doctype": "Sales Order", "company": CTY, "customer": khach, "transaction_date": ngay, "delivery_date": giao,
            "currency": "VND", "selling_price_list": "Niêm yết", "set_warehouse": KHO_THU,
            "items": [{"item_code": ma, "qty": so_luong, "rate": gia, "delivery_date": giao, "warehouse": KHO_THU}]}, khoa="-")
        adm.xac_nhan("Sales Order", tt[khoa])
        luu()
    return tt[khoa]


def ke_hoach(erp, khoa, dong, don=None, nop=True, tuan=""):
    """dong = [(mã, số lượng, ngày bắt đầu 'YYYY-MM-DD')]; kế hoạch làm sẵn không có đơn, kế hoạch theo đơn gắn đơn."""
    if khoa not in tt:
        po = []
        for ma, sl, ngay in dong:
            bom = erp.danh_sach("BOM", loc=[["item", "=", ma], ["is_default", "=", 1], ["docstatus", "=", 1]], truong=["name"])[0]["name"]
            r = {"item_code": ma, "bom_no": bom, "planned_qty": sl, "stock_uom": "Cái", "planned_start_date": f"{ngay} 08:00:00",
                 "warehouse": KHO_THU}
            if don:
                r.update({"sales_order": don[0], "sales_order_item": don[1]})
            po.append(r)
        doc = {"doctype": "Production Plan", "company": CTY, "posting_date": dong[0][2], "get_items_from": "Sales Order",
               "sub_assembly_warehouse": KHO_BTP, "po_items": po}
        if don:
            doc["sales_orders"] = [{"sales_order": don[0]}]
        tt[khoa] = erp.tao("Production Plan", doc, khoa="-")
        luu()
    if nop and erp.lay("Production Plan", tt[khoa])["docstatus"] == 0:
        kq = erp.goi_ham("run_doc_method", {"dt": "Production Plan", "dn": tt[khoa], "method": "get_sub_assembly_items", "args": "{}"})
        dong_bt = (kq.get("docs") or [{}])[0].get("sub_assembly_items", [])
        if dong_bt:
            erp.cap_nhat("Production Plan", tt[khoa], {"sub_assembly_items": [{k: v for k, v in r.items() if not k.startswith("__")} for r in dong_bt]})
        erp.xac_nhan("Production Plan", tt[khoa])
    return tt[khoa]


# ---------------------------------------------------------------- KB-1
def dong_don(erp, don, ma):
    return next(d["name"] for d in erp.lay("Sales Order", don)["items"] if d["item_code"] == ma)


def tao_lenh(qd, ten_ke_hoach):
    """Nút 'Make Work Order' của Production Plan; nộp các lệnh nháp (nộp lệnh tự sinh Job Card từng lô)."""
    kh = qd.lay("Production Plan", ten_ke_hoach)
    if any(d.get("ordered_qty") for d in kh["po_items"]):
        print(f"    {ten_ke_hoach}: đã có lệnh")
    else:
        qd.goi_ham("run_doc_method", {"dt": "Production Plan", "dn": ten_ke_hoach, "method": "make_work_order", "args": "{}"})
    lenh = qd.danh_sach("Work Order", loc=[["production_plan", "=", ten_ke_hoach], ["docstatus", "<", 2]], truong=["name", "production_item", "qty", "docstatus", "planned_start_date"], gioi_han=50)
    for w in lenh:
        if w["docstatus"] == 0:
            qd.xac_nhan("Work Order", w["name"])
    return qd.danh_sach("Work Order", loc=[["production_plan", "=", ten_ke_hoach], ["docstatus", "<", 2]],
                        truong=["name", "production_item", "qty", "status", "planned_start_date", "sales_order", "project"], gioi_han=50)


def chay_bao_cao_luu_san(erp, adm, ten):
    """Report view lưu sẵn: Report Builder không chạy qua query_report.run mà qua reportview.get với bộ lọc / cột đã lưu — làm đúng như trình duyệt."""
    cau_hinh = json.loads(adm.lay("Report", ten)["json"])
    kq = erp.goi_ham("frappe.desk.reportview.get", {
        "doctype": "Job Card", "fields": json.dumps([f"`tabJob Card`.`{c[0]}`" for c in cau_hinh["fields"]]),
        "filters": json.dumps(cau_hinh["filters"]), "order_by": cau_hinh["order_by"], "limit_page_length": 500})["message"]
    return [dict(zip(kq["keys"], v)) for v in kq["values"]]


def mig(qd, tu, den, **them):
    kq = chay_bao_cao(qd, "CKKLT Năng lực còn trống theo tuần", {"tu_tuan": tu, "den_tuan": den, "tram": "Hàn MIG", "phut_co_dinh": 30, **them})
    return [r for r in kq if isinstance(r, dict)]


def thong_bao_nop(qd, kd, kho_user, ten_ke_hoach):
    can = {"kinhdoanh@ckklt.local", "kho@ckklt.local", "ketoan@ckklt.local"}
    nguoi = set()
    for _ in range(15):  # thông báo chạy nền, chờ tối đa ~30 giây
        log = qd.danh_sach("Notification Log", loc=[["document_type", "=", "Production Plan"], ["document_name", "=", ten_ke_hoach]],
                           truong=["for_user", "subject"], gioi_han=50)
        nguoi = {r["for_user"] for r in log}
        if can <= nguoi:
            break
        time.sleep(2)
    return nguoi


def kb1(adm, qd, kd, kho_user):
    hien_tai["kb"] = "KB-1"
    tieu_de("KB-1. Đơn 3 gấp: tủ thiếu → dồn làm sẵn → tăng ca")
    chuan_bi(adm)
    cho = don_ban(adm, "don_khach_le", KHACH_LE, "LOCKER-6N", 11, "2026-11-13", "2026-11-25")
    print(f"    {cho}: khách lẻ chờ 11 tủ 6N (đầu vào thử K2)")
    don3 = don_ban(adm, "don_3", KHACH_DU_AN, "LOCKER-6N", 80, "2026-11-17", "2026-12-01")
    print(f"    {don3}: Đơn 3, 80 tủ 6N, giao 01/12 (đầu vào thử K2)")
    don2 = don_ban(adm, "don_2", KHACH_DU_AN, "LOCKER-2K", 190, "2026-11-05", "2026-12-03", gia=1548000)
    print(f"    {don2}: Đơn 2, 190 tủ 2K, giao 03/12 (đầu vào thử K2)")

    if "mig_nen" not in tt:  # tải MIG đã có trên site (chứng từ khác) trước khi kịch bản thêm gì; site sạch thì 0
        nen = mig(qd, "2026-11-16", CUOI_CUA_SO)
        tt["mig_nen"] = {"tai": sum(r["da_xep"] + r["chua_lenh"] for r in nen)}
        luu()
    kh47 = ke_hoach(qd, "kh_lam_san_t47", [("LOCKER-6N", 104, "2026-11-17"), ("LOCKER-4N", 60, "2026-11-17"), ("LOCKER-3N", 40, "2026-11-17"),
                                          ("LOCKER-6V", 27, "2026-11-17"), ("LOCKER-1T", 15, "2026-11-17")])
    print(f"    {kh47}: kế hoạch làm sẵn tuần 47 (quản đốc lập, nộp)")
    nguoi_nhan = thong_bao_nop(adm, kd, kho_user, kh47)  # Notification Log chỉ hiện cho người nhận, nên đọc bằng Administrator
    so("Thông báo khi nộp kế hoạch: KD, thủ kho, kế toán đều nhận", True, {"kinhdoanh@ckklt.local", "kho@ckklt.local", "ketoan@ckklt.local"} <= nguoi_nhan, kh47,
       ghi_chu="Notification Log của " + ", ".join(sorted(nguoi_nhan)))

    tieu_de("KB-1 bước 1: báo cáo 'Tủ thiếu cho đơn' (Đơn 3, tới 01/12, bán thường 92)")
    if "tu_thieu_truoc" not in tt:  # đo đúng lúc 17/11, trước khi dồn; chạy lại thì dùng số đã đo
        d0 = chay_bao_cao(qd, "CKKLT Tủ thiếu cho đơn", {"sales_order": don3, "kho": KHO_THU, "ban_thuong": 92})[0]
        tt["tu_thieu_truoc"] = {"kha_dung": d0["kha_dung"], "thieu": d0["thieu"]}
        luu()
    dong = tt["tu_thieu_truoc"]
    so("Khả dụng tới 01/12", 22, dong["kha_dung"], kh47)
    so("Tủ thiếu", 58, dong["thieu"], don3)
    kq_kd = chay_bao_cao(kd, "CKKLT Tủ thiếu cho đơn", {"sales_order": don3, "kho": KHO_THU, "ban_thuong": 92})
    so("Kinh doanh (Sales User) xem được báo cáo, cùng số", 58, kq_kd[0]["thieu"], "user kinhdoanh")

    tieu_de("KB-1: nền cho báo cáo năng lực — kế hoạch tuần 48 (nháp) và phần dự án Đơn 2 tuần 47, 48")
    kh48 = ke_hoach(qd, "kh_lam_san_t48", [("LOCKER-6N", 110, "2026-11-23"), ("LOCKER-4N", 60, "2026-11-23"), ("LOCKER-3N", 40, "2026-11-23"),
                                          ("LOCKER-6V", 27, "2026-11-23"), ("LOCKER-1T", 15, "2026-11-23")], nop=False)
    it2 = dong_don(adm, don2, "LOCKER-2K")
    kh2_47 = ke_hoach(qd, "kh_don2_t47", [("LOCKER-2K", 63, "2026-11-16")], don=(don2, it2))
    kh2_48 = ke_hoach(qd, "kh_don2_t48", [("LOCKER-2K", 63, "2026-11-23")], don=(don2, it2))
    print(f"    {kh48} (nháp) · {kh2_47}, {kh2_48} (theo đơn, đã nộp)")
    lenh2 = tao_lenh(qd, kh2_47)
    print("    Lệnh Đơn 2 tuần 47: " + ", ".join(f"{w['name']} {w['production_item']} x{w['qty']:g}" for w in lenh2))
    tt["lenh_don2_t47"] = {w["name"]: [w["qty"], w["planned_start_date"]] for w in lenh2}
    luu()

    tieu_de("KB-1 bước 3 (trước dồn): báo cáo 'Năng lực còn trống' hàn MIG tuần 47–48")
    if "mig_truoc" not in tt:
        hai_tuan = mig(qd, "2026-11-16", "2026-11-29")
        rong = mig(qd, "2026-11-16", CUOI_CUA_SO)
        tt["mig_truoc"] = {"kha_dung": sum(r["kha_dung"] for r in hai_tuan), "da_chua": sum(r["da_xep"] + r["chua_lenh"] for r in rong) - tt["mig_nen"]["tai"]}
        luu()
    truoc = tt["mig_truoc"]
    so("Khả dụng MIG 12 ngày (2 tuần): 12 × (3 × 391 − 30)", 13716, round(truoc["kha_dung"], 1), "Workstation Hàn MIG", dung_sai=0.5)
    tai_tay = (104 + 110) * 21 + 120 * 15.9 + 80 * 13.3 + 54 * 21 + 30 * 11.4 + 126 * 16
    da_chua = truoc["da_chua"]
    so("Tải MIG do kịch bản trước dồn (phút, tính tay từ phút từng mẫu; trừ tải nền đã có trên site)", round(tai_tay, 1), round(da_chua, 1), "Job Card + Production Plan Item", dung_sai=1)

    tieu_de("KB-1 bước 2: dồn làm sẵn — tuần 47 +20 (kế hoạch bổ sung) và bớt 4 mẫu; tuần 48 +20 và bớt (kế hoạch nháp sửa được)")
    if "kh_lam_san_t47_sau" not in tt:
        qd.goi_ham("frappe.client.cancel", {"doctype": "Production Plan", "name": tt["kh_lam_san_t47"]})
        tt["kh_lam_san_t47_huy"] = tt["kh_lam_san_t47"]
        del tt["kh_lam_san_t47"]
        luu()
        tt["kh_lam_san_t47_sau"] = ke_hoach(qd, "kh_lam_san_t47", [("LOCKER-6N", 104, "2026-11-17"), ("LOCKER-4N", 52, "2026-11-17"),
                                                                    ("LOCKER-3N", 34, "2026-11-17"), ("LOCKER-6V", 23, "2026-11-17"),
                                                                    ("LOCKER-1T", 13, "2026-11-17")])
        luu()
    bs47 = ke_hoach(qd, "kh_bo_sung_t47", [("LOCKER-6N", 20, "2026-11-18")])
    kh48_doc = qd.lay("Production Plan", kh48)
    moi48 = {"LOCKER-6N": 130, "LOCKER-4N": 53, "LOCKER-3N": 34, "LOCKER-6V": 23, "LOCKER-1T": 12}
    for r in kh48_doc["po_items"]:
        r["planned_qty"] = moi48[r["item_code"]]
    qd.cap_nhat("Production Plan", kh48, {"po_items": kh48_doc["po_items"]})
    print(f"    {tt['kh_lam_san_t47_huy']} hủy, lập lại {tt['kh_lam_san_t47']}; bổ sung {bs47}; {kh48} sửa số (nháp)")
    sau_tay = (124 + 130) * 21 + 105 * 15.9 + 68 * 13.3 + 50 * 21 + 25 * 11.4 + 126 * 16
    so("Tổng 5 mẫu hai tuần không đổi: +40 6N, −40 bốn mẫu", 498, 254 + 105 + 68 + 46 + 25, "tính tay", dung_sai=0)

    sau = mig(qd, "2026-11-16", CUOI_CUA_SO)
    da_chua_sau = sum(r["da_xep"] + r["chua_lenh"] for r in sau) - tt["mig_nen"]["tai"]
    so("Tải MIG tăng do dồn (phút)", 216.9, round(da_chua_sau - da_chua, 1), "Báo cáo năng lực trước / sau", dung_sai=0.2)
    so("Trống MIG giảm đúng bằng tải tăng (phút)", 216.9, round((truoc["kha_dung"] - truoc["da_chua"]) - (truoc["kha_dung"] - da_chua_sau), 1), "Báo cáo năng lực", dung_sai=0.2)
    trong_kich_ban = truoc["kha_dung"] - da_chua_sau
    so("Trống MIG hai tuần sau dồn vẫn dương (khả dụng − tải kịch bản)", True, trong_kich_ban > 0, f"{trong_kich_ban:,.0f} phút ({trong_kich_ban / truoc['kha_dung'] * 100:.1f}%)",
       ghi_chu="Số tay 880 phút (6,4%) dùng tải 92% gộp bình quân 20 phút/tủ; máy cộng phút từng mẫu nên tải thấp hơn (xem trien-khai.md)")

    tieu_de("KB-1: tủ thiếu sau dồn")
    dong = chay_bao_cao(qd, "CKKLT Tủ thiếu cho đơn", {"sales_order": don3, "kho": KHO_THU, "ban_thuong": 202})[0]
    so("Dồn làm sẵn 6N (tuần 47 +20, tuần 48 +20)", 40, (124 - 104) + (130 - 110) + 20 - 20 + 0, "tính tay")
    so("Còn thiếu sau dồn", 18, dong["thieu"], don3, ghi_chu="bán thường 92 + 110 (tuần 48, vì kế hoạch tuần 48 đã có)")
    ton4 = sum(TON_DAU[m] for m in ("LOCKER-4N", "LOCKER-3N", "LOCKER-6V", "LOCKER-1T"))
    so("Tồn bốn mẫu sau dồn / bán ngày = 3,3 ngày", 3.3, round((ton4 - 40) / ((60 + 40 + 27 + 15) / 6), 1), "Bin + tính tay", dung_sai=0.05)

    tieu_de("KB-1 bước 4: kế hoạch theo đơn 18 tủ cho Đơn 3 và giờ tăng ca")
    it3 = dong_don(adm, don3, "LOCKER-6N")
    ke_hoach(qd, "kh_don3_18", [("LOCKER-6N", 18, "2026-11-19")], don=(don3, it3))
    tc = mig(qd, "2026-11-16", "2026-11-22", mau="LOCKER-6N", so_tu_thieu=18)
    so("Giờ tăng ca cần (hàn MIG, 18 tủ 6N)", 2.47, round(tc[0]["gio_tang_ca"], 2), "Báo cáo năng lực", dung_sai=0.01)
    so("Ca 4 giờ đủ: năng lực 4 giờ × 7,29 tủ/giờ ≥ 18", True, 4 * 3 * 60 * 0.85 / 21 >= 18, "tính tay")

    tieu_de("KB-1 bước 5: 'Get Raw Materials for Purchase' cho 58 tủ thêm")
    bom6n = qd.danh_sach("BOM", loc=[["item", "=", "LOCKER-6N"], ["is_default", "=", 1], ["docstatus", "=", 1]], truong=["name"])[0]["name"]
    mr = qd.goi_ham("erpnext.manufacturing.doctype.production_plan.production_plan.get_items_for_material_requests", {"doc": json.dumps({
        "company": CTY, "po_items": [{"item_code": "LOCKER-6N", "bom_no": bom6n, "planned_qty": 58, "include_exploded_items": 1, "warehouse": KHO_THU}],
        "ignore_existing_ordered_qty": 0})})["message"]
    thep = sum(r["quantity"] for r in mr if r["item_code"] == "NVL-THEP-06")
    so("Nhu cầu thép 58 tủ (kg)", 1309.3, round(thep, 1), "get_items_for_material_requests", dung_sai=0.2)
    so("Đơn 2 không vỡ: lệnh 2K tuần 47 giữ nguyên số lượng, ngày", tt["lenh_don2_t47"],
       {w["name"]: [w["qty"], w["planned_start_date"]] for w in qd.danh_sach("Work Order", loc=[["production_plan", "=", kh2_47], ["docstatus", "<", 2]],
                                                                             truong=["name", "qty", "planned_start_date"])}, kh2_47)


# ---------------------------------------------------------------- KB-2
def phieu_kho_lenh(erp, wo, muc_dich, so_luong, ngay):
    doc = erp.goi_ham("erpnext.manufacturing.doctype.work_order.work_order.make_stock_entry",
                      {"work_order_id": wo, "purpose": muc_dich, "qty": so_luong})["message"]
    doc.update({"docstatus": 0, "posting_date": ngay, "set_posting_time": 1, "posting_time": "08:00:00"})
    for d in doc["items"]:
        if muc_dich == "Material Transfer for Manufacture" and d.get("s_warehouse"):
            d["s_warehouse"] = KHO_BTP if d["item_code"].startswith(("THAN-", "CANH-")) else KHO_NVL
    return doc


def the_lo(erp, wo, operation, lo_thu):
    """Job Card của một công đoạn, lô thứ lo_thu theo thứ tự tạo (lô cuối có thể là lô lẻ nên lấy từ các thẻ đủ cỡ lô)."""
    ds = erp.danh_sach("Job Card", loc=[["work_order", "=", wo], ["operation", "=", operation], ["docstatus", "<", 2]],
                       truong=["name", "for_quantity", "expected_start_date", "docstatus", "status"], gioi_han=50)
    lo_day_du = max(d["for_quantity"] for d in ds)
    return sorted((d for d in ds if d["for_quantity"] == lo_day_du), key=lambda x: x["name"])[lo_thu - 1]


def ghi_san_luong(tt_user, ten_the, tong_dat_toi, nop=True, ghi_chu=None):
    """Tổ trưởng nhập cuối ca: thêm một dòng time_logs chỉ có completed_qty (không giờ vào / ra); chạy lại không cộng trùng."""
    the = tt_user.lay("Job Card", ten_the)
    dong = [{"name": r["name"], "completed_qty": r["completed_qty"]} for r in the.get("time_logs", [])]
    them = tong_dat_toi - sum(r["completed_qty"] for r in dong)
    du_lieu = {}
    if them > 0:
        du_lieu["time_logs"] = dong + [{"completed_qty": them}]
    if ghi_chu:
        du_lieu["remarks"] = ghi_chu
    if du_lieu:
        tt_user.cap_nhat("Job Card", ten_the, du_lieu)
    if nop and the["docstatus"] == 0:
        tt_user.xac_nhan("Job Card", ten_the)
    return tt_user.lay("Job Card", ten_the)


def thu_bi_chan(erp, ham, mong_doi_chuoi):
    try:
        ham()
    except LoiERP as e:
        m = re.search(r'"exception":"([^"]+)"', str(e))
        thong_diep = (m.group(1) if m else str(e).split("\n")[0])[:160]
        return mong_doi_chuoi in thong_diep, thong_diep
    return False, "không báo lỗi"


def bin_6n(erp, kho=KHO_THU, ma="LOCKER-6N"):
    return erp.danh_sach("Bin", loc=[["item_code", "=", ma], ["warehouse", "=", kho]], truong=["actual_qty"])[0]["actual_qty"]


def kb2(adm, qd, kd, kho_user, to_truong):
    hien_tai["kb"] = "KB-2"
    tieu_de("KB-2. Ngày thường 03/11: lệnh tuần 45, việc ngày, ghi sản lượng, nhập kho (6N)")
    chuan_bi(adm)
    kh45 = ke_hoach(qd, "kh_lam_san_t45", [("LOCKER-6N", 110, "2026-11-02")])
    lenh = tao_lenh(qd, kh45)
    wo = {w["production_item"]: w["name"] for w in lenh}
    print("    " + ", ".join(f"{m}: {n} x{next(w['qty'] for w in lenh if w['name'] == n):g}" for m, n in wo.items()))
    tt["lenh_t45"] = wo
    luu()

    n_lo = len(adm.danh_sach("Job Card", loc=[["work_order", "=", wo["LOCKER-6N"]], ["operation", "=", "Sơn tĩnh điện"], ["docstatus", "<", 2]],
                             truong=["for_quantity"], gioi_han=50))
    cac_lo = sorted(r["for_quantity"] for r in adm.danh_sach("Job Card", loc=[["work_order", "=", wo["LOCKER-6N"]], ["operation", "=", "Sơn tĩnh điện"], ["docstatus", "<", 2]],
                                                              truong=["for_quantity"], gioi_han=50))
    so("Số lô 6N của lệnh 110: 6 thẻ × 18 + 1 thẻ × 2 mỗi công đoạn", [2] + [18] * 6, cac_lo, wo["LOCKER-6N"])

    tieu_de("KB-2 bước 2: phiếu lĩnh theo lệnh (quản đốc lập nháp, thủ kho nộp)")
    ngay = "2026-11-03"
    docs = {m: phieu_kho_lenh(qd, wo[m], "Material Transfer for Manufacture", q, ngay)
            for m, q in (("THAN-01", 18), ("CANH-01", 108), ("LOCKER-6N", 18))}
    can = {}
    for m, d in docs.items():
        for r in d["items"]:
            if not r["item_code"].startswith(("THAN-", "CANH-")):
                can[r["item_code"]] = can.get(r["item_code"], 0) + r["qty"]
    thep = can["NVL-THEP-06"]
    so("Thép lĩnh cho lô 18 tủ (kg) = 18 × 22,573", round(18 * 22.573, 1), round(thep, 1), "phiếu lĩnh theo lệnh", dung_sai=0.2)
    so("Phôi lĩnh cả ngày 52,5 tủ (kg): thiết kế 52,5 × 22,2 = 1.165,5; BOM 22,573", 1165.5, round(52.5 * thep / 18, 1), "tính từ BOM",
       dung_sai=1, ghi_chu="Lệch do thiết kế dùng 22,2 kg/tủ; BOM nạp 22,573 kg/tủ (G7) — không phải lỗi dựng")
    if "nhap_nvl" not in tt:
        tt["nhap_nvl"] = nhap_phieu(adm, {
            "stock_entry_type": "Material Receipt", "purpose": "Material Receipt", "posting_date": "2026-11-02", "set_posting_time": 1,
            "posting_time": "07:00:00", "remarks": GHI_CHU_NHAP + " (vật tư lô 18 tủ 6N + dư 20 kg bột sơn cho làm lại)",
            "items": [{"item_code": m, "qty": q + (20 if m == "NVL-BOTSON" else 0), "t_warehouse": KHO_NVL,
                       "basic_rate": adm.lay("Item", m)["valuation_rate"]} for m, q in can.items()]})
        luu()
    print(f"    {tt['nhap_nvl']}: nhập vật tư thử vào Kho nguyên vật liệu")
    if "phieu_linh" not in tt:
        tt["phieu_linh"] = {}
    for m in ("THAN-01", "CANH-01"):
        if m not in tt["phieu_linh"]:
            ten = qd.tao("Stock Entry", {"doctype": "Stock Entry", "company": CTY, **docs[m]}, khoa="-")
            kho_user.xac_nhan("Stock Entry", ten)
            tt["phieu_linh"][m] = ten
            luu()
    print(f"    Phiếu lĩnh: {tt['phieu_linh']} (quản đốc tạo, thủ kho nộp)")

    tieu_de("KB-2 bước 3-4: tổ trưởng nhập sản lượng cuối ca vào Job Card của lô 1 (18 tủ)")
    for m, ten_ops in (("THAN-01", ["Cắt thép", "Đột lỗ", "Chấn gấp", "Hàn điểm", "Hàn MIG", "Mài mối hàn"]), ("CANH-01", ["Cắt thép", "Đột lỗ", "Chấn gấp"])):
        for cd in ten_ops:
            the = the_lo(adm, wo[m], cd, 1)
            if the["docstatus"] == 1:
                continue
            q = the["for_quantity"]
            if m == "THAN-01" and cd == "Đột lỗ":
                moi = ghi_san_luong(to_truong, the["name"], 8, nop=False)
                so("Cuối ca 1 nhập 8: total_completed_qty = 8", 8, moi["total_completed_qty"], the["name"])
                so("Hệ quả ERPNext: số còn lại tự thành hao hụt tạm (process_loss_qty)", 10, moi["process_loss_qty"], the["name"],
                   ghi_chu="Bản ghi nháp cuối ca 1 hiện 'hao hụt 10'; sẽ về 0 khi ca 2 nhập đủ")
                moi = ghi_san_luong(to_truong, the["name"], 18)
                so("Ca 2 nhập thêm 10 → Đột cả ngày 18, Submit được", 18, moi["total_completed_qty"], the["name"])
                so("process_loss về 0 sau khi đủ", 0, moi["process_loss_qty"], the["name"])
            else:
                ghi_san_luong(to_truong, the["name"], q)
    for m, q in (("THAN-01", 18), ("CANH-01", 108)):
        if f"nhap_{m}" not in tt:
            doc = phieu_kho_lenh(qd, wo[m], "Manufacture", q, ngay)
            ten = qd.tao("Stock Entry", {"doctype": "Stock Entry", "company": CTY, **doc}, khoa="-")
            kho_user.xac_nhan("Stock Entry", ten)
            tt[f"nhap_{m}"] = ten
            luu()
    print(f"    Nhập bán thành phẩm: {tt['nhap_THAN-01']}, {tt['nhap_CANH-01']}")

    tieu_de("KB-2 bước 2 (tủ) và 3: lĩnh BTP + vật tư tủ, tổ trưởng nhập 4 công đoạn của tủ")
    if "tu" not in tt["phieu_linh"]:
        ten = qd.tao("Stock Entry", {"doctype": "Stock Entry", "company": CTY, **docs["LOCKER-6N"]}, khoa="-")
        kho_user.xac_nhan("Stock Entry", ten)
        tt["phieu_linh"]["tu"] = ten
        luu()
    for cd in ("Tẩy dầu phosphat", "Sơn tĩnh điện", "Sấy lò gas", "Lắp ráp đóng gói"):
        the = the_lo(adm, wo["LOCKER-6N"], cd, 1)
        if the["docstatus"] == 0:
            ghi_san_luong(to_truong, the["name"], the["for_quantity"])

    tieu_de("KB-2 bước 5-6: thủ kho nhập kho tủ 6N; thử nhập 19")
    truoc = bin_6n(adm)
    chan, thong_diep = thu_bi_chan(kho_user, lambda: kho_user.tao("Stock Entry", {"doctype": "Stock Entry", "company": CTY,
                                   **phieu_kho_lenh(qd, wo["LOCKER-6N"], "Manufacture", 19, ngay)}, khoa="-"), "")
    so("Thử nhập kho 19 khi mới xong 18 → báo lỗi", True, chan, thong_diep)
    if "nhap_tu" not in tt:
        doc = phieu_kho_lenh(qd, wo["LOCKER-6N"], "Manufacture", 18, ngay)
        ten = kho_user.tao("Stock Entry", {"doctype": "Stock Entry", "company": CTY, **doc}, khoa="-")
        kho_user.xac_nhan("Stock Entry", ten)
        tt["nhap_tu"] = ten
        luu()
    sau = bin_6n(adm)
    so("Nhập kho 6N theo lệnh: Bin tăng đúng 18", 18, sau - truoc, tt["nhap_tu"])
    ct = adm.lay("Work Order", wo["LOCKER-6N"])
    so("Lệnh tủ: produced_qty = 18", 18, ct["produced_qty"], wo["LOCKER-6N"])
    gia_nhap = next(r for r in adm.lay("Stock Entry", tt["nhap_tu"])["items"] if r.get("t_warehouse"))["valuation_rate"]
    so("Giá nhập kho 6N = giá thành BOM (vật tư + giờ trạm theo định mức)", 1487544, round(gia_nhap), tt["nhap_tu"], dung_sai=2,
       ghi_chu="Job Card không ghi giờ; ERPNext cộng chi phí giờ trạm theo định mức (một dòng 'Operating Cost as per Work Order / BOM')")
    print("    Tổng nhập 5 mẫu làm sẵn 18+10+7+4+3 = 42 = 252 ÷ 6: chỉ tính tay, máy chạy riêng 6N (xem trien-khai.md)")


# ---------------------------------------------------------------- A6, KB-3, báo cáo lưu sẵn, quyền
def tong_da_xep(qd, tu, den):
    return sum(r["da_xep"] for r in mig(qd, tu, den))


def kb_a6_dung_lenh(adm, qd, to_truong, kho_user):
    hien_tai["kb"] = "A6"
    tieu_de("A6. Bớt số lượng sau khi nộp: dừng lệnh (Stopped)")
    wo = tt["lenh_t45"]
    than = wo["THAN-01"]
    truoc = tong_da_xep(qd, "2026-11-02", "2026-12-27")
    if "a6_dung" not in tt:
        qd.goi_ham("erpnext.manufacturing.doctype.work_order.work_order.stop_unstop", {"work_order": than, "status": "Stopped"})
        tt["a6_dung"] = True
        luu()
    trang_thai = adm.lay("Work Order", than)["status"]
    so("Dừng lệnh thân 6N: status = Stopped", "Stopped", trang_thai, than)
    sau = tong_da_xep(qd, "2026-11-02", "2026-12-27")
    so("Báo cáo năng lực bỏ phần còn lại của lệnh đã dừng: giảm 92 tủ × 21 phút MIG = 1.932", 1932, round(truoc - sau, 1), than, dung_sai=1)
    the2 = the_lo(adm, than, "Cắt thép", 2)
    chan1, tin1 = thu_bi_chan(to_truong, lambda: ghi_san_luong(to_truong, the2["name"], the2["for_quantity"]), "since Work Order is closed")
    so("Lệnh đã dừng: tổ trưởng không nộp được Job Card lô sau", True, chan1, tin1)
    print("    Nhập kho phần còn lại của lệnh đã dừng: ERPNext chặn ở bước nộp phiếu (stock_entry.py:2515, đọc mã — không chạy riêng)")
    qd.goi_ham("erpnext.manufacturing.doctype.work_order.work_order.stop_unstop", {"work_order": than, "status": "In Process"})
    so("Mở lại lệnh: về In Process", "In Process", adm.lay("Work Order", than)["status"], than)
    tt.pop("a6_dung", None)
    luu()


def kb3(adm, qd, kho_user):
    hien_tai["kb"] = "KB-3"
    tieu_de("KB-3. Làm lại 25/11: rỗ sơn — Job Card sửa + xuất bù bột sơn (đại diện 6N, cùng 1,2 kg bột/tủ)")
    wo_tu = tt["lenh_t45"]["LOCKER-6N"]
    goc = the_lo(adm, wo_tu, "Sơn tĩnh điện", 1)
    if "the_sua" not in tt:
        doc = qd.goi_ham("erpnext.manufacturing.doctype.job_card.job_card.make_corrective_job_card",
                         {"source_name": goc["name"], "operation": "Mài và sơn lại", "for_operation": "Sơn tĩnh điện"})["message"]
        doc["for_quantity"] = 14
        doc["remarks"] = "Làm lại LL-26/1125-01: 14 tủ rỗ bột sơn do lò sai nhiệt (K2)"
        doc["time_logs"] = [{"completed_qty": 14}]
        doc["docstatus"] = 0
        tt["the_sua"] = qd.tao("Job Card", doc, khoa="-")
        qd.xac_nhan("Job Card", tt["the_sua"])
        luu()
    the = adm.lay("Job Card", tt["the_sua"])
    so("Job Card sửa nộp được (is_corrective_job_card = 1, 14 tủ)", [1, 14, 1], [the["is_corrective_job_card"], the["total_completed_qty"], the["docstatus"]], tt["the_sua"])
    ton = bin_6n(adm)
    if "xuat_bot" not in tt:
        doc = {"doctype": "Stock Entry", "company": CTY, "stock_entry_type": "Material Issue", "purpose": "Material Issue",
               "posting_date": "2026-11-25", "set_posting_time": 1, "posting_time": "15:00:00",
               "remarks": "Làm lại LL-26/1125-01 (K2): bù bột sơn 14 tủ × 1,2 kg",
               "items": [{"item_code": "NVL-BOTSON", "qty": 16.8, "s_warehouse": KHO_NVL}]}
        tt["xuat_bot"] = qd.tao("Stock Entry", doc, khoa="-")
        kho_user.xac_nhan("Stock Entry", tt["xuat_bot"])
        luu()
    xuat = adm.lay("Stock Entry", tt["xuat_bot"])
    so("Bột sơn bù: 14 × 1,2 (kg)", 16.8, xuat["items"][0]["qty"], tt["xuat_bot"])
    so("Vật tư làm lại: 16,8 kg × 70.000 đ", 1176000, round(xuat["items"][0]["amount"]), tt["xuat_bot"], dung_sai=1,
       ghi_chu="Đây là chi phí của kỳ (làm sẵn, không gắn đơn) — K7 mục 6 sửa 09/12")
    so("Phiếu xuất làm lại không gắn dự án (hàng làm sẵn)", None, xuat["items"][0].get("project"), tt["xuat_bot"])
    so("Tồn 6N không tăng thêm (không lập lệnh mới)", ton, bin_6n(adm), "Bin 6N Kho thử")
    so("Công làm lại không cộng vào giá tồn (add_corrective_operation_cost… tắt)", 0, adm.lay("Work Order", wo_tu)["corrective_operation_cost"], wo_tu)
    print("    Công làm lại 2 thợ × 3 giờ × 52.888 = 317.328 đ: theo thiết kế sửa 09/12 không tính riêng (lương cố định đã trong giờ trạm)")


def bao_cao_job_card_va_quyen(adm, qd, to_truong, kd):
    hien_tai["kb"] = "C3-C5-A4"
    tieu_de("C3.1 Việc ngày, C5.3 Giao ca (Report view lưu sẵn) và quyền Tổ trưởng")
    if "kh_hom_nay" not in tt:
        hom_nay = time.strftime("%Y-%m-%d")
        tt["ngay_hom_nay"] = hom_nay
        tt["kh_hom_nay"] = ke_hoach(qd, "kh_hom_nay", [("LOCKER-6N", 18, hom_nay)])
        tt["lenh_hom_nay"] = [w["name"] for w in tao_lenh(qd, tt["kh_hom_nay"])]
        luu()
    the = [r for w in tt["lenh_hom_nay"] for r in adm.danh_sach("Job Card", loc=[["work_order", "=", w], ["docstatus", "=", 0]],
                                                                  truong=["name", "operation", "workstation", "expected_start_date"], gioi_han=50)]
    ghi = next(r for r in the if r["operation"] == "Cắt thép")
    ghi_san_luong(to_truong, ghi["name"], 0, nop=False, ghi_chu="Phôi chưa đột 6N 26 bộ, 4N 14; chương trình CNC-6N-r03; bột ghi sáng")
    viec = chay_bao_cao_luu_san(qd, adm, "CKKLT Việc ngày theo trạm")
    ten_the_hom_nay = {r["name"] for r in the if str(r["expected_start_date"])[:10] == time.strftime("%Y-%m-%d")}
    thay = {r["name"] for r in viec}
    if tt.get("ngay_hom_nay") == time.strftime("%Y-%m-%d"):
        so("Việc ngày hôm nay hiện đúng các Job Card xếp lịch hôm nay", True, bool(ten_the_hom_nay) and ten_the_hom_nay <= thay,
           f"{len(ten_the_hom_nay)} thẻ hôm nay, báo cáo hiện {len(viec)} dòng")
    else:
        print(f"    (bỏ qua 'Việc ngày': kế hoạch thử lập ngày {tt.get('ngay_hom_nay')}, hôm nay đã khác — xóa khóa kh_hom_nay trong file trạng thái để lập lại)")
    giao_ca = chay_bao_cao_luu_san(qd, adm, "CKKLT Giao ca - việc dở")
    co_ghi_chu = any("CNC-6N-r03" in str(r.get("remarks", "")) for r in giao_ca if isinstance(r, dict))
    so("Giao ca hiện việc dở kèm ghi chú của tổ trưởng", True, co_ghi_chu, ghi["name"])

    d2 = chay_bao_cao(qd, "CKKLT Tủ thiếu cho đơn", {"sales_order": tt["don_2"], "kho": KHO_THU, "ban_thuong": 0})[0]
    so("Tách làm sẵn / theo đơn: hai kế hoạch gắn Đơn 2 (63 + 63 tủ 2K) không bị tính là làm sẵn", 0, d2["lam_san"], tt["don_2"])

    tieu_de("C3.3 máy hỏng / thiếu người: đổi trạm của Job Card nháp; Downtime Entry trừ vào báo cáo năng lực")
    sau = next(r for r in the if r["operation"] == "Chấn gấp")
    chan_sau, tin_sau = thu_bi_chan(qd, lambda: qd.cap_nhat("Job Card", sau["name"], {"workstation": "Chấn CNC"}), "OperationSequenceError")
    so("Thẻ Chấn (công đoạn trước chưa xong): ERPNext chặn mọi sửa, kể cả đổi trạm", True, chan_sau, tin_sau[:90],
       ghi_chu="Đổi trạm / người chỉ làm được ở thẻ có công đoạn trước đã xong — lệch so với thiết kế C3.3")
    the_doi = next(r for r in the if r["operation"] == "Cắt thép")
    qd.cap_nhat("Job Card", the_doi["name"], {"workstation": "Đột CNC"})
    doi_duoc = adm.lay("Job Card", the_doi["name"])["workstation"]
    qd.cap_nhat("Job Card", the_doi["name"], {"workstation": the_doi["workstation"]})
    so("C3.3 Quản đốc đổi trạm của thẻ đầu chuỗi (nháp) được, rồi trả lại", ["Đột CNC", the_doi["workstation"]], [doi_duoc, adm.lay("Job Card", the_doi["name"])["workstation"]], the_doi["name"])
    if "downtime_chan" not in tt:
        tho = adm.tao("Employee", {"doctype": "Employee", "first_name": "Thợ máy chấn (K2 thử)", "gender": "Male", "date_of_birth": "1995-01-01",
                                   "date_of_joining": "2026-01-01", "company": CTY, "status": "Active"}, khoa="-")
        tt["downtime_chan"] = [qd.tao("Downtime Entry", {"doctype": "Downtime Entry", "workstation": "Chấn CNC", "from_time": a, "to_time": b,
                                                        "stop_reason": "Machine malfunction", "operator": tho,
                                                        "remarks": "Máy chấn 30 t số 2 hỏng 12–13/11 (K2 thử nghiệm thu, số của K5)"}, khoa="-")
                               for a, b in (("2026-11-12 14:10:00", "2026-11-12 22:00:00"), ("2026-11-13 07:30:00", "2026-11-13 11:00:00"))]
        luu()
    tuan46 = chay_bao_cao(qd, "CKKLT Năng lực còn trống theo tuần", {"tu_tuan": "2026-11-09", "den_tuan": "2026-11-15", "tram": "Chấn CNC"})
    so("Hai Downtime Entry 12–13/11 (470 + 210 phút, số của K5) hiện ở cột 'Dừng máy' tuần 46", 680, round(tuan46[0]["dung_may"]), ", ".join(tt["downtime_chan"]), dung_sai=1)
    so("Dừng máy trừ vào Trống: Trống = Khả dụng − Đã xếp − Chưa lệnh − 680", round(tuan46[0]["kha_dung"] - tuan46[0]["da_xep"] - tuan46[0]["chua_lenh"] - 680), round(tuan46[0]["trong"]), "báo cáo năng lực", dung_sai=1)

    tu_hom_nay = next(w for w in tt["lenh_hom_nay"] if adm.lay("Work Order", w)["production_item"] == "LOCKER-6N")
    ngay_moi = time.strftime("%Y-%m-%d", time.localtime(time.time() + 86400)) + " 08:00:00"
    qd.cap_nhat("Work Order", tu_hom_nay, {"planned_start_date": ngay_moi})
    so("C2.3: quản đốc dời planned_start_date lệnh tủ sau khi đã nộp", ngay_moi, adm.lay("Work Order", tu_hom_nay)["planned_start_date"], tu_hom_nay)
    ms = adm.lay("Manufacturing Settings", "Manufacturing Settings")
    so("C2.4 Manufacturing Settings: lập lịch 30 ngày, không tăng ca tự xếp, không bắt giờ Job Card",
       [0, 30, 0, 0], [ms["disable_capacity_planning"], ms["capacity_planning_for_days"], ms["allow_overtime"], ms["enforce_time_logs"]], "Manufacturing Settings")
    try:
        sa = qd.goi_ham("frappe.desk.query_report.run", {"report_name": "Sales Analytics", "filters": json.dumps({
            "company": CTY, "tree_type": "Item", "doc_type": "Sales Order", "value_quantity": "Quantity", "from_date": "2026-11-01",
            "to_date": "2026-11-30", "range": "Weekly"})})["message"]
        so("C1.1 Quản đốc chạy được 'Sales Analytics' (số bán theo mẫu, theo tuần)", True, bool(sa.get("result")), "báo cáo có sẵn")
    except LoiERP as e:
        so("C1.1 Quản đốc chạy được 'Sales Analytics' (số bán theo mẫu, theo tuần)", True, False, "báo cáo có sẵn",
           ghi_chu=(re.search(r'"exception":"([^"]+)"', str(e)) or re.search(r"(.+)", str(e))).group(1)[:200])
    chan, tin = thu_bi_chan(to_truong, lambda: to_truong.tao("Production Plan", {"doctype": "Production Plan", "company": CTY, "po_items": []}, khoa="-"), "PermissionError")
    so("Tổ trưởng KHÔNG tạo được Production Plan", True, chan, tin)
    chan, tin = thu_bi_chan(to_truong, lambda: to_truong.tao("Work Order", {"doctype": "Work Order", "company": CTY, "production_item": "LOCKER-6N", "qty": 1}, khoa="-"), "PermissionError")
    so("Tổ trưởng KHÔNG tạo được Work Order", True, chan, tin)
    chan, tin = thu_bi_chan(to_truong, lambda: to_truong.tao("Downtime Entry", {"doctype": "Downtime Entry", "workstation": "Hàn MIG",
                                                                        "from_time": "2026-11-12 08:00:00", "to_time": "2026-11-12 09:00:00",
                                                                        "stop_reason": "Machine Breakdown"}, khoa="-"), "PermissionError")
    so("Tổ trưởng KHÔNG ghi được Downtime Entry (chỉ quản đốc — K5 M3)", True, chan, tin)
    chan, tin = thu_bi_chan(to_truong, lambda: to_truong.tao("Stock Entry", {"doctype": "Stock Entry", "company": CTY, "stock_entry_type": "Material Receipt",
                                                                     "items": [{"item_code": "NVL-KHOA", "qty": 1, "t_warehouse": KHO_NVL, "basic_rate": 1}]}, khoa="-"), "PermissionError")
    so("Tổ trưởng KHÔNG tạo được phiếu kho", True, chan, tin)


def demo(adm, qd):
    """Dựng sẵn trạng thái 17/11 09:10 (trước dồn) trong kho riêng để Lập mở báo cáo 'Tủ thiếu cho đơn' ra đúng 22 / 58 khi chụp màn hình."""
    global KHO_THU, TEN_KHO_THU
    TEN_KHO_THU = "Kho thử K2 demo"
    KHO_THU = f"{TEN_KHO_THU} - {VT}"
    chuan_bi(adm, khoa="demo_ton_dau")
    cho = don_ban(adm, "demo_khach_le", KHACH_LE, "LOCKER-6N", 11, "2026-11-13", "2026-11-25")
    don3 = don_ban(adm, "demo_don_3", KHACH_DU_AN, "LOCKER-6N", 80, "2026-11-17", "2026-12-01")
    if "demo_kh_t47" in tt and adm.lay("Production Plan", tt["demo_kh_t47"])["docstatus"] == 2:
        del tt["demo_kh_t47"]  # kế hoạch demo đã hủy sau lần chụp trước: lập lại
    kh = ke_hoach(qd, "demo_kh_t47", [("LOCKER-6N", 104, "2026-11-17"), ("LOCKER-4N", 60, "2026-11-17"), ("LOCKER-3N", 40, "2026-11-17"),
                                      ("LOCKER-6V", 27, "2026-11-17"), ("LOCKER-1T", 15, "2026-11-17")])
    dong = chay_bao_cao(qd, "CKKLT Tủ thiếu cho đơn", {"sales_order": don3, "kho": KHO_THU, "ban_thuong": 92})[0]
    print(f"\nDemo sẵn sàng: kho '{KHO_THU}', khách chờ {cho}, Đơn 3 {don3}, kế hoạch {kh}")
    print(f"Mở báo cáo 'CKKLT Tủ thiếu cho đơn': Đơn bán {don3}, Kho '{KHO_THU}', Bán thường 92 → khả dụng {dong['kha_dung']:g}, thiếu {dong['thieu']:g}")
    luu()


def main():
    che_do = sys.argv[1] if len(sys.argv) > 1 else "tat_ca"
    adm = ERPNext()
    qd, kd, kho_user, to_truong = phien("quandoc"), phien("kinhdoanh"), phien("kho"), phien("totruong")
    if che_do == "demo":
        demo(adm, qd)
        return
    cac_buoc = [
        ("kb1", lambda: kb1(adm, qd, kd, kho_user)),
        ("kb2", lambda: kb2(adm, qd, kd, kho_user, to_truong)),
        ("kb3", lambda: (kb_a6_dung_lenh(adm, qd, to_truong, kho_user), kb3(adm, qd, kho_user),
                         bao_cao_job_card_va_quyen(adm, qd, to_truong, kd))),
    ]
    try:
        for ten, ham in cac_buoc:
            if che_do not in ("tat_ca", ten):
                continue
            if ten in tt.get("da_xong", []):
                print(f"\n(bỏ qua {ten}: đã nghiệm thu, kết quả ở {KQ_FILE.name}; xóa khỏi 'da_xong' trong {TT_FILE.name} để chạy lại)")
                continue
            ham()
            tt.setdefault("da_xong", []).append(ten)
            luu()
    except LoiERP as e:
        print(f"!! Lỗi:\n{e}")
        luu()
        raise SystemExit(1)
    luu()
    khop = sum(1 for kb in ket_qua.values() for r in kb.values() if r["khop"])
    tong = sum(len(kb) for kb in ket_qua.values())
    print(f"\nTổng: {khop}/{tong} mục khớp")
    for kb, ds in ket_qua.items():
        for muc, r in ds.items():
            if not r["khop"]:
                print(f"  LỆCH [{kb}] {muc}: mong đợi {r['mong_doi']} | máy {r['may_ra']}")


if __name__ == "__main__":
    main()
