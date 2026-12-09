# Báo cáo giai đoạn thiết kế lại 10 khối — 09/12/2026

Làm lại đúng quy trình từ phân rã đến tiêu chí chấp nhận cho cả 10 khối K1–K10, trước khi triển khai lại trên ERPNext.
Nhánh `docs/sap-xep-va-thiet-ke-module`, **chỉ commit ở máy, chưa push** (Lập dặn: ổn định mới push / PR).

## Yêu cầu ← bằng chứng

| Yêu cầu | Bằng chứng (kiểm cái gì) |
|---|---|
| Thư mục `docs` theo trình tự hồ sơ → kiến trúc → module → triển khai | `docs/README.md` (bản đồ); dời bằng `git mv`, sửa đường dẫn 36 file; script dò liên kết markdown: chỉ còn 3 liên kết hỏng có từ trước (trỏ ghi chú riêng ngoài repo) |
| Hồ sơ đủ để thiết kế | Agent kiểm hồ sơ: không có chỗ chặn; 5 mẫu tủ thiếu định mức → bổ sung `1-ho-so-doanh-nghiep/BucTranh_DoanhNghiep/DinhMuc_CongDoan_7Mau.md` (G33–G51, mỗi số có phép tính); Claude tính tay lại 6N (22,13 × 1,02 = 22,57) và 1T (12,318 kg) |
| Không nhảy cóc | Agent đối chiếu SAP Activate + quy trình đối tác Frappe → chuỗi 9 bước có thêm fit-gap sớm, tiêu chí chấp nhận, nghiệm thu bằng giao diện (`3-module/README.md` mục 1) |
| ① phân rã 10 khối | 67 việc con, Lập duyệt 09/12; 69/73 giấy tờ có việc con nhận + 4 ngoài phạm vi; 14/14 yêu cầu con (`3-module/TRUY-VET.md`, sinh tự động) |
| Fit-gap (có thì dùng, thiếu thì xây) | `2-kien-truc-tong-the/FIT-GAP.md`: 21 module ERPNext dùng / bỏ / vì sao; 10 chỗ "chưa kiểm" cũ kiểm lại trong mã v16.35.0 (dẫn file:dòng). Không chỗ nào sửa mã gốc |
| ②③④ + tiêu chí chấp nhận cả 10 khối | `3-module/K*/thiet-ke.md`; mỗi việc con neo ngày trong kịch bản tháng 11 + nhãn Demo / Trình bày |
| Giám sát nội dung sinh ra | Script `scripts/5_KiemTra/kiem_truy_vet.py`: mã giấy tờ, yêu cầu con, **tên DocType và tên trường có trong mã nguồn**, cột mức xây, dòng neo kịch bản, chỗ nối nhận / giao hai chiều — mỗi kiểm đã thử bằng lỗi gài (bắt được). Kết quả cuối: **0 lỗi, 0 cảnh báo** |
| Phản biện độc lập (Q7) | 1 agent cùng cấp, chỉ đọc: **tính lại mọi phép tính ở mục 5 các khối — không sai số nào**; số giữa các khối khớp (giá thành 6N 1.939.530; lãi Đơn 3 +15.624.800; tăng ca 3.040.000; xe thuê 6.000.000). Bắt 16 điểm lệch quy ước → đã sửa 15 |

## Chỗ còn nghi

- **Máy không kiểm được:** quy tắc có hợp lý không — dựa vào phản biện + kiểm tay ngẫu nhiên.
- Phút công đoạn 5 mẫu (4N, 3N, 6V, 1T, 1K) là ngoại suy, chưa bấm giờ (G45 nhạy nhất — hàn MIG là nút thắt).
- MISA SME nhập bảng lương từ Excel: **Giả định** (trang trợ giúp 2026 không liệt kê bảng lương).
- Frappe HR chưa cài; tiền tăng ca chia 8 giờ cần mã nhỏ trong app (K6) — kiểm khi dựng.
- Điều luật dẫn ở K6 (BLLĐ 2019 điều 105, 113) ghi "theo hiểu biết, chưa mở văn bản".

## Quyết định trong giai đoạn

| Ai | Quyết định |
|---|---|
| Lập 09/12 | Làm đủ 10 khối, quan trọng trước · việc con sát thực tế, demo được · phiếu công đoạn chỉ ghi số lượng (chỉnh phút theo giờ thật → hướng phát triển) · làm xong rồi trình một lần |
| Claude quyết (chờ Lập xem lại nếu muốn) | Bỏ CRM, Quality, Maintenance, Subcontracting · giám đốc duyệt báo giá chỉ đơn gấp · lẻ giá niêm yết, −4% khi ≥ 5 tủ (G52) · lãi thực = giá vốn xuất kho (`Gross Profit`) + chi phí riêng đơn (xe thuê, tăng ca, làm lại / bảo hành theo đơn) · thép mua, lệnh, phiếu lĩnh không gắn dự án · tiền chở thép nằm trong giá thép · phí xe công ty trong chi phí chung · không tự xây giữ chỗ hàng chưa làm · `Asset` chỉ để bảo trì (không khấu hao) |
| Lập 09/12 (sau giải thích) | **Giữ** trừ "công suất chưa dùng" 203.629 đ/tủ trong lãi thực — là chi phí giờ máy rảnh ở các trạm không nút thắt, xảy ra mọi tháng; khác H1-C điểm 5 (tháng bán dưới năng lực). Phản biện hiểu nhầm (K7 mục 6 cuối) |

## Phải đổi so với MVP 04/12 khi triển khai (gom từ các khối)

Báo cáo "Lãi đơn" đổi cột (giá vốn xuất kho thay vật tư + chuyển đổi) · bỏ 2 hook gắn dự án cho lệnh · bỏ `project` ở đơn mua / phiếu nhập thép, bỏ dòng cước 500.000 · `Pricing Rule` lẻ thêm `min_qty` 5 ·
Workflow xuất hàng trên `Delivery Note`, duyệt đơn mua, duyệt nhà cung cấp, kiểm kê · giờ làm việc trạm theo giờ hiệu dụng · tách kế hoạch làm sẵn / theo đơn · cài Frappe HR · `KICH-BAN-DEMO.md` cập nhật.

## Việc tiếp theo

1. ✅ Lập quyết công suất chưa dùng, cho push + PR (09/12). PR #3 RAG: Lập duyệt / merge — bổ sung tài liệu, sửa tên vai trò, quyền đọc ở PR sau của nhóm.
2. **Chat mới cho triển khai** (Lập 09/12): sao lưu site → sửa MVP theo bảng trên → dựng từng khối theo thứ tự K1 → K2 → K4 → K3 → K7 → K9 → K5 → K8 → K6 (cài `hrms` trước) → K10 khi PR #3 vào `main` → nghiệm thu bằng giao diện theo mục 5 từng khối.
3. Cần báo nhóm (Lập): PR #3 RAG chờ duyệt từ 06/12 · quyền đọc "All" trên 2 DocType tài liệu (K10 mục 6).

## Tự kiểm chứng

- `python -X utf8 scripts/5_KiemTra/kiem_truy_vet.py` (chạy trong `Project`) → "0 lỗi, 0 cảnh báo".
- Mở `docs/3-module/TRUY-VET.md` → bảng giấy tờ → việc con, yêu cầu con → việc con, DocType → việc con.
- `git log --oneline main..HEAD` → các commit của giai đoạn.
