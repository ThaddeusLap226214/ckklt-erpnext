# Hướng dẫn phần K10 — Trợ lý tra cứu tài liệu xưởng (RAG)

Người làm: **Kim, Tuấn Anh** · Người ráp vào ERPNext: Lập (+ Claude) · Soạn 04/12/2026 · **Nộp sản phẩm: 12/12/2026**

> RAG (Retrieval-Augmented Generation — sinh câu trả lời có tăng cường truy hồi): trước khi mô hình ngôn ngữ lớn (LLM) trả lời,
> hệ thống tìm các đoạn tài liệu liên quan nhất, đưa vào câu lệnh, và bắt mô hình **chỉ trả lời dựa trên đó**.

---

## 1. Làm cái gì — trong một câu

Thợ đứng máy hỏi (gõ hoặc nói) *"Hàn MIG thép 0,6 mm cần đồ bảo hộ gì?"* → hệ thống trả lời ngắn **kèm nguồn**
(`ATLD_Han_QCVN-03-2011.pdf`, trang …) và **chỉ dùng tài liệu mà tài khoản đó được xem**.

| Có làm | Không làm (ghi vào "Hướng phát triển" nếu muốn nói) |
|---|---|
| Tra tài liệu: quy trình vận hành (SOP), an toàn (QCVN), hóa chất (MSDS), bản vẽ, thông số máy | Hỏi số liệu ERPNext ("đơn nào trễ?") — đó là truy vấn dữ liệu có cấu trúc, không phải RAG |
| Trả lời có trích nguồn; không có trong tài liệu thì nói "không tìm thấy" | Tự trả lời khách hàng qua Zalo/Facebook |
| Lọc tài liệu theo vai trò người hỏi | AI Agent tự tạo chứng từ |
| Bộ **30 câu hỏi** kiểm định + bảng chấm điểm | |
| (Nếu kịp) hỏi bằng giọng nói | |

Vì sao đồ án có phần này: đề tài bắt buộc; lý do thật của xưởng là **giữ tri thức cho thợ mới + an toàn** (vấn đề N5 "thông tin nằm trong đầu một người"
— `docs/KienTrucHeThong/3_KienTruc/KienTruc_TongThe.md` mục 1).

## 2. Lý thuyết cần nắm — đọc giáo trình, không cần đọc thêm

Giáo trình HTTTDN (TS. Trịnh Công Duy) — file PDF lớp phát (không đưa lên repo công khai; xin Lập nếu chưa có), **mục 10.4, tr. 63–65**. Trích nguyên văn các ý dùng trong bài:

- 10.4.2 — hai giai đoạn: *"nạp dữ liệu (ingestion) chạy định kỳ hoặc khi tài liệu thay đổi, và truy vấn (query) chạy mỗi khi có câu hỏi"*.
  Nạp gồm 4 bước: thu nạp (kèm *"siêu dữ liệu như phòng ban, ngày ban hành, quyền truy cập"*) → chia đoạn (*"vài trăm token"*) → tạo embedding → lưu vào CSDL vector.
- 10.4.3 — câu hỏi *"được chuyển thành vector bằng chính mô hình embedding đã dùng khi nạp"* → tìm k đoạn gần nghĩa nhất → ghép vào prompt → LLM sinh câu trả lời *"kèm trích dẫn nguồn"*.
- 10.4.4 — system prompt (chỉ dẫn hệ thống): ràng buộc *"chỉ trả lời theo tài liệu"* là *"chốt chặn quan trọng chống hallucination"*.
- 10.4.5 — đánh giá trên bộ câu hỏi kiểm định với 3 tiêu chí: *"độ chính xác câu trả lời"*, *"tính có căn cứ (groundedness)"*, *"chất lượng truy hồi"*.

Thầy hỏi phần này sẽ hỏi đúng các ý trên → mỗi bạn phải tự nói lại được luồng nạp và luồng hỏi, chỉ vào file code tương ứng.

## 3. Kiến trúc đã chốt (đừng đổi nếu không báo Lập)

```
GIAI ĐOẠN NẠP (chạy khi thêm/sửa tài liệu)
TaiLieu_MRP_Locker/**  ──đọc PDF/ảnh──▶ tách đoạn ──▶ embedding ──▶ kho đoạn (văn bản + vector + nguồn + vai trò được xem)

GIAI ĐOẠN HỎI (mỗi câu hỏi)
câu hỏi + vai trò người hỏi ──▶ embedding câu hỏi ──▶ lọc đoạn theo vai trò ──▶ lấy k đoạn gần nhất
        ──▶ prompt (system prompt + đoạn + câu hỏi) ──▶ LLM ──▶ { trả lời, nguồn[] }
```

