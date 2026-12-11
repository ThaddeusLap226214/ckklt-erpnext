# K1 — Triển khai và nghiệm thu (bước ⑦ Dựng, bước ⑧ Nghiệm thu)

Ngày làm: 09/12/2026 · nhánh `feat/trien-khai-k1-k2` · site `ckklt.localhost` (ERPNext/Frappe v16.35.0).
Thiết kế gốc: `thiet-ke.md` (mục 3 bảng ③, mục 5 kịch bản, mục 6 quyết định). Nhật ký thao tác: `../../4-trien-khai/NhatKy_ThucHien.md` mục "09/12/2026 — Triển khai K1".
Mọi số trong kịch bản là **Giả định** của mô hình doanh nghiệp (nhãn G, K ở thiết kế); số "máy ra" dưới đây là **đo thật** từ `scripts/1_ERPNext/trien_khai/k1_nghiem_thu.py` (kết quả thô: `k1_nghiem_thu_ket_qua.json`).

## 1. Yêu cầu ← bằng chứng

| Yêu cầu | Bằng chứng (kiểm cái gì) | Trạng thái |
|---|---|---|
| Kịch bản A: báo giá đơn gấp ra đúng số (đơn giá 2.007.000, lãi −3.642.400, hòa vốn 2,27%, phụ phí 12% = 19.267.200, tổng 197.809.920, cọc 59.342.976) | Nghiệm thu A: `SAL-QTN-2026-00004`, `SAL-ORD-2026-00003`, `ACC-PAY-2026-00003`; phụ phí 0,5% bị chặn khi giám đốc duyệt | Khớp (3 số lệch ≤ 40 đ do làm tròn giá thành, mục 5.2) |
| Kịch bản B: Đại lý E dư nợ 92.163.456 ≤ hạn mức, đơn thứ hai vượt hạn mức: kinh doanh bị chặn, giám đốc Submit qua | `SAL-ORD-2026-00004` qua; `SAL-ORD-2026-00005` máy báo "141615936.0/100000000.0", `kinhdoanh@` bị chặn, `giamdoc@` qua | Khớp |
| Kịch bản C: cọc 66.231.000, hai phiếu giao 72 + 28, hóa đơn trừ cọc tự động còn nợ 154.539.000, thanh toán 03/12 còn 0 | `SAL-ORD-2026-00006`, `MAT-DN-2026-00004/5`, `ACC-SINV-2026-00006`, `ACC-PAY-2026-00004/5` | Khớp |
| Workflow xuất hàng: KD gửi → kế toán xác nhận (hoặc giám đốc duyệt ngoại lệ) → ghi xuất | 3 phiếu giao chạy đủ chuỗi bằng 3 user khác nhau (`kinhdoanh@` → `ketoan@` → Administrator thay thủ kho); kế toán thấy `advance_paid` trước khi xác nhận | Đã chạy; nhánh "giám đốc duyệt ngoại lệ" và "trả KD" **chưa chạy thử** (mục 6) |
| Giữ hàng khi xác nhận đơn | `Stock Reservation Entry` MAT-SRE-2026-00001…00004 sinh tự động (80, 24, 24 rồi hủy, 100) | Khớp |
| Đ7: Submit đơn dự án / đơn gấp tự mở `Project` | `PROJ-0002` (Bệnh viện D), `PROJ-0003` (Trường THPT B); đơn Đại lý E không mở | Khớp |
| C11: KD tạo được yêu cầu bảo hành, thấy ngày hóa đơn, quản đốc nhận thông báo | `SER-WRN-2026-00001` tạo bằng `kinhdoanh@`, `ckklt_ngay_hoa_don` = 13/11/2026; Notification Log cho `quandoc@` | Khớp |

