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

Ghép từ PR #3 `feat/rag-k10` của Kim, Tuấn Anh (đọc 09/12, **chưa vào `main`** — tên trường ghi chữ thường, không backtick, vì chưa có trong app ở `main`).
Dịch vụ AI: Google Gemini (embedding `gemini-embedding-001`, trả lời bằng model flash-lite) — `rag/QUYET-DINH.md` của nhóm. Đoạn ~400–500 từ, chồng 50–80 từ, lấy 5 đoạn gần nhất.

| Việc con | # | Bước trên hệ thống | DocType | Trường / kiểm tra | Trạng thái / duyệt | Vai trò | Mức |
|---|---|---|---|---|---|---|---|
| C1 | 1 | Kỹ thuật tạo bản ghi tài liệu, đính kèm tệp (bản vẽ, SOP, QCVN), gắn mẫu tủ / trạm / công đoạn, chọn vai trò được xem | `+Tai Lieu Xuong` | tieu_de, tep_tai_lieu, loai, mau_tu (Link `Item`), tram_lam_viec (Link `Workstation`), cong_doan, vai_tro_duoc_xem | Lưu | Kỹ thuật | Code |
| C2 | 1 | Quản đốc viết SOP ngoài hệ thống (Word, mẫu trong `rag/tao_sop_mau.py`), cuối SOP ghi tham chiếu; đưa kỹ thuật tải lên ở C1 | `File` | tệp đính kèm | — | Quản đốc | Có sẵn |
| C3 | 1 | Chạy nạp: trích chữ → chia đoạn → tạo vector → lưu từng đoạn kèm trang, vai trò được xem | `+Doan Tai Lieu` | tai_lieu, trang, khau, vai_tro_duoc_xem, van_ban, vector_json | — | Kỹ thuật (chạy lệnh nạp) | Code |
| C4 | 1 | Thợ mở trang **Tra cứu tài liệu**, gõ câu hỏi → hệ thống lọc đoạn theo vai trò người hỏi, lấy 5 đoạn gần nhất, trả lời **kèm tên tài liệu nguồn**; không có thông tin thì trả "KHÔNG TÌM THẤY" | `Page` | trang tra_cuu_tai_lieu gọi API hoi_tai_lieu (`apps/ckklt/ckklt/rag_api.py` nhánh PR) | — | Thợ, tổ trưởng | Code |

## 4. ④ Luồng chứng từ

```
Tệp (bản vẽ, SOP, QCVN) ──C1──▶ [Tai Lieu Xuong] ──C3 nạp──▶ [Doan Tai Lieu] (văn bản + vector + vai trò được xem)
                                   ▲ gắn Item (K7), Workstation (K5)                 │
Thợ tại máy ──C4 câu hỏi──▶ trang Tra cứu ──▶ API hoi_tai_lieu ──lọc vai trò, 5 đoạn gần nhất──▶ Gemini ──▶ trả lời + nguồn
```
Điểm nối: K7 (mẫu tủ, bản vẽ) · K5 (trạm / máy) — chỉ là liên kết để lọc tài liệu theo máy, không ghi ngược.

## 5. Tiêu chí chấp nhận

Bộ 30 câu của nhóm (`rag/danh_gia/bo_cau_hoi.csv`, kết quả `rag/danh_gia/KET-QUA.md` nhánh PR #3, chạy thật — **Nguồn thật** của nhóm):
truy hồi đúng tài liệu **14/20** câu có thông tin · chặn bịa / chặn ngoài quyền **9/10**. Demo: hỏi 1 câu có thông tin (vd vành chắn máy mài) → có nguồn; 1 câu ngoài quyền → bị chặn.

## 6. Chỗ hở, Claude quyết

- Claude quyết (09/12): định mức (ND3) có hai việc dùng — K7.C1 giữ **số** định mức, K10.C1 giữ **tệp** bản vẽ / chương trình.
- Không làm lấn phần Kim, Tuấn Anh: mục 3–5 chỉ ghép lại khi PR #3 vào `main`.
- Claude ghép 09/12 từ PR #3 — **góp ý cho nhóm (chưa báo, cần Lập báo Kim, Tuấn Anh):**
  - Quyền `Tai Lieu Xuong`, `Doan Tai Lieu` đang cho vai trò **All** đọc → tài liệu hạn chế vẫn mở được qua danh sách / API chung; nên chỉ cho vai trò cần, việc lọc theo vai trò ở API giữ nguyên.
  - Truy hồi 14/20 (70%) — 6 câu "lệch nguồn" (trả KHÔNG TÌM THẤY dù có tài liệu) → tinh chỉnh kích thước đoạn / số đoạn ở bước 10 của nhóm.
  - Khóa API Gemini chỉ nằm trong `dev/.env` / `site_config.json` (quy tắc cứng 4).
