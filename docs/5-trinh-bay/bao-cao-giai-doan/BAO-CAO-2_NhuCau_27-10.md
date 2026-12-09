# Báo cáo bước 2 — Nhu cầu của CKKLT (27/10/2026)

**Giao cái gì — cho ai — dùng thế nào:** bản chuẩn nhu cầu `1-ho-so-doanh-nghiep/NhuCau.md` cho Lập (và nhóm nếu dùng chung), làm **đầu vào duy nhất của bước 3 (sơ đồ kiến trúc tổng thể)**: mỗi khối trong sơ đồ phải trỏ về một yêu cầu con ở đây. Quyết định duyệt: `2_YeuCau/GhiChu_Duyet.md`.
**Trạng thái:** đủ, Lập duyệt từng phần trong chat 27/10. Chưa gửi ai.

## Yêu cầu ← bằng chứng

| Yêu cầu (Lập đặt) | Bằng chứng — kiểm cái gì |
|---|---|
| Nhu cầu lấy từ hiện trạng đã duyệt, không từ bản 20/10 | NhuCau mục 1: 5 nhu cầu, cột "Gom từ" trỏ mã chỗ vướng V1–V16 của `BoChungTu.md` mục 4; bản 20/10 ở `_cu/2_YeuCau_06-20-10/`, bảng "Đã bỏ" ghi lý do |
| Phân rã cụ thể: khi nào · ai cần · đang bị ảnh hưởng thế nào | NhuCau mục 2: 15 yêu cầu con, mỗi dòng có số/giờ/ngày lấy từ `KichBan_Thang11.md` (ví dụ hỏi 03/11 14:00 → trả 04/11 08:10), cột "Xong khi" kiểm lại trên kịch bản |
| Ngân sách: đang chi gì, giám đốc muốn chi bao nhiêu | NhuCau mục 3: đang chi 2,24 tr/tháng (4 khoản, trả cho ai, căn cứ); giám đốc: lần đầu ≤ ~190 tr trọn gói, mỗi tháng ≤ ~9,5 tr |
| Hiện trạng công nghệ thông tin bước 1 bỏ sót | `NguonLuc_ChiTiet.md` mục 2.3: 11 PC, 2 máy in, máy chấm công, mạng, thiết bị không kết nối — kiểm bằng kịch bản dùng trong ngày; bức tranh mục 5 thêm dòng |
| Ý tưởng phát sinh không phình phạm vi | Hướng phát triển H1–H4 (lịch sử máy, cỡ phôi, chatbot hỏi tiến độ, trả lời khách tự động) |

**Chỗ còn nghi:** phí đám mây 3,5 tr/tháng là Giả định (thay bằng báo giá ở bước 5) · mô hình đã chạy lại (lãi 73,0 / tiền dư 97,4), bảng lãi Đơn 1–3 trong kịch bản giữ số cũ (lệch ≤ 0,33 tr/đơn) · giá Internet doanh nghiệp, hóa đơn điện tử, chữ ký số chưa có báo giá chính thức · mốc pháp lý N4 chưa mở văn bản · 5.2 bằng chứng yếu, giữ vì đề tài.

## Các bước đã làm

### 1. Gom 13 chỗ vướng thành 5 nhu cầu
- **Ngữ cảnh:** bản 20/10 có 9 nhu cầu dựa hiện trạng cũ (hao hụt 22%, lỗ −22,6 tr) — 4 nhu cầu không còn bằng chứng.
- **Thực hiện:** truy vết ngược (phương pháp ⓪ hiện trạng → ① nhu cầu → ② hệ thống): mỗi nhu cầu gom các chỗ vướng cùng gốc; khâu "Ổn" không sinh nhu cầu; V9, V13 nhẹ → hướng phát triển.
- **Luồng:** `BoChungTu.md` mục 4 (V1–V16) → NhuCau mục 1 (N1–N5) → bước 3 (khối hệ thống).
- **Kết quả:** Hứa ngày giao · Lãi từng đơn (nặng nhất) · Nhập một lần · Hạn theo người · Tri thức dùng chung.
- **Tự kiểm chứng:** mở NhuCau mục 1, mỗi mã V trong cột "Gom từ" tìm được ở `BoChungTu.md` mục 4; 13 chỗ vướng = 11 vào N1–N5 + 2 vào H1.

### 2. Phân rã 15 yêu cầu con
- **Thực hiện:** mỗi nhu cầu trình riêng trong chat, Lập duyệt; 1.3 "giữ chỗ" gộp vào 1.1 (giữ hàng) và 1.2 (giữ năng lực) theo góp ý Lập.
- **Kết quả & ý nghĩa:** cột "Xong khi" là tiêu chí nghiệm thu cho bước 3–5 (ví dụ 2.1: Đơn 3 ra −3,80 tr và hòa vốn 2,4% trong một lần tính).
- **Tự kiểm chứng:** chọn một dòng bất kỳ, mở ngày tương ứng trong `KichBan_Thang11.md` (ví dụ ⑦ dòng 17/11 08:55 → khả dụng 10).

### 3. Ngân sách công nghệ thông tin
- **Thực hiện:** tính lại khoản đang chi (bỏ IT thuê ngoài theo Lập, thêm chữ ký số; tra giá meInvoice, chữ ký số, cáp quang); giám đốc ước trần theo tiền dư.
- **Luồng:** tiền dư ~97 tr/tháng → lần đầu ≈ 2 tháng tiền dư (190 tr, trọn gói gồm thiết bị) · mỗi tháng ≈ 10% tiền dư (9,5 tr, gồm đám mây) → lãi sau thuế giảm ~17%, ≈ chi phí một người văn phòng.
- **Kết quả & ý nghĩa:** ràng buộc cho bước 3 (chọn thiết bị tầng người dùng) và bước 5 (so chi – lợi).
- **Tự kiểm chứng:** `cd Project/scripts/2_MoHinh_DoanhNghiep; python -X utf8 giam_doc_nhin_dn.py` → tiền dư 97,4, lãi sau thuế 73,0 (chạy lại 27/10; bản trước ở `scripts/2_MoHinh_DoanhNghiep/_cu/truoc_bo_IT_27-10/`).

## Mở đường cho bước sau
- **Bước 3 sơ đồ tổng thể:** mỗi khối trỏ về yêu cầu con 1.1–5.2; tầng người dùng chọn thiết bị xưởng trong trần 190 tr; ERPNext + Frappe HR + MISA (giữ); 6 thay đổi sơ đồ đã gom từ 20/10 (`CLAUDE.local.md`) xét lại theo nhu cầu mới (ví dụ thay đổi (3) Zalo OA/Fanpage 24/7 nay là H4 — hướng phát triển).
- Cần báo ai: nếu nhóm dùng chung → Lập báo nhóm đường dẫn `1-ho-so-doanh-nghiep/NhuCau.md`.
