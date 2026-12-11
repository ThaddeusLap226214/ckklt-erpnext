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

## 7. Đối chiếu sơ đồ RAG chuẩn và ghi nhận thiết kế ban đầu lệch chuẩn (11/12/2026)

**Thẳng thắn:** thiết kế K10 ban đầu (09/12) **không đối chiếu với sơ đồ RAG chuẩn** của giáo trình (`ca-nhan/TaiLieuMonHoc/GiaoTrinh_HTTTDN.pdf`, mục 10.4.2–10.4.3, trang 63–64, Hình 10.3 và 10.4). Đó là lỗi của khâu thiết kế, không phải của người viết mã; lần rà 09/12 cũng không bắt được. Hậu quả đo được, không phải lý thuyết:

| Chỗ lệch chuẩn | Hậu quả | Đã sửa chưa |
|---|---|---|
| **Thiếu xếp hạng lại (reranking)**: giáo trình viết "Hệ thống thực tế thường tăng cường bằng tìm kiếm lai kết hợp từ khóa với ngữ nghĩa và bước xếp hạng lại (re-ranking)" | Câu 117 ("Bình khí nén có phải kiểm định không?") sai khi chấm 10/12: truy hồi chỉ theo cosine, đoạn đúng (Thông tư 36/2019 trang 3) không lọt top 6. Đo offline 11/12: đoạn đó đứng **hạng 9** theo cosine, tức nằm trong 20 ứng viên, nên xếp hạng lại có thể đưa lên | **Đã thêm 11/12** (`truy_hoi.py`): câu 22 và 117 đạt, nhưng tổng điểm 122 câu **không tăng** (120 → 120), xem `trien-khai.md` mục 8.3 |
| Mỗi câu hỏi **đọc lại toàn bộ vector** từ CSDL | Chậm (1,05 giây/câu chỉ để dựng kho) | Đã sửa 10/12: ma trận vector giữ trong cache Redis (0,002 giây) |
| **Nạp là script ngoài hệ thống** (`python -m rag_core.nap`), tài liệu mới phải chạy tay | Không đúng tinh thần "tài liệu đổi thì kho cập nhật": mất đồng bộ giữa ERPNext và kho | Đã sửa 10/12: job nền `rag_nap.py`, `Tai Lieu Xuong` là nguồn chuẩn |
| Nạp dở mà hết hạn mức thì **mất vector đã tạo** trong job ERPNext | Tốn lại lượt Gemini (hạn mức ngày 1.000) | **Đã sửa 11/12**: ghi bộ đệm sau từng lô (mục 8 `trien-khai.md`) |
| **Không có tìm kiếm lai** (từ khóa + ngữ nghĩa) | Chưa đo ảnh hưởng; các câu sai còn lại không thuộc kiểu "thiếu từ khóa" | **Còn**, ghi ở Hướng phát triển |
| **Không có bước mở rộng câu hỏi (Query Augmentation)** | Chưa đo ảnh hưởng | **Còn**, cố ý không làm: xem lý do ở dưới |
| Vector lưu dạng chuỗi JSON, so cosine bằng numpy trong bộ nhớ, không dùng CSDL vector | Đủ cho 648 đoạn; không mở rộng tới hàng trăm nghìn đoạn | **Còn**; MariaDB 11.8 trên site dev có kiểu `VECTOR` (kiểm 10/12), chưa dùng |
| PDF là ảnh quét: không có OCR | Tài liệu ảnh quét không nạp được (chỉ làm tệp đính kèm) | **Còn** |

### Bảng đối chiếu từng khối

Nguồn các khối: giáo trình mục 10.4.2 (nạp, 4 bước) và 10.4.3 (truy vấn), Hình 10.3 ("Nguồn tài liệu DN → Thu nạp và làm sạch → Chia đoạn → Mô hình embedding → Vector và siêu dữ liệu → CSDL vector") và Hình 10.4 (người dùng → chatbot → CSDL vector → LLM). Hình 10.4 **không vẽ** xếp hạng lại; chữ trong mục 10.4.3 mới nhắc.

