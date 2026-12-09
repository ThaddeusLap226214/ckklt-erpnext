# K4 — Triển khai và nghiệm thu (bước ⑦ Dựng, bước ⑧ Nghiệm thu)

Ngày làm: 09/12/2026 · nhánh `feat/trien-khai-k4-k3-k7` · site `ckklt.localhost` (ERPNext/Frappe v16.35.0).
Thiết kế gốc: `thiet-ke.md` (mục 3 bảng ③, mục 5 kịch bản, mục 6 quyết định). Nhật ký thao tác: `../../4-trien-khai/NhatKy_ThucHien.md` mục "09/12/2026 — Triển khai K4".
Mọi giá, thuế, hạn trả trong kịch bản là **Giả định** của mô hình doanh nghiệp (G8 22.900 đ/kg, G22 hạn 11 ngày, G28, G30, VAT 10%); số kg cân thực 5.702 và 1.318 là số ví dụ trong kịch bản. Số "máy ra" dưới đây là **đo thật** từ `scripts/1_ERPNext/trien_khai/k4_nghiem_thu.py` (kết quả thô: `k4_nghiem_thu_ket_qua.json`, 59 mục, 59 khớp).

## 1. Yêu cầu ← bằng chứng

| Yêu cầu | Bằng chứng (kiểm cái gì) | Trạng thái |
|---|---|---|
| Kịch bản A: thép tuần 5.695 kg → đơn 130.415.500 + VAT = 143.457.050 → nhập 5.702 kg → hóa đơn 143.633.380 hạn 17/11 → trả, công nợ về 0 | Báo cáo `Item Wise Consumption` (thủ kho đăng nhập `kho@`) ra 5.695 kg; `MAT-MR-2026-00003` → `DH-26-1209-02` → `MAT-PRE-2026-00009` → `ACC-PINV-2026-00003` → `ACC-PAY-2026-00006`; `Accounts Payable` 12/11 = 143.633.380, sau trả còn nợ 0 | Khớp (34 mục) |
| Kịch bản B: thép bổ sung Đơn 3, 1.316 kg → đơn 33.150.040 → nhập 1.318 kg → hóa đơn 33.200.420 hạn 02/12; thép không làm tăng `Project.total_purchase_cost` | `MAT-MR-2026-00004` → `DH-26-1209-03` → `MAT-PRE-2026-00010` → `ACC-PINV-2026-00004`; chi phí mua của `PROJ-0002` đo trước / sau hóa đơn thép: bằng nhau; hóa đơn xe thuê `ACC-PINV-2026-00005` (6.000.000, không qua đơn mua) làm tăng đúng 6.000.000 | Khớp (16 mục) |
| Giám đốc duyệt đơn mua thay "ok" qua Zalo; kế toán không tự duyệt, không tự Submit | Workflow "CKKLT Duyệt đơn mua": hành động kế toán thấy ở "Chờ giám đốc duyệt" là rỗng, giám đốc thấy "Duyệt", "Trả lại"; Submit qua REST của `ketoan@` bị chặn; giám đốc nhận thông báo (Notification Log) | Khớp |
| Hóa đơn mua chỉ vào được khi có đơn mua và phiếu nhập; trùng số hóa đơn NCC bị chặn | Hóa đơn thép không nối đơn: máy từ chối ngay lúc lưu nháp ("Purchase Order Required"); hóa đơn xe thuê thứ hai trùng số `HD-X-0231` bị chặn | Khớp |
| NCC mới phải được giám đốc duyệt mới đặt hàng được | Workflow "CKKLT Duyệt NCC mới": NCC mới chưa duyệt (`disabled` = 1), lập đơn mua bị `PartyDisabled`; sau giám đốc duyệt `disabled` = 0; kế toán không tự bỏ cờ `disabled` (ô chỉ giám đốc sửa) | Khớp (cần thêm 2 cấu hình, mục 5 số 1, 2) |
| Đề nghị thanh toán 05-TT | Mẫu in "CKKLT 05-TT Đề nghị thanh toán" trên `Purchase Invoice` ra đủ tên NCC, số hóa đơn, số tiền 143.633.380 (đọc từ HTML in) | Khớp về nội dung; chưa xem trên giấy (chỗ còn nghi 2) |

