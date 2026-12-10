"""K3 — nghiệm thu 3 kịch bản (KB-1 giao Đơn 1 kèm chuyến xe và xe thuê Đơn 3 · KB-2 nhập thép, kiểm nghiệm, đổi khóa lỗi · KB-3 kiểm kê).

Chạy bằng REST, đăng nhập đúng user mẫu: kho@ (thủ kho), kinhdoanh@, ketoan@, giamdoc@, quandoc@. Administrator chỉ làm phần "thay khối khác":
tồn đầu (thay K2), đơn mua thép / khóa (thay K4), tạo kho thử và khách thử, hủy / xóa chứng từ thử.
Dùng kho thử riêng ("Kho thử K3 giao hàng", "Kho thử K3 kiểm kê") để số tồn tính tay khớp, không đụng kho thật của K1, K2, K7.
Chạy lại không nhân đôi chứng từ: tên chứng từ lưu ở k3_nghiem_thu_trang_thai.json; phần đo số luôn chạy lại.
Cần chạy trước: k1_*, k4_cau_hinh.py, k4_du_lieu.py, k3_cau_hinh.py, k3_du_lieu.py, k4_nghiem_thu.py (hóa đơn xe thuê HD-X-0231).
    python -X utf8 scripts/1_ERPNext/trien_khai/k3_nghiem_thu.py
"""

import json
import os
import time
from pathlib import Path

import _moi_truong

_moi_truong.nap_env()

from du_lieu_xuong import CONG_TY  # noqa: E402
from erp_client import ERPNext, LoiERP  # noqa: E402

TT_FILE = Path(__file__).with_name("k3_nghiem_thu_trang_thai.json")
KQ_FILE = Path(__file__).with_name("k3_nghiem_thu_ket_qua.json")
CTY = CONG_TY["ten"]
VT = CONG_TY["viet_tat"]
KHO_NVL = f"Kho nguyên vật liệu - {VT}"
KHO_GH = f"Kho thử K3 giao hàng - {VT}"
KHO_KK = f"Kho thử K3 kiểm kê - {VT}"
CHI_PHI = f"Main - {VT}"
CH_LECH = f"Stock Adjustment - {VT}"
THEP = "NVL-THEP-06"
KHOA = "NVL-KHOA"
BOT_SON = "NVL-BOTSON"
MA = "LOCKER-6N"
GIA_BOM_6N = 1487544
XE_CT, XE_THUE = "XE-CONG-TY-01", "XE-THUE-CHUNG"
GHI_THAY_K2 = "Dữ liệu thử nghiệm thu K3 — thay K2 (sản xuất)"
GHI_THAY_K4 = "Dữ liệu thử nghiệm thu K3 — thay K4 (đơn mua đã duyệt)"

tt = json.loads(TT_FILE.read_text(encoding="utf-8")) if TT_FILE.exists() else {}
ket_qua = []


def luu():
    TT_FILE.write_text(json.dumps(tt, ensure_ascii=False, indent=1), encoding="utf-8")


def phien(user):
    return ERPNext(user=f"{user}@ckklt.local", password=os.environ["CKKLT_USER_PASSWORD"])


def tieu_de(s):
    print(f"\n=== {s} ===")


def so(kich_ban, muc, mong, may, chung_tu="", dung_sai=0.5):
    kieu_so = isinstance(mong, (int, float)) and isinstance(may, (int, float)) and not isinstance(mong, bool)
    khop = (abs(float(mong) - float(may)) < dung_sai) if kieu_so else mong == may
    ket_qua.append({"kb": kich_ban, "muc": muc, "mong_doi": mong, "may_ra": may, "chung_tu": chung_tu, "khop": bool(khop)})
    fm = (lambda v: f"{v:,}") if kieu_so else (lambda v: str(v))
    print(f"    [{'KHỚP' if khop else 'LỆCH'}] {muc}: mong đợi {fm(mong)} | máy {fm(may)}")


def bi_chan(ham):
    try:
        ham()
        return False, ""
    except LoiERP as e:
        return True, str(e)


def workflow(erp, doctype, ten, hanh_dong):
    doc = erp.lay(doctype, ten)
    print(f"[API] Workflow {doctype} {ten}: '{hanh_dong}' (từ '{doc.get('workflow_state')}')")
    return erp.goi_ham("frappe.model.workflow.apply_workflow", {"doc": doc, "action": hanh_dong})["message"]


def goi_ve(erp, ham, nguon, **them):
    return erp.goi_ham(ham, {"source_name": nguon, **them})["message"]


def bin_(erp, item, kho):
    r = erp.danh_sach("Bin", loc=[["item_code", "=", item], ["warehouse", "=", kho]], truong=["actual_qty", "stock_value"])
    return (r[0]["actual_qty"], r[0]["stock_value"]) if r else (0.0, 0.0)


def ton_sau(adm, voucher, item, kho):
    """Tồn sau phiếu = qty_after_transaction của dòng sổ kho (đọc lại được ở mọi lần chạy)."""
    r = adm.danh_sach("Stock Ledger Entry", loc=[["voucher_no", "=", voucher], ["item_code", "=", item], ["warehouse", "=", kho],
                                                  ["is_cancelled", "=", 0]], truong=["qty_after_transaction"])
    return r[0]["qty_after_transaction"] if r else None


