# Thư mục script

| Thư mục | Script | Làm gì | Chạy | Ra |
|---|---|---|---|---|
| `1_ERPNext/` | `erp_client.py` | Lớp gọi REST API của ERPNext (đăng nhập, tạo, sửa chứng từ) | (được script khác import) | — |
| | `du_lieu_xuong.py` | Dữ liệu nền xưởng (số mới 04/12): công ty, vật tư, 7 mẫu tủ, BOM 3 cấp 6N, trạm, công đoạn, giá, khách, nhà cung cấp | (import) | — |
| | `chay_setup_wizard.py` · `nap_du_lieu.py` · `kiem_tra_bom.py` | Chạy Setup Wizard, nạp dữ liệu nền, kiểm BOM (100 tủ → 600 cánh, giá thành) | xem `dev/README.md` mục "Làm việc hằng ngày" (ERPNext dev ở `localhost:8100`) | Dữ liệu trong ERPNext; nhật ký `docs/4-trien-khai/NhatKy_ThucHien.md` |
| | `cau_hinh_ckklt.py` · `cap_nhat_gia_thanh.py` · `chay_luong_mvp.py` · `don_dep_mvp.py` | Luồng MVP đơn gấp 100 tủ 6N: cấu hình (Custom Field, Workflow, Pricing Rule, user mẫu, báo cáo) · giá thành đầy đủ 6N · chạy báo giá → thu tiền → lãi thực · hủy chứng từ để chạy lại | xem `docs/4-trien-khai/BAO-CAO-LuongMVP.md` mục "Chạy lại" (cần `ERP_PASSWORD`, `CKKLT_USER_PASSWORD`) | Dữ liệu trong ERPNext; `docs/4-trien-khai/BAO-CAO-LuongMVP.md` |
| | `mua_hang.py` · `chay_mrp.py` · `hoan_thanh_san_xuat.py` | Vòng đời đơn 100 tủ bản giữa kỳ (27/09) — **cũ**, chưa sửa theo số mới | — | — |
| | `dem_doctype_theo_module.py` · `so_ma_container_voi_repo.py` | Đếm DocType theo module; so mã trong container với bản clone ERPNext | cần bản clone ERPNext v16.35.0 | `kq_dem_doctype.md` |
| `2_MoHinh_DoanhNghiep/` | `mo_hinh_quy_mo.py` | Mô hình quy mô xưởng: tải trạm, máy, người, chi phí, lãi, vốn | `python mo_hinh_quy_mo.py` (trong thư mục đó) | `ketqua/kq_80-20_6N-2K.md` |
| | `lai_tung_mau.py` | Lãi ước tính từng mẫu tủ | `python lai_tung_mau.py` | `ketqua/kq_lai_tung_mau.md` |
| | `giam_doc_nhin_dn.py` | Góc giám đốc: thu chi tháng, vốn | `python giam_doc_nhin_dn.py` | `ketqua/kq_giam_doc_nhin_dn.md` |
| | `dong_tien_tong_the.py` | Dòng tiền 10 năm, độ nhạy | `python dong_tien_tong_the.py` | `ketqua/kq_dong_tien_80-20.md` |
| `3_VeHinh/` | `ve_sodo_tongthe.py` | Sơ đồ kiến trúc tổng thể | `python -X utf8 ve_sodo_tongthe.py` (trong `3_VeHinh/`) | `docs/2-kien-truc-tong-the/hinh/` |
| | `ve_frappe_*.py` · `xuat_pdf_frappe.py` | 3 sơ đồ Frappe + PDF | | `docs/tham-khao/frappe/` |
| | `ve_banve_locker6n.py` | Bản vẽ khai triển tủ 6N | | `TaiLieu_MRP_Locker/02_SanPham/` |

Số đang chốt: 80% làm sẵn (6N đại diện) / 20% dự án (2K), 52,5 tủ/ngày, 47 người, 19 máy.
Bốn script trong `2_MoHinh_DoanhNghiep/` import lẫn nhau → chạy **từ trong thư mục đó**.