**Chỗ còn nghi**
1. Chưa bấm trên giao diện (form), chỉ chạy REST bằng user mẫu (`kho@`, `ketoan@`, `giamdoc@`). Quyền và logic phía máy chủ được kiểm thật; các hiệu ứng riêng của form (nút hiện / ẩn theo trạng thái Workflow, tự điền mẫu thuế, giá, hạn thanh toán khi chọn NCC) chưa chụp. Danh sách màn hình Lập cần tự bấm ở mục 4.
2. Mẫu in 05-TT mới kiểm nội dung HTML, chưa xuất PDF xem bố cục (máy chưa thử `wkhtmltopdf`).
3. Chứng từ thử đều ghi tay ngày tháng 11/2026 (hậu kiểm). Tồn kho thép đầu tuần 44 (6.000 kg nhập 25/10) và hai phiếu xuất 2.489 + 3.206 kg là **dữ liệu thay K3** (`MAT-STE-2026-00048…50`, ghi chú "thay K3"); sổ xuất thật của K3 chưa có.
4. Số tiền trả ghi từ tài khoản mặc định `Cash - CKKLT` vì `Mode of Payment` "Wire Transfer" chưa khai tài khoản ngân hàng (sổ thật nằm ở MISA, K9). Không ảnh hưởng số công nợ.
5. M3 (thiết kế mục 6): báo cáo K2 "nhu cầu thép 58 tủ" ra 1.309,2 kg (K2 `k2_nghiem_thu_ket_qua.json`) so với 1.316 kg tính tay của kịch bản B (949 phôi). Chênh 6,8 kg (0,5%). Kịch bản B làm theo kịch bản: thủ kho lập đề nghị 1.316 kg bằng tay, không bấm từ `Production Plan`.
6. `Item Wise Consumption` cộng mọi lần xuất kho thép (kể cả phiếu giao khách), không riêng "phôi thép"; hiện kho chỉ có một mã thép `NVL-THEP-06` nên khớp. Khi có nhiều mã thép, thủ kho phải đọc đúng dòng.

## 2. Dòng thiết kế ③ → đã dựng gì → nằm ở đâu

Mức xây: Có sẵn · Thêm trường · Cấu hình · Code (đúng như cột "Mức" của thiết kế). Nơi: **fixture** = tạo trên site, Claude chính xuất bằng `export-fixtures` · **script** = `scripts/1_ERPNext/trien_khai/k4_cau_hinh.py` / `k4_du_lieu.py` dựng lại từ site sạch.