def gia_tri_sle(adm, voucher, item, kho):
    r = adm.danh_sach("Stock Ledger Entry", loc=[["voucher_no", "=", voucher], ["item_code", "=", item], ["warehouse", "=", kho],
                                                  ["is_cancelled", "=", 0]], truong=["stock_value_difference"])
    return r[0]["stock_value_difference"] if r else None


def phieu_kho(adm, khoa, loai, ngay, gio, dong, ghi_chu):
    if khoa not in tt:
        tt[khoa] = adm.tao("Stock Entry", {
            "doctype": "Stock Entry", "stock_entry_type": loai, "purpose": loai, "company": CTY, "posting_date": ngay,
            "set_posting_time": 1, "posting_time": gio, "remarks": ghi_chu, "items": dong}, khoa="-")
        adm.xac_nhan("Stock Entry", tt[khoa])
        luu()
    return tt[khoa]


def kho_thu(adm, ten):
    adm.tao("Warehouse", {"warehouse_name": ten, "company": CTY, "is_group": 0, "parent_warehouse": f"All Warehouses - {VT}"},
            khoa=f"{ten} - {VT}")


def khach_thu(adm, ten):
    adm.tao("Customer", {"doctype": "Customer", "customer_name": ten, "customer_type": "Company", "customer_group": "Đại lý",
                         "territory": "All Territories"}, khoa=ten)
    if not adm.danh_sach("Address", loc=[["address_title", "=", ten]], truong=["name"]):
        adm.tao("Address", {"doctype": "Address", "address_title": ten, "address_type": "Shipping", "address_line1": "Địa chỉ giao thử (K3)",
                            "city": "Đà Nẵng", "country": "Vietnam", "links": [{"link_doctype": "Customer", "link_name": ten}]}, khoa="-")
    return adm.danh_sach("Address", loc=[["address_title", "=", ten]], truong=["name"])[0]["name"]


# ---------------------------------------------------------------- KB-1
def don_ban(kd, khoa, khach, so_luong, ngay, ngay_giao):
    if khoa not in tt:
        tt[khoa] = kd.tao("Sales Order", {
            "doctype": "Sales Order", "customer": khach, "company": CTY, "order_type": "Sales", "transaction_date": ngay,
            "delivery_date": ngay_giao, "ignore_pricing_rule": 1, "remarks": "K3 nghiệm thu: đơn thử, không thuộc dữ liệu thật",
            "items": [{"item_code": MA, "qty": so_luong, "rate": 2007000, "warehouse": KHO_GH, "delivery_date": ngay_giao,
                       "ignore_pricing_rule": 1}]}, khoa="-")
        kd.xac_nhan("Sales Order", tt[khoa])
        luu()
    return tt[khoa]


def phieu_giao_nhap(kd, khoa, don, so_luong, ngay, gio):
    if khoa not in tt:
        doc = goi_ve(kd, "erpnext.selling.doctype.sales_order.sales_order.make_delivery_note", don)
        doc.update({"posting_date": ngay, "set_posting_time": 1, "posting_time": gio})
        for d in doc["items"]:
            d["qty"] = so_luong
            d["warehouse"] = KHO_GH
        tt[khoa] = kd.tao("Delivery Note", doc, khoa="-")
        luu()
    return tt[khoa]


def xac_nhan_xuat(kd, kt, dn):
    """KD gửi yêu cầu → kế toán xác nhận điều kiện thanh toán (K1.C6–C7). Chuyến xe chỉ lập được khi phiếu ở trạng thái này."""
    d = kd.lay("Delivery Note", dn)
    if d["workflow_state"] == "CKKLT Phiếu nháp":
        workflow(kd, "Delivery Note", dn, "CKKLT Gửi yêu cầu xuất")
    d = kt.lay("Delivery Note", dn)
    if d["workflow_state"] == "CKKLT Chờ kế toán xác nhận":
        workflow(kt, "Delivery Note", dn, "CKKLT Xác nhận đủ điều kiện xuất")


def ghi_xuat(kho_, dn):
    """THỦ KHO (kho@) bấm 'Ghi xuất kho' = Submit phiếu giao (K3.C9)."""
    d = kho_.lay("Delivery Note", dn)
    if d["workflow_state"] == "CKKLT Đã xác nhận xuất":
        workflow(kho_, "Delivery Note", dn, "CKKLT Ghi xuất kho")
    return kho_.lay("Delivery Note", dn)


def chuyen_nhap(kho_, khoa, khach, dia_chi, dn, so_tu, gio, xe, lai_xe):
    if khoa in tt:
        d = kho_.lay("Delivery Trip", tt[khoa])
        if d["docstatus"] == 0 and d["delivery_stops"][0]["delivery_note"] != dn:
            d["delivery_stops"][0]["delivery_note"] = dn
            kho_._goi("PUT", f"/api/resource/Delivery%20Trip/{tt[khoa]}", {"delivery_stops": d["delivery_stops"]})
    if khoa not in tt:
        tt[khoa] = kho_.tao("Delivery Trip", {
            "doctype": "Delivery Trip", "company": CTY, "vehicle": xe, "driver": lai_xe, "departure_time": gio,
            "delivery_stops": [{"customer": khach, "address": dia_chi, "delivery_note": dn, "ckklt_so_luong": so_tu}]}, khoa="-")
        luu()
    return tt[khoa]