- **Kho vector:** không dựng CSDL vector riêng. Tài liệu xưởng ít (vài trăm đoạn) → lưu vector dạng thường, tìm bằng tính cosine trong Python
  (quyết định kiến trúc 27/10, `KienTruc_TongThe.md` mục 5.2 dòng 5 — vì Frappe Cloud chạy MariaDB 10.6 chưa có kiểu vector, và để giữ chi phí thấp).
  Giai đoạn A lưu ra file JSON; giai đoạn B chuyển vào bảng của ERPNext (DocType).
- **Phân quyền:** mỗi tài liệu có danh sách vai trò được xem. Lọc **trước** khi tìm đoạn, không lọc sau khi LLM đã đọc.
- **Thư viện:** giữ nhẹ (thuần Python + `numpy` + thư viện đọc PDF + SDK của nhà cung cấp AI). **Tránh LangChain/LlamaIndex** — giai đoạn B phải cài
  vào môi trường Python của ERPNext, thư viện nặng dễ xung đột phiên bản.
- **Nhà cung cấp AI (embedding + LLM):** hai bạn tự chọn một, ghi lý do vào `rag/QUYET-DINH.md` theo 3 tiêu chí: hiểu tiếng Việt · có gói miễn phí / chi phí thấp đủ cho demo ·
  gọi bằng API Python đơn giản. **Khóa API chỉ để trong file `.env`, không commit** (repo công khai).

## 4. Việc cần làm

### Giai đoạn A — chạy độc lập, KHÔNG cần ERPNext (Kim + Tuấn Anh)

| # | Việc | Ai (đề xuất — hai bạn tự đổi) | Xong khi |
|---|---|---|---|
| A1 | **Gom tài liệu** vào `TaiLieu_MRP_Locker/` (hiện mới có 3 QCVN + 1 bản vẽ). Cần thêm: SOP cho 7 công đoạn (đột CNC, chấn CNC, hàn MIG, mài, tẩy dầu/phosphat, sơn tĩnh điện + sấy, lắp ráp) · manual/thông số máy · MSDS sơn bột, hóa chất phosphat | Kim | Mỗi công đoạn có ≥ 1 SOP; có ≥ 2 MSDS; tên file đúng quy ước (dưới) |
| A2 | **Danh mục tài liệu** `rag/danh_muc_tai_lieu.csv`: tên file · loại · công đoạn/máy · vai trò được xem · ngày ban hành · nguồn | Kim | Mọi file trong `TaiLieu_MRP_Locker/` (trừ `07_MasterData`, `08_BaoCao`) có một dòng |
| A3 | **Nạp:** `rag/rag_core/nap.py` đọc danh mục + file → tách đoạn (vài trăm token, giữ số trang) → embedding → `rag/du_lieu/kho_doan.json` | Tuấn Anh | Chạy một lệnh ra file JSON; in được số đoạn theo từng tài liệu |
| A4 | **Hỏi:** `rag/rag_core/hoi.py` hàm `tra_loi(...)` (chữ ký ở mục 5) + system prompt | Tuấn Anh | Chạy dòng lệnh `python -m rag_core.hoi "câu hỏi" --vai-tro "Tho Han"` ra câu trả lời có nguồn |
| A5 | **Bộ 30 câu hỏi kiểm định** `rag/danh_gia/bo_cau_hoi.csv`: câu hỏi · đáp án chuẩn · tài liệu + trang chứa đáp án · vai trò hỏi. Gồm cả câu **không có trong tài liệu** (phải trả "không tìm thấy") và câu **hỏi tài liệu không được xem** (phải không lộ) | Kim | 30 dòng, mỗi dòng có nguồn kiểm được |
| A6 | **Chấm điểm** `rag/danh_gia/cham.py` → bảng 3 tiêu chí (mục 2) cho 30 câu, ghi `rag/danh_gia/KET-QUA.md` | Cả hai | Có bảng điểm + 3–5 câu sai và vì sao sai |

**Quy ước tên file tài liệu** (tên file thành siêu dữ liệu khi nạp): `[Loại]_[Máy hoặc công đoạn]_[Tên ngắn].[đuôi]`
— ví dụ `ATLD_Han_QCVN-03-2011.pdf`, `SOP_ChanGap_CaiDatGocChan.docx`, `Manual_MayDotCNC_Durma.pdf`.

**Quy tắc tài liệu (bắt buộc, `CLAUDE.md` của dự án mục quy tắc cứng 4):**
- QCVN, manual máy, MSDS phải là **bản gốc tải về**, có số hiệu và ngày ban hành. Không tự viết lại rồi gọi là tài liệu gốc.
- SOP nhóm tự soạn được, nhưng **cuối mỗi SOP ghi rõ tham chiếu** (manual nào, QCVN mục nào). Số liệu máy (tốc độ, nhiệt độ sấy…) phải dẫn nguồn.
- Thư mục `TaiLieu_MRP_Locker/` chỉ chứa tài liệu của xưởng — ghi chú, kế hoạch để ở `rag/`.

