# K10 — Triển khai và nghiệm thu (bước ⑦ Dựng, bước ⑧ Nghiệm thu)

Ngày làm: 10/12/2026 · nhánh `feat/trien-khai-k4-k3-k7` · site `ckklt.localhost` (ERPNext/Frappe v16.35.0).
Thiết kế gốc: `thiet-ke.md`. Tổng hợp cho nhóm (Kim, Tuấn Anh): `../../../rag/THAY-DOI-2026-12-10.md`. Nhật ký thao tác: `../../4-trien-khai/NhatKy_ThucHien.md` mục "10/12/2026 — Hoàn thiện K10".
**Trạng thái (cập nhật tối 10/12/2026): đã chấm 122 câu bằng Gemini thật (104/106 truy hồi đúng); nạp tài liệu chạy trong ERPNext bằng job nền, cache kho vector trong Redis đã làm. Còn 26/45 tài liệu chưa nạp xong vì hết hạn mức embedding ngày của gói miễn phí (xem mục 7). Chi tiết số liệu: `../../../rag/THAY-DOI-2026-12-10.md` mục 11.** Các bảng mục 1–5 dưới đây là kết quả buổi sáng (44 câu, 526 đoạn, vector giả); mục 7 là bản mới nhất.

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
| Hỏi có thông tin → có nguồn; ngoài quyền → bị chặn | Nghiệm thu REST 17:17: `totruong@` có nguồn, `kinhdoanh@` hỏi luật có nguồn, hỏi manual bị chặn; chấm 122 câu: 104/106, chặn 3/4 | Khớp (mục 7); điểm "trước" trên cùng 122 câu: chưa có |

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
| Sau 15:00 ngày 11/12: `python -X utf8 nap_vao_erpnext.py --cho` để nạp 26 tài liệu còn lại (Chưa nạp / Lỗi) | Claude hoặc Lập | Đoạn đã có vector không gọi lại Gemini |
| Chấm lại câu 41 (đã thay câu hỏi), chạy lại `nghiem_thu_erpnext.py` trọn bộ | Claude | Cần hạn mức ngày |
| Quyết định có cắt thêm ~150 đoạn văn bản pháp quy để ≤500 đoạn | Lập quyết | Hiện 648 |
| Manual máy đột CNC; SDS epoxy-polyester; SDS tiếng Việt | Nhóm | Không tìm được bản gốc tải công khai |
| Tách vai trò thợ chấn / thợ đột | Lập quyết | Thêm Role + fixtures |
| Đối chiếu hiệu lực 3 QCVN | Nhóm | |
| Chụp màn hình mục 4 (đã có khóa, kho nạp một phần) | Lập | Làm sau khi nạp đủ |

## 7. Nạp tự động trong ERPNext, cache kho, kiểm VECTOR (tối 10/12/2026)

### 7.1. Luồng nạp (thay dòng C3 #1 ở mục 2; thay L1 ở mục 5)

```
lưu / sửa Tai Lieu Xuong (đổi tệp, trang_nap, doan_nap, vai trò, khâu, tiêu đề)
  → ckklt.rag_nap.yeu_cau_nap (trạng thái Đang nạp) → frappe.enqueue(queue="long", deduplicate)
  → chay_nap: rag_core.nap.doan_tu_tep (trích chữ, chọn trang, chia đoạn; mã đọc qua ckklt_rag_path, không chép)
  → vector: tra Doan Tai Lieu.khoa_cache; thiếu thì gọi Gemini (khúc 60 đoạn, thử lại 3 lần cách 60 giây)
  → chỉ khi đủ vector: ghi / sửa / xóa Doan Tai Lieu → commit → xóa cache Redis → trạng thái Xong (+ thông báo "N đoạn gọi Gemini, M lấy từ bộ đệm")
```

| Thành phần | Nằm ở đâu |
|---|---|
| Job, nút Nạp lại (`nap_lai`, cần quyền sửa), xóa đoạn khi xóa tài liệu | `apps/ckklt/ckklt/rag_nap.py` |
| Trường mới: `trang_nap`, `doan_nap`, `trang_thai_nap`, `so_doan`, `nap_luc`, `thong_bao_nap`; Select `loai` thêm TDS, PhapQuy | `tai_lieu_xuong/` (json, py, js: nút, chấm màu trạng thái, realtime `k10_nap`) |
| Trường mới `khoa_cache` (bộ đệm vector trong CSDL, có chỉ mục) | `doan_tai_lieu/` |
| Đồng bộ danh mục lên ERPNext (không còn đọc `kho_doan.json`) | `rag/nap_vao_erpnext.py` |
| Lỗi 429 ngày: báo Lỗi ngay khi `retryDelay` > 300 giây | `rag/rag_core/gemini.py`, `rag_nap._embedding_co_thu_lai` |