def chuyen_di(kho_, ten):
    """Submit chuyến, rồi tick đã giao ở từng điểm."""
    d = kho_.lay("Delivery Trip", ten)
    if d["docstatus"] == 0:
        kho_.xac_nhan("Delivery Trip", ten)
        d = kho_.lay("Delivery Trip", ten)
    if not all(s.get("visited") for s in d["delivery_stops"]):
        for s in d["delivery_stops"]:
            s["visited"] = 1
        kho_._goi("PUT", f"/api/resource/Delivery%20Trip/{ten}", {"delivery_stops": d["delivery_stops"]})
        d = kho_.lay("Delivery Trip", ten)
    return d


def bao_cao(erp, ten):
    r = erp.goi_ham("frappe.desk.query_report.run", {"report_name": ten, "filters": {}})["message"]
    return r["result"]


def dem_tep(adm, dn):
    return len(adm.danh_sach("File", loc=[["attached_to_doctype", "=", "Delivery Note"], ["attached_to_name", "=", dn]], truong=["name"]))


def dinh_kem(kho_, dn, ten_tep):
    kho_.tao("File", {"doctype": "File", "file_name": ten_tep, "attached_to_doctype": "Delivery Note", "attached_to_name": dn,
                      "content": "Biên bản giao nhận (bản thử nghiệm thu K3)", "is_private": 1}, khoa="-")


