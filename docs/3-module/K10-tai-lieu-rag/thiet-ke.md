# K10 — Tài liệu & tra cứu (RAG)

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Claude làm 09/12 — **chờ Lập duyệt** |
| Fit-gap thô · tiêu chí chấp nhận · ③ · triển khai · nghiệm thu | Kim, Tuấn Anh đang làm phần mã (PR #3 `feat/rag-k10`) — ở đây chỉ ghép thiết kế |

Nguồn: `../../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 3.3 (dữ liệu nền: định mức, bản vẽ, tài liệu quy trình), mục 4 (dòng K10), mục 5.1 · `NhuCau.md` (5.1, 5.2) · `../../../rag/HUONG-DAN.md`.

## 0. Vai trò trong hệ thống

Giữ tri thức xưởng (bản vẽ, chương trình CNC, quy trình vận hành, an toàn) có phân quyền; thợ tra tại máy, trả lời kèm nguồn.
Lý do thật (nhận định 27/10): giữ tri thức cho thợ mới + an toàn — phần đắt là viết tri thức ra tài liệu, không phải phần mềm.

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | K7 Giá thành | Bản vẽ, thông số mẫu tủ |
| Nhận | K5 Máy | Danh sách máy (tài liệu gắn máy) |
| Giao | Thợ, tổ trưởng | Câu trả lời kèm nguồn |

## 1. ① Phân rã

| Mã | Việc con | Ai làm | Giấy tờ | Yêu cầu con | Kết quả rõ |
|---|---|---|---|---|---|
| C1 | Giữ tài liệu kỹ thuật (bản vẽ, chương trình CNC) | Kỹ thuật | ND3 | 5.1 | Tài liệu gắn mẫu tủ / máy, có phiên bản, phân quyền |
| C2 | Viết, duyệt quy trình vận hành và an toàn | Quản đốc | — | 5.2 | SOP từng máy / công đoạn, có tham chiếu nguồn |
| C3 | Nạp tài liệu vào kho tra cứu | Kỹ thuật | — | 5.1, 5.2 | Tài liệu đã tách đoạn, sẵn để tra |
| C4 | Tra cứu tại máy | Thợ | — | 5.1, 5.2 | Câu trả lời kèm tên tài liệu nguồn |

## 2. ② Quy trình nghiệp vụ

Không có (khối hỗ trợ).

## 3. ③ Tin học hóa + fit-gap tinh

(ghép từ PR #3 khi nhóm xong)

## 4. ④ Luồng chứng từ

(ghép từ PR #3)

## 5. Tiêu chí chấp nhận

(lấy từ `rag/danh_gia/` của nhóm)

## 6. Chỗ hở, Claude quyết

- Claude quyết (09/12): định mức (ND3) có hai việc dùng — K7.C1 giữ **số** định mức, K10.C1 giữ **tệp** bản vẽ / chương trình.
- Không làm lấn phần Kim, Tuấn Anh: mục 3–5 chỉ ghép lại khi PR #3 vào `main`.