| Dòng ③ | Đã dựng gì | Nằm ở đâu | Mức |
|---|---|---|---|
| C1 #1 | `Custom DocPerm` `Supplier`: `Purchase User` thêm create, write (máy chép 7 dòng quyền chuẩn sang Custom DocPerm khi thêm) | fixture (`Custom DocPerm`) | Cấu hình |
| C1 #2 | `Payment Term` "Nợ 11 ngày (toàn bộ)" + `Payment Terms Template` "Nợ 11 ngày" (G22); "Nợ 30 ngày" dùng lại từ K1. Gắn vào NCC Thép tấm A (11 ngày), NCC Phụ kiện B (30 ngày) | script `k4_du_lieu.py` | Có sẵn (dữ liệu) |
| C1 #3 | Workflow "CKKLT Duyệt NCC mới" trên `Supplier`: 3 trạng thái ("CKKLT NCC nháp", "chờ giám đốc duyệt", "đã duyệt"), 3 hành động; `update_field` = `disabled` đặt 1, 1, 0 theo trạng thái. Thêm `Property Setter` `Supplier.disabled` mặc định 1 và `permlevel` 1 + `Custom DocPerm` mức 1 read, write cho `Purchase Manager` | fixture (`Workflow`, `Workflow State`, `Workflow Action Master`, `Property Setter` ×2, `Custom DocPerm`, `Custom Field` `Supplier-workflow_state`) | Cấu hình |
| C1 (dữ liệu nền) | NCC "NCC Thép tấm A", "NCC Phụ kiện B" tạo rồi đi hai bước Workflow tới "đã duyệt"; "Hãng xe thuê (mẫu)" bật `allow_purchase_invoice_creation_without_purchase_order` | script `k4_du_lieu.py` | dữ liệu |
| C2 #1, #2 | Dùng báo cáo `Item Wise Consumption` và `Material Request` có sẵn; `kho@` (Stock User) chạy được báo cáo | — | Có sẵn |
| C2 #3 | Không gắn `project` ở đề nghị mua (Đ2 đã sửa); MVP: script `chay_luong_mvp.py` bỏ `project` ở dòng đơn mua và phiếu nhập | script `chay_luong_mvp.py` (xóa 2 chỗ) | Có sẵn |
| C3 #1, #2 | **Tạo → Đơn đặt mua** từ đề nghị; đơn giá lấy từ `Item Price` "Standard Buying" 22.900 (lùi `valid_from` về 01/10/2026, mục 5 số 3); mẫu thanh toán lấy từ NCC; mẫu thuế mua "CKKLT VAT 10% mua" đặt mặc định | script `k4_du_lieu.py` (`Item Price`, `Purchase Taxes and Charges Template` — dữ liệu) | Có sẵn + dữ liệu |
| C3 #3 | `Property Setter` `Purchase Order.naming_series` options và default `DH-.YY.-.MM.DD.-.##` | fixture (`Property Setter` ×2) | Thêm trường |
| C3 #4 | Nút In có sẵn; kiểm HTML in đơn ra tên NCC | — | Có sẵn |
| C4 #1, #2 | Workflow "CKKLT Duyệt đơn mua" trên `Purchase Order`: 4 trạng thái (nháp, chờ giám đốc duyệt, đã duyệt docstatus 1, đã hủy docstatus 2), 4 hành động (Gửi, Duyệt, Trả lại, Hủy). **Và** `Custom DocPerm` tắt `submit` của `Purchase User` trên `Purchase Order` (Workflow không tự chặn Submit qua REST, mục 5 số 1) | fixture (`Workflow`, `Workflow State` ×4, `Workflow Action Master` ×4, `Custom DocPerm` Purchase Order, `Custom Field` `Purchase Order-workflow_state`) | Cấu hình |
| C4 #1 | `Notification` "CKKLT Đơn mua chờ giám đốc duyệt" (đổi `workflow_state` → Purchase Manager); thêm "CKKLT NCC mới chờ giám đốc duyệt" (Supplier) | fixture (`Notification` ×2) | Cấu hình |
| C4 #3 | `Buying Settings.po_required` = Yes, `pr_required` = Yes | script `k4_du_lieu.py` (Single, không vào fixtures) | Cấu hình |
| C5 #1 | `Stock Settings.over_delivery_receipt_allowance` = 1 (%); **thêm** 3 `Custom DocPerm` read cho `Stock User` trên `Account`, `Cost Center`, `Purchase Taxes and Charges Template` để thủ kho lập phiếu nhập từ đơn có dòng VAT (mục 5 số 4) | script (Stock Settings); fixture (`Custom DocPerm` ×3 DocType, mỗi DocType kèm các dòng quyền chuẩn được chép) | Cấu hình |
| C5 #2 | Tạo → Hóa đơn mua từ phiếu nhập (có sẵn); `bill_no`, `bill_date`, `update_stock` = 0 | — | Có sẵn |
| C5 #3 | `Accounts Settings.check_supplier_invoice_uniqueness` = 1, `over_billing_allowance` = 1 (%) | script `k4_du_lieu.py` | Cấu hình |
| C5 #4 | Báo cáo `Purchase Order Analysis` ra dòng đơn: SL đặt 5.695, nhận 5.702 | — | Có sẵn |
| C5 #5 | `Print Format` "CKKLT 05-TT Đề nghị thanh toán" (Jinja) trên `Purchase Invoice` | fixture (`Print Format`) | Cấu hình |
| C5 #6 | Hóa đơn xe thuê `DV-XE-THUE` gắn `project`, NCC xe thuê không cần đơn mua | script (cờ NCC); hóa đơn trong nghiệm thu | Có sẵn + cờ NCC |
| C5 #7 | **Bỏ** (thép không gắn dự án từ đề nghị mua) | — | — |
| C6 #2, #3 | Tạo → Thanh toán từ hóa đơn mua; công nợ qua `Accounts Payable` | — | Có sẵn |
| Vai trò | `ketoan@` thêm `Purchase User`; `giamdoc@` thêm `Purchase Manager`, `Stock Manager`; `kho@` bỏ `Purchase User`, `Stock Manager`, thêm `Item Manager`, `Delivery User` (phần Item Manager, Delivery User thuộc K3) | script `k4_du_lieu.py` (User không vào fixtures) | dữ liệu |

### 2.1 Workflow "CKKLT Duyệt đơn mua" (`Purchase Order`)

