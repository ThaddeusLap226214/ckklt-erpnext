"""Hoàn thành sản xuất: xuất vật tư ra xưởng → nhập thành phẩm, cho cả 3 cấp BOM.

Mỗi lệnh sản xuất đi qua 2 phiếu kho (Stock Entry):
  1. Material Transfer for Manufacture — chuyển vật tư từ kho NVL sang kho sản phẩm dở dang
  2. Manufacture — trừ vật tư, nhập thành phẩm, đồng thời tính giá thành

Làm từ dưới lên: cánh cửa → cụm thân → tủ hoàn chỉnh.

    python scripts/hoan_thanh_san_xuat.py
"""

from datetime import datetime, timedelta

from erp_client import ERPNext

THU_TU = ["CANH-01", "THAN-01", "LOCKER-6N"]


def phieu_kho(erp, ten_wo, muc_dich, so_luong, kho_nguon,
              chi_phi_gio_may_1_don_vi=0, tai_khoan_chi_phi=None):
    kq = erp.goi_ham(
        "erpnext.manufacturing.doctype.work_order.work_order.make_stock_entry",
        {"work_order_id": ten_wo, "purpose": muc_dich, "qty": so_luong},
    )
    doc = kq["message"]
    if not doc.get("items"):
        print(f"    (không còn gì để {muc_dich.lower()} — đã làm ở lần chạy trước)")
        return None
    doc["docstatus"] = 0
    # Hàm sinh phiếu lấy kho mặc định của hệ thống ("Stores"), phải sửa về kho của xưởng
    # Mỗi vật tư lấy ở kho của nó: bán thành phẩm ở kho bán thành phẩm, còn lại ở kho NVL
    for d in doc.get("items", []):
        if d.get("s_warehouse"):
            d["s_warehouse"] = kho_nguon(d["item_code"]) if callable(kho_nguon) else kho_nguon
    if not callable(kho_nguon):
        doc["from_warehouse"] = kho_nguon

    # Sửa dòng chi phí giờ máy: ERPNext lấy TỔNG chi phí thực tế của lệnh sản xuất rồi
    # nhân tiếp với số lượng (erpnext/manufacturing/doctype/bom/bom.py, get_additional_costs),
    # nên con số bị thổi lên gấp `qty` lần. Ở đây đặt lại đúng: chi phí một đơn vị × số làm ra.
    for c in doc.get("additional_costs", []):
        if c.get("has_operating_cost"):
            c["amount"] = round(chi_phi_gio_may_1_don_vi * so_luong)
            c["base_amount"] = c["amount"]
            c["expense_account"] = tai_khoan_chi_phi
    ten = erp.tao("Stock Entry", doc)
    erp.xac_nhan("Stock Entry", ten)
    return ten


def hoan_thanh_job_card(erp, ten_wo, so_luong, lich_may):
    """Ghi nhận giờ máy và số lượng đạt trên từng phiếu công đoạn, rồi xác nhận.

    Ngoài xưởng đây là lúc thợ bấm bắt đầu / kết thúc trên tablet. ERPNext bắt buộc
    làm xong bước này mới cho nhập kho thành phẩm.

    `lich_may` là mốc rảnh gần nhất của từng trạm máy: một máy không thể chạy hai phiếu
    cùng lúc, nên phải xếp nối tiếp — chính là ràng buộc năng lực sản xuất.
    """
    ds = erp.danh_sach(
        "Job Card",
        loc=[["work_order", "=", ten_wo], ["docstatus", "=", 0]],
        truong=["name", "operation", "workstation", "expected_start_date", "expected_end_date"],
        gioi_han=50,
    )
    for jc in sorted(ds, key=lambda x: x["expected_start_date"]):
        bat_dau_dk = datetime.fromisoformat(jc["expected_start_date"])
        ket_thuc_dk = datetime.fromisoformat(jc["expected_end_date"])
        keo_dai = ket_thuc_dk - bat_dau_dk
        tram = jc["workstation"]
        bat_dau = max(bat_dau_dk, lich_may.get(tram, bat_dau_dk))
        ket_thuc = bat_dau + keo_dai
        lich_may[tram] = ket_thuc + timedelta(minutes=10)

        erp.cap_nhat(
            "Job Card",
            jc["name"],
            {
                "time_logs": [
                    {
                        "from_time": bat_dau.strftime("%Y-%m-%d %H:%M:%S"),
                        "to_time": ket_thuc.strftime("%Y-%m-%d %H:%M:%S"),
                        "completed_qty": so_luong,
                    }
                ]
            },
        )
        erp.xac_nhan("Job Card", jc["name"])
        print(f"    ⑧ Xong {jc['operation']} trên {tram}: {bat_dau:%d/%m %H:%M} → {ket_thuc:%d/%m %H:%M}")


