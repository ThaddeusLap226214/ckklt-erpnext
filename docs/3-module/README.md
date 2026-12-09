# Thiết kế và triển khai từng module — quy trình, quy ước, cổng kiểm

Khung lý thuyết: 2 tầng module (khối / việc con) × 2 loại quy trình (nghiệp vụ / tin học hóa) — ① luồng tổng quát khối · ② từng bước một việc ·
③ từng bước trên hệ thống (= đặc tả cấu hình DocType) · ④ luồng chứng từ của khối. Thứ tự ① → ② → ③ → ④ (giáo trình HTTTDN mục 8.1.3, 8.2.1).

## 1. Chuỗi bước (sửa 09/12/2026 — thêm fit-gap sớm, tiêu chí chấp nhận, nghiệm thu)

Đối chiếu với phương pháp triển khai ERP chuẩn: SAP Activate đặt *fit-to-standard* trước khi dựng
([SAP](https://learning.sap.com/courses/discovering-sap-activate-implementation-tools-and-methodology/analyzing-each-phase-of-sap-activate));
quy trình đối tác Frappe có UAT (kiểm thử chấp nhận) trước khi vận hành ([Frappe](https://frappe.io/partner-sop/implementation-procedure)).

| # | Bước | Ra cái gì | Cổng kiểm (xong khi) |
|---|---|---|---|
| 1 | **① Phân rã khối** | Bảng việc con mỗi khối: ai làm, giấy tờ, yêu cầu con | Script truy vết: 73 giấy tờ đều thuộc một khối (hoặc ghi ngoài phạm vi), 14/14 yêu cầu con có việc con |
| 2 | **Fit-gap thô** | `../2-kien-truc-tong-the/FIT-GAP.md`: 21 module ERPNext → dùng / bỏ / vì sao; khối → module | Mỗi khẳng định "có sẵn" dẫn thư mục DocType trong mã nguồn v16.35.0 |
| 3 | **Tiêu chí chấp nhận** | Mỗi khối 1–3 kịch bản lấy từ kịch bản tháng 11 | Kịch bản có số liệu đầu vào và kết quả mong đợi tính tay |
| 4 | **② Quy trình nghiệp vụ** | Bảng bước từng việc con | Chạy được qua kịch bản tháng 11 trên giấy |
| 5 | **③ Tin học hóa + fit-gap tinh** | Bảng bước trên hệ thống, cột DocType + mức xây | Script: mọi DocType có thật trong mã nguồn hoặc app `ckklt` |
| 6 | **④ Luồng chứng từ + vai trò chung** | Sơ đồ chứng từ của khối, chỗ nối khối khác | Chỗ nối khớp hai đầu (khối giao ↔ khối nhận) |
| 7 | **Dựng** | Cấu hình trong ERPNext, xuất `fixtures` vào app `ckklt` | Dựng lại được từ site sạch |
| 8 | **Nghiệm thu (UAT nhẹ)** | `trien-khai.md`: chạy kịch bản chấp nhận bằng giao diện, user mẫu | Số trên ERPNext khớp số tính tay; có ảnh chụp |
| 9 | Học, ôn, slide | Nói được 5 dạng câu | — |

**Mức xây (thứ tự ưu tiên, quy tắc cứng 1 trong `Project/CLAUDE.md`):** `Có sẵn` (DocType có sẵn, chỉ nhập dữ liệu / chọn tùy chọn) ·
`Thêm trường` (Custom Field, Property Setter) · `Cấu hình` (Workflow, Notification, quyền, báo cáo, Client/Server Script) · `Code` (mã Python trong app `ckklt`).

**Cổng "sát thực tế, demo được" (Lập dặn 09/12)** — áp ở bước 3–5: mỗi việc con neo vào **một ngày cụ thể trong kịch bản tháng 11**
(ai làm, giờ nào, giấy gì — cột "KB" trong `BoChungTu.md` mục 2) và được đánh dấu **Demo** (chạy trên giao diện khi bảo vệ) hoặc **Trình bày** (chỉ nói, ví dụ việc hằng năm).
Ở bước ③: đi đúng luồng màn hình có sẵn của ERPNext (nút "Tạo →" sinh chứng từ sau), không thêm bước nhập tay mà người thật không làm; mỗi việc demo ≤ 1–2 màn hình.

## 2. Ba lớp gác chống sinh nội dung không kiểm soát

1. **Truy vết (kiểm bằng máy):** `python -X utf8 scripts/5_KiemTra/kiem_truy_vet.py` — mã giấy tờ có thật, yêu cầu con có thật,
   DocType có thật, phủ đủ. Sinh lại `TRUY-VET.md`. Lỗi thì không qua cổng.
   Thêm 09/12 (Lập lo "kiểm không ra lỗi cũng đáng lo"): **tên trường / tên kỹ thuật** trong cột `Trường` của ③ phải có trong mã nguồn (trừ Custom Field `ckklt_…`) ·
   cột **Mức** đúng 4 giá trị · mỗi việc con ở ② có **dòng `Neo:` + Demo / Trình bày** · **chỗ nối** mục 0: A ghi Giao cho B thì B phải ghi Nhận từ A (cảnh báo).
   Mỗi kiểm đều đã thử bằng lỗi gài (file giả `K99`) — bắt được. **Không kiểm được:** phép tính số liệu, quy tắc có hợp lý không → kiểm tay ngẫu nhiên + một lượt phản biện cuối giai đoạn.
2. **Cổng kiểm theo từng bước** (bảng trên): bước sau không bắt đầu khi bước trước chưa qua cổng.
3. **10 tiêu chí** `../../../TIEU-CHI-KIEM-CHUNG.md` (ngoài repo, riêng Lập–Claude): số có phép tính + nhãn **Nguồn thật** / **Giả định**,
   chỗ chưa duyệt ghi "Claude quyết (ngày)". Mỗi khối chốt xong: một lượt phản biện độc lập, chỉ đọc.

## 3. Quy ước viết `thiet-ke.md` (script đọc theo quy ước này)

- Mục **① Phân rã** có một bảng, dòng đầu là tiêu đề có đủ cột **`Mã` · `Việc con` · `Ai làm` · `Giấy tờ` · `Yêu cầu con` · `Kết quả rõ`**.
  Mã việc con `C1`, `C2`… (mã đầy đủ khi nhắc từ khối khác: `K1.C2`). Cột giấy tờ ghi mã như `BH2, BH4`; yêu cầu con như `2.1`; không có ghi `—`.
- Mục **③ Tin học hóa** có bảng với cột **`DocType`**: tên DocType đúng chính tả trong backtick, ví dụ `` `Sales Order` ``; và cột **`Mức`**.
- Mỗi số liệu ghi nhãn; mỗi quyết định Claude tự đưa ra ghi "Claude quyết (ngày)" ở mục cuối.

Mẫu khung: xem `K1-ban-hang/thiet-ke.md`.

## 4. Thứ tự làm (Lập chốt 09/12: đủ 10 khối, quan trọng trước)

Theo luồng đơn hàng — thầy hỏi và demo trên luồng này:
**K1 Bán hàng → K2 Kế hoạch & sản xuất → K4 Mua hàng → K3 Kho & giao hàng → K7 Giá thành (rà lại bản 23/11) → K9 Đồng bộ MISA →
K5 Máy & bảo trì → K8 Báo cáo → K6 Nhân sự → K10 Tài liệu & RAG** (Kim, Tuấn Anh làm phần mã; ở đây chỉ ghép thiết kế).

| Khối | Thư mục |
|---|---|
| K1 Bán hàng & công nợ khách | `K1-ban-hang/` |
| K2 Kế hoạch & sản xuất | `K2-ke-hoach-san-xuat/` |
| K3 Kho & giao hàng | `K3-kho-giao-hang/` |
| K4 Mua hàng & công nợ NCC | `K4-mua-hang/` |
| K5 Máy & bảo trì | `K5-may-bao-tri/` |
| K6 Nhân sự – chấm công – lương | `K6-nhan-su/` |
| K7 Sản phẩm, giá thành & lãi đơn | `K7-san-pham-gia-thanh-lai/` |
| K8 Báo cáo | `K8-bao-cao/` |
| K9 Đồng bộ kế toán MISA | `K9-dong-bo-misa/` |
| K10 Tài liệu & tra cứu (RAG) | `K10-tai-lieu-rag/` |

## 5. Giấy tờ không thuộc khối nào (ngoài phạm vi — script đọc bảng này)

| Giấy | Vì sao | Nguồn quyết định |
|---|---|---|
| NS7 | Bảo hiểm xã hội tăng/giảm — hành chính khai tay trên cổng | Lập 27/10, `KienTruc_TongThe.md` mục 3.3 → hướng phát triển H6 |
| NS11 | Nộp bảo hiểm xã hội — như trên | Lập 27/10 → H6 |
| NS14 | Huấn luyện an toàn, cấp bảo hộ | Lập 27/10 → H5 |
| NS15 | Tai nạn lao động | Lập 27/10 → H5 |
