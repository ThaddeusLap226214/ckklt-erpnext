# Kịch bản câu hỏi thực tế — K10 tra cứu tài liệu

Lập chốt 10/12/2026: **có câu hỏi trước rồi mới đi tìm tài liệu trả lời.** Bộ câu hỏi cũ soạn từ tài liệu sẵn có nên chỉ kiểm được cái đã có.

Nguồn tình huống: `docs/1-ho-so-doanh-nghiep/NhuCau.md` yêu cầu con 5.2 ("Thợ mới vào · quên cách làm mẫu ít làm (1K, 1T theo đơn) ·
ca 2 không có quản đốc · máy báo lỗi cần tra hướng dẫn hãng") và sự việc trong `docs/1-ho-so-doanh-nghiep/BoChungTu/KichBan_Thang11.md`.
Câu hỏi do Claude suy ra (xưởng là giả định, không phỏng vấn thợ thật).

## 1. Tình huống → câu hỏi → tài liệu

| # | Tình huống (nguồn) | Ai hỏi | Câu hỏi thực tế | Tài liệu trả lời | Trạng thái 10/12 |
|---|---|---|---|---|---|
| T1 | Thợ mới vào (NV-048, huấn luyện 16/11: đột, chấn, cầu trục, bốc phôi) | Lao động phổ thông | Bốc phôi tôn phải đeo găng gì? | Nội quy an toàn chung xưởng | Thiếu |
| | | | Máy đột đang chạy thì đứng chỗ nào? | SOP đột | Có |
| | | | Ai được điều khiển cầu trục? | QCVN 07:2012/BLĐTBXH | Có |
| T2 | Tai nạn nhẹ 24/11 (cạnh phôi cứa tay khi chuyển phôi) | Thợ, tổ trưởng | Bị phôi cứa tay thì sơ cứu thế nào, báo ai? | Hướng dẫn ứng phó sự cố | Thiếu |
| T3 | Ca 2 không có quản đốc; lỗi rỗ sơn 24–25/11 (cảm biến nhiệt lò lệch ~15 °C) | Thợ sơn | Sơn ra bị rỗ thì kiểm cái gì trước? | Bảng xử lý lỗi sơn + tài liệu kỹ thuật bột sơn (TDS) của hãng | Thiếu |
| | | | Lò sấy đặt bao nhiêu độ, sấy bao lâu? | SOP sấy, SDS bột sơn | Có |
| | | Thợ xử lý bề mặt | Dung dịch phosphat bắn vào mắt thì làm gì? | SDS mục 4 | Có (tiếng Anh) |
| T4 | Mẫu ít làm (1K, 1T theo đơn) | Thợ đột, chấn, lắp | Cánh 1K kích thước bao nhiêu, đột mấy lỗ? Lắp 1T khác 6N chỗ nào? | Thông số / bản vẽ dạng chữ từng mẫu | Thiếu (chỉ có 6N) |
| T5 | Lỗi phụ kiện 23/11 (5 khóa kẹt lõi khi lắp 2K) | Thợ lắp | Khóa kẹt thì để riêng hay lắp tiếp, báo ai? | Mục kiểm phụ kiện trong SOP lắp ráp | Thiếu |
| T6 | Máy báo lỗi 12/11 (máy chấn hỏng phớt xi lanh) | Thợ chấn | Máy chấn kêu bất thường, rỉ dầu thì dừng thế nào, báo ai? | Manual máy chấn + quy trình báo hỏng máy | Manual có · quy trình thiếu |
| | | Thợ đột | Máy đột báo lỗi thì tra ở đâu? | Manual máy đột CNC | Thiếu |
| | | Thợ hàn | Hàn MIG kẹt dây, bắn tóe thì chỉnh gì? | Manual máy hàn MIG | Có |
| T7 | Bảo trì thứ Bảy (K5) | Bảo trì | Bảo trì tuần máy chấn kiểm những gì? | SOP bảo trì định kỳ (dựa trên manual) | Thiếu |
| T8 | Quyền lợi người lao động (tăng ca Đơn 3, nghỉ phép — nối K6) | Thợ | Tháng này em tăng ca tối đa được bao nhiêu giờ? Nghỉ phép năm được mấy ngày? Tăng ca ngày thường trả bao nhiêu phần trăm? | Bộ luật Lao động 2019 + nghị định hướng dẫn | Thiếu |
| | | Thợ đột, mài | Khu đột ồn quá có bắt buộc đeo nút tai không? | QCVN tiếng ồn nơi làm việc | Thiếu |
| T9 | Quản đốc tra quy định (thợ mới 16/11, tai nạn 24/11, cầu trục, máy nén khí, khu hóa chất) | Quản đốc, hành chính | Thợ mới phải huấn luyện an toàn bao nhiêu giờ, nhóm nào? Tai nạn nhẹ có phải khai báo không, trong bao lâu? Cầu trục, bình khí nén có phải kiểm định không, bao lâu một lần? Thợ hàn được cấp bảo hộ gì? Giới hạn tiếp xúc hóa chất khu phosphat? | Văn bản pháp quy gốc (luật, nghị định, thông tư, QCVN) | Thiếu |
| N | Ngoài phạm vi (phải từ chối) | Kinh doanh, tổ trưởng | Đơn 3 còn mấy tủ chưa làm? Tồn thép bao nhiêu? | Dữ liệu ERPNext, không phải tài liệu (hướng phát triển H3) | Kiểm từ chối |

## 2. Tài liệu cần thêm (suy ra từ bảng)

1. Nội quy an toàn chung + bảo hộ (SOP tự soạn, dẫn QCVN) — T1.
2. Ứng phó sự cố: đứt tay, hóa chất bắn, cháy khu sơn (SOP tự soạn, dẫn SDS) — T2, T3.
3. Bảng xử lý lỗi sơn (SOP tự soạn) + TDS bột sơn bản gốc của hãng — T3.
4. Quy trình báo hỏng máy + SOP bảo trì định kỳ (dẫn manual) — T6, T7.
5. Bổ sung mục kiểm phụ kiện vào SOP lắp ráp — T5.
6. Thông số dạng chữ 6 mẫu còn lại (1K, 1T trước) từ `docs/1-ho-so-doanh-nghiep/BucTranh_DoanhNghiep/DinhMuc_CongDoan_7Mau.md` — T4.
7. Manual máy đột CNC (tìm lại; không có bản chính thức thì để trống) — T6.

8. Văn bản pháp quy nhà nước bản gốc (T8, T9) — **bản thật, còn hiệu lực**, tải từ nguồn chính thức (vanban.chinhphu.vn, cổng bộ ngành, thuvienphapluat.vn), ghi số hiệu, ngày ban hành, URL;
   văn bản đã bị thay thế thì lấy văn bản thay thế. Danh sách cần kiểm hiệu lực khi tải: Bộ luật Lao động 2019 (tăng ca, phép) + nghị định hướng dẫn điều kiện lao động ·
   Luật An toàn, vệ sinh lao động 2015 · nghị định về huấn luyện an toàn (NĐ 44/2016 và văn bản sửa đổi) · nghị định khai báo, điều tra tai nạn lao động (NĐ 39/2016 hoặc thay thế) ·
   thông tư danh mục máy có yêu cầu nghiêm ngặt về an toàn (phải kiểm định) · thông tư trang cấp phương tiện bảo vệ cá nhân · QCVN 01:2008/BLĐTBXH (bình chịu áp lực) ·
   QCVN 24:2016/BYT (tiếng ồn) · QCVN 03:2019/BYT (giới hạn tiếp xúc hóa chất).

**Lập chốt 10/12:** chỉ văn bản pháp quy nhà nước cần bản thật, và cần đủ nhiều; SOP, thông số, bảng lỗi là **giả định** — ghi "Giả định" trong danh mục (cột nguồn), không cần dòng cảnh báo trong tài liệu.

## 3. Dùng cho chấm điểm

Mỗi dòng "Thiếu" sau khi bổ sung thành câu phải trả lời được kèm nguồn; dòng N thành câu phải từ chối. Bộ câu hỏi `bo_cau_hoi.csv` mở rộng theo bảng này
(mỗi tình huống vài cách hỏi khác nhau, kiểu nói của thợ).
