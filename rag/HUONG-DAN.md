# Hướng dẫn xây dựng phân hệ tra cứu tài liệu xưởng (K10 — RAG)

## 1. Mục tiêu và phạm vi

Phân hệ cho phép người lao động tại xưởng đặt câu hỏi bằng ngôn ngữ tự nhiên (gõ hoặc nói) và nhận câu trả lời ngắn,
**dựa hoàn toàn trên tài liệu của xưởng**, **kèm trích dẫn nguồn** (tên tài liệu, trang), và **chỉ từ những tài liệu mà tài khoản người hỏi được phép xem**.

Ví dụ: *"Hàn MIG cần trang bị bảo hộ gì?"* → câu trả lời + nguồn `ATLD_Han_QCVN-03-2011.pdf`, trang tương ứng.

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Tra cứu quy trình thao tác (SOP), quy chuẩn an toàn, phiếu an toàn hóa chất, hướng dẫn sử dụng máy, bản vẽ | Truy vấn số liệu giao dịch ERPNext (tồn kho, tiến độ đơn) — đây là truy vấn dữ liệu có cấu trúc, không phải RAG |
| Trả lời có trích dẫn; nói rõ "không tìm thấy" khi tài liệu không có thông tin | Trả lời khách hàng; AI Agent tự tạo chứng từ |
| Lọc tài liệu theo vai trò người dùng | |
| Bộ 30 câu hỏi kiểm định và bảng đánh giá | |

## 2. Cơ sở lý thuyết

Giáo trình *Hệ thống thông tin doanh nghiệp* (TS. Trịnh Công Duy), mục 10.4, tr. 63–65:

- RAG (Retrieval-Augmented Generation — sinh câu trả lời có tăng cường truy hồi): trước khi mô hình ngôn ngữ lớn (LLM) trả lời,
  hệ thống *"tự động tìm các đoạn tài liệu liên quan nhất, đưa vào ngữ cảnh và yêu cầu mô hình chỉ trả lời dựa trên đó"* (10.4.1).
- Hai giai đoạn: *"nạp dữ liệu (ingestion) chạy định kỳ hoặc khi tài liệu thay đổi, và truy vấn (query) chạy mỗi khi có câu hỏi"* (10.4.2).
  Nạp gồm: thu nạp kèm siêu dữ liệu → chia đoạn (*"vài trăm token"*) → tạo embedding (vector biểu diễn ngữ nghĩa) → lưu trữ có chỉ mục.
- Truy vấn: câu hỏi *"được chuyển thành vector bằng chính mô hình embedding đã dùng khi nạp"* → tìm k đoạn gần nghĩa nhất → ghép vào prompt → LLM sinh câu trả lời kèm trích dẫn (10.4.3).
- Ràng buộc *"chỉ trả lời theo tài liệu"* trong system prompt (chỉ dẫn hệ thống) là *"chốt chặn quan trọng chống hallucination"* (10.4.4).
- Đánh giá trên bộ câu hỏi kiểm định theo ba tiêu chí: *"độ chính xác câu trả lời"*, *"tính có căn cứ (groundedness)"*, *"chất lượng truy hồi"* (10.4.5).

## 3. Kiến trúc

```
NẠP (khi thêm / sửa tài liệu)
  TaiLieu_MRP_Locker/**  →  trích văn bản theo trang  →  chia đoạn  →  embedding  →  kho đoạn
                                                                          (văn bản · vector · nguồn · trang · vai trò được xem)
TRUY VẤN (mỗi câu hỏi)
  câu hỏi + vai trò người hỏi  →  embedding câu hỏi  →  lọc đoạn theo vai trò  →  k đoạn gần nhất (cosine)
                               →  prompt = system prompt + các đoạn + câu hỏi  →  LLM  →  { trả lời, nguồn[] }
```

Ba quyết định thiết kế (căn cứ: `docs/2-kien-truc-tong-the/KienTruc_TongThe.md` mục 5.1–5.2):

1. **Không dùng CSDL vector riêng.** Kho tài liệu của xưởng nhỏ (cỡ vài trăm đoạn); vector lưu như dữ liệu thường và tính độ tương đồng cosine bằng Python.
   Lý do: MariaDB bản đang phổ biến trên dịch vụ lưu trữ Frappe chưa có kiểu vector, và ràng buộc chi phí của doanh nghiệp. Giai đoạn phát triển lưu kho đoạn ra file JSON (chỉ để chấm điểm ngoài hệ thống); khi tích hợp, DocType của ERPNext là nguồn chuẩn duy nhất (mục 9).
   Kiểm 10/12/2026: MariaDB 11.8.10 của site dev **có** kiểu `VECTOR`; câu về MariaDB trên Frappe Cloud chưa kiểm được.