**Việc (b) đã làm** (bỏ dòng "(b) chưa làm, chờ Lập"). Môi trường: `python-docx` cài vào bench (container thiếu), thêm `pypdf`, `python-docx` vào `pyproject.toml`; `bench migrate`; **không có gì để `export-fixtures`** (DocType của app, không Custom Field / Role mới).

### 7.2. Nghiệm thu nạp tự động (REST, `nghiem_thu_erpnext.py`, 17:17)

| Kiểm | Mong đợi | Máy ra | Khớp? |
|---|---|---|---|
| Bỏ trang 21 khỏi `trang_nap` SH-12010 | job tự chạy, số đoạn giảm | 19 → 16, CSDL 16 bản ghi | Khớp |
| Đoạn không đổi có gọi lại Gemini? | 0 lần | "16 đoạn: 0 gọi Gemini, 16 lấy từ bộ đệm" | Khớp |
| Hết hạn mức ngày giữa lúc nạp | Lỗi, đoạn cũ nguyên | trạng thái Lỗi, 16 đoạn còn nguyên | Khớp |
| Tổ trưởng bấm Nạp lại | bị chặn | 403 | Khớp |
| Hỏi đáp sau khi nạp lại | có nguồn | HTTP 417 (429) | **Chưa kiểm** |
| Khôi phục `trang_nap` → 19 đoạn, chỉ 3 đoạn gọi Gemini | | cần hạn mức | **Chưa kiểm** |
| Nút Nạp lại → 0 lần gọi | | phụ thuộc dòng trên | **Chưa kiểm** (script đã sửa để ghi "bỏ qua") |

Tổng: 20 đạt · 1 không đạt (lỗi kịch bản vừa nêu) · 2 bỏ qua.

### 7.3. Cache kho vector (việc a)

`rag_api._doc_kho_doan`: ma trận numpy trong `frappe.cache`, dấu mốc = (số bản ghi, lần sửa cuối) của `Doan Tai Lieu` và `Tai Lieu Xuong`; xóa ở `on_update` / `on_trash` của `Doan Tai Lieu` và sau job nạp. Đo trong bench, 274 đoạn: lần 1 1,054 s, lần 2 0,002 s, lần 3 0,001 s. Chưa đo hai lần hỏi REST liên tiếp (429 lúc đó).

### 7.4. Số liệu hiện tại

`Tai Lieu Xuong`: Xong 19 (258 đoạn) · Lỗi 9 · Chưa nạp 17; `Doan Tai Lieu` 274. Chấm 122 câu (kho cục bộ 648 đoạn): truy hồi 104/106, căn cứ 105/106, chính xác 104/106, từ chối 12/12, chặn ngoài quyền 3/4 (câu 41 thiết kế sai, đã thay). `kiem_dap_an`: 0 lỗi.

### 7.5. Kiểm VECTOR của MariaDB

MariaDB **11.8.10**; trong CSDL tạm (root container, đã DROP): `VECTOR(3)`, `VECTOR INDEX`, `VEC_DISTANCE_COSINE` chạy được. Site dev **có** hỗ trợ; Frappe Cloud: **chưa kiểm**.

## 8. 11/12/2026: xếp hạng lại, kiểm câu 22 / 30 / 107, nạp ghi bộ đệm theo lô

### 8.1. Bảng ①–⑥