| Trạng thái | docstatus | Hành động đi tới | Vai trò |
|---|---|---|---|
| CKKLT Đơn mua nháp | 0 | → "Gửi giám đốc duyệt đơn mua" → Chờ giám đốc duyệt | Purchase User |
| CKKLT Đơn mua chờ giám đốc duyệt | 0 | → "Duyệt đơn mua" → Đã duyệt (Submit) | Purchase Manager |
| | | → "Trả lại đơn mua" → Nháp | Purchase Manager |
| CKKLT Đơn mua đã duyệt | 1 | → "Hủy đơn mua" → Đã hủy | Purchase Manager |
| CKKLT Đơn mua đã hủy | 2 | — | — |

### 2.2 Số lượng cấu hình đã tạo trên site (để Claude chính xuất fixtures)

Workflow 2 ("CKKLT Duyệt NCC mới", "CKKLT Duyệt đơn mua") · Workflow State 7 · Workflow Action Master 7 · Custom Field 2 (`Supplier-workflow_state`, `Purchase Order-workflow_state`, đã gán `module` = CKKLT) · Notification 2 · Property Setter 4 (`Purchase Order-naming_series-options`, `Purchase Order-naming_series-default`, `Supplier-disabled-default`, `Supplier-disabled-permlevel`) · Custom DocPerm: `Supplier` (Purchase User create, write; Purchase Manager mức 1), `Purchase Order` (Purchase User tắt submit), `Account`, `Cost Center`, `Purchase Taxes and Charges Template` (Stock User read) — mỗi DocType có kèm các dòng quyền chuẩn được máy chép · Print Format 1 · Payment Term 1 · Payment Terms Template 1 · Supplier 2 (+ 2 NCC thử) · Purchase Taxes and Charges Template 1 · Item Price 14 (sửa ngày).
Con số trên đếm theo script; Claude chính xác nhận lại bằng `git diff` sau `export-fixtures`.

## 3. Kết quả nghiệm thu

Ngày chứng từ theo kịch bản tháng 11/2026. Đăng nhập đúng user: `kho@` (thủ kho), `ketoan@` (kế toán kiêm mua hàng), `giamdoc@`; Administrator chỉ cho sổ xuất thép tuần 44 (thay K3), đọc ô `disabled` của NCC (ẩn với Purchase User), hủy / xóa chứng từ thử.
Tổng: **59/59 mục khớp** (A 34, B 16, C1 9).
Cột "Chứng từ" ghi số máy tự sinh; số đơn mua dạng `DH-YY-MMDD-nn` theo ngày lập thật (mục 5 số 5), nên mục "Số đơn mua tự sinh" chỉ so phần đầu `DH-26-1209-`.

### Kịch bản A — Thép tuần (02/11 → 06/11 → trả 17/11)