def kb1(adm, kho_, kd, kt, gd):
    tieu_de("KB-1 — Giao Đơn 1 (11–12/11) kèm chuyến xe, xe thuê Đơn 3 (02/12)")
    kb = "KB-1"
    kho_thu(adm, "Kho thử K3 giao hàng")
    khach1, khach3 = "Khách thử K3 Đơn 1", "Khách thử K3 Đơn 3"
    dc1, dc3 = khach_thu(adm, khach1), khach_thu(adm, khach3)
    lx_ct = adm.danh_sach("Driver", loc=[["full_name", "=", "Lái xe công ty (mẫu)"]], truong=["name"])[0]["name"]
    lx_thue = adm.danh_sach("Driver", loc=[["full_name", "=", "Tài xế hãng xe (mẫu)"]], truong=["name"])[0]["name"]
    phieu_kho(adm, "ton_6n_1111", "Material Receipt", "2026-11-11", "07:00:00",
              [{"item_code": MA, "qty": 98, "t_warehouse": KHO_GH, "basic_rate": GIA_BOM_6N}], GHI_THAY_K2 + ": tồn 6N đầu 11/11 = 98 (kịch bản)")
    don1 = don_ban(kd, "don1", khach1, 100, "2026-11-06", "2026-11-11")
    dn1 = phieu_giao_nhap(kd, "dn1", don1, 72, "2026-11-11", "07:45:00")
    dn2 = phieu_giao_nhap(kd, "dn2", don1, 28, "2026-11-12", "08:00:00")
    xac_nhan_xuat(kd, kt, dn1)
    xac_nhan_xuat(kd, kt, dn2)
    # 1. lịch 5 chuyến (nháp) trước ngày giao
    chuyen = [chuyen_nhap(kho_, f"ch{i}", khach1, dc1, dn, so, gio, XE_CT, lx_ct)
              for i, (dn, so, gio) in enumerate([(dn1, 24, "2026-11-11 07:30:00"), (dn1, 24, "2026-11-11 10:30:00"),
                                                 (dn1, 24, "2026-11-11 14:00:00"), (dn2, 24, "2026-11-12 08:00:00"),
                                                 (dn2, 4, "2026-11-12 13:00:00")], 1)]
    so(kb, "Số Delivery Trip nháp lập trước ngày giao", 5, len([c for c in chuyen if kho_.lay("Delivery Trip", c)["docstatus"] in (0, 1)]), ", ".join(chuyen))
    # 2. báo cáo xe còn trống
    r = [x for x in bao_cao(kho_, "CKKLT Xe còn trống") if x["xe"] == XE_CT]
    theo_ngay = {str(x["ngày"]): x for x in r}
    n11, n12 = theo_ngay.get("2026-11-11"), theo_ngay.get("2026-11-12")
    cot = ("số_chuyến", "số_tủ", "chuyến_còn_trống", "tình_trạng")
    so(kb, "Báo cáo 11/11 (xe công ty): số chuyến · số tủ · còn trống · tình trạng", [3, 72, -0.5, "Vượt"],
       [n11[c] for c in cot] if n11 else [], "CKKLT Xe còn trống")
    so(kb, "Báo cáo 12/11: số chuyến · số tủ · còn trống · tình trạng", [2, 28, 0.5, "Còn trống"],
       [n12[c] for c in cot] if n12 else [], "CKKLT Xe còn trống")
    so(kb, "Hai ngày 11–12/11: 5 chuyến so với 2 × 2,5 = 5,0 → trống", 0.0,
       (n11["chuyến_tối_đa/ngày"] + n12["chuyến_tối_đa/ngày"]) - (n11["số_chuyến"] + n12["số_chuyến"]) if n11 and n12 else None,
       "CKKLT Xe còn trống")
    so(kb, "Sales User (kinhdoanh@) mở được báo cáo xe còn trống", True, len(bao_cao(kd, "CKKLT Xe còn trống")) > 0, "CKKLT Xe còn trống")
    # M8: Sales User không tự ghi xuất
    chan, _ = bi_chan(lambda: kd.xac_nhan("Delivery Note", dn2))
    so(kb, "Kinh doanh tự Submit phiếu giao (qua REST) bị chặn — Workflow là cửa duy nhất với Sales User", True, chan, dn2)
    # 3. Submit chuyến khi phiếu giao còn nháp bị chặn (thử trên một đơn 1 tủ riêng, xóa sau khi thử)
    if "chuyen_nhap_thu" not in tt:
        don_t = don_ban(kd, "don_thu", khach1, 1, "2026-11-12", "2026-11-12")
        dn_t = phieu_giao_nhap(kd, "dn_thu", don_t, 1, "2026-11-12", "07:00:00")
        xac_nhan_xuat(kd, kt, dn_t)
        ch_t = chuyen_nhap(kho_, "ch_thu", khach1, dc1, dn_t, 1, "2026-11-12 07:00:00", XE_CT, lx_ct)
        chan, tin = bi_chan(lambda: kho_.xac_nhan("Delivery Trip", ch_t))
        adm.goi_ham("frappe.client.delete", {"doctype": "Delivery Trip", "name": ch_t})
        adm.goi_ham("frappe.client.delete", {"doctype": "Delivery Note", "name": dn_t})
        adm.goi_ham("frappe.client.cancel", {"doctype": "Sales Order", "name": don_t})
        tt["chuyen_nhap_thu"] = {"chan": chan, "tin": "draft" in tin, "dn": dn_t}
        luu()
    so(kb, "Submit chuyến khi phiếu giao còn nháp bị chặn ('should not be in draft state')", True,
       tt["chuyen_nhap_thu"]["chan"] and tt["chuyen_nhap_thu"]["tin"], tt["chuyen_nhap_thu"]["dn"])
    # 4. 11/11 ghi xuất, 3 chuyến
    ghi_xuat(kho_, dn1)
    d1 = kho_.lay("Delivery Note", dn1)
    so(kb, "Thủ kho (kho@) ghi xuất phiếu 72 tủ: trạng thái Workflow, docstatus", ["CKKLT Đã ghi xuất", 1], [d1["workflow_state"], d1["docstatus"]], dn1)
    so(kb, "Tồn 6N kho thử sau ghi xuất 11/11 (98 − 72; đọc từ dòng sổ kho của phiếu)", 26, ton_sau(adm, dn1, MA, KHO_GH), dn1)
    for c in chuyen[:3]:
        chuyen_di(kho_, c)
    if dem_tep(adm, dn1) < 3:
        for i in range(1, 4):
            dinh_kem(kho_, dn1, f"BB-chuyen-{i}.txt")
    so(kb, "3 chuyến 11/11: trạng thái", ["Completed"] * 3, [kho_.lay("Delivery Trip", c)["status"] for c in chuyen[:3]], ", ".join(chuyen[:3]))
    so(kb, "Biên bản đính kèm vào phiếu giao 11/11", 3, dem_tep(adm, dn1), dn1)
    d1 = kho_.lay("Delivery Note", dn1)
    so(kb, "Máy ghi chuyến và lái xe ngược lên phiếu giao (chuyến nào là chuyến Submit sau cùng, A1)", True,
       bool(d1.get("delivery_trip")) and bool(d1.get("driver_name")), dn1)
    # M2: 3 tủ nhập chiều 11/11
    phieu_kho(adm, "ton_6n_3tu", "Material Receipt", "2026-11-11", "17:00:00",
              [{"item_code": MA, "qty": 3, "t_warehouse": KHO_GH, "basic_rate": GIA_BOM_6N}], GHI_THAY_K2 + ": 3 tủ 6N nhập chiều 11/11 (kịch bản ghi tồn đầu 12/11 = 29)")
    so(kb, "Tồn 6N đầu 12/11 sau 3 tủ nhập trong ngày (kịch bản 29)", 29, ton_sau(adm, tt["ton_6n_3tu"], MA, KHO_GH), tt["ton_6n_3tu"])
    # 5. 12/11
    ghi_xuat(kho_, dn2)
    so(kb, "Tồn 6N sau ghi xuất 12/11 (29 − 28)", 1, ton_sau(adm, dn2, MA, KHO_GH), dn2)
    for c in chuyen[3:]:
        chuyen_di(kho_, c)
    if dem_tep(adm, dn2) < 2:
        for i in range(4, 6):
            dinh_kem(kho_, dn2, f"BB-chuyen-{i}.txt")
    so(kb, "2 chuyến 12/11: trạng thái", ["Completed"] * 2, [kho_.lay("Delivery Trip", c)["status"] for c in chuyen[3:]], ", ".join(chuyen[3:]))
    so(kb, "Phiếu giao Đơn 1: 72 + 28", 100, kho_.lay("Delivery Note", dn1)["total_qty"] + kho_.lay("Delivery Note", dn2)["total_qty"], f"{dn1}, {dn2}")
    so(kb, "Chuyến Đơn 1: 24 + 24 + 24 + 24 + 4", 100,
       sum(s["ckklt_so_luong"] for c in chuyen for s in kho_.lay("Delivery Trip", c)["delivery_stops"]), ", ".join(chuyen))
    so(kb, "Sales Order Đơn 1: per_delivered", 100, kd.lay("Sales Order", don1)["per_delivered"], don1)
    # 6. Đơn 3: xe thuê 02/12
    phieu_kho(adm, "ton_6n_1201", "Material Receipt", "2026-12-01", "07:00:00",
              [{"item_code": MA, "qty": 32, "t_warehouse": KHO_GH, "basic_rate": GIA_BOM_6N}], GHI_THAY_K2 + ": 32 tủ 6N cho Đơn 3")
    don3 = don_ban(kd, "don3", khach3, 32, "2026-11-17", "2026-12-02")
    dn3 = phieu_giao_nhap(kd, "dn3", don3, 32, "2026-12-02", "09:00:00")
    xac_nhan_xuat(kd, kt, dn3)
    xe_trip = [chuyen_nhap(kho_, "ct1", khach3, dc3, dn3, 24, "2026-12-02 08:00:00", XE_THUE, lx_thue),
               chuyen_nhap(kho_, "ct2", khach3, dc3, dn3, 8, "2026-12-02 13:00:00", XE_THUE, lx_thue)]
    ghi_xuat(kho_, dn3)
    hd = adm.danh_sach("Purchase Invoice", loc=[["bill_no", "=", "HD-X-0231"], ["docstatus", "=", 1]], truong=["name"])
    if not hd:
        raise SystemExit("Thiếu hóa đơn xe thuê HD-X-0231: chạy k4_nghiem_thu.py trước")
    for c in xe_trip:
        d = chuyen_di(kho_, c)
        if d.get("ckklt_hoa_don_xe") != hd[0]["name"]:
            kho_._goi("PUT", f"/api/resource/Delivery%20Trip/{c}", {"ckklt_hoa_don_xe": hd[0]["name"]})
    so(kb, "2 chuyến xe thuê (24 + 8): trạng thái", ["Completed"] * 2, [kho_.lay("Delivery Trip", c)["status"] for c in xe_trip], ", ".join(xe_trip))
    so(kb, "Số tủ trên 2 chuyến xe thuê", 32, sum(s["ckklt_so_luong"] for c in xe_trip for s in kho_.lay("Delivery Trip", c)["delivery_stops"]), ", ".join(xe_trip))
    hd_d = kt.lay("Purchase Invoice", hd[0]["name"])
    so(kb, "Hóa đơn xe thuê HD-X-0231: 2 chuyến × 3.000.000", 6000000, hd_d["total"], hd[0]["name"])
    so(kb, "Hóa đơn xe thuê gắn dự án Đơn 3", "PROJ-0002", hd_d["items"][0]["project"], hd[0]["name"])
    r = [x for x in bao_cao(kt, "CKKLT Chuyến xe theo đơn") if x["chuyến"] in xe_trip]
    so(kb, "Báo cáo 'Chuyến xe theo đơn' (ketoan@): 2 chuyến → dự án, tổng tủ, hóa đơn", ["PROJ-0002", 32, hd[0]["name"]],
       [r[0]["dự_án"], sum(x["số_tủ"] for x in r), r[0]["hóa_đơn_xe_thuê"]] if len(r) == 2 else [], "CKKLT Chuyến xe theo đơn")
    so(kb, "Giao dồn 30/11–04/12 (tính tay): nhu cầu − xe công ty", 2.1, round((11 - 4.4 + 8) - 5 * 2.5, 1), "tính tay")