**Chỗ còn nghi**
1. Chưa bấm trên giao diện (form) mà chỉ chạy REST bằng user mẫu. Quyền và logic server được kiểm thật; các hiệu ứng riêng của form (tự điền giá, đổi ngày hóa đơn thì tính lại hạn thanh toán, nút hiện/ẩn theo trạng thái) chưa chụp. Danh sách màn hình Lập cần tự bấm ở mục 4.
2. Bước thủ kho "Ghi xuất kho" do Administrator thay (thay K3.C9). **Cập nhật 09/12 tối:** K3 đã chạy lại bước này bằng `kho@` (Đơn 1, 72 + 28 tủ) — xem `../K3-kho-giao-hang/trien-khai.md`. K3 cũng tắt `submit` của Sales User trên `Delivery Note` và bỏ `Stock User` khỏi `kinhdoanh@` (Workflow không phải cửa duy nhất); chạy lại `k1_nghiem_thu.py` vẫn 40/40.
3. Nhánh "Giám đốc duyệt xuất ngoại lệ" (giao trước cọc) và "Chưa đủ điều kiện, trả kinh doanh" đã khai trong Workflow, chưa chạy thử vì cả ba kịch bản đều đủ điều kiện.
4. Máy chỉ kiểm hạn mức lúc Submit đơn (Đ4); đã đo đúng chỗ này. Lúc xuất hàng không kiểm lại, kế toán xem tay.
5. Thông báo gửi nền (vài giây sau thao tác), người nhận theo vai trò `Stock User`/`Accounts User` nên cả 5 user mẫu đều nhận (user mẫu nào cũng có `Stock User`); chưa thu hẹp.

## 2. Dòng thiết kế ③ → đã dựng gì → nằm ở đâu

Mức xây: Có sẵn · Thêm trường · Cấu hình · Code (đúng như cột "Mức" của thiết kế). Nơi: **fixture** = tạo trên site, Claude chính xuất bằng `export-fixtures` · **script** = `scripts/1_ERPNext/trien_khai/` dựng lại từ site sạch · **app** = `apps/ckklt`.

