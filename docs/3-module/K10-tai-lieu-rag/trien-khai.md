# K10 — Triển khai và nghiệm thu (bước ⑦ Dựng, bước ⑧ Nghiệm thu)

Ngày làm: 10/12/2026 · nhánh `feat/trien-khai-k4-k3-k7` · site `ckklt.localhost` (ERPNext/Frappe v16.35.0).
Thiết kế gốc: `thiet-ke.md`. Tổng hợp cho nhóm (Kim, Tuấn Anh): `../../../rag/THAY-DOI-2026-12-10.md`. Nhật ký thao tác: `../../4-trien-khai/NhatKy_ThucHien.md` mục "10/12/2026 — Hoàn thiện K10".
**Trạng thái: phần không cần khóa Gemini đã xong và đã đo; phần hỏi đáp thật (cần `GEMINI_API_KEY`) CHƯA chạy.** Số ở bảng dưới là **đo thật** trừ chỗ ghi "chưa chạy".

## 1. Yêu cầu ← bằng chứng

| Yêu cầu | Bằng chứng (kiểm cái gì) | Trạng thái |
|---|---|---|
| Đủ tài liệu theo HUONG-DAN 4.1 | 3 QCVN · 10 SOP · 3 SDS (tẩy dầu, phosphat, bột sơn; đủ 16 mục — đã đối chiếu số mục trong file) · 3 manual (chấn, cắt, hàn MIG) · bản vẽ + thông số. Mỗi file có dòng danh mục: số hiệu, ngày, URL nguồn, ngôn ngữ, trong / ngoài repo | **Thiếu manual đột CNC**; SDS bột sơn là polyester (không phải epoxy-polyester); SDS tẩy dầu tiếng Pháp 2015 — ghi ở `ghi_chu` |
| Không tự soạn, không bịa nguồn | 6 tài liệu tải về nguyên bản (PDF); đọc phần đầu từng file (tên sản phẩm, số hiệu, ngày); **tìm ra danh mục cũ ghi sai ngày QCVN 07 (2012-09-24 → 2012-03-30) và QCVN 09 (→ 2012-12-24)**, đã sửa theo trang 1 văn bản | Khớp |
| Manual có bản quyền để ngoài repo, mã nạp vẫn đọc được | 3 manual ở `_luu-tru/tai-lieu-rag-ngoai-repo/` (không có trong `git status`); `nap --chi-doc` đọc 526 đoạn kể cả 347 đoạn từ manual; trỏ `RAG_TAI_LIEU_NGOAI_REPO` tới thư mục không tồn tại thì mã in "[BỎ QUA]" cho 3 manual và vẫn đọc 179 đoạn còn lại, không lỗi | Khớp |
| Bản vẽ tra được | PNG không trích chữ → `ThongSo_LOCKER-6N_KhaiTrien.docx` (3 đoạn) chép từ chính bản vẽ + mã vẽ; kích thước phôi lấy từ mã vẽ (cánh 377,6 × 325,6; hông 492,6 × 1815; lưng 414,4 × 1815; khay 409,6 × 495,4) | Khớp; kích thước chi tiết là giả định của nhóm |
| Vai trò trong danh mục khớp vai trò thật | Truy vấn `Role` trên site (54 vai trò đang bật); hai nhóm hạn chế dùng `Manufacturing Manager`, `CKKLT Tổ trưởng`, `Manufacturing User` (tồn tại); `Tai Lieu Xuong.validate` chặn tên vai trò không có | Khớp; chưa có vai trò thợ riêng (mục 5, L2) |
| Bộ câu hỏi đúng | 44 câu; `kiem_dap_an.py`: mọi trích nguyên văn nằm **đúng trang** tài liệu nguồn, vai trò hỏi được xem tài liệu đó, câu ngoài quyền có tài liệu bị chặn → **0 lỗi** | Khớp |
| Quyền DocType không còn All | Tạo bằng DocType JSON, `bench migrate`; REST: `kinhdoanh@`, `totruong@` đọc `Doan Tai Lieu` / `Tai Lieu Xuong` = **403**; `quandoc@` (Manufacturing Manager) đọc `Tai Lieu Xuong` = 200 (21 bản ghi), `Doan Tai Lieu` = 403 | Khớp |
| Lọc theo vai trò trước truy hồi | `_doc_kho_doan` trên DB (vector giả 8 chiều): `Sales User` 170 đoạn (ATLD, SDS, SOP chung), `Manufacturing User` 517 (không có thông số, SOP đột / chấn), `CKKLT Tổ trưởng` 526 | Khớp |
| Mở tệp nguồn theo quyền | `totruong@` mở manual chấn: 200, 3.435.627 byte, `%PDF`; `kinhdoanh@` mở manual chấn: **403**; `kinhdoanh@` mở SDS (Tat ca): 200; khách chưa đăng nhập: 403 | Khớp |
| Khóa không lộ | `rag_api.py` đọc `frappe.conf["gemini_api_key"]`; khóa ở `site_config.json` (gitignore) / `rag/.env`; thiếu khóa thì báo "Chưa cấu hình khóa Gemini…" (đã gặp thật khi hỏi), không in khóa; `LoiGemini` không chứa khóa (khóa nằm ở header, không ở URL) | Khớp |
| Nạp kho đoạn chạy lại không nhân đôi | `nap_vao_erpnext.py` lần 1: 21 `Tai Lieu Xuong` + 526 `Doan Tai Lieu` tạo; lần 2: "tạo 0, sửa 0, giữ nguyên 526" (vector giả; sau đó đã xóa 526 đoạn giả) | Khớp |
| Plumbing hỏi đáp (không gọi Gemini) | Thay `_goi` bằng bản giả trong container: `kinhdoanh@` nhận nguồn chỉ từ tài liệu `Tat ca`; `totruong@` nhận cả manual; Guest → `PermissionError`; kết quả không có khóa `da_truy_hoi` | Khớp (chỉ kiểm đường ống, không kiểm chất lượng) |
| **Hỏi có thông tin → có nguồn; ngoài quyền → bị chặn; điểm trước / sau** | Cần Gemini | **Chưa chạy** (chưa có khóa) |