# ---------------------------------------------------------------- KB-2
def don_mua_thay_k4(adm, khoa, ncc, item, kg, ngay, ngay_giao):
    if khoa not in tt:
        mau = adm.danh_sach("Purchase Taxes and Charges Template", loc=[["is_default", "=", 1], ["company", "=", CTY]], truong=["name"])[0]["name"]
        thue = adm.goi_ham("erpnext.controllers.accounts_controller.get_taxes_and_charges", {
            "master_doctype": "Purchase Taxes and Charges Template", "master_name": mau})["message"]
        tt[khoa] = adm.tao("Purchase Order", {
            "doctype": "Purchase Order", "supplier": ncc, "company": CTY, "transaction_date": ngay, "schedule_date": ngay_giao,
            "taxes_and_charges": mau, "taxes": thue, "remarks": GHI_THAY_K4,
            "items": [{"item_code": item, "qty": kg, "schedule_date": ngay_giao, "warehouse": KHO_NVL}]}, khoa="-")
        adm.xac_nhan("Purchase Order", tt[khoa])
        luu()
    return tt[khoa]


def phieu_nhap(kho_, khoa, po, kg, ngay):
    if khoa not in tt:
        doc = goi_ve(kho_, "erpnext.buying.doctype.purchase_order.purchase_order.make_purchase_receipt", po)
        doc.update({"posting_date": ngay, "set_posting_time": 1})
        for d in doc["items"]:
            d["qty"] = kg
            d["received_qty"] = kg
            d["stock_qty"] = kg
        tt[khoa] = kho_.tao("Purchase Receipt", doc, khoa="-")
        kho_.xac_nhan("Purchase Receipt", tt[khoa])
        luu()
    return tt[khoa]