| Dòng ③ | Đã dựng gì | Nằm ở đâu | Mức |
|---|---|---|---|
| C1 #1, C2, C3 #1/#4, C4 #1–#3 | Dùng lại bản 04/12 (Customer, Quotation, trường đơn gấp, hook tính lãi) | app + fixture cũ | Có sẵn / Thêm trường / Code |
| C1 #2 | 3 `Payment Term` + 2 `Payment Terms Template`: "Nợ 30 ngày" (100%, 30 ngày), "Cọc 30% – 70% sau nghiệm thu" (30% hạn 0 ngày, 70% hạn 30 ngày); gắn vào khách Đại lý E, Trường THPT B | script `k1_du_lieu.py` | Có sẵn (dữ liệu) |
| C1 #3 | Khách "Đại lý E", `Customer Credit Limit` 100.000.000 cho công ty; `Accounts Settings.credit_controller` = `Sales Master Manager` (xem 5.1) | script `k1_du_lieu.py` | Có sẵn + cấu hình |
| C3 #2 | `Sales Taxes and Charges Template` "CKKLT VAT 10%" `is_default` = 1 (đã bật từ 04/12, script kiểm và tắt cờ ở mẫu khác); M3: `Pricing Rule` lẻ −4% chỉ khi `min_qty` = 5 (PRLE-0001) | script | Cấu hình |
| C3 #4 (M4) | Hành động Workflow báo giá đơn thường đổi tên thành "CKKLT Gửi khách" (không thêm bước); bỏ `Workflow Action Master` cũ | fixture (`Workflow`, `Workflow Action Master`) + `k1_cau_hinh.py` | Cấu hình |
| C4 #4 | Workflow "CKKLT Duyệt báo giá đơn gấp" giữ từ 04/12 | fixture cũ | Cấu hình |
| C5 #3 (Đ8) | 2 `Custom Field` trên `Sales Order`: `ckklt_phat_tre_pct_ngay`, `ckklt_phat_tre_tran_pct` (+ 1 Section Break, 1 Column Break) | fixture (`Custom Field`) | Thêm trường |
| C5 #4 | Kiểm hạn mức có sẵn của ERPNext; chỉ cần đặt credit controller | script | Có sẵn |
| C5 #5 | `Stock Settings`: `enable_stock_reservation`, `auto_reserve_stock`, `allow_partial_reservation` = 1 | script | Cấu hình |
| C5 #6 (Đ7) | Hook `Sales Order.on_submit` → `ckklt.du_an.tu_tao_project`: mở `Project` khi khách nhóm "Dự án" hoặc báo giá nguồn `ckklt_don_gap`; không tạo trùng | app: `apps/ckklt/ckklt/du_an.py`, `hooks.py` (1 dòng trong `doc_events`) | Code |
| C6 #1, C7 #1, C8, C9, C10 | Dùng nút **Tạo →** và báo cáo có sẵn | — | Có sẵn |
| C6 #2, C7 #2, C7 #3 (Đ3) | Workflow "CKKLT Xuất hàng" trên `Delivery Note`: 4 trạng thái, 5 hành động (xem 2.1) | fixture (`Workflow`, `Workflow State`, `Workflow Action Master`, `Custom Field` `Delivery Note-workflow_state`) | Cấu hình |
| C7 #2 | `Custom DocPerm` `Delivery Note`: Accounts User thêm quyền write. Máy tự chép 7 dòng quyền chuẩn của `Delivery Note` sang Custom DocPerm (bắt buộc khi thêm quyền, nếu không các quyền chuẩn mất), rồi bật write ở dòng Accounts User | fixture (`Custom DocPerm`, 7 dòng Delivery Note) | Cấu hình |
| C6 #2 | 2 `Notification` trên `Delivery Note` (đổi `workflow_state`): "Yêu cầu xuất chờ kế toán xác nhận" → Accounts User + Stock User; "Phiếu giao đã xác nhận xuất" → Stock User. Kênh System Notification | fixture (`Notification`, module CKKLT) | Cấu hình |
| C8 #2 (Đ6) | `Property Setter` `Sales Invoice.allocate_advances_automatically` default = 1 | fixture (`Property Setter`, module CKKLT) | Cấu hình |
| C11 #1 | 2 `Custom Field` trên `Warranty Claim`: `ckklt_hoa_don` (Link `Sales Invoice`), `ckklt_ngay_hoa_don` (lấy ngày hóa đơn, chỉ đọc) | fixture (`Custom Field`) | Thêm trường |
| C11 #2 | `Custom DocPerm` `Warranty Claim`: Sales User read, write, create (kèm 1 dòng chép quyền `Maintenance User`) | fixture (`Custom DocPerm`) | Cấu hình |
| C11 #3 | `Notification` "Yêu cầu bảo hành mới" (sự kiện New) → Manufacturing Manager | fixture (`Notification`) | Cấu hình |
| Dữ liệu nền kịch bản B | Hóa đơn `ACC-SINV-2026-00004`: số MISA `00001540`, 24 × `LOCKER-4N` × 1.617.840 + VAT = 42.710.976, ngày 22/10/2026, không xuất kho | script `k1_du_lieu.py` | dữ liệu |
| Điều chỉnh để chạy tháng 11 | Lùi `valid_from` của 8 `Item Price` bảng "Niêm yết" và 3 `Pricing Rule` từ 04/12 về 01/10/2026 (xem 5.3) | script `k1_du_lieu.py` | dữ liệu |

### 2.1 Workflow "CKKLT Xuất hàng" (`Delivery Note`)

| Trạng thái | docstatus | Hành động đi tới | Vai trò |
|---|---|---|---|
| CKKLT Phiếu nháp | 0 | → "Gửi yêu cầu xuất" → Chờ kế toán xác nhận | Sales User |
| CKKLT Chờ kế toán xác nhận | 0 | → "Xác nhận đủ điều kiện xuất" → Đã xác nhận xuất | Accounts User |
| | | → "Giám đốc duyệt xuất ngoại lệ" → Đã xác nhận xuất | Sales Manager |
| | | → "Chưa đủ điều kiện, trả kinh doanh" → Phiếu nháp | Accounts User |
| CKKLT Đã xác nhận xuất | 0 | → "Ghi xuất kho" → Đã ghi xuất (Submit; K3.C9) | Stock User |
| CKKLT Đã ghi xuất | 1 | — | — |

### 2.2 Số lượng cấu hình đã tạo trên site