| Việc | Làm gì | Bằng chứng (kiểm cái gì, số thật) | Trạng thái |
|---|---|---|---|
| ① Xếp hạng lại | `rag_core/truy_hoi.py`: lọc vai trò → 20 đoạn theo cosine → 1 lượt Gemini chấm 0–10 (JSON) → tối đa 4 đoạn mỗi tài liệu, 2 đoạn mỗi trang → 6 đoạn. Lỗi / hết hạn mức / JSON sai → lùi về cosine như cũ. `hoi.tra_loi` dùng chung nên ERPNext (`rag_api.py`) không cần sửa | Chạy thật câu 22: SOP_TayDauPhosphat_XuLyBeMat (đúng nguồn) vào top 6 với điểm 5, trước đó không có. 3 kiểm thử máy (cap mỗi tài liệu; lỗi → cosine; đoạn ngoài quyền không vào ứng viên) | Xong; tổng điểm không tăng (mục 8.3) |
| ② Câu 22, 30, 107 | Mục 8.2 | Trích nguyên văn từng trang | Xong; 107 sửa từ khóa + đáp án mẫu, 30 sửa mã nhận trích dẫn |
| ③ Chấm lại 122 câu + nghiệm thu ERPNext | Chấm trước / sau, nghiệm thu 23/23 | Mục 8.3 | Xong; bản cuối còn 8 câu chờ hạn mức |
| ④ Query Augmentation | Không làm | Ghi ở `thiet-ke.md` mục 8, kèm lý do | Xong |
| ⑤ Thiết kế K10 | Bảng khối RAG chuẩn → có / không + ghi nhận lệch chuẩn | `thiet-ke.md` mục 7, 8; nguồn giáo trình 10.4.2–10.4.3 trang 63–64 đã mở đọc cả chữ lẫn Hình 10.3, 10.4 | Xong |
| ⑥ Nạp ghi bộ đệm theo lô | `rag_core/bo_dem_vector.py` + `nap.tao_vector_con_thieu` (callback sau từng lô 20 đoạn); `rag_nap.py` ghi `private/k10_bo_dem_vector.jsonl` của site; `nap.py` máy cũng lưu sau từng lô | `rag/kiem_thu/test_nap_theo_lo.py` đạt: giả lập 429 ngày ở lô 3 → 40 vector còn trong file, lần sau chỉ gửi 10 văn bản; lỗi tạm thời → thử lại không gửi lại lô đã xong; dòng cuối bị cắt khi tắt giữa chừng thì bỏ qua. Chạy trong ERPNext: nghiệm thu 11/12, nạp lại SH-12010 chỉ gọi Gemini cho 3 đoạn mới | Xong |

### 8.2. Câu 22, 30, 107 — mở đúng trang, trích nguyên văn

| Câu | Trang nêu trong bộ câu hỏi | Nguyên văn trong trang | Kết luận: sai ở đâu |
|---|---|---|---|
| 22 "khu bể hóa chất, treo khung tủ bằng cầu trục có được đứng dưới tải không?" | `SOP_TayDauPhosphat_XuLyBeMat.docx` trang 1 (mục 7) | "Không đứng dưới tải đang treo trên cầu trục" | **Đáp án mẫu ĐÚNG**, không sửa. Lỗi ở **truy hồi**: lần 10/12 đoạn này không vào top 6; trang `SOP_AnToan_NoiQuyChungVaBaoHo.docx` cũng có câu "Không đứng dưới tải đang treo" nên câu trả lời đúng nội dung nhưng dẫn nguồn khác. Đo offline: đoạn đúng đứng hạng 8 cosine, trong 20 ứng viên; chạy thật có rerank thì vào top 6. Chấm "truoc-rerank" vẫn sai (đúng như mong đợi vì tắt rerank) |
| 30 "máy chấn BP-3305CNC dừng máy ngay khi nguy hiểm bằng cách nào?" | `Manual_ChanCNC_Baileigh-BP3305CNC.pdf` trang 9 | "In the event of incorrect operation or dangerous conditions, the machine can be stopped immediately by pressing the E-STOP button" (tr. 27, 28 lặp lại) | **Đáp án mẫu ĐÚNG, truy hồi ĐÚNG, câu trả lời ĐÚNG** ("nhấn nút dừng khẩn cấp (E-STOP)"). Lỗi ở **cách nhận trích dẫn**: mô hình viết `[file.pdf tr.9, tr.27, tr.28]`, biểu thức chính quy cũ chỉ nhận "trang N" nên coi là không trích dẫn. Sửa `hoi.tach_trich_dan` (nhận `tr.`, danh sách nhiều trang); lỗi này cũng làm bước chọn nguồn hiển thị trong ERPNext rơi về toàn bộ đoạn. Sau sửa: câu 30 đạt |
| 107 "Khu đột ồn quá có bắt buộc đeo nút tai không?" | `ATLD_TiengOn_QCVN-24-2016-BYT.pdf` trang 6 | "nếu chưa thực hiện được các giải pháp giảm mức áp suất âm xuống dưới 85 dBA thì phải thực hiện chế độ bảo vệ thính lực cho người lao động" | Đáp án mẫu **đúng nhưng thiếu**: nguồn thứ hai `SOP_AnToan_NoiQuyChungVaBaoHo.docx` mục 4 ghi "Đột CNC: nút tai chống ồn, kính bảo hộ". Hệ thống trả lời "Có, bắt buộc … nút tai" dẫn SOP: đúng với quy định xưởng, nhưng từ khóa chỉ nhận "85 / thính lực" nên chấm sai. Sửa: thêm vào đáp án mẫu ý SOP và từ khóa `nút tai`. **Đây là việc nới cách chấm, có căn cứ nguyên văn, không phải nới để lên điểm**: truy hồi vẫn đòi đúng QCVN trang 6; điểm 104/106 → 105/106 chủ yếu do câu 30 và 107 |

Điểm lưu ý: câu trả lời cho 107 không nêu điều kiện luật (85 dBA); nếu cần trả lời đủ cả hai nguồn thì sửa chỉ dẫn hệ thống, chưa làm.

