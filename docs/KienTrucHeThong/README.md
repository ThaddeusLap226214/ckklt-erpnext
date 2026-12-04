# Thư mục Kiến trúc hệ thống — đọc file này trước (sắp xếp lại 27/10/2026)

**Quy ước:** ngoài `_cu/` chỉ có **bản hiện hành** (bàn và duyệt 26–27/10). **Mọi bản cũ** ở **một chỗ** `_cu/` — **không đọc khi làm việc**.

Quy trình: **1. Hiện trạng ✅ → 2. Nhu cầu ✅ → 3. Sơ đồ tổng thể ✅ → 4. Sơ đồ triển khai + chi phí → 5. Trình bày.**

## Cần việc gì → mở file nào

| Cần | Mở |
|---|---|
| Doanh nghiệp là ai, **quy mô**, tiền, lỗ hổng | `1_KhaoSat/BucTranh_DoanhNghiep/BucTranh_DoanhNghiep.md` |
| Chi tiết 7 mẫu tủ (cấu tạo, giá, lãi, hình) | `1_KhaoSat/BucTranh_DoanhNghiep/SanPham_ChiTiet.md` (+ `hinh/`) |
| Người, máy, thiết bị công nghệ thông tin, lương | `1_KhaoSat/BucTranh_DoanhNghiep/NguonLuc_ChiTiet.md` |
| **Mục lục tài liệu + chứng từ**: bao nhiêu, lưu ở đâu, nguồn hay giả định | `1_KhaoSat/MucLuc_TaiLieu_ChungTu.md` |
| Một con số lấy từ đâu (Nguồn [n] / Giả định Gn) | `1_KhaoSat/BucTranh_DoanhNghiep/NguonThamKhao.md` |
| Giấy tờ, chỗ vướng, khâu "Ổn", DocType | `1_KhaoSat/BoChungTu/BoChungTu.md` (+ `TruongDuLieu.md` trường dữ liệu, `KichBan_Thang11.md` bản điền số) |
| **Nhu cầu, yêu cầu con, ngân sách** | `2_YeuCau/NhuCau.md` |
| **Vấn đề → nhận định → khâu → khối → sơ đồ tổng thể** (bước 3 ✅ 27/10) | `3_KienTruc/KienTruc_TongThe.md` (+ `GhiChu_Duyet.md`, hình `3_KienTruc/hinh/SoDo_TongThe.png`) |
| Vì sao quyết định như vậy | `1_KhaoSat/BoChungTu/GhiChu_Duyet.md` (bước 1), `2_YeuCau/GhiChu_Duyet.md` (bước 2) |
| Tóm tắt từng bước để báo cáo | `9_BaoCao/BAO-CAO-1b_HienTrang_27-10.md`, `9_BaoCao/BAO-CAO-2_NhuCau_27-10.md`, `9_BaoCao/BAO-CAO-3_SoDoTongThe_27-10.md` |
| Số tính bằng script | `../../scripts/2_MoHinh_DoanhNghiep/` (chạy từ trong thư mục đó; kết quả `ketqua/`) |
| **Slide trình bày** (bản 1 27/10; bỏ qua bước 4) | `5_TrinhBay/MoTa_Slide_NotebookLM.md` (đưa NotebookLM) · `5_TrinhBay/ChuThich_Slide.md` (lời nói từng slide) |
| Cách đọc, vẽ sơ đồ kiến trúc | `0_KienThucNen/GHI-CHU-KTHT-MSTeams.md` (mục 11 = 8 bước vẽ) |
| **Quy trình nghiệp vụ vs quy trình tin học hóa, module khối / chi tiết** (lý thuyết, 29/10) | `0_KienThucNen/QuyTrinhNghiepVu_TinHocHoa_Module.md` |
| **Từng module: nghiệp vụ → tin học hóa → ánh xạ DocType** (sản phẩm cuối kỳ, từ 09/11) | `6_Module/` — K7 trước: `6_Module/K7_SanPham_GiaThanh_Lai.md` |
| **Kiến trúc Frappe → DocType** (3 sơ đồ, trước khi sang ERPNext; từ 10/11) | `7_Frappe/BaoCao_KienTruc_Frappe_3SoDo.md` (3 sơ đồ + giải thích + điểm quyết định) · hình `7_Frappe/hinh/Frappe_1..3_*.png` (script `scripts/3_VeHinh/ve_frappe_*.py`) · lời thầy `7_Frappe/ThayGoiY_10-11.md` |

```
KienTrucHeThong/
├── 0_KienThucNen/                  kiến thức nền vẽ sơ đồ (ví dụ MS Teams)
├── 1_KhaoSat/                      BƯỚC 1 — HIỆN TRẠNG ✅ 27/10
│   ├── BucTranh_DoanhNghiep/       bức tranh 7 phần · sản phẩm · nguồn lực · nguồn tham khảo · hinh/
│   └── BoChungTu/                  bộ chứng từ · trường dữ liệu · kịch bản tháng 11 · ghi chú duyệt
├── 2_YeuCau/                       BƯỚC 2 — NHU CẦU ✅ 27/10: NhuCau.md · GhiChu_Duyet.md
├── 6_Module/                       SẢN PHẨM CUỐI KỲ — mỗi khối K1–K10 một file ①–⑤ (từ 09/11)
├── 9_BaoCao/                       báo cáo bước 1b, 2
└── _cu/                            BẢN CŨ — không đọc khi làm việc
    ├── 1_HienTrang_truoc-26-10/    hồ sơ doanh nghiệp 06/10, 00_BoiCanh, ChiTiet/02–14 (số liệu nền, nhiều số cũ), bo_26-10/ (quy mô 18N, 70/30, bộ chứng từ 2 đơn)
    ├── 2_YeuCau_06-20-10/          Buoc0_DauVao (06/10), Cau1_NhuCau_20-10
    ├── 3_KienTruc_06-20-10/        3_QuyetDinh, 4_SoDo (sơ đồ + đặc tả 06–20/10), 5_TrinhBay (slide 13/10, 20/10)
    └── 9_BaoCao_06-20-10/          báo cáo hồ sơ, sơ đồ kiến trúc, sơ đồ triển khai
```

**Bước 3 tham khảo bản cũ** `_cu/3_KienTruc_06-20-10/` (6 thay đổi đã gom 20/10, ghi ở `../../CLAUDE.local.md` mục VIỆC ĐANG DỞ). Bản cũ còn ghi "IT thuê ngoài" — doanh nghiệp không có IT (27/10).
Đường dẫn bên trong các file ở `_cu/` có thể đã hỏng sau khi chuyển 27/10 — không sửa.

**Ngoài thư mục này:** `../../CLAUDE.local.md` (VIỆC ĐANG DỞ) · `../_cu/` (lộ trình học repo, bài trình bày 21–29/09, nghiệp vụ để dành 12/10, lịch sử ghi chú cá nhân).