2. **Lọc phân quyền trước khi truy hồi**, không lọc sau khi LLM đã đọc đoạn văn.
3. **Thư viện tối thiểu** (Python chuẩn, `numpy`, thư viện đọc PDF/DOCX, SDK của nhà cung cấp AI). Không dùng LangChain/LlamaIndex: mã cuối cùng chạy trong môi trường Python của ERPNext, phụ thuộc nặng dễ xung đột phiên bản.

## 4. Yêu cầu về tài liệu

### 4.1. Danh mục tài liệu cần có

Xưởng có 10 khâu: cắt, đột CNC, chấn CNC, hàn điểm, hàn MIG, mài, tẩy dầu – phosphat, sơn tĩnh điện, sấy, lắp ráp – đóng gói
(danh sách máy và kiểu máy: `docs/1-ho-so-doanh-nghiep/BucTranh_DoanhNghiep/NguonLuc_ChiTiet.md` mục 1 và 2.1).

| Loại | Mã loại trong tên file | Yêu cầu tối thiểu | Nguồn hợp lệ |
|---|---|---|---|
| Quy chuẩn an toàn lao động | `ATLD` | Mỗi mối nguy chính có ít nhất một văn bản: hàn điện, thiết bị nâng (cầu trục), máy cắt – đột – chấn (kẹp, ép), mài, hóa chất bể tẩy – phosphat, sơn tĩnh điện (bụi, cháy nổ), lò sấy dùng gas | Bản PDF chính thức của QCVN / TCVN / văn bản pháp luật, tải từ cổng văn bản nhà nước hoặc cơ quan ban hành; ghi đúng số hiệu, cơ quan, năm |
| Phiếu an toàn hóa chất | `SDS` | Mỗi hóa chất dùng trong xưởng: chất tẩy dầu, dung dịch phosphat, bột sơn tĩnh điện | SDS của nhà sản xuất / nhà phân phối, đủ 16 mục theo cấu trúc GHS (Hệ thống hài hòa toàn cầu về phân loại và ghi nhãn hóa chất) |
| Hướng dẫn sử dụng máy | `Manual` | Máy chính: đột CNC, chấn CNC, máy cắt thủy lực, máy hàn MIG | Tài liệu của hãng cho đúng kiểu máy; không có thì dùng kiểu máy tương đương và ghi rõ "tương đương" trong danh mục |
| Quy trình thao tác chuẩn | `SOP` | Ít nhất một SOP cho mỗi khâu (10 SOP) | Nhóm tự soạn (xem 4.3) |
| Bản vẽ, thông số sản phẩm | `BanVe`, `ThongSo` | Bản vẽ và thông số các mẫu tủ | Tài liệu thiết kế của dự án (`TaiLieu_MRP_Locker/02_SanPham/`) |

### 4.2. Yêu cầu chung cho mọi tài liệu

- **Xác thực nguồn:** văn bản pháp quy, SDS, manual phải là **bản gốc tải về**, không tự viết lại nội dung rồi gọi là tài liệu gốc. Mỗi tài liệu có dòng trong danh mục ghi rõ nguồn (đường dẫn URL hoặc cơ quan phát hành) và ngày ban hành / phiên bản.
- **Hiệu lực:** kiểm văn bản pháp quy còn hiệu lực hay đã bị thay thế; nếu đã bị thay thế, dùng văn bản thay thế.
- **Định dạng đọc được:** PDF có lớp văn bản (chọn và sao chép được chữ) hoặc DOCX. PDF dạng ảnh quét cần nhận dạng ký tự (OCR) trước khi nạp, và phải kiểm lại kết quả nhận dạng.
- **Ngôn ngữ:** ưu tiên tiếng Việt. Manual tiếng Anh được chấp nhận; ghi ngôn ngữ trong danh mục và chọn mô hình embedding hỗ trợ đa ngôn ngữ.
- **Quyền phân phối:** repo ở chế độ công khai. Chỉ đưa vào repo tài liệu được phép phân phối công khai (văn bản pháp luật, SDS công bố công khai, tài liệu tự soạn). Tài liệu có bản quyền hoặc không rõ quyền (nhiều manual của hãng) **lưu ngoài repo**, danh mục chỉ ghi nguồn tải.
- **Đặt tên:** `[Loại]_[Khâu hoặc máy]_[Tên ngắn].[đuôi]`, không dấu, không khoảng trắng — ví dụ `ATLD_Han_QCVN-03-2011.pdf`, `SDS_SonTinhDien_<TênSảnPhẩm>.pdf`, `SOP_Chan_CaiDatGocChan.docx`, `Manual_DotCNC_Yawei-HPE.pdf`. Tên file được dùng làm siêu dữ liệu khi nạp.
- **Vị trí:** `TaiLieu_MRP_Locker/` theo thư mục con hiện có (`02_SanPham`, `03_MayMoc`, `04_AnToan`, `05_HoaChat`, `06_SOP`). Thư mục này chỉ chứa tài liệu của xưởng; ghi chú, danh mục, mã nguồn đặt trong `rag/`.

