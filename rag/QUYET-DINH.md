# Quyết định thiết kế phân hệ RAG (K10)

(Bản của nhóm 04/12/2026, sửa 10/12/2026: các dòng có nhãn "sửa 10/12" — lý do chi tiết ở `THAY-DOI-2026-12-10.md`.)

## 1. Dịch vụ AI (Embedding & LLM)
- **Nhà cung cấp:** Google Gemini API (qua Google AI Studio).
- **Cách gọi (sửa 10/12):** HTTP bằng `requests` (`rag_core/gemini.py`), không dùng SDK `google-genai`. Lý do: mã chạy trong Python của
  ERPNext, nơi cài SDK kéo `google-auth` lên bản mới hơn bản Frappe ghim; `requests` có sẵn trong Frappe.
- **Mô hình Embedding:** `gemini-embedding-001`, 768 chiều (sửa 10/12: bản đầu để 3072 chiều; 768 nhỏ hơn 4 lần, vẫn do Gemini hỗ trợ), loại tác vụ
  `RETRIEVAL_DOCUMENT` khi nạp và `RETRIEVAL_QUERY` khi hỏi (sửa 10/12).
- **Mô hình LLM:** `gemini-3.5-flash-lite`.
- **Khóa API:** `rag/.env` khi chạy ngoài ERPNext; `site_config.json` (`gemini_api_key`) khi chạy trong ERPNext. Không vào repo.
- **Lý do chọn:** hỗ trợ tiếng Việt · gói miễn phí đủ cho thử nghiệm · gọi được bằng Python.

## 2. Tham số hệ thống (đặt trong `rag_core/cau_hinh.py`, đổi được bằng biến môi trường `RAG_*`)
| Tham số | Bản đầu (04/12) | Hiện tại (10/12) | Lý do đổi |
|---|---|---|---|
| Kích thước đoạn tối đa | ~350 từ | 200 từ | QCVN dài, một đoạn gộp nhiều điều khoản nên vector "loãng"; đoạn ngắn bám sát một ý |
| Chồng lấn | 50 từ | 40 từ | theo tỉ lệ |
| SOP (DOCX) | cả tài liệu một đoạn | chia theo mục "1. … 10." (gộp mục ngắn cho đủ ≥ 80 từ) | mỗi mục (an toàn, thông số…) có vector riêng |
| Văn bản đem embedding | chỉ nội dung đoạn | tiêu đề tài liệu + trang + nội dung | đoạn QCVN không ghi mình thuộc quy chuẩn nào |
| `k` | 5 | 6 | đoạn nhỏ hơn thì cần thêm một đoạn để phủ cùng lượng văn bản (giả thuyết, chưa đo) |
| System prompt | "chỉ dùng đoạn được cung cấp…" | thêm: đọc hết mọi đoạn, nhận ra cách diễn đạt khác, ghép nhiều đoạn | câu 11 (thay đá mài ↔ "thay thế phụ kiện") |
Các giá trị mới là **giả thuyết chuẩn bị trước khi có khóa**; điểm trước / sau ghi ở `danh_gia/KET-QUA.md` khi chạy phần B.

## 3. Lưu trữ
- Giai đoạn phát triển: `rag/du_lieu/kho_doan.json` (không commit).
- Khi tích hợp: DocType `Doan Tai Lieu` (mỗi đoạn một bản ghi, tên = mã đoạn) + `Tai Lieu Xuong`; nạp bằng `rag/nap_vao_erpnext.py` (chạy lại không nhân đôi).
- Quyền (sửa 10/12): hai DocType không mở cho vai trò All; người dùng hỏi qua `ckklt.rag_api.hoi_tai_lieu`, API lọc đoạn theo vai trò thật trên site **trước** truy hồi.