| Mục | Mong đợi | Máy ra | Chứng từ | Khớp? |
|---|---|---|---|---|
| Báo cáo xuất thép 26–31/10 (kg) | 5695 | 5.695 | Item Wise Consumption | Khớp |
| Đề nghị mua (kg) | 5695 | 5.695 | MAT-MR-2026-00003 | Khớp |
| Purchase User tự Submit đơn nháp (qua REST) bị chặn | có | có | DH-26-1209-02 | Khớp |
| Hành động kế toán thấy ở 'Chờ giám đốc duyệt' | (không có) | (không có) | DH-26-1209-02 | Khớp |
| Hành động giám đốc thấy ở 'Chờ giám đốc duyệt' | CKKLT Duyệt đơn mua; CKKLT Trả lại đơn mua | CKKLT Duyệt đơn mua; CKKLT Trả lại đơn mua | DH-26-1209-02 | Khớp |
| Giám đốc 'Trả lại' → đơn về nháp | CKKLT Đơn mua nháp | CKKLT Đơn mua nháp | DH-26-1209-02 | Khớp |
| Số đơn mua tự sinh theo ngày lập thực (DH-YY-MMDD-nn) | DH-26-1209- | DH-26-1209- | DH-26-1209-02 | Khớp |
| Đơn giá tự hiện (Item Price) | 22.900 | 22.900 | DH-26-1209-02 | Khớp |
| Đơn mua: thành tiền | 130.415.500 | 130.415.500 | DH-26-1209-02 | Khớp |
| Đơn mua: VAT | 13.041.550 | 13.041.550 | DH-26-1209-02 | Khớp |
| Đơn mua: cộng | 143.457.050 | 143.457.050 | DH-26-1209-02 | Khớp |
| Mẫu thanh toán lấy từ NCC | Nợ 11 ngày | Nợ 11 ngày | DH-26-1209-02 | Khớp |
| Đơn mua sau duyệt: docstatus | 1 | 1 | DH-26-1209-02 | Khớp |
| Đơn mua không gắn dự án | trống | trống | DH-26-1209-02 | Khớp |
| Giám đốc nhận thông báo đơn chờ duyệt | có | có | DH-26-1209-02 | Khớp |
| In đơn mua ra được (có tên NCC) | có | có | DH-26-1209-02 | Khớp |
| Phiếu nhập: giá trị hàng (5.702 × 22.900) | 130.575.800 | 130.575.800 | MAT-PRE-2026-00009 | Khớp |
| Phiếu nhập: SL nhận (kg) | 5702 | 5.702 | MAT-PRE-2026-00009 | Khớp |
| Tồn thép kho NVL sau nhập − trước (chỉ đo khi chạy lần đầu) | 5702 | 5.702 | MAT-PRE-2026-00009 | Khớp |
| Hóa đơn mua: thành tiền | 130.575.800 | 130.575.800 | ACC-PINV-2026-00003 | Khớp |
| Hóa đơn mua: VAT | 13.057.580 | 13.057.580 | ACC-PINV-2026-00003 | Khớp |
| Hóa đơn mua: cộng | 143.633.380 | 143.633.380 | ACC-PINV-2026-00003 | Khớp |
| Hóa đơn: hạn thanh toán (06/11 + 11 ngày) | 2026-11-17 | 2026-11-17 | ACC-PINV-2026-00003 | Khớp |
| Hóa đơn: không xuất kho (update_stock tắt) | 0 | 0 | ACC-PINV-2026-00003 | Khớp |
| Hóa đơn: số hóa đơn NCC | HD-A-0441 | HD-A-0441 | ACC-PINV-2026-00003 | Khớp |
| Chênh hóa đơn so với đơn (trước thuế) | 160.300 | 160.300 | ACC-PINV-2026-00003 | Khớp |
| Hóa đơn nối đơn mua và phiếu nhập | có | có | ACC-PINV-2026-00003 | Khớp |
| Mẫu in 05-TT ra đủ NCC, số hóa đơn, số tiền | có | có | ACC-PINV-2026-00003 | Khớp |
| Hóa đơn không nối đơn/phiếu: bị chặn 'Purchase Order Required' | có | có | (máy chặn ngay khi lưu nháp) | Khớp |
| Công nợ NCC Thép tấm A ngày 12/11 (Accounts Payable) | 143.633.380 | 143.633.380 | Accounts Payable | Khớp |
| Sau trả tiền: còn nợ | 0 | 0 | ACC-PAY-2026-00006 | Khớp |
| Sau trả tiền: trạng thái hóa đơn | Paid | Paid | ACC-PAY-2026-00006 | Khớp |
| Công nợ ngày 17/11 sau thanh toán (số dòng còn nợ của hóa đơn A) | 0 | 0 | Accounts Payable | Khớp |
| Purchase Order Analysis có dòng của đơn (SL đặt 5.695, nhận 5.702) | 5695; 5702 | 5.695; 5.702 | DH-26-1209-02 | Khớp |

### Kịch bản B — Thép bổ sung Đơn 3 (17/11 → 21/11)