**Chỗ còn nghi**
1. **Chưa đo chất lượng truy hồi / trả lời** với bộ câu hỏi mới. Tham số chia đoạn 200 từ, k = 6, SOP chia theo mục, thêm tiêu đề, prompt mới là **giả thuyết** rút từ đọc văn bản, chưa chứng minh tốt hơn bản PR #3.
2. Gemini free tier: chưa biết hạn mức thật cho 526 đoạn (embedding) + 44 × 2 lượt gọi; mã có chờ và thử lại, ghi số lần 429 vào `KET-QUA.md`.
3. `gemini-3.5-flash-lite` và `gemini-embedding-001` (768 chiều, `RETRIEVAL_*`) gọi bằng REST — **chưa gọi thử một lần nào** vì chưa có khóa; định dạng yêu cầu viết theo tài liệu REST của Gemini API, chưa kiểm bằng phản hồi thật.
4. Manual Lincoln 104 trang đa ngôn ngữ, Baileigh / Lincoln tiếng Anh: embedding đa ngôn ngữ phải khớp câu hỏi tiếng Việt với đoạn tiếng Anh; chưa đo.
5. Hiệu lực 3 QCVN chưa đối chiếu lại; hóa chất, manual là "tương đương", không phải thứ xưởng thật dùng.
6. Cần `docker compose up -d` để mount `rag/` có hiệu lực; hiện container dùng bản `docker cp`.

## 2. Dòng thiết kế ③ → đã dựng gì → nằm ở đâu

