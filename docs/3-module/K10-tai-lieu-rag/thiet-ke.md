# K10 — Tài liệu & tra cứu (RAG)

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Claude làm 09/12 — **chờ Lập duyệt** |
| Mã RAG | Kim, Tuấn Anh làm (PR #3 `feat/rag-k10`, đã vào `main`) |
| ⑦ Dựng, ⑧ nghiệm thu | Claude làm 10/12: tài liệu bổ sung, quyền, khóa, nạp kho đoạn vào DocType, nghiệm thu REST 10/10 (phần không cần khóa). **Phần hỏi đáp thật + điểm trước / sau chờ khóa Gemini** — xem `trien-khai.md` và `../../../rag/THAY-DOI-2026-12-10.md` |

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

Ghép từ PR #3 `feat/rag-k10` của Kim, Tuấn Anh; tên trường nay là tên thật trong app (`apps/ckklt/ckklt/ckklt/doctype/`), đã dựng và migrate trên site 10/12.
Dịch vụ AI: Google Gemini (embedding `gemini-embedding-001` 768 chiều, trả lời bằng model flash-lite), gọi bằng HTTP — `rag/QUYET-DINH.md`. Tham số chia đoạn / k đã chuẩn bị lại 10/12 (đoạn 200 từ, chồng 40, k = 6; SOP chia theo mục) nhưng **chưa đo** vì chưa có khóa.

| Việc con | # | Bước trên hệ thống | DocType | Trường / kiểm tra | Trạng thái / duyệt | Vai trò | Mức |
|---|---|---|---|---|---|---|---|
| C1 | 1 | Kỹ thuật (vai trò `Manufacturing Manager`) tạo bản ghi tài liệu, đính kèm tệp (bản vẽ, SOP, QCVN, SDS, manual), gắn mẫu tủ / trạm / công đoạn, chọn vai trò được xem (tên vai trò thật, cách nhau `;`, hoặc `Tat ca`) | `+Tai Lieu Xuong` | `tieu_de`, `ten_file`, `tep_tai_lieu`, `loai`, `khau`, `vai_tro_duoc_xem`, `so_hieu`, `ngay_ban_hanh`, `ngon_ngu`, `trong_repo`, `nguon`, `ghi_chu`, `mau_tu` (Link `Item`), `tram_lam_viec` (Link `Workstation`), `cong_doan` (Link `Operation`) | Lưu; tên vai trò được kiểm có thật | Kỹ thuật | Code |
| C2 | 1 | Quản đốc viết SOP ngoài hệ thống (Word, mẫu trong `rag/tao_sop_mau.py`), cuối SOP ghi tham chiếu; đưa kỹ thuật tải lên ở C1 | `File` | tệp đính kèm | — | Quản đốc | Có sẵn |
| C3 | 1 | Chạy nạp: trích chữ → chia đoạn → tạo vector (`python -m rag_core.nap`) rồi `rag/nap_vao_erpnext.py` đưa vào ERPNext; chạy lại không nhân đôi | `+Doan Tai Lieu` | `ma_doan` (= tên bản ghi), `tai_lieu`, `trang`, `khau`, `vai_tro_duoc_xem`, `van_ban`, `vector_json`, `dau_van_tay` | — | Quản trị (System Manager) chạy lệnh nạp | Code |
| C4 | 1 | Tổ trưởng / thợ mở trang **Tra cứu tài liệu**, gõ câu hỏi → API `ckklt.rag_api.hoi_tai_lieu` lọc đoạn theo vai trò người hỏi **trước** khi truy hồi, lấy 6 đoạn gần nhất, trả lời **kèm tên tài liệu nguồn** (bấm tên mở tệp qua `ckklt.rag_api.tai_tep`, có kiểm quyền); không có thông tin thì trả "KHÔNG TÌM THẤY" | `Page` | trang `tra-cuu-tai-lieu`; khóa Gemini ở `site_config.json` (`gemini_api_key`) | — | Tổ trưởng (`CKKLT Tổ trưởng`), mọi người dùng nội bộ cho tài liệu `Tat ca` | Code |

## 4. ④ Luồng chứng từ

```
Tệp (bản vẽ, SOP, QCVN) ──C1──▶ [Tai Lieu Xuong] ──C3 nạp──▶ [Doan Tai Lieu] (văn bản + vector + vai trò được xem)
                                   ▲ gắn Item (K7), Workstation (K5)                 │
Thợ tại máy ──C4 câu hỏi──▶ trang Tra cứu ──▶ API hoi_tai_lieu ──lọc vai trò, 5 đoạn gần nhất──▶ Gemini ──▶ trả lời + nguồn
```
Điểm nối: K7 (mẫu tủ, bản vẽ) · K5 (trạm / máy) — chỉ là liên kết để lọc tài liệu theo máy, không ghi ngược.

## 5. Tiêu chí chấp nhận

Bản của nhóm (PR #3, chạy thật — **Nguồn thật**): truy hồi đúng **tên tài liệu** 14/20 · chặn bịa / ngoài quyền 9/10 (`rag/danh_gia/KET-QUA-PR3.md`). Sau khi đọc lại văn bản (10/12): cách chấm cũ không so trang, nhiều trang đáp án ghi sai, 4 trong 6 câu "lệch nguồn" là câu hỏi sai. Bộ câu hỏi mới **44 câu** (`rag/danh_gia/bo_cau_hoi.csv`), mỗi câu có trích nguyên văn đúng trang (kiểm máy 44/44, không cần khóa); chấm theo ba tiêu chí giáo trình (truy hồi · có căn cứ · chính xác) + chặn ngoài quyền. **Điểm trên bộ mới chưa chạy (chờ khóa Gemini).**
Demo: `totruong@` (Tổ trưởng) hỏi 1 câu có thông tin (vd vành chắn máy mài) → có nguồn; `kinhdoanh@` hỏi manual máy chấn → bị chặn; `kinhdoanh@` không đọc được danh sách `Doan Tai Lieu` (đã kiểm 403).

## 6. Chỗ hở, Claude quyết

- Claude quyết (09/12): định mức (ND3) có hai việc dùng — K7.C1 giữ **số** định mức, K10.C1 giữ **tệp** bản vẽ / chương trình.
- Không làm lấn phần Kim, Tuấn Anh: mục 3–5 chỉ ghép lại khi PR #3 vào `main`.
- Góp ý 09/12 cho Kim, Tuấn Anh — **đã sửa trong cây của Claude 10/12** (cần Lập báo nhóm, chi tiết `rag/THAY-DOI-2026-12-10.md`):
  - Quyền `Tai Lieu Xuong`, `Doan Tai Lieu` bỏ vai trò All: xong, kiểm 403 bằng user mẫu.
  - Truy hồi 14/20: sau khi đọc văn bản, 4/6 câu lệch là câu hỏi sai; 2 lỗi thật (đá mài ↔ phụ kiện, SOP một đoạn cả tài liệu) có sửa chuẩn bị, chưa đo.
  - Khóa Gemini chỉ ở `site_config.json` / `rag/.env`: xong (quy tắc cứng 4).
- Claude quyết (10/12): xưởng chưa có vai trò "Kỹ thuật / Quản đốc / Thợ chấn" riêng → dùng `Manufacturing Manager`, `CKKLT Tổ trưởng`, `Manufacturing User`; tách thợ chấn / đột là việc thêm Role, chưa làm.
- Tài liệu hóa chất, manual là **bản "tương đương"** (không phải sản phẩm thật của xưởng); manual máy đột CNC chưa có.