### 4.3. Yêu cầu riêng cho SOP tự soạn

Mỗi SOP gồm các mục: mục đích · phạm vi áp dụng · người thực hiện · thiết bị, vật tư · các bước thao tác (đánh số) · thông số vận hành ·
an toàn và trang bị bảo hộ · kiểm tra chất lượng đầu ra · xử lý sự cố thường gặp · **tài liệu tham chiếu**.

- Mọi thông số kỹ thuật (lực chấn, dòng hàn, nhiệt độ và thời gian sấy, nồng độ bể…) phải dẫn tới manual, SDS hoặc quy chuẩn cụ thể (tên tài liệu, mục / trang).
  Thông số không tìm được nguồn thì ghi rõ "giả định" kèm căn cứ.
- Đầu SOP ghi "Tài liệu nội bộ do nhóm soạn", phiên bản và ngày soạn.
- Mỗi SOP chỉ cho một khâu; câu văn ngắn, mỗi bước một hành động — đây là đơn vị nội dung được chia đoạn và trích dẫn.

### 4.4. Danh mục tài liệu (siêu dữ liệu)

File `rag/danh_muc_tai_lieu.csv`, mỗi tài liệu một dòng:

| Cột | Ví dụ |
|---|---|
| `ten_file` | `ATLD_Han_QCVN-03-2011.pdf` |
| `loai` | ATLD / SDS / Manual / SOP / BanVe / ThongSo |
| `khau` | Han / Chan / Dot / … / Chung |
| `tieu_de` | Tên đầy đủ trên trang bìa |
| `so_hieu`, `ngay_ban_hanh` | Số hiệu văn bản; ngày ban hành hoặc phiên bản |
| `nguon` | URL hoặc nơi phát hành; "nội bộ" với SOP |
| `ngon_ngu` | vi / en |
| `vai_tro_duoc_xem` | Tên **vai trò thật trên site ERPNext** cách nhau bởi `;` (vd. `Manufacturing Manager;CKKLT Tổ trưởng` cho bản vẽ, SOP đột / chấn); `Tat ca` = mọi người dùng nội bộ đã đăng nhập |
| `trong_repo` | co / khong (tài liệu không được phân phối công khai; file `khong` đặt ở thư mục ngoài repo, đường dẫn `RAG_TAI_LIEU_NGOAI_REPO`, mặc định `_luu-tru/tai-lieu-rag-ngoai-repo` cạnh thư mục repo) |
| `ghi_chu` | (thêm 10/12) vd. "tương đương", giới hạn của tài liệu |

## 5. Chuỗi công việc

Mỗi bước có đầu ra kiểm chứng được; bước sau dùng đầu ra của bước trước. Bước 2–3 (tài liệu) và bước 1, 4–8 (mã nguồn) chạy song song được:
các bước mã nguồn dùng trước 3 văn bản QCVN đang có trong `TaiLieu_MRP_Locker/04_AnToan/`.

