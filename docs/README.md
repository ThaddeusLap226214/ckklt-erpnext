# Tài liệu thiết kế và triển khai HTTT cho xưởng CKKLT — bản đồ

Đi theo đúng trình tự: **hồ sơ doanh nghiệp → kiến trúc tổng thể → từng module (phân rã → nghiệp vụ → tin học hóa → luồng chứng từ) → triển khai trên ERPNext → trình bày**.
Mọi file ở đây là bản đang dùng. Bản cũ không nằm trong repo.

## Cần gì → mở file nào

| Cần | Mở |
|---|---|
| Doanh nghiệp là ai, quy mô, tiền, chỗ vướng | `1-ho-so-doanh-nghiep/BucTranh_DoanhNghiep/BucTranh_DoanhNghiep.md` |
| 7 mẫu tủ (cấu tạo, định mức, giá, lãi, hình) | `1-ho-so-doanh-nghiep/BucTranh_DoanhNghiep/SanPham_ChiTiet.md` (+ `hinh/`) |
| Định mức vật tư (BOM 3 cấp) + phút 7 công đoạn cho đủ 7 mẫu (bổ sung 09/12, giả định G33–G51) | `1-ho-so-doanh-nghiep/BucTranh_DoanhNghiep/DinhMuc_CongDoan_7Mau.md` |
| Người, máy, lương, chi phí | `1-ho-so-doanh-nghiep/BucTranh_DoanhNghiep/NguonLuc_ChiTiet.md` |
| Một con số lấy từ đâu (Nguồn [n] / Giả định Gn) | `1-ho-so-doanh-nghiep/BucTranh_DoanhNghiep/NguonThamKhao.md` |
| 73 giấy tờ: ai lập, chuyển cho ai, trường dữ liệu, kịch bản tháng 11 | `1-ho-so-doanh-nghiep/MucLuc_TaiLieu_ChungTu.md` · `1-ho-so-doanh-nghiep/BoChungTu/` |
| 5 nhu cầu, 14 yêu cầu con, ngân sách | `1-ho-so-doanh-nghiep/NhuCau.md` |
| Vấn đề → 43 khâu → 10 khối K1–K10 → sơ đồ tổng thể | `2-kien-truc-tong-the/KienTruc_TongThe.md` (hình `2-kien-truc-tong-the/hinh/`) |
| Module lõi ERPNext; module nào dùng / bỏ (fit-gap thô) | `2-kien-truc-tong-the/ERPNext_ModuleLoi.md` · `2-kien-truc-tong-the/FIT-GAP.md` |
| **Quy trình làm từng module, quy ước, cổng kiểm** | `3-module/README.md` |
| Thiết kế từng khối (① phân rã · ② nghiệp vụ · ③ tin học hóa · ④ luồng chứng từ) | `3-module/K?-…/thiet-ke.md` |
| Triển khai từng khối trên ERPNext (cấu hình gì, chạy thử ra sao) | `3-module/K?-…/trien-khai.md` |
| Truy vết: giấy tờ / yêu cầu con → việc con → DocType (sinh tự động) | `3-module/TRUY-VET.md` |
| Ánh xạ nghiệp vụ → DocType toàn hệ thống, kịch bản demo, nhật ký thao tác | `4-trien-khai/` |
| Slide, báo cáo giai đoạn | `5-trinh-bay/` |
| Kiến trúc Frappe (3 sơ đồ đã nộp 10/11), kế hoạch cũ | `tham-khao/` |

```
docs/
├── 1-ho-so-doanh-nghiep/   hiện trạng + nhu cầu: bức tranh, bộ chứng từ, kịch bản tháng 11
├── 2-kien-truc-tong-the/   43 khâu → 10 khối, sơ đồ, module lõi ERPNext, fit-gap thô
├── 3-module/               mỗi khối một thư mục: thiet-ke.md + trien-khai.md; TRUY-VET.md
├── 4-trien-khai/           chung cho cả hệ thống: ánh xạ DocType, kịch bản demo, nhật ký, báo cáo chạy
├── 5-trinh-bay/            slide, báo cáo giai đoạn
└── tham-khao/              kiến trúc Frappe, kế hoạch cũ (NguonDuLieu_MasterData.md là số cũ — đã thay)
```

Đường dẫn dạng `repo/erpnext/...` trong các file là đường dẫn **bên trong mã nguồn ERPNext tag v16.35.0**
(`git clone --branch v16.35.0 https://github.com/frappe/erpnext`), không nằm trong repo này.
Số tính bằng script: `../scripts/2_MoHinh_DoanhNghiep/` (kết quả `ketqua/`). Script kiểm truy vết: `../scripts/5_KiemTra/kiem_truy_vet.py`.