def phieu_kiem_nghiem(qd, khoa, pr, item, ngay, trang_thai, mau, ghi_chu):
    if khoa not in tt:
        tt[khoa] = qd.tao("Quality Inspection", {
            "doctype": "Quality Inspection", "report_date": ngay, "status": trang_thai, "inspection_type": "Incoming",
            "reference_type": "Purchase Receipt", "reference_name": pr, "item_code": item, "sample_size": mau,
            "inspected_by": "quandoc@ckklt.local", "manual_inspection": 1, "remarks": ghi_chu}, khoa="-")
        qd.xac_nhan("Quality Inspection", tt[khoa])
        luu()
    return tt[khoa]


def kb2(adm, kho_, kt, qd):
    tieu_de("KB-2 — Nhập thép 06/11 có kiểm nghiệm, đổi khóa lỗi")
    kb = "KB-2"
    po = don_mua_thay_k4(adm, "po_thep", "NCC Thép tấm A", THEP, 5695, "2026-11-02", "2026-11-06")
    so(kb, "Đơn thép (thay K4): thành tiền 5.695 × 22.900", 130415500, adm.lay("Purchase Order", po)["total"], po)
    if "thep_vuot" not in tt:
        ds = {}

        def thu():
            doc = goi_ve(kho_, "erpnext.buying.doctype.purchase_order.purchase_order.make_purchase_receipt", po)
            doc.update({"posting_date": "2026-11-06", "set_posting_time": 1})
            for d in doc["items"]:
                d["qty"] = d["received_qty"] = d["stock_qty"] = 5800
            ds["ten"] = kho_.tao("Purchase Receipt", doc, khoa="-")
            kho_.xac_nhan("Purchase Receipt", ds["ten"])
        chan, tin = bi_chan(thu)
        tt["thep_vuot"] = {"chan": chan, "tin": tin[:240]}
        if ds.get("ten"):
            adm.goi_ham("frappe.client.delete", {"doctype": "Purchase Receipt", "name": ds["ten"]})
        luu()
    so(kb, "Nhận 5.800 kg (> 5.695 × 1,01 = 5.751,95) bị chặn", True, tt["thep_vuot"]["chan"], po)
    if "thep_ton_truoc" not in tt:
        tt["thep_ton_truoc"] = bin_(kho_, THEP, KHO_NVL)[0]
        luu()
    pr = phieu_nhap(kho_, "pr_thep", po, 5702, "2026-11-06")
    if "thep_ton_sau" not in tt:
        tt["thep_ton_sau"] = bin_(adm, THEP, KHO_NVL)[0]
        luu()
    pr_d = kho_.lay("Purchase Receipt", pr)
    so(kb, "Nhận 5.702 kg (≤ 5.751,95): Submit được, giá trị 5.702 × 22.900", 130575800, pr_d["total"], pr)
    so(kb, "Tồn thép kho NVL tăng đúng (đo lúc chạy lần đầu)", 5702, round(tt["thep_ton_sau"] - tt["thep_ton_truoc"], 3), pr)
    chan, _ = bi_chan(lambda: kho_.tao("Quality Inspection", {
        "doctype": "Quality Inspection", "report_date": "2026-11-06", "status": "Accepted", "inspection_type": "Incoming",
        "reference_type": "Purchase Receipt", "reference_name": pr, "item_code": THEP, "sample_size": 3,
        "inspected_by": "kho@ckklt.local", "manual_inspection": 1}, khoa="-"))
    so(kb, "Thủ kho không tạo được phiếu kiểm nghiệm (chỉ Quality Manager)", True, chan, pr)
    qi = phieu_kiem_nghiem(qd, "qi_thep", pr, THEP, "2026-11-06", "Accepted", 3, "Đo độ dày vài tấm, kiểm gỉ: đạt (số mẫu 3 là minh họa)")
    q = qd.lay("Quality Inspection", qi)
    so(kb, "Phiếu kiểm nghiệm thép (lập sau khi phiếu nhập đã Submit): trạng thái, gắn phiếu nhập", ["Accepted", pr, 1],
       [q["status"], q["reference_name"], q["docstatus"]], qi)
    # Khóa lô PN-26/1110-02
    po_k = don_mua_thay_k4(adm, "po_khoa", "NCC Phụ kiện B", KHOA, 200, "2026-11-09", "2026-11-10")
    pr_k = phieu_nhap(kho_, "pr_khoa", po_k, 200, "2026-11-10")
    qi_k = phieu_kiem_nghiem(qd, "qi_khoa", pr_k, KHOA, "2026-11-23", "Rejected", 45,
                             "Thử 45 khóa (5 lỗi phát hiện + 40 cùng thùng): 5 không đạt")
    time.sleep(6)
    q = qd.lay("Quality Inspection", qi_k)
    tb = adm.danh_sach("Notification Log", loc=[["for_user", "=", "ketoan@ckklt.local"], ["document_name", "=", qi_k]], truong=["subject"])
    so(kb, "Phiếu kiểm nghiệm khóa: Rejected, sample_size 45", ["Rejected", 45], [q["status"], q["sample_size"]], qi_k)
    so(kb, "Kế toán kiêm mua hàng nhận thông báo khóa không đạt", True, len(tb) > 0, qi_k)
    if "khoa_doi" not in tt:
        truoc = bin_(adm, KHOA, KHO_NVL)
        ret = goi_ve(kho_, "erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_return", pr_k)
        ret.update({"posting_date": "2026-11-26", "set_posting_time": 1})
        for d in ret["items"]:
            d["qty"] = -5
            d["received_qty"] = -5
            d["stock_qty"] = -5
        ten_ret = kho_.tao("Purchase Receipt", ret, khoa="-")
        kho_.xac_nhan("Purchase Receipt", ten_ret)
        giua = bin_(adm, KHOA, KHO_NVL)
        ten_moi = None
        try:
            doc = goi_ve(kho_, "erpnext.buying.doctype.purchase_order.purchase_order.make_purchase_receipt", po_k)
            if doc.get("items"):
                doc.update({"posting_date": "2026-11-26", "set_posting_time": 1})
                for d in doc["items"]:
                    d["qty"] = d["received_qty"] = d["stock_qty"] = 5
                ten_moi = kho_.tao("Purchase Receipt", doc, khoa="-")
                kho_.xac_nhan("Purchase Receipt", ten_moi)
        except LoiERP as e:
            ten_moi = f"LỖI {str(e)[:200]}"
        sau = bin_(adm, KHOA, KHO_NVL)
        tt["khoa_doi"] = {"truoc": truoc, "giua": giua, "sau": sau, "tra": ten_ret, "doi": ten_moi}
        luu()
    k = tt["khoa_doi"]
    so(kb, "Trả hàng 5 khóa: tồn giảm", -5, k["giua"][0] - k["truoc"][0], k["tra"])
    so(kb, "Phiếu nhập đổi 5 khóa: tồn tăng", 5, k["sau"][0] - k["giua"][0], str(k["doi"]))
    gia_ra, gia_vao = gia_tri_sle(adm, k["tra"], KHOA, KHO_NVL), gia_tri_sle(adm, k["doi"], KHOA, KHO_NVL)
    so(kb, "Giá trị sổ kho: trả 5 khóa ra −225.000 (5 × 45.000), nhập đổi vào +225.000", [-225000, 225000], [gia_ra, gia_vao], f"{k['tra']}, {k['doi']}")
    so(kb, "Sau đổi hàng: tồn thay đổi 0 và giá trị thay đổi 0", [0, 0], [k["sau"][0] - k["truoc"][0], (gia_ra or 0) + (gia_vao or 0)], k["tra"])
    # mẫu in
    html = kho_.goi_ham("frappe.www.printview.get_html_and_style", {"doc": "Purchase Receipt", "name": pr,
                                                                   "print_format": "CKKLT 01-VT Phiếu nhập kho"})["message"]["html"]
    so(kb, "Mẫu 01-VT ra đủ tiêu đề, NCC, 5.702", True, all(s in html for s in ("PHIẾU NHẬP KHO (01-VT)", "NCC Thép tấm A", "5,702")), pr)
    # mã MISA duy nhất
    ma_cu = kho_.lay("Item", KHOA).get("ckklt_ma_misa") or ""  # trả lại mã cũ: để trống thì Excel xuất vật tư (K9) có dòng thiếu mã MISA
    kho_._goi("PUT", f"/api/resource/Item/{KHOA}", {"ckklt_ma_misa": "K3-THU-MISA"})
    chan, _ = bi_chan(lambda: kho_._goi("PUT", "/api/resource/Item/NVL-BANLE", {"ckklt_ma_misa": "K3-THU-MISA"}))
    kho_._goi("PUT", f"/api/resource/Item/{KHOA}", {"ckklt_ma_misa": ma_cu})
    so(kb, "Mã MISA trùng giữa hai vật tư bị chặn (thủ kho nhập, Item Manager)", True, chan, f"{KHOA}, NVL-BANLE")


