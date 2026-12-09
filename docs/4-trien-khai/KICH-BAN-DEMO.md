# Kịch bản demo luồng "đơn gấp 100 tủ LOCKER-6N" (~10 phút)

Chuẩn bị (trước giờ demo, ~3 phút, không tính vào 10 phút):

```powershell
cd dev ; .\bat.ps1                  # bật container, chờ 1–2 phút
# dữ liệu của lần chạy 04/12 còn trong site; nếu site mới thì chạy lần lượt (xem BAO-CAO-LuongMVP.md mục "Chạy lại"):
#   cau_hinh_ckklt.py -> cap_nhat_gia_thanh.py -> chay_luong_mvp.py
```

Mở http://localhost:8100 bằng hai cửa sổ trình duyệt (một cửa sổ thường, một cửa sổ ẩn danh) để đổi người không phải đăng xuất.
Tài khoản: `Administrator` (mật khẩu `ADMIN_PASSWORD` trong `dev/.env`); `kinhdoanh@ckklt.local`, `giamdoc@ckklt.local`, `ketoan@ckklt.local`
(mật khẩu dòng `USER_MAU_PASSWORD` trong `dev/.env`, không đọc to, không chiếu lên slide).
Số dưới đây là của lần chạy đã có (Giả định cho đầu vào; số tính ra là đo thật từ ERPNext).

| # | Phút | Đăng nhập | Mở màn hình (đường dẫn `/desk/...`) | Thấy gì / nói gì |
|---|---|---|---|---|
| 1 | 0–1 | Administrator | `item/LOCKER-6N`, kéo xuống mục **Giá thành CKKLT (K7)** | Giá thành sản xuất **1.487.544** (= BOM) · phụ phí ngoài sản xuất **248.357** · phụ phí công suất chưa dùng **203.629** · giá thành đầy đủ **1.939.530** (thiết kế 1.939.284, lệch +246 đ). Nói: BOM là giá trị tủ trong kho; hai phụ phí **không vào kho**, chỉ dùng báo giá. Mở thêm `bom/BOM-LOCKER-6N-001` thấy tổng 1.487.544 |
| 2 | 1–2 | Administrator | `pricing-rule` | 3 quy tắc giảm theo nhóm khách: lẻ 4%, đại lý 16%, dự án 10%. Nói: số % là Giả định G3; đổi % ở đây, không sửa code |
| 3 | 2–4 | `kinhdoanh@` | **Báo giá mới**: `quotation/new` → Khách "Trường học - dự án (mẫu)" → thêm dòng `LOCKER-6N` SL 100 → mục **Đơn lớn/gấp CKKLT**: tick *Đơn lớn/gấp*, Ngày giao hứa = hôm nay + 15 ngày, Tăng ca 3.800.000, Xe thuê 6.000.000, Cước 0 → Lưu | Giá tự áp **2.230.000 − 10% = 2.007.000**. Thấy **Giá thành đầy đủ x SL 193.953.050**, **Lãi không phụ phí −3.053.050**, **Phụ phí hòa vốn 1,52%**. Thanh đỏ trên đầu form "phụ phí 0% thấp hơn hòa vốn". Nút trạng thái hiện **CKKLT Gửi giám đốc duyệt** (không có "Duyệt (đơn thường)" vì đã tick đơn gấp) → bấm |
| 4 | 4–6 | `giamdoc@` | Cùng báo giá, trạng thái "CKKLT Chờ GĐ duyệt" | Giám đốc nhập **Phụ phí chọn 0,5%** → Lưu → bấm **CKKLT Giám đốc duyệt** → **bị chặn** ("Phụ phí 0.5% thấp hơn mức hòa vốn 1.52%…"). Đổi **12%** → Lưu: có thêm dòng **Phụ phí đơn gấp 24.084.000**, Lãi dự kiến cuối **21.030.950** → Duyệt → "CKKLT Đã duyệt" |
| 5 | 6–7 | Administrator | `project/PROJ-0001` (hoặc **Connections** trên Sales Order `SAL-ORD-2026-00002`) | Mở lần lượt từ ô liên kết: Sales Order → Production Plan `MFG-PP-2026-00002` → Material Request → 4 Purchase Order → 4 Purchase Receipt → 3 Work Order (THAN-01, CANH-01, LOCKER-6N, đều thuộc PROJ-0001) → Job Card → Stock Entry → Delivery Note → Sales Invoice → Payment Entry. Nói: mọi chứng từ mang mã dự án nên gom được chi phí theo đơn |
| 6 | 7–8 | `giamdoc@` | `report/Lãi đơn` | 1 dòng: Doanh thu **224.784.000** · Vật tư 105.555.370 · Chuyển đổi 43.199.021 · Chi phí đơn (xe + tăng ca thực) 10.600.000 · Phụ phí ngoài SX + công suất 45.198.600 · **Lãi dự kiến 21.030.951** · **Lãi thực 20.231.009 (9,0%)** · **Chênh −799.941** (xe thuê thực 6,5 tr so với dự kiến 6,0; tăng ca thực 4,1 tr so với 3,8 — đều là số giả định để có chênh). Cột "Lãi gộp ERPNext (Project)" **65.429.609** chưa trừ 45,2 tr chi phí chung → đó là lý do báo cáo riêng |
| 7 | 8–10 | `ketoan@` | `report/CKKLT Xuất Excel cho MISA - Hóa đơn bán` | 2 dòng (tủ + phụ phí): ngày, số hóa đơn nội bộ, **Số hóa đơn MISA "MISA-MAU-0001"**, khách, mã hàng, SL, đơn giá, thành tiền, thuế. **Menu → Export → Excel** → mở file. Rồi mở `sales-invoice/ACC-SINV-2026-00002`: hai ô *Số / Ngày hóa đơn MISA* sửa được dù hóa đơn đã Submit. Nói: hóa đơn điện tử thật vẫn phát hành ở MISA (H4) |

Nếu hết giờ: bỏ bước 2 và bước 5 (chỉ nói), giữ 3, 4, 6.

## Câu hỏi giảng viên hay hỏi — trỏ nhanh

| Câu hỏi | Mở |
|---|---|
| "Đổi nghiệp vụ thì sửa ở đâu?" | `docs/4-trien-khai/03-anh-xa-doctype.md` (bảng 19 dòng, cột cuối) |
| "Sao không sửa thẳng ERPNext?" | `CLAUDE.md` quy tắc cứng 1 · `apps/ckklt/ckklt/hooks.py` (`doc_events`) |
| "Lãi thực lấy từ đâu?" | `Project.gross_margin` + báo cáo Lãi đơn; số từng chứng từ ở `docs/4-trien-khai/BAO-CAO-LuongMVP.md` |
| "Số nào đo thật, số nào giả định?" | `docs/4-trien-khai/BAO-CAO-LuongMVP.md` mục "Giả định" |