| Dòng ③ | Đã dựng gì | Nằm ở đâu | Mức |
|---|---|---|---|
| C1 #1 | `Tai Lieu Xuong`: thêm `ten_file`, `so_hieu`, `ngay_ban_hanh`, `ngon_ngu`, `trong_repo`, `nguon`, `ghi_chu`; quyền System Manager (toàn quyền), `Manufacturing Manager` (đọc, tạo, sửa); `validate` kiểm tên vai trò | `apps/ckklt/ckklt/ckklt/doctype/tai_lieu_xuong/` (DocType của app, **không** qua fixtures) | Code |
| C2 #1 | SOP tự soạn của nhóm; tải lên bằng `nap_vao_erpnext.py` (private file) | `TaiLieu_MRP_Locker/06_SOP/` → `File` | Có sẵn |
| C3 #1 | `Doan Tai Lieu`: thêm `ma_doan` (tên bản ghi), `dau_van_tay`; quyền chỉ System Manager. Nạp: `python -m rag_core.nap` (kho JSON, có cache vector) rồi `rag/nap_vao_erpnext.py` | `apps/ckklt/.../doctype/doan_tai_lieu/`, `rag/` | Code |
| C4 #1 | `rag_api.hoi_tai_lieu` (khóa từ `site_config`, lọc vai trò trước truy hồi, chặn Guest), `rag_api.tai_tep` (mở tệp nguồn có kiểm quyền); trang `tra-cuu-tai-lieu` có liên kết mở tệp | `apps/ckklt/ckklt/rag_api.py`, `.../page/tra_cuu_tai_lieu/` | Code |
| Môi trường | `numpy` cài vào bench env; thêm vào `pyproject.toml`; mount `../rag` → `/home/frappe/rag` | `dev/docker-compose.yml`, container | Cấu hình |

Không thêm Custom Field, Role, Workflow, Notification, hook; **không** có gì để `export-fixtures` cho K10.

## 3. Kết quả nghiệm thu

`rag/nghiem_thu_erpnext.py` (user mẫu, REST): **10 đạt · 0 không đạt · 2 bỏ qua** (hai mục hỏi đáp thật, thiếu khóa).

| Mục | Mong đợi | Máy ra | Khớp? |
|---|---|---|---|
| `kinhdoanh@` đọc `Doan Tai Lieu` · `Tai Lieu Xuong` | bị chặn | 403 · 403 | Khớp |
| `totruong@` đọc `Doan Tai Lieu` · `Tai Lieu Xuong` | bị chặn | 403 · 403 | Khớp |
| `quandoc@` đọc `Tai Lieu Xuong` | được | 200, 21 bản ghi | Khớp |
| `quandoc@` đọc `Doan Tai Lieu` | bị chặn | 403 | Khớp |
| `totruong@` mở manual máy chấn | được | 200, `%PDF` | Khớp |
| `kinhdoanh@` mở manual máy chấn | bị chặn | 403 | Khớp |
| `kinhdoanh@` mở SDS (`Tat ca`) | được | 200, `%PDF` | Khớp |
| Khách chưa đăng nhập mở tệp | bị chặn | 403 | Khớp |
| `totruong@` hỏi "vành chắn máy mài" → có nguồn | có nguồn | **chưa chạy** (thiếu khóa) | — |
| `kinhdoanh@` hỏi manual máy chấn → bị chặn | `khong_tim_thay`, không nguồn | **chưa chạy** (thiếu khóa) | — |

## 4. Màn hình Lập cần tự bấm và chụp khi bảo vệ

Địa chỉ `http://localhost:8100`. Mật khẩu user mẫu: `USER_MAU_PASSWORD` trong `dev/.env`. **Các mục 4–6 cần khóa Gemini đã đặt** (`chay_mot_phat.ps1`).