Custom Field 6 (Sales Order 4, Warranty Claim 2) · Workflow 1 mới (xuất hàng) + 1 sửa (báo giá) · Workflow State 4 · Workflow Action Master 6 mới, 1 xóa · Custom DocPerm 9 dòng (Delivery Note 7, Warranty Claim 2) · Notification 3 · Property Setter 1 · Payment Term 3 · Payment Terms Template 2 · Customer 2 (+ Bệnh viện D tạo trong nghiệm thu) · Pricing Rule sửa 3 (ngày) + 1 (min_qty) · hook 1.

## 3. Kết quả nghiệm thu

Ngày chứng từ theo kịch bản tháng 11/2026. Đăng nhập đúng user: `kinhdoanh@`, `giamdoc@`, `ketoan@`; Administrator chỉ cho bước thay K3.C9 (ghi xuất), nhập tồn thử và hủy đơn thử. Tồn thử: `MAT-STE-2026-00013` Material Receipt 300 `LOCKER-6N` vào Kho thành phẩm, giá 1.487.544 (giá BOM), ghi chú "Dữ liệu thử nghiệm thu K1 — thay sản xuất K2".
Tổng: **40/40 mục khớp** (4 mục lệch ≤ 40 đ do làm tròn, tính là khớp có chú thích — mục 5.2).

### Kịch bản A — Đơn 3, đơn gấp Bệnh viện D

| Mục | Mong đợi | Máy ra | Chứng từ | Khớp? |
|---|---|---|---|---|
| Đơn giá sau giảm dự án | 2.007.000 | 2.007.000 | SAL-QTN-2026-00004 | Khớp |
| Tiền hàng | 160.560.000 | 160.560.000 | SAL-QTN-2026-00004 | Khớp |
| Giá thành đầy đủ × SL | 155.162.400 | 155.162.439,6 | SAL-QTN-2026-00004 | Khớp, lệch làm tròn 39,6 đ |
| Lãi theo bảng | 5.397.600 | 5.397.560,4 | SAL-QTN-2026-00004 | Khớp, lệch làm tròn 39,6 đ |
| Lãi không phụ phí | −3.642.400 | −3.642.439,6 | SAL-QTN-2026-00004 | Khớp, lệch làm tròn 39,6 đ |
| Phụ phí hòa vốn | 2,27% | 2,27% | SAL-QTN-2026-00004 | Khớp |
| Phụ phí 0,5%, không lý do | Duyệt bị chặn | Bị chặn (thông báo hòa vốn) | SAL-QTN-2026-00004 | Khớp |
| Phụ phí 12% | 19.267.200 | 19.267.200 | SAL-QTN-2026-00004 | Khớp |
| Lãi dự kiến cuối | 15.624.800 | 15.624.760,4 | SAL-QTN-2026-00004 | Khớp, lệch làm tròn 39,6 đ |
| Tổng báo giá (VAT) | 197.809.920 | 197.809.920 | SAL-QTN-2026-00004 | Khớp |
| Tổng đơn bán | 197.809.920 | 197.809.920 | SAL-ORD-2026-00003 | Khớp |
| Cọc 30% / còn 70% (lịch thanh toán) | 59.342.976 / 138.466.944 | 59.342.976 / 138.466.944 | SAL-ORD-2026-00003 | Khớp |
| `Project` tự mở khi Submit | có | PROJ-0002 | SAL-ORD-2026-00003 | Khớp |
| `advance_paid` sau thu cọc | 59.342.976 | 59.342.976 | ACC-PAY-2026-00003 | Khớp |

### Kịch bản B — Đại lý E có hạn mức

