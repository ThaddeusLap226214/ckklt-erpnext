# Thư mục script — đọc file này trước (sắp xếp 26/10/2026)

Quy ước như thư mục tài liệu: file nằm ngay trong thư mục con = **bản đang dùng**; `_cu/` = bản cũ, chỉ giữ để đối chiếu.

| Thư mục | Script | Làm gì | Chạy | Ra |
|---|---|---|---|---|
| `1_ERPNext/` | `erp_client.py` | Lớp gọi REST API của ERPNext (đăng nhập, tạo, sửa chứng từ) | (được các script khác import) | — |
| | `du_lieu_xuong.py` | Dữ liệu nền xưởng: công ty, vật tư, nhà cung cấp, khách, giá | (import) | — |
| | `chay_setup_wizard.py` · `nap_du_lieu.py` · `mua_hang.py` · `chay_mrp.py` · `hoan_thanh_san_xuat.py` | Dựng site, nạp dữ liệu, mua hàng, chạy MRP, hoàn thành sản xuất — vòng đời đơn 100 tủ ngày 27/09 | `python 1_ERPNext/<script>.py` (ERPNext phải đang chạy ở localhost:8080) | Dữ liệu trong ERPNext; nhật ký `docs/NhatKy_ThucHien.md` |
| `2_MoHinh_DoanhNghiep/` | `mo_hinh_quy_mo.py` | **Mô hình quy mô xưởng**: tải trạm, máy, người, chi phí, lãi, vốn. Tham số ở khối đầu file (`MAU_2`, `CO_CAU_SP`, `TY_LE_GIA_BAN`…) | `python mo_hinh_quy_mo.py` | `ketqua/kq_80-20_6N-2K.md` |
| | `lai_tung_mau.py` | Lãi ước tính từng mẫu tủ (12 mẫu) | `python lai_tung_mau.py` | `ketqua/kq_lai_tung_mau.md` |
| | `giam_doc_nhin_dn.py` | Góc giám đốc: thu chi tháng, tiền đang nằm ở đâu, vốn ban đầu (doanh nghiệp đã chạy 4 năm, vay 30%) | `python giam_doc_nhin_dn.py` | `ketqua/kq_giam_doc_nhin_dn.md` |
| | `dong_tien_tong_the.py` | Dòng tiền 10 năm từ lúc mở xưởng, vay 30%, độ nhạy | `python dong_tien_tong_the.py` | `ketqua/kq_dong_tien_80-20.md` |
| | `_cu/` | Bản sao lưu mô hình trước mỗi lần sửa lớn (26/10) và kết quả các phiên bản đã bỏ (thép tấm, 18N 70/30) | — | — |
| `3_VeHinh/` | **`ve_sodo_tongthe.py`** | **Sơ đồ kiến trúc tổng thể bản hiện hành (27/10)** | `python -X utf8 ve_sodo_tongthe.py` (trong `3_VeHinh/`) | `docs/KienTrucHeThong/3_KienTruc/hinh/SoDo_TongThe.{svg,drawio,png}` |
| | `ve_sodo_tongquan.py` · `ve_sodo_chitiet.py` · `ve_sodo_trienkhai.py` | Vẽ sơ đồ kiến trúc, triển khai bản 06–20/10 (.svg, .drawio) — **cũ**: đường dẫn ra trỏ `4_SoDo/` đã chuyển 27/10 vào `docs/KienTrucHeThong/_cu/3_KienTruc_06-20-10/4_SoDo/`; viết lại ở bước 3 | — | — |
| | `ve_banve_locker6n.py` | Bản vẽ khai triển tủ 6N | | `TaiLieu_MRP_Locker/02_SanPham/` |
| `4_Slide/` | `chot_slide_20-10.py` | Ghép bộ slide chốt 20/10 — **cũ**: `5_TrinhBay/` đã chuyển 27/10 vào `docs/KienTrucHeThong/_cu/3_KienTruc_06-20-10/5_TrinhBay/` | — | — |
| | `_cu/` | Script slide 12–13/10 (`chot_slide.py`, `ghep_slide.py`, `cat_anh_trinhbay.py`) | — | `docs/KienTrucHeThong/5_TrinhBay/_cu/` |

**Chạy lại 27/10** (bỏ IT thuê ngoài, `QUAN_LY`): lãi sau thuế 73,0 · tiền dư 97,4 tr/tháng; bản trước ở `2_MoHinh_DoanhNghiep/_cu/truoc_bo_IT_27-10/`.
**Phiên bản số đang chốt (26/10):** 80% làm sẵn (6N đại diện) / 20% dự án (2K), 52,5 tủ/ngày, 47 người, 19 máy, giá bán 6N 88% / mẫu khác 85% niêm yết Hòa Phát,
thép cắt đúng khổ, sân bãi thuê riêng. Bức tranh doanh nghiệp: `docs/KienTrucHeThong/1_KhaoSat/BucTranh_DoanhNghiep/BucTranh_DoanhNghiep.md`.
Bốn script trong `2_MoHinh_DoanhNghiep/` import lẫn nhau → chạy **từ trong thư mục đó**.