| Mục | Mong đợi | Máy ra | Chứng từ | Khớp? |
|---|---|---|---|---|
| Đề nghị mua (kg), không gắn dự án | 1316; trống | 1.316; trống | MAT-MR-2026-00004 | Khớp |
| Đơn mua: thành tiền | 30.136.400 | 30.136.400 | DH-26-1209-03 | Khớp |
| Đơn mua: VAT | 3.013.640 | 3.013.640 | DH-26-1209-03 | Khớp |
| Đơn mua: cộng | 33.150.040 | 33.150.040 | DH-26-1209-03 | Khớp |
| Phiếu nhập: giá trị (1.318 × 22.900) | 30.182.200 | 30.182.200 | MAT-PRE-2026-00010 | Khớp |
| Hóa đơn mua: thành tiền | 30.182.200 | 30.182.200 | ACC-PINV-2026-00004 | Khớp |
| Hóa đơn mua: cộng | 33.200.420 | 33.200.420 | ACC-PINV-2026-00004 | Khớp |
| Hóa đơn: hạn thanh toán (21/11 + 11 ngày) | 2026-12-02 | 2026-12-02 | ACC-PINV-2026-00004 | Khớp |
| Hóa đơn thép không có project | trống | trống | ACC-PINV-2026-00004 | Khớp |
| Project Đơn 3: total_purchase_cost không tăng sau hóa đơn thép | 0 | 0 | PROJ-0002 | Khớp |
| Hóa đơn xe thuê (không qua đơn mua) Submit được; thành tiền | 6.000.000 | 6.000.000 | ACC-PINV-2026-00005 | Khớp |
| Project Đơn 3: total_purchase_cost tăng đúng tiền xe thuê (đo lúc chạy lần đầu) | 6.000.000 | 6.000.000 | PROJ-0002 | Khớp |
| Hóa đơn NCC trùng số bị chặn (check_supplier_invoice_uniqueness) | có | có | Hãng xe thuê (mẫu) | Khớp |
| Thời gian đặt → hàng về (ngày) | 4 | 4 | DH-26-1209-03 | Khớp |
| Công nợ NCC Thép tấm A ngày 30/11 (chỉ hóa đơn B) | 33.200.420 | 33.200.420 | Accounts Payable | Khớp |
| Hạn trả trên báo cáo | 2026-12-02 | 2026-12-02 | Accounts Payable | Khớp |

Phép đối chiếu Đơn 2 (không chạy demo): `3.956 × 22.900 = 90.592.400 + VAT 9.059.240 = 99.651.640` (tính tay theo thiết kế).

### Kiểm phụ — C1 NCC mới phải qua giám đốc duyệt

| Mục | Mong đợi | Máy ra | Chứng từ | Khớp? |
|---|---|---|---|---|
| Kế toán tạo NCC mới: chưa duyệt (disabled = 1; đọc bằng Administrator vì ô này ẩn với Purchase User) | 1 | 1 | NCC thử K4 (xóa được) | Khớp |
| Lập đơn mua cho NCC chưa duyệt bị chặn (PartyDisabled) | có | có | NCC thử K4 (xóa được) | Khớp |
| Hành động kế toán thấy ở NCC nháp | CKKLT Gửi giám đốc duyệt NCC | CKKLT Gửi giám đốc duyệt NCC | NCC thử K4 (xóa được) | Khớp |
| Hành động kế toán thấy ở 'Chờ giám đốc duyệt' | (không có) | (không có) | NCC thử K4 (xóa được) | Khớp |
| Hành động giám đốc thấy | CKKLT Duyệt NCC mới; CKKLT Trả lại NCC | CKKLT Duyệt NCC mới; CKKLT Trả lại NCC | NCC thử K4 (xóa được) | Khớp |
| Sau giám đốc duyệt: disabled và trạng thái | 0; CKKLT NCC đã duyệt | 0; CKKLT NCC đã duyệt | NCC thử K4 (xóa được) | Khớp |
| Kế toán tạo NCC với disabled = 0: máy vẫn giữ chưa duyệt (ô chỉ giám đốc sửa) | 1 | 1 | NCC thử K4 ép duyệt (xóa được) | Khớp |
| Thủ kho không sửa được NCC (PermissionError) | có | có | NCC Thép tấm A | Khớp |
| NCC thép: Payment Terms Template | Nợ 11 ngày | Nợ 11 ngày | NCC Thép tấm A | Khớp |

## 4. Màn hình Lập cần tự bấm và chụp khi bảo vệ

Địa chỉ `http://localhost:8100`. Mật khẩu user mẫu: `USER_MAU_PASSWORD` trong `dev/.env`.