| Mục | Mong đợi | Máy ra | Chứng từ | Khớp? |
|---|---|---|---|---|
| Đơn giá đại lý | 1.873.200 | 1.873.200 | SAL-QTN-2026-00005 | Khớp |
| Tiền hàng / tổng báo giá | 44.956.800 / 49.452.480 | 44.956.800 / 49.452.480 | SAL-QTN-2026-00005 | Khớp |
| "Gửi khách" đi thẳng tới Đã duyệt | CKKLT Đã duyệt | CKKLT Đã duyệt | SAL-QTN-2026-00005 | Khớp |
| Mẫu thanh toán lấy từ hồ sơ khách | Nợ 30 ngày | Nợ 30 ngày | SAL-ORD-2026-00004 | Khớp |
| Submit đơn #1 (dư nợ 92.163.456 ≤ 100.000.000) | Qua, không cần giám đốc | Qua | SAL-ORD-2026-00004 | Khớp |
| Phiếu giao sau ghi xuất | Đã ghi xuất | Đã ghi xuất | MAT-DN-2026-00003 | Khớp |
| Hóa đơn: tổng; hạn thanh toán | 49.452.480; 06/12/2026 | 49.452.480; 06/12/2026 | ACC-SINV-2026-00005 | Khớp |
| Dư nợ Đại lý E sau hóa đơn | 92.163.456 | 92.163.456 | ACC-SINV-2026-00004 + 00005 | Khớp |
| Thử: đơn #2, `kinhdoanh@` Submit | Bị chặn | Bị chặn: "Credit limit has been crossed for customer Đại lý E (141615936.0/100000000.0)", máy gợi ý liên hệ `giamdoc@` | SAL-ORD-2026-00005 | Khớp |
| Thử: đơn #2, `giamdoc@` Submit | Qua | Qua | SAL-ORD-2026-00005 | Khớp |

Đơn thử #2 sau đó Administrator hủy (docstatus 2, `Stock Reservation Entry` MAT-SRE-2026-00003 cũng hủy) để dư nợ và tồn đặt giữ trở lại sạch.

### Kịch bản C — Đơn 1 Trường THPT B

| Mục | Mong đợi | Máy ra | Chứng từ | Khớp? |
|---|---|---|---|---|
| Tiền hàng; tổng đơn | 200.700.000; 220.770.000 | 200.700.000; 220.770.000 | SAL-ORD-2026-00006 | Khớp |
| Cọc 30% | 66.231.000 | 66.231.000 | SAL-ORD-2026-00006 | Khớp |
| `Project` tự mở (khách nhóm Dự án) | có | PROJ-0003 | SAL-ORD-2026-00006 | Khớp |
| `advance_paid` sau cọc (kế toán thấy khi xác nhận xuất) | 66.231.000 | 66.231.000 | ACC-PAY-2026-00004 | Khớp |
| Hai phiếu giao | 72 + 28 = 100 | 100 | MAT-DN-2026-00004, MAT-DN-2026-00005 | Khớp |
| Hóa đơn 13/11: tổng | 220.770.000 | 220.770.000 | ACC-SINV-2026-00006 | Khớp |
| Cọc tự trừ: còn nợ lúc lập | 154.539.000 | 154.539.000 (`total_advance` = 66.231.000 tự điền) | ACC-SINV-2026-00006 | Khớp |
| Sau thanh toán 03/12 | còn nợ 0, Paid | 0, Paid | ACC-PAY-2026-00005 | Khớp |

### Kiểm thêm

| Mục | Mong đợi | Máy ra | Chứng từ | Khớp? |
|---|---|---|---|---|
| Đơn Đại lý E (đại lý, không gấp) không mở `Project` | không | không | SAL-ORD-2026-00004 | Khớp |
| `kinhdoanh@` tạo `Warranty Claim`, ngày hóa đơn tự lấy | 13/11/2026 | 13/11/2026 | SER-WRN-2026-00001 | Khớp |
| Quản đốc nhận thông báo yêu cầu bảo hành mới | có | có (sau vài giây) | SER-WRN-2026-00001 | Khớp |

## 4. Màn hình Lập cần tự bấm và chụp khi bảo vệ

Địa chỉ `http://localhost:8100`. Mật khẩu user mẫu: `USER_MAU_PASSWORD` trong `dev/.env`.