| # | Việc | Đầu vào | Hoàn thành khi |
|---|---|---|---|
| 1 | **Chuẩn bị môi trường và chọn dịch vụ AI.** Tạo `rag/` theo cấu trúc mục 7; chọn một nhà cung cấp cho embedding và LLM theo ba tiêu chí: hỗ trợ tiếng Việt · chi phí / gói miễn phí đủ cho thử nghiệm · gọi được bằng Python. Ghi lựa chọn và lý do vào `rag/QUYET-DINH.md`. Khóa API đặt trong `rag/.env` | — | Gọi thử embedding một câu tiếng Việt và nhận vector |
| 2 | **Thu thập tài liệu** theo mục 4.1–4.3 | Danh sách máy, khâu | Đủ mức tối thiểu ở bảng 4.1 |
| 3 | **Lập danh mục** `rag/danh_muc_tai_lieu.csv` (mục 4.4) | Tài liệu bước 2 | Mỗi tài liệu có đúng một dòng, đủ cột |
| 4 | **Trích văn bản** (`rag_core/trich.py`): đọc PDF / DOCX → danh sách (trang, văn bản); phát hiện trang không có chữ (ảnh quét) | Tài liệu + danh mục | In được số trang và số ký tự từng tài liệu; liệt kê trang rỗng |
| 5 | **Chia đoạn** (`rag_core/chia_doan.py`): đoạn vài trăm token, không cắt giữa câu, có chồng lấn ngắn giữa hai đoạn liền kề, giữ số trang | Văn bản bước 4 | Thống kê số đoạn, độ dài trung bình; đọc ngẫu nhiên 5 đoạn thấy trọn ý |
| 6 | **Tạo embedding và lưu kho đoạn** (`rag_core/nap.py`): ghi `rag/du_lieu/kho_doan.json`, mỗi đoạn có các khóa ở mục 6 | Đoạn bước 5 + danh mục | Một lệnh chạy lại được toàn bộ giai đoạn nạp; số vector = số đoạn |
| 7 | **Truy hồi** (`rag_core/truy_hoi.py`): embedding câu hỏi → lọc đoạn theo vai trò → k đoạn có cosine cao nhất | Kho đoạn | Với 5 câu hỏi thử, đoạn đúng nằm trong k kết quả; vai trò không được xem thì không có đoạn của tài liệu đó |
| 8 | **Sinh câu trả lời** (`rag_core/hoi.py`, hàm `tra_loi`): system prompt yêu cầu chỉ dùng đoạn được cung cấp, trích nguồn, trả "không tìm thấy" khi thiếu thông tin | Kết quả truy hồi | Chạy dòng lệnh `python -m rag_core.hoi "<câu hỏi>" --vai-tro "<vai trò>"` ra câu trả lời có nguồn |
| 9 | **Bộ câu hỏi kiểm định** `rag/danh_gia/bo_cau_hoi.csv`: 30 câu, trải đều các loại tài liệu; mỗi câu có đáp án chuẩn, tài liệu + trang chứa đáp án, vai trò hỏi. Gồm cả câu **không có trong tài liệu** và câu **hỏi tài liệu ngoài quyền** | Tài liệu + danh mục | 30 dòng, mỗi đáp án đối chiếu được với trang nguồn |
| 10 | **Đánh giá** (`rag/danh_gia/cham.py`): chấm 30 câu theo ba tiêu chí ở mục 2; phân tích câu sai (lỗi truy hồi hay lỗi sinh); điều chỉnh kích thước đoạn, k, system prompt rồi chấm lại | Bước 8 + 9 | `rag/danh_gia/KET-QUA.md`: bảng điểm trước / sau điều chỉnh, phân tích các câu sai |
| 11 | **Tích hợp ERPNext** (trong app `apps/ckklt`): DocType *Tài liệu xưởng* (tệp, loại, khâu, liên kết mẫu tủ `Item` / trạm `Workstation` / công đoạn `Operation`, vai trò được xem) và *Đoạn tài liệu* (văn bản, vector, trang); hàm API `@frappe.whitelist` nhận câu hỏi, lấy vai trò của người dùng đang đăng nhập, gọi `tra_loi`; trang hỏi – đáp cho máy tính bảng | Mã bước 4–8 | Đăng nhập bằng tài khoản thợ, hỏi trên giao diện ERPNext, thấy câu trả lời và mở được tệp nguồn |
| 12 | *(Tùy chọn)* **Giọng nói**: chuyển giọng nói thành văn bản và đọc câu trả lời (ví dụ Web Speech API của trình duyệt) | Bước 11 | Hỏi bằng giọng nói tiếng Việt trên máy demo |

## 6. Giao diện hàm (điểm nối giữa mã RAG và ERPNext)