| # | User | Mở đâu | Thấy gì (chụp) |
|---|---|---|---|
| 1 | `kho@` | Báo cáo Item Wise Consumption, lọc 26/10 – 31/10/2026 | Dòng `NVL-THEP-06`, "Consumed Qty" 5.695 |
| 2 | `kho@` | Đề nghị mua `MAT-MR-2026-00003` | Loại Purchase, 5.695 kg, cần về 06/11, đã Submit |
| 3 | `ketoan@` | Từ đề nghị bấm **Tạo → Purchase Order** (làm một đơn mới nếu muốn chụp trực tiếp) | NCC chọn "NCC Thép tấm A": mẫu thanh toán "Nợ 11 ngày", mẫu thuế VAT, đơn giá 22.900 tự hiện; số đơn `DH-YY-MMDD-nn` |
| 4 | `ketoan@` | Đơn mua ở trạng thái nháp | Chỉ có nút Workflow **Gửi giám đốc duyệt đơn mua**, không có nút Submit |
| 5 | `giamdoc@` | Chuông thông báo, mở đơn chờ duyệt | "CKKLT Đơn mua chờ giám đốc duyệt"; nút **Duyệt đơn mua**, **Trả lại đơn mua** |
| 6 | `ketoan@` | Đơn mua `DH-26-1209-02` → In | Bản in gửi NCC |
| 7 | `kho@` | Đơn đã duyệt → **Tạo → Phiếu nhập** (nhập 5.702) | Mẫu thuế và tài khoản hiện được (không báo thiếu quyền); nhận 5.702 > 5.695 vẫn Submit được |
| 8 | `ketoan@` | Phiếu nhập `MAT-PRE-2026-00009` → **Tạo → Purchase Invoice** | `bill_no` `HD-A-0441`, hạn 17/11/2026, cộng 143.633.380, bảng liên kết đơn / phiếu |
| 9 | `ketoan@` | Hóa đơn `ACC-PINV-2026-00003` → In → chọn mẫu "CKKLT 05-TT Đề nghị thanh toán" | Mẫu 05-TT (xem bố cục giấy) |
| 10 | `ketoan@` | Tạo hóa đơn mua mới, thêm dòng thép, không chọn đơn / phiếu, bấm Lưu | Thông báo "Purchase Order Required" |
| 11 | `ketoan@` | Hóa đơn `ACC-PINV-2026-00003` → Tạo → Payment Entry | Số tham chiếu UNC, số tiền 143.633.380; sau Submit hóa đơn "Paid" |
| 12 | `ketoan@` | Báo cáo Accounts Payable, bộ lọc NCC Thép tấm A, ngày 30/11/2026 | Hóa đơn `HD-A-0460` còn 33.200.420, hạn 02/12/2026 |
| 13 | `ketoan@` | Nhà cung cấp mới (thử) → Lưu → **Gửi giám đốc duyệt NCC** | NCC chưa duyệt (ô "Disabled" không hiện với kế toán); thử lập đơn mua: không chọn được |
| 14 | `giamdoc@` | NCC chờ duyệt | Nút **Duyệt NCC mới**, **Trả lại NCC**; sau Duyệt, ô "Disabled" bỏ chọn |
| 15 | `ketoan@` | `Project` `PROJ-0002` | `total_purchase_cost` gồm 6.000.000 xe thuê của K4 (cộng thêm các hóa đơn xe thuê khác nếu K3, K7 đã chạy) |
| 16 | Quản trị | Menu → Workflow → "CKKLT Duyệt đơn mua", "CKKLT Duyệt NCC mới" | Sơ đồ trạng thái (dùng khi giải thích luồng) |

## 5. Lệch so với thiết kế và lý do