| # | User | Mở đâu | Thấy gì (chụp) |
|---|---|---|---|
| 1 | `kinhdoanh@` | Báo giá `SAL-QTN-2026-00004` | Khách Bệnh viện D, 80 tủ, giá 2.007.000 tự hiện, ô "Đơn lớn/gấp", chi phí phát sinh, lãi theo bảng, hòa vốn 2,27%, trạng thái "CKKLT Đã duyệt" |
| 2 | `giamdoc@` | Mở một báo giá đơn gấp mới ở "Chờ GĐ duyệt", nhập phụ phí 0,5%, bấm Duyệt | Thông báo chặn vì thấp hơn hòa vốn (chụp lúc bị chặn; báo giá 00004 đã duyệt xong nên làm bản mới nếu muốn chụp trực tiếp) |
| 3 | `kinhdoanh@` | Báo giá `SAL-QTN-2026-00005` (Đại lý E) | Nút hành động "Gửi khách" (không có bước giám đốc) |
| 4 | `giamdoc@` hoặc `kinhdoanh@` | Hồ sơ khách "Đại lý E" | Mẫu thanh toán "Nợ 30 ngày", bảng hạn mức 100.000.000; xem lịch sử sửa (Timeline) |
| 5 | `kinhdoanh@` | Đơn bán `SAL-ORD-2026-00003` | Mẫu thanh toán "Cọc 30% – 70%", mục "Phạt trễ hợp đồng" (0,1 và 5), ô `po_no` `HĐ-26/130/BVD`, ô Project, đã giữ hàng (nút/mục Stock Reservation) |
| 6 | `kinhdoanh@` | Làm một đơn bán mới cho Đại lý E vượt hạn mức rồi Submit; sau đó `giamdoc@` Submit | Hộp thoại "Credit Limit Crossed" nêu `giamdoc@` là người gia hạn; `giamdoc@` Submit qua |
| 7 | `ketoan@` | Đơn `SAL-ORD-2026-00006` → Tạo → Thanh toán | Phiếu thu cọc 66.231.000, `reference_no`; sau Submit đơn hiện `advance_paid` |
| 8 | `kinhdoanh@` | Phiếu giao `MAT-DN-2026-00004` (hoặc tạo mới từ đơn) | Trạng thái "CKKLT Phiếu nháp" và nút **Gửi yêu cầu xuất** |
| 9 | `ketoan@` | Phiếu giao đang "Chờ kế toán xác nhận" | Nút **Xác nhận đủ điều kiện xuất** / **Chưa đủ điều kiện**; sửa được phiếu (quyền write); chuông thông báo hiện "CKKLT Yêu cầu xuất chờ kế toán xác nhận" |
| 10 | `giamdoc@` | Phiếu giao đang "Chờ kế toán xác nhận" | Nút **Giám đốc duyệt xuất ngoại lệ** (chưa chạy thử, nên chụp luôn để xác nhận) |
| 11 | `kho@` | Phiếu giao "Đã xác nhận xuất" | Nút **Ghi xuất kho** (chưa kiểm bằng user `kho@`) |
| 12 | `ketoan@` | Hóa đơn `ACC-SINV-2026-00006` | Bảng "Advances" đã điền sẵn 66.231.000, còn nợ 154.539.000, lịch thanh toán 2 kỳ (mục 5.5) |
| 13 | `ketoan@` | Báo cáo Accounts Receivable, lọc Đại lý E | Dư nợ 92.163.456 gồm 2 hóa đơn (00004 và 00005), hạn 06/12 |
| 14 | `ketoan@` | Báo cáo "Lãi đơn" | Dòng `PROJ-0002`, `PROJ-0003` (hồ sơ tự mở, chưa có chi phí thực nên lãi thực chỉ có doanh thu) |
| 15 | `kinhdoanh@` | Warranty Claim `SER-WRN-2026-00001` hoặc tạo mới | Ô "Hóa đơn bán", "Ngày hóa đơn" tự điền; `quandoc@` thấy thông báo |
| 16 | Quản trị | Workflow "CKKLT Xuất hàng" (Menu → Workflow) | Sơ đồ trạng thái và bảng hành động (dùng khi giải thích luồng) |

## 5. Lệch so với thiết kế và lý do