```python
def tra_loi(cau_hoi: str, vai_tro: list[str], k: int | None = None, kho_doan=None, khoa=None) -> dict:
    # k mặc định theo rag_core/cau_hinh.py; kho_doan, khoa do ERPNext truyền vào (đoạn đọc từ DocType, khóa từ site_config.json)
    # trả về:
    # {
    #   "tra_loi": str,
    #   "khong_tim_thay": bool,
    #   "nguon": [{"tai_lieu": str, "trang": int, "trich": str}, ...]
    # }
```

Mỗi đoạn trong kho có tối thiểu các khóa: `id`, `tai_lieu`, `trang`, `van_ban`, `vector`, `vai_tro_duoc_xem`, `khau`.
Giữ nguyên giao diện này thì bước 11 chỉ cần gọi lại hàm, không viết lại logic.

## 9. Đường nạp thật trong ERPNext (từ 10/12/2026)

`Tai Lieu Xuong` là nguồn chuẩn duy nhất; `kho_doan.json` và `rag_core.nap` (không `--chi-doc`) chỉ còn để chấm điểm ngoài hệ thống (`danh_gia.cham`).

```
lưu / sửa Tai Lieu Xuong (đổi tệp, trang_nap, doan_nap, vai trò, khâu, tiêu đề)
  → ckklt.rag_nap.yeu_cau_nap  → frappe.enqueue (hàng đợi long)  → chay_nap
  → rag_core.nap.doan_tu_tep (trích chữ, chọn trang, chia đoạn)
  → vector lấy từ bộ đệm `Doan Tai Lieu.khoa_cache` (đoạn không đổi: không gọi Gemini), thiếu thì gọi Gemini
  → ghi / xóa Doan Tai Lieu → xóa cache kho trong Redis (ckklt.rag_api.xoa_cache_kho)
```

- Trạng thái (Chưa nạp / Đang nạp / Xong / Lỗi), số đoạn, thông báo hiện trên form `Tai Lieu Xuong`; nút **Nạp lại** gọi `ckklt.rag_nap.nap_lai`.
- Lỗi (kể cả hết hạn mức Gemini): đoạn cũ giữ nguyên; bấm **Nạp lại** khi hết lỗi.
- Đưa danh mục lên ERPNext: `python -X utf8 nap_vao_erpnext.py --cho` (tạo / cập nhật `Tai Lieu Xuong` từ `danh_muc_tai_lieu.csv`, yêu cầu nạp bản ghi chưa nạp; chạy lại an toàn).
- Cột `trang_nap` (PDF) và `doan_nap` (DOCX, số thứ tự đoạn) trong danh mục chọn phần cần nhúng để giảm số lần gọi embedding.
- Hỏi đáp: `rag_api` giữ ma trận vector trong cache Redis của Frappe, chỉ dựng lại khi `Doan Tai Lieu` / `Tai Lieu Xuong` đổi.

## 7. Cấu trúc thư mục `rag/`

```
rag/
├── HUONG-DAN.md            tài liệu này
├── QUYET-DINH.md           dịch vụ AI đã chọn, tham số (kích thước đoạn, k) và lý do
├── danh_muc_tai_lieu.csv   siêu dữ liệu tài liệu (mục 4.4)
├── requirements.txt
├── .env.example            mẫu biến môi trường (khóa API để trống)
├── rag_core/               trich.py · chia_doan.py · nap.py · truy_hoi.py · hoi.py · gemini.py · cau_hinh.py
├── nap_vao_erpnext.py      đưa danh mục lên Tai Lieu Xuong (ERPNext tự nạp đoạn trong job nền)
├── nghiem_thu_erpnext.py   nghiệm thu REST
├── danh_gia/               bo_cau_hoi.csv · cham.py · KET-QUA.md
└── du_lieu/                kho_doan.json (sinh ra khi nạp — không commit)
```

## 8. Quy ước làm việc với Git

- Mỗi việc một nhánh `feat/rag-<việc>` (ví dụ `feat/rag-chia-doan`), mở Pull Request vào `main`.
- Commit theo dạng `loại(phạm vi): mô tả`, ví dụ `feat(rag): chia đoạn có chồng lấn, giữ số trang`.
- Không commit `rag/.env`, khóa API, `rag/du_lieu/`, tài liệu không được phân phối công khai.
- Bước 1–10 không cần chạy ERPNext. Bước 11 cần môi trường ở `dev/README.md`.