1. **Workflow không tự chặn Submit qua REST (thiết kế C4 #1 sai).** Thiết kế ghi "Workflow thay nút Submit nên chỉ đi qua trạng thái duyệt". Thực tế (đo bằng `PUT docstatus = 1` của `ketoan@` lúc nghiệm thu): `validate_workflow` (`frappe/model/workflow.py:243-292`) chỉ kiểm chuyển trạng thái của trường `workflow_state`, không kiểm `docstatus`; Purchase User Submit được đơn nháp và máy tự đặt trạng thái "Đã duyệt". Cách xử lý: `Custom DocPerm` tắt `submit` của `Purchase User` trên `Purchase Order`; giám đốc (Purchase Manager) vẫn Submit qua nút Duyệt. Cùng kiểu lỗi có thể xảy ra ở Workflow xuất hàng `Delivery Note` của K1 (K3 phải kiểm, thiết kế K3 M8).
2. **Workflow `update_field` chỉ chạy khi bấm hành động, không chạy lúc tạo (Đ3 thiết kế thiếu).** NCC tạo mới có `disabled` = 0 nếu không có mặc định. Xử lý: `Property Setter` mặc định 1; `permlevel` 1 + `Custom DocPerm` mức 1 cho `Purchase Manager` để kế toán không tự bỏ chọn được (đã kiểm: tạo với `disabled` = 0 vẫn lưu 1). Hệ quả: ô "Disabled" **ẩn với Purchase User**; muốn đọc phải là giám đốc hoặc quản trị. Khóa chặn khi lập đơn là `PartyDisabled`.
3. **Giá mua có hiệu lực từ 04/12.** `Item Price` "Standard Buying" nạp 04/12 có `valid_from` 04/12/2026 nên đơn lập ngày tháng 11 ra giá 0 (cùng nguyên nhân K1, mục 5 số 3). Đã lùi 14 giá về 01/10/2026, cùng giá trị (`k4_du_lieu.py`).
4. **Thủ kho không đọc được `Account`, `Cost Center`, `Purchase Taxes and Charges Template`.** Lập phiếu nhập từ đơn có dòng VAT báo `PermissionError: User don't have permissions to select/read this account`. Trước đây `kho@` làm được vì mang thêm `Purchase User` (dữ liệu thử), mà thiết kế đã bỏ vai trò đó. Xử lý: 3 `Custom DocPerm` read cho `Stock User`. Mức: Cấu hình, nhưng mở xem danh mục tài khoản cho thủ kho — Lập / Claude chính cân nhắc nếu muốn thu hẹp.
5. **Số đơn mua theo ngày lập thật.** `DH-.YY.-.MM.DD.-.##` lấy ngày của hôm tạo, không lấy `transaction_date` lùi ngày; đơn thép tuần lập hôm nay mang số `DH-26-1209-02`, không phải `DH-26-1102-01` như kịch bản. Dấu `/` của số mẫu bỏ. Khi dùng thật (lập đúng ngày) số khớp ngày đặt.
6. **Hóa đơn không nối đơn bị chặn lúc lưu nháp,** không phải lúc Submit (`po_required` chạy ở `validate`). Kết quả vẫn "bị chặn, Purchase Order Required"; thông báo hiện ngay khi Lưu.
7. **Mẫu thuế phải điền khi tạo qua REST.** Máy chỉ tự gắn mẫu thuế mặc định khi form mở đơn mới (phía trình duyệt); `Accounts Settings.add_taxes_from_taxes_and_charges_template` mặc định tắt. Script nghiệm thu điền `taxes_and_charges` và bảng thuế như form. Chưa kiểm trên form thật (chỗ còn nghi 1). Lần đầu bỏ điền thuế: đơn `DH-26-1209-01` ra VAT 0, đã hủy (docstatus 2).
8. **Lần thử đầu Purchase User Submit được đơn.** Đơn thử trong lần chạy đầu `DH-26-1209-02` bị Submit qua REST bởi kế toán (xem số 1); Administrator hủy và xóa, tạo lại sau khi đã tắt quyền.
9. **Số liệu chi phí dự án đo lúc chạy lần đầu.** `Project.total_purchase_cost` của `PROJ-0002` hiện 15.000.000 vì có thêm hóa đơn xe thuê (`ACC-PINV-2026-00006…08`, 3 × 3.000.000) không phải của K4 (nguồn chưa kiểm; K7 đang dựng cùng site). Mục "tăng đúng 6.000.000" so trước / sau hóa đơn K4 lúc chạy lần đầu, lưu ở trạng thái chạy.
10. **MVP 04/12:** `chay_luong_mvp.py` bỏ `project` ở đơn mua / phiếu nhập và đổi xe thuê thực 6.500.000 → 6.000.000 (bỏ dòng cước 500.000, tiền chở thép nằm trong giá thép). Dữ liệu MVP đã nằm trên site (ví dụ `ACC-PINV-2026-00002`) không sửa; sửa chỉ có tác dụng khi chạy lại MVP từ site sạch.

## 6. Chưa làm / việc còn lại

- Bấm và chụp 16 màn hình ở mục 4; kiểm hiệu ứng form (tự điền thuế, giá, hạn thanh toán, nút Workflow).
- NCC phụ tùng sửa máy (K5) chưa tạo: khi K5 dựng, bật `allow_purchase_invoice_creation_without_purchase_order` như NCC xe thuê (thiết kế mục 6 dòng K5 M4).
- Mẫu 05-TT chưa xuất PDF.
- `Item Wise Consumption` lọc theo mã thép, chưa tạo báo cáo riêng "xuất thép tuần" (thiết kế Đ1: không tự động hóa).
- K8 báo cáo "NCC giao trễ" (K4 Đ9) chưa làm.