| Khối trong sơ đồ RAG chuẩn | Có / không | Nằm ở file nào | Lý do |
|---|---|---|---|
| Thu nạp kèm siêu dữ liệu (vai trò được xem, khâu, ngày ban hành) | Có | DocType `Tai Lieu Xuong`; `apps/ckklt/ckklt/rag_nap.py` | Siêu dữ liệu quyền là yêu cầu cứng (giáo trình 10.4.1: "kiểm soát quyền truy cập") |
| Làm sạch | **Một phần** | `rag/rag_core/trich.py` | Chỉ trích chữ (pypdf, python-docx) và báo trang rỗng; không bỏ đầu trang / số trang, không OCR |
| Chia đoạn | Có | `rag/rag_core/chia_doan.py` (200 từ, chồng 40; SOP chia theo mục) | Chốt sau phân tích 6 câu lệch nguồn (`rag/THAY-DOI-2026-12-10.md` mục 4) |
| Mô hình embedding | Có | `rag/rag_core/gemini.py` (`gemini-embedding-001`, 768 chiều) | Quyết định dịch vụ AI: `rag/QUYET-DINH.md` |
| Vector + siêu dữ liệu trong CSDL vector | **Một phần** | `Doan Tai Lieu.vector_json`; cosine ở `rag_core/truy_hoi.py`; ma trận trong cache Redis (`rag_api._doc_kho_doan`) | Không dùng CSDL vector thật: 648 đoạn, so bằng numpy chỉ vài mili giây |
| Vector hóa câu hỏi bằng đúng model đã nạp | Có | `rag_core/truy_hoi.py` (`vector_cau_hoi`, loại `RETRIEVAL_QUERY`) | Theo 10.4.3 |
| Lọc quyền trước khi truy hồi | Có (ngoài sơ đồ) | `truy_hoi.loc_theo_vai_tro`; `rag_api._doc_kho_doan` (lọc lần hai) | Yêu cầu K10: đoạn ngoài quyền không bao giờ đến tay mô hình |
| Truy hồi k đoạn gần nghĩa | Có | `rag_core/truy_hoi.py`: lấy 20 đoạn theo cosine | Theo 10.4.3 |
| Tìm kiếm lai (từ khóa + ngữ nghĩa) | **Không** | — | Giáo trình chỉ nói "thường tăng cường". Hai câu truy hồi còn sai (22, 117) có đoạn đúng nằm trong 20 ứng viên đầu theo cosine (hạng 8 và 9, đo offline), nên không phải kiểu "ngữ nghĩa bỏ lỡ từ khóa"; thêm BM25 là thêm một thành phần phải bảo trì. Hướng phát triển |
| Xếp hạng lại (re-ranking) | **Có từ 11/12** | `rag_core/truy_hoi.py` (`xep_hang_lai`, `chon_sau_xep_hang`); dùng chung cho máy và ERPNext (`rag_api.py` gọi `tra_loi`) | Sửa lỗi câu 117; lỗi / hết hạn mức thì lùi về thứ tự cosine |
| Ghép prompt + chỉ dẫn hệ thống | Có | `rag_core/hoi.py` (`SYSTEM_PROMPT`: chỉ trả lời theo đoạn, "KHÔNG TÌM THẤY" khi không có) | 10.4.4: ràng buộc "chỉ trả lời theo tài liệu" |
| LLM sinh câu trả lời kèm trích dẫn nguồn | Có | `rag_core/hoi.py`; `rag_api.hoi_tai_lieu` | Theo 10.4.3 |
| Đánh giá trên bộ câu hỏi kiểm định (truy hồi, có căn cứ, chính xác) | Có | `rag/danh_gia/` (122 câu) | Theo 10.4.5 |
| Mở rộng câu hỏi (Query Augmentation) | **Không** | — | Xem mục 8 |

## 8. Hướng phát triển

- **Query Augmentation (mở rộng / viết lại câu hỏi): không làm ở bản này.** Tôi không tìm thấy khái niệm này trong giáo trình trang 63–64 (chữ và hình); nó được Lập nêu ngày 10/12 là một khối của sơ đồ RAG chuẩn, nguồn đó tôi chưa mở được. Lý do không làm: (1) nó tốn thêm một lượt gọi Gemini cho **mỗi** câu hỏi (cộng thêm độ trễ và hạn mức; gói miễn phí đã cạn hạn mức ngày hôm qua); (2) hai câu truy hồi còn sai (22, 117) có đoạn đúng đứng hạng 8 và 9 theo cosine, nghĩa là câu hỏi đã đủ gần tài liệu; chỗ sai là **thứ tự**, việc của xếp hạng lại; (3) chưa có phép đo nào cho thấy cách diễn đạt câu hỏi làm truy hồi bỏ sót đoạn, nên không có căn cứ để biết bước này có giúp hay không. Khi nào làm: nếu bộ câu hỏi thật của thợ (câu cụt, tiếng lóng) cho thấy truy hồi sai theo kiểu đó thì thêm bước viết lại câu hỏi và đo trước / sau trên cùng bộ 122 câu.
- Tìm kiếm lai (BM25 + vector): làm khi có câu sai vì mã số, tên riêng, số hiệu (ví dụ "SH-12010") mà ngữ nghĩa bỏ lỡ.
- CSDL vector thật (`VECTOR` của MariaDB 11.8) khi số đoạn vượt vài nghìn.
- OCR cho tài liệu PDF ảnh quét.