### Giai đoạn B — ráp vào ERPNext (Lập + Claude, hai bạn hỗ trợ)

| # | Việc | Xong khi |
|---|---|---|
| B1 | DocType "Tài liệu xưởng" (tệp, loại, gắn mẫu tủ `Item` / trạm `Workstation` / công đoạn `Operation`, vai trò được xem) + DocType "Đoạn tài liệu" (văn bản, vector, trang) trong app `ckklt` | Tạo tài liệu trên giao diện ERPNext được |
| B2 | API `ckklt.api.hoi_dap(cau_hoi)` — lấy vai trò người đang đăng nhập → gọi `tra_loi(...)` của giai đoạn A | Gọi API trả JSON có nguồn |
| B3 | Trang chat trên máy tính bảng (Frappe Page) | Thợ đăng nhập, hỏi, thấy câu trả lời + nguồn bấm mở được tệp |
| B4 | (Nếu kịp) giọng nói: thử Web Speech API của trình duyệt (nói → chữ, chữ → nói) | Hỏi bằng giọng nói tiếng Việt được trên máy demo |

Vì giai đoạn A viết đúng chữ ký ở mục 5, B chỉ cần **gọi lại**, không phải viết lại.

## 5. Chữ ký hàm — "cửa nối" giữa giai đoạn A và B

```python
def tra_loi(cau_hoi: str, vai_tro: list[str], k: int = 5) -> dict:
    """Trả về:
    {
      "tra_loi": "…",                      # tiếng Việt, ngắn
      "khong_tim_thay": False,             # True nếu tài liệu không có thông tin
      "nguon": [ {"tai_lieu": "ATLD_Han_QCVN-03-2011.pdf", "trang": 5, "trich": "…"} ]
    }
    """
```

`nap.py` ghi mỗi đoạn tối thiểu: `id`, `tai_lieu`, `trang`, `van_ban`, `vector`, `vai_tro_duoc_xem`, `cong_doan`.
Giữ đúng các khóa này thì giai đoạn B chép thẳng vào DocType.

## 6. Mốc đề xuất (Lập chốt lại với hai bạn)

| Ngày | Mốc |
|---|---|
| 06/12 | A1 ≥ 50% tài liệu · chọn xong nhà cung cấp AI · A3 nạp chạy với 3 QCVN đang có |
| 08/12 | A1, A2, A4 xong · hỏi dòng lệnh được |
| 09/12 | A5, A6 xong (30 câu + bảng điểm) → bàn giao cho giai đoạn B |
| 10–11/12 | B1–B3 ráp vào ERPNext, chạy thử demo; B4 nếu kịp |
| 12/12 | Nộp |

Kẹt quá nửa ngày ở một chỗ → báo nhóm ngay, đừng ôm.

## 7. Làm với Git

```bash
git clone https://github.com/ThaddeusLap226214/ckklt-erpnext.git
cd ckklt-erpnext
git switch -c feat/rag-<tên-việc>        # ví dụ feat/rag-nap-tai-lieu
# … làm, rồi:
git add rag/ TaiLieu_MRP_Locker/
git commit -m "feat(rag): nạp và tách đoạn tài liệu QCVN"
git push -u origin feat/rag-<tên-việc>   # rồi mở Pull Request vào main trên GitHub
```

- Commit mỗi lần xong **một việc trọn** (A1, A3…), message theo dạng `loại(phạm vi): mô tả` (`feat`, `fix`, `docs`).
- **Không commit** `.env`, khóa API, `rag/du_lieu/` (thêm vào `.gitignore` nếu sinh ra file lớn).
- Môi trường ERPNext chạy trên máy: xem `dev/README.md` (đang dựng). Giai đoạn A **không cần** nó.

## 8. Khi bảo vệ — mỗi bạn phải nói được

Thầy hỏi từng người về phần mình. Với K10, chuẩn bị 5 câu:

1. K10 đóng vai trò gì trong hệ thống: nhận gì từ khối nào (tài liệu, mẫu tủ, trạm máy, vai trò người dùng), đưa gì cho ai (thợ tại máy).
2. Vì sao chọn cách này: RAG thay vì tinh chỉnh mô hình (10.4.1); không dựng CSDL vector riêng (mục 3); nhà cung cấp AI đã chọn.
3. Demo một câu hỏi: dữ liệu đi qua file nào, hàm nào.
4. Phân quyền chặn ở bước nào; chứng minh bằng câu hỏi trong bộ 30 câu.
5. Thêm một SOP mới thì làm gì (chép file → thêm dòng danh mục → chạy nạp lại); đổi nhà cung cấp AI thì sửa ở đâu.