### 8.3. Điểm chấm 122 câu

| Lần | Truy hồi đúng | Có căn cứ | Chính xác | Từ chối | Chặn ngoài quyền | Giây / câu |
|---|---|---|---|---|---|---|
| 10/12 `sau` (mã cũ) | 104/106 | 105/106 | 104/106 | 12/12 | 4/4 | không đo |
| 11/12 `truoc-rerank` (tắt rerank, đã sửa trích dẫn + từ khóa 107) | 104/106 | 106/106 | 105/106 | 12/12 | 4/4 | **3,4** (trung vị 2,0) |
| 11/12 `rerank` (tối đa 3 đoạn mỗi tài liệu) | 105/106 | 105/106 | 105/106 | 12/12 | 4/4 | **9,1** (trung vị 4,2) |
| 11/12 `rerank-trang` (4 đoạn mỗi tài liệu, 2 đoạn mỗi trang; **bản đang dùng**) | **106/106** | 103/106 | 105/106 | 12/12 | 4/4 | 9,7 (trung vị 3,9) |

Đạt trọn câu: `truoc-rerank` 120/122 · `rerank` 120/122 · `rerank-trang` 119/122 (121/122 câu có xếp hạng lại, 1 câu lùi về cosine vì Gemini báo quá tải 503).

**Đọc điểm cho đúng:** xếp hạng lại **không làm tổng điểm tăng**. Nó cứu câu 22 và 117 nhưng các lượt có xếp hạng lại hỏng 2 câu khác, và mỗi lượt hỏng câu khác nhau:

| Câu | Lượt hỏng | Vì sao |
|---|---|---|
| 115 "báo cáo tình hình tai nạn lao động gửi trước ngày nào" | `rerank` | **Lỗi do luật chọn đoạn mới thêm.** Trả lời mốc của Sở (15/7, 25/01) thay vì của người sử dụng lao động (05/7, 10/01). Gemini cho 9 đoạn cùng 10 điểm; ba đoạn chồng lấn của trang 19 chiếm hết 3 chỗ của Nghị định 39, trang 18 bị loại. Sửa: giới hạn theo trang (`TOI_DA_MOI_TRANG` = 2), tài liệu 4. Chấm lại: **đạt**, trả lời đúng mốc của người sử dụng lao động |
| 55 "hóa chất dính lên quần áo và da" | `rerank` | Nội dung đúng, dẫn thêm một trang (Microlok trang 1) không nằm trong đoạn truy hồi. Lượt sau đạt |
| 21 "nhiệt độ sấy sơn tủ LOCKER-6N" | `rerank-trang` | Truy hồi đúng SOP sấy nhưng mô hình trả "KHÔNG TÌM THẤY"; hai lượt trước đạt, hỏi lại 3 lần tối 11/12 đều ra 190°C → dao động của mô hình |
| 87 "bảo trì tuần máy chấn" | `rerank-trang` | Nội dung đúng, có trích dẫn không hợp lệ; hai lượt trước đạt |
| 119 "đồ bảo hộ thợ hàn điện" | `rerank-trang` | Nội dung đúng, mô hình ghi nguồn sai khuôn (gõ nhầm tên file); hai lượt trước đạt |

Chênh 1–2 câu giữa các lượt nằm trong dao động của mô hình, nên **không được nói xếp hạng lại làm hệ thống chính xác hơn**; chỉ nói được: sửa đúng hai câu truy hồi sai đã biết, đổi lại mỗi câu tốn 2 lượt gọi và chậm hơn khoảng 2 giây (trung vị 2,0 → 4,2 giây). Câu 117 đạt theo từ khóa, nhưng câu trả lời nói về "chai" chứa khí nhiều hơn "bình chịu áp lực".

**Nghiệm thu ERPNext 11/12: 23/23 đạt** (tối 11/12 chạy lại trên bản cuối), gồm nạp lại chỉ gọi Gemini cho 3 đoạn mới (việc ⑥).

Hạn mức: gói miễn phí 500 lượt sinh/ngày; một lượt chấm 122 câu tốn khoảng 244. Hết hạn mức thì trang Tra cứu báo "Dịch vụ AI đang bận hoặc hết hạn mức" → **không chấm lại trong 24 giờ trước demo**.

### 8.4. Việc còn lại (Hướng phát triển)

- Ép khuôn trích dẫn nguồn (3 câu nội dung đúng hoặc gần đúng bị trừ điểm vì ghi nguồn sai khuôn hay từ chối nhầm: 21, 87, 119).
- Chấm nhiều lượt để tách dao động của mô hình khỏi tác dụng thật của từng thay đổi.