def main():
    erp = ERPNext()
    viet_tat = erp.lay("Company", "Cơ khí Kim loại tấm")["abbr"]
    kho_nvl = f"Kho nguyên vật liệu - {viet_tat}"
    kho_btp = f"Kho bán thành phẩm - {viet_tat}"
    kho_wip = f"Kho sản phẩm dở dang - {viet_tat}"
    # Mốc rảnh của từng máy: lấy sau toàn bộ lịch dự kiến đã xếp cho máy đó, vì ERPNext
    # không cho hai phiếu công đoạn chồng giờ trên cùng một trạm máy.
    tai_khoan_chi_phi = f"Expenses Included In Valuation - {viet_tat}"
    lich_may = {}
    for jc in erp.danh_sach(
        "Job Card",
        truong=["workstation", "expected_end_date", "actual_end_date"],
        gioi_han=100,
    ):
        tram = jc["workstation"]
        for moc in (jc["expected_end_date"], jc.get("actual_end_date")):
            if not moc:
                continue
            ket = datetime.fromisoformat(moc) + timedelta(minutes=10)
            if ket > lich_may.get(tram, ket - timedelta(days=999)):
                lich_may[tram] = ket
    wos = {
        w["production_item"]: w
        for w in erp.danh_sach(
            "Work Order",
            loc=[["docstatus", "=", 1]],
            truong=["name", "production_item", "qty", "produced_qty", "status"],
        )
    }

    for ma in THU_TU:
        wo = wos.get(ma)
        if not wo:
            print(f"!! Không thấy lệnh sản xuất cho {ma}")
            continue
        con_lai = wo["qty"] - wo["produced_qty"]
        if con_lai <= 0:
            print(f"[API] {ma}: đã sản xuất đủ {wo['qty']}, bỏ qua")
            continue

        # Tủ hoàn chỉnh: cụm thân và cánh cửa lấy ở kho bán thành phẩm, phụ kiện ở kho NVL
        if ma == "LOCKER-6N":
            kho_xuat = lambda mv: kho_btp if mv in ("THAN-01", "CANH-01") else kho_nvl  # noqa: E731
        else:
            kho_xuat = kho_nvl

        print(f"\n=== {ma} — lệnh {wo['name']}, làm {con_lai:.0f} cái ===")
        print("⑦ Xuất vật tư ra xưởng (Material Transfer for Manufacture)")
        phieu_kho(erp, wo["name"], "Material Transfer for Manufacture", con_lai, kho_xuat)
        print("⑧ Hoàn thành các phiếu công đoạn (Job Card)")
        hoan_thanh_job_card(erp, wo["name"], con_lai, lich_may)
        print("⑨ Nhập thành phẩm (Manufacture) — hệ thống tự tính giá thành")
        chi_tiet_wo = erp.lay("Work Order", wo["name"])
        chi_phi_1_cai = chi_tiet_wo["planned_operating_cost"] / chi_tiet_wo["qty"]
        ten_se = phieu_kho(
            erp, wo["name"], "Manufacture", con_lai, kho_wip, chi_phi_1_cai, tai_khoan_chi_phi
        )
        if not ten_se:
            continue
        se = erp.lay("Stock Entry", ten_se)
        print(f"    Tổng giá trị phiếu: {se['total_outgoing_value']:,.0f} đ")
        for d in se["items"]:
            chieu = "xuất" if d.get("s_warehouse") else "nhập"
            print(f"      {chieu} {d['item_code']:12s} {d['qty']:>9.2f} {d['uom']:4s}"
                  f" | {d['amount']:>14,.0f} đ")

    print("\n=== Tồn kho sau sản xuất ===")
    for b in erp.danh_sach(
        "Bin",
        loc=[["actual_qty", "!=", 0]],
        truong=["item_code", "warehouse", "actual_qty", "stock_uom", "stock_value"],
        gioi_han=50,
    ):
        print(f"  {b['item_code']:12s} {b['actual_qty']:>10.2f} {b['stock_uom']:4s}"
              f" | {b['warehouse']:34s} | {b['stock_value']:>16,.0f} đ")


if __name__ == "__main__":
    main()