# ---------------------------------------------------------------- KB-3
def kb3(adm, kho_, gd, kt):
    tieu_de("KB-3 — Kiểm kê cuối tháng 11 (30/11)")
    kb = "KB-3"
    kho_thu(adm, "Kho thử K3 kiểm kê")
    so_sach = [(THEP, 9412, 22900), (BOT_SON, 350, 70000), (MA, 80, 1000000), ("LOCKER-4N", 35, 1000000), ("LOCKER-3N", 21, 1000000),
               ("LOCKER-6V", 14, 1000000), ("LOCKER-1T", 8, 1000000), ("LOCKER-2K", 46, 1000000)]
    phieu_kho(adm, "ton_kk", "Material Receipt", "2026-11-30", "07:00:00",
              [{"item_code": m, "qty": q, "t_warehouse": KHO_KK, "basic_rate": g} for m, q, g in so_sach],
              "Dữ liệu thử nghiệm thu K3 — sổ đầu kiểm kê (thép 9.412 kg, bột sơn 350 kg = 14 thùng, thành phẩm 204; giá thành phẩm 1.000.000 là minh họa)")
    dem = {THEP: 9325, BOT_SON: 337.5, MA: 80, "LOCKER-4N": 35, "LOCKER-3N": 21, "LOCKER-6V": 13, "LOCKER-1T": 7, "LOCKER-2K": 46}
    if "kk" not in tt:
        tt["kk"] = kho_.tao("Stock Reconciliation", {
            "doctype": "Stock Reconciliation", "purpose": "Stock Reconciliation", "company": CTY, "posting_date": "2026-11-30",
            "set_posting_time": 1, "posting_time": "17:00:00", "expense_account": CH_LECH, "cost_center": CHI_PHI,
            "remarks": "Kế toán chứng kiến; quản đốc xác nhận phần dở dang (số liệu thử nghiệm thu K3)",
            "items": [{"item_code": m, "warehouse": KHO_KK, "qty": dem[m], "valuation_rate": g} for m, q, g in so_sach]}, khoa="-")
        luu()
    kk = kho_.lay("Stock Reconciliation", tt["kk"])
    chenh = {d["item_code"]: d for d in kk["items"]}

    def lech(ma):
        return float(chenh[ma]["quantity_difference"]) if ma in chenh else 0.0
    so(kb, "Thép: chênh lệch (kg)", -87, lech(THEP), tt["kk"])
    so(kb, "Bột sơn: chênh lệch (kg) = −0,5 thùng × 25", -12.5, lech(BOT_SON), tt["kk"])
    tp = [m for m in dem if m.startswith("LOCKER")]
    so(kb, "Thành phẩm: tổng chênh lệch (6V −1, 1T −1)", -2, sum(lech(m) for m in tp), tt["kk"])
    so(kb, "Thành phẩm: 6V và 1T", [-1, -1], [lech("LOCKER-6V"), lech("LOCKER-1T")], tt["kk"])
    so(kb, "Dòng không lệch (6N, 4N, 3N, 2K) máy bỏ khỏi phiếu: số dòng còn lại (thép, bột sơn, 6V, 1T)", 4, len(kk["items"]), tt["kk"])
    so(kb, "Giá trị vật tư lệch (minh họa): −87 × 22.900 − 12,5 × 70.000", -2867300,
       float(chenh[THEP]["amount_difference"]) + float(chenh[BOT_SON]["amount_difference"]), tt["kk"])
    chan, _ = bi_chan(lambda: kho_.xac_nhan("Stock Reconciliation", tt["kk"]))
    so(kb, "Thủ kho tự Submit phiếu kiểm kê (qua REST) bị chặn", True, chan, tt["kk"])
    if kk["workflow_state"] in (None, "", "CKKLT Kiểm kê nháp"):
        workflow(kho_, "Stock Reconciliation", tt["kk"], "CKKLT Gửi giám đốc xử lý chênh lệch")
    if "kk_truoc" not in tt:
        tt["kk_truoc"] = bin_(adm, THEP, KHO_KK)[0]
        luu()
    so(kb, "Trước giám đốc duyệt: tồn thép trong máy vẫn 9.412 (đo lúc chạy lần đầu)", 9412, tt["kk_truoc"], tt["kk"])
    if gd.lay("Stock Reconciliation", tt["kk"])["docstatus"] == 0:
        workflow(gd, "Stock Reconciliation", tt["kk"], "CKKLT Điều chỉnh tồn theo số đếm")
    so(kb, "Sau giám đốc duyệt (Submit): tồn thép = số đếm 9.325", 9325, bin_(adm, THEP, KHO_KK)[0], tt["kk"])
    so(kb, "Sau duyệt: tồn bột sơn 337,5 kg; thành phẩm 6V 13, 1T 7", [337.5, 13, 7],
       [bin_(adm, BOT_SON, KHO_KK)[0], bin_(adm, "LOCKER-6V", KHO_KK)[0], bin_(adm, "LOCKER-1T", KHO_KK)[0]], tt["kk"])
    html = kho_.goi_ham("frappe.www.printview.get_html_and_style", {"doc": "Stock Reconciliation", "name": tt["kk"],
                                                                   "print_format": "CKKLT 05-VT Biên bản kiểm kê"})["message"]["html"]
    so(kb, "Mẫu 05-VT ra đủ tiêu đề và số đếm thép 9,325", True, all(s in html for s in ("BIÊN BẢN KIỂM KÊ (05-VT)", "9,325")), tt["kk"])
    html = kho_.goi_ham("frappe.www.printview.get_html_and_style", {"doc": "Delivery Note", "name": tt["dn1"],
                                                                   "print_format": "CKKLT 02-VT Phiếu xuất kho"})["message"]["html"]
    so(kb, "Mẫu 02-VT ra đủ tiêu đề và khách", True, all(s in html for s in ("PHIẾU XUẤT KHO (02-VT)", "Khách thử K3 Đơn 1")), tt["dn1"])


def main():
    adm = ERPNext()
    kho_, kd, kt, gd, qd = phien("kho"), phien("kinhdoanh"), phien("ketoan"), phien("giamdoc"), phien("quandoc")
    kb1(adm, kho_, kd, kt, gd)
    kb2(adm, kho_, kt, qd)
    kb3(adm, kho_, gd, kt)
    khop = sum(1 for k in ket_qua if k["khop"])
    print(f"\n=== TỔNG: {khop}/{len(ket_qua)} mục khớp ===")
    for k in ket_qua:
        if not k["khop"]:
            print(f"  LỆCH: [{k['kb']}] {k['muc']}: mong đợi {k['mong_doi']} | máy {k['may_ra']}")
    KQ_FILE.write_text(json.dumps(ket_qua, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
