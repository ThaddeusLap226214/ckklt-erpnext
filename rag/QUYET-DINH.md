# Quyết định thiết kế phân hệ RAG (K10)

## 1. Dịch vụ AI (Embedding & LLM)
- **Nhà cung cấp:** Google Gemini API (qua Google AI Studio), sử dụng SDK chính thức `google-genai`.
- **Mô hình Embedding:** `gemini-embedding-001` (hỗ trợ đa ngôn ngữ, tiếng Việt tốt).
- **Mô hình LLM:** `gemini-3.5-flash-lite` (tốc độ nhanh, chi phí thấp/miễn phí ở Free Tier, hỗ trợ tiếng Việt tốt và tuân thủ system prompt chống hallucination).
- **Lý do lựa chọn:**
  1. **Hỗ trợ tiếng Việt:** Cả embedding và LLM của Gemini đều xử lý tiếng Việt tự nhiên tốt, phù hợp với tài liệu xưởng (QCVN, SOP, SDS).
  2. **Chi phí:** Có gói miễn phí (Free Tier) đủ cho giai đoạn phát triển, nạp vài trăm đoạn tài liệu và chạy bộ 30 câu hỏi kiểm định.
  3. **Tích hợp Python:** SDK `google-genai` gọn nhẹ, ít phụ thuộc, dễ chạy trong môi trường Python của ERPNext/Frappe sau này (không cần LangChain/LlamaIndex).

## 2. Tham số hệ thống (dự kiến ban đầu, sẽ tinh chỉnh ở Bước 10)
- **Kích thước đoạn (chunk size):** ~400–500 từ (hoặc ~1500–2000 ký tự), không cắt giữa câu.
- **Chồng lấn (overlap):** ~50–80 từ giữa hai đoạn liền kề để giữ ngữ cảnh.
- **Số đoạn truy hồi (`k`):** `5` đoạn gần nhất (theo độ tương đồng cosine).
- **Lưu trữ giai đoạn phát triển:** File JSON (`rag/du_lieu/kho_doan.json`); khi tích hợp sẽ chuyển vào DocType của ERPNext.