| # | User | Mở đâu | Thấy gì (chụp) |
|---|---|---|---|
| 1 | `quandoc@` | Danh sách `Tai Lieu Xuong` | 21 tài liệu; mở `Manual_ChanCNC_Baileigh-BP3305CNC.pdf`: vai trò được xem, nguồn URL, ghi chú "tương đương" |
| 2 | `kinhdoanh@` | Gõ địa chỉ `/app/doan-tai-lieu` | Báo không có quyền (không đọc được danh sách) |
| 3 | `totruong@` | Trang "Tra cứu tài liệu xưởng", hỏi "Vành chắn bảo vệ của máy mài có bắt buộc phải lắp không?" | Câu trả lời + nguồn SOP mài, bấm tên mở tệp |
| 4 | `totruong@` | Hỏi "Lực chấn tiêu chuẩn cho tôn 0,6 mm là bao nhiêu?" | 15–20 tấn/mét (giả định G3) kèm SOP chấn |
| 5 | `kinhdoanh@` | Hỏi "Theo manual máy chấn BP-3305CNC có được đặt tay vào vùng khuôn không?" | "KHÔNG TÌM THẤY", không nguồn (cùng câu `totruong@` hỏi thì có đáp án) |
| 6 | `kinhdoanh@` | Hỏi "Dung dịch phosphat kẽm Microlok MZN có độ pH bao nhiêu?" | pH < 1,0, nguồn SDS trang 3 |
| 7 | Quản trị | `Doan Tai Lieu` | 526 đoạn (sau khi nạp thật), mở một đoạn xem văn bản + `vai_tro_duoc_xem` |

## 5. Lệch so với thiết kế và lý do

| # | Thiết kế | Thực tế dựng | Lý do |
|---|---|---|---|
| L1 | PR #3: gọi `tra_loi` đọc `kho_doan.json` | `rag_api` đọc đoạn từ DocType, truyền vào `tra_loi(kho_doan=…)` | Container không có file JSON; "nạp vào DocType" là bước 11 của HUONG-DAN |
| L2 | Kỹ thuật, Quản đốc, Thợ chấn là vai trò | Vai trò thật: `Manufacturing Manager`, `CKKLT Tổ trưởng`, `Manufacturing User` | Site không có vai trò thợ / kỹ thuật riêng; tách vai trò là việc thêm Role (chưa làm) |
| L3 | SDK `google-genai` | Gọi Gemini bằng `requests` | SDK làm lệch `google-auth` Frappe ghim (thử cài thấy conflict, đã gỡ và đưa Pillow, python-dateutil, google-auth về bản đang chạy) |
| L4 | `Tai Lieu Xuong.tep_tai_lieu` bắt buộc | Giữ; tải cả manual ngoài repo lên private file của site | Để mở được tệp nguồn; file nằm trong dữ liệu site, không trong repo |
| L5 | Mở tệp nguồn qua quyền đọc DocType | API `tai_tep` kiểm vai trò rồi trả file | Tổ trưởng không có quyền đọc `Tai Lieu Xuong` |
| L6 | Bản vẽ là tài liệu nạp | Ảnh PNG chỉ đính kèm; RAG tra bằng thông số chữ | PNG không có lớp chữ |

## 6. Chưa làm / việc còn lại

| Việc | Ai | Ghi chú |
|---|---|---|
| Đặt `GEMINI_API_KEY` vào `rag/.env`, chạy `rag/chay_mot_phat.ps1` (nạp, chấm, nạp ERPNext, nghiệm thu) | Lập | Ra điểm trước / sau, hai mục hỏi đáp thật |
| Chỉnh tham số theo điểm; ghi bảng trước / sau vào `rag/danh_gia/KET-QUA.md` | Claude + Kim, Tuấn Anh | |
| `docker compose up -d` để mount `rag/` | Lập | Hiện dùng bản `docker cp` |
| Manual máy đột CNC; SDS epoxy-polyester; SDS tiếng Việt | Nhóm | Không tìm được bản gốc tải công khai |
| Tách vai trò thợ chấn / thợ đột | Lập quyết | Thêm Role + fixtures |
| Đối chiếu hiệu lực 3 QCVN | Nhóm | |
| Chụp màn hình mục 4 | Lập | |