1. **Đ4 thiết kế thiếu một bước cấu hình.** `thiet-ke.md` ghi credit controller mặc định là `Sales Master Manager`. Thực tế (`customer.py` hàm `check_credit_limit`): nếu `Accounts Settings.credit_controller` để trống thì **không ai** Submit vượt hạn mức được, kể cả giám đốc. Đã đặt `credit_controller` = `Sales Master Manager` (script `k1_du_lieu.py`). Cần sửa thiết kế mục 3 dòng C5 #4 và danh sách Đ15.
2. **Làm tròn giá thành.** Máy lưu giá thành đầy đủ `LOCKER-6N` là 1.939.530,495 đ/tủ; thiết kế dùng 1.939.530. Lệch 39,6 đ trên 80 tủ ở bốn con số của kịch bản A. Không phải lỗi cấu hình; chấp nhận sai số ≤ 100 đ ở các mục này.
3. **Giá hiệu lực từ 04/12.** `Item Price` và `Pricing Rule` nạp 04/12 có `valid_from` 04/12/2026 nên báo giá lùi ngày tháng 11 ra giá 0. Lần chạy đầu tạo `SAL-QTN-2026-00003` sai (giá 0, đã duyệt) rồi phải hủy. Đã lùi `valid_from` về 01/10/2026 (cùng giá trị). Nếu nạp lại dữ liệu nền từ site sạch phải chạy `k1_du_lieu.py` trước khi nghiệm thu.
4. **Workflow xuất hàng có thêm trạng thái "Đã ghi xuất" (docstatus 1).** Thiết kế dừng ở "Đã xác nhận xuất"; nhưng khi Workflow đã bật, Submit `Delivery Note` chỉ hợp lệ qua một hành động có `doc_status` 1. K3.C9 dùng hành động "Ghi xuất kho"; K3 cần tính điều này (nếu K3 thiết kế khác thì sửa transition).
5. **Hóa đơn dự án chia cọc theo tỷ lệ các kỳ.** Hóa đơn `ACC-SINV-2026-00006` có lịch thanh toán 2 dòng: 46.361.700 hạn 13/11 và 108.177.300 hạn 13/12 (cộng 154.539.000). ERPNext phân bổ tiền ứng theo tỷ lệ 30/70 của các kỳ thay vì trừ hết vào kỳ cọc. Tổng còn nợ đúng 154.539.000; chỉ tuổi nợ khác thiết kế ("hạn 13/12"): báo cáo Accounts Receivable sẽ coi 46.361.700 đến hạn từ 13/11.
6. **Hóa đơn tạo bằng REST phải bỏ `due_date`/`payment_schedule` khi đổi ngày lập.** `make_sales_invoice` tính hạn theo ngày hôm nay; đặt lại `posting_date` về tháng 11 thì máy báo "Due Date cannot be after…". Script xóa hai trường để máy tính lại. Trên form đây là thao tác tự động khi đổi ngày (suy đoán, chưa chụp; xem mục 4 số 12).
7. **Nhóm nhận thông báo rộng.** Cả 5 user mẫu nhận do cùng có `Stock User`; thiết kế ghi "Accounts User, Stock User" nên đúng thiết kế, nhưng người dùng thật cần quyết có thu hẹp không.
8. **Sửa thiết kế/tài liệu cũ chưa làm:** `thiet-ke.md`, `../../4-trien-khai/KICH-BAN-DEMO.md`, `../../4-trien-khai/BAO-CAO-LuongMVP.md` còn nhắc hành động "Duyệt (đơn thường)" (đã đổi thành "Gửi khách"; `chay_luong_mvp.py` và `cau_hinh_ckklt.py` đã sửa theo). Fixtures hiện trong `apps/ckklt/ckklt/fixtures/` còn tên cũ cho tới khi Claude chính chạy `export-fixtures`.

## 6. Chưa làm / việc còn lại

- Chạy thử nhánh "Giám đốc duyệt xuất ngoại lệ" và "Chưa đủ điều kiện, trả KD" của Workflow xuất hàng (không có trong kịch bản chấp nhận).
- Kiểm `kho@` bấm "Ghi xuất kho" khi K3 dựng.
- Địa chỉ giao (`Address`) cho khách đại lý / dự án (ghi từ K3 M4 ở thiết kế) chưa làm.
- Bấm và chụp 16 màn hình ở mục 4.
