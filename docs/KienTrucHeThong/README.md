# Kiến trúc hệ thống CKKLT — bản đồ thư mục

Thiết kế hệ thống thông tin cho xưởng tủ locker CKKLT, đi theo trình tự: **1. Hiện trạng → 2. Nhu cầu → 3. Kiến trúc tổng thể → 6. Từng module → 7–8. Nền tảng Frappe / ERPNext**.
Mọi file ở đây là bản đang dùng.

## Cần việc gì → mở file nào

| Cần | Mở |
|---|---|
| Doanh nghiệp là ai, quy mô, tiền, chỗ vướng | `1_KhaoSat/BucTranh_DoanhNghiep/BucTranh_DoanhNghiep.md` |
| Chi tiết 7 mẫu tủ (cấu tạo, định mức, giá, lãi, hình) | `1_KhaoSat/BucTranh_DoanhNghiep/SanPham_ChiTiet.md` (+ `hinh/`) |
| Người, máy, lương, chi phí | `1_KhaoSat/BucTranh_DoanhNghiep/NguonLuc_ChiTiet.md` |
| Một con số lấy từ đâu (Nguồn [n] / Giả định Gn) | `1_KhaoSat/BucTranh_DoanhNghiep/NguonThamKhao.md` |
| Mục lục tài liệu, chứng từ | `1_KhaoSat/MucLuc_TaiLieu_ChungTu.md` |
| Giấy tờ, chỗ vướng, khâu "Ổn", trường dữ liệu, kịch bản tháng 11 | `1_KhaoSat/BoChungTu/` (`BoChungTu.md`, `TruongDuLieu.md`, `KichBan_Thang11.md`) |
| Nhu cầu, yêu cầu con, ngân sách | `2_YeuCau/NhuCau.md` |
| Vấn đề → nhận định → 43 khâu → 10 khối K1–K10 → sơ đồ tổng thể | `3_KienTruc/KienTruc_TongThe.md` (hình `3_KienTruc/hinh/SoDo_TongThe.png`) |
| Từng module: nghiệp vụ → tin học hóa → ánh xạ DocType | `6_Module/` (`K7_SanPham_GiaThanh_Lai.md`, `K5_May_BaoTri.md`) |
| Kiến trúc Frappe (3 sơ đồ) | `7_Frappe/BaoCao_KienTruc_Frappe_3SoDo.md` (+ `.pdf`, `hinh/`) |
| Danh sách module lõi ERPNext v16.35.0, số DocType | `8_ERPNext/ERPNext_ModuleLoi.md` |
| Báo cáo từng bước | `9_BaoCao/` |
| Slide trình bày 27/10 | `5_TrinhBay/` |
| Số tính bằng script | `../../scripts/2_MoHinh_DoanhNghiep/` (kết quả `ketqua/`) |

Đường dẫn dạng `repo/erpnext/...` trong các file là đường dẫn **bên trong mã nguồn ERPNext tag v16.35.0**
(`git clone --branch v16.35.0 https://github.com/frappe/erpnext`), không nằm trong repo này.

```
KienTrucHeThong/
├── 1_KhaoSat/      BƯỚC 1 — hiện trạng: BucTranh_DoanhNghiep/ · BoChungTu/
├── 2_YeuCau/       BƯỚC 2 — nhu cầu
├── 3_KienTruc/     BƯỚC 3 — kiến trúc tổng thể + hình
├── 5_TrinhBay/     slide
├── 6_Module/       thiết kế từng khối K1–K10
├── 7_Frappe/       kiến trúc Frappe (đã nộp 10/11)
├── 8_ERPNext/      module lõi ERPNext
└── 9_BaoCao/       báo cáo từng bước
```
