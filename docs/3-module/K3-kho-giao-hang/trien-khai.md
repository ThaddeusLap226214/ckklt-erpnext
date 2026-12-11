# K3 — Triển khai và nghiệm thu (bước ⑦ Dựng, bước ⑧ Nghiệm thu)

Ngày làm: 09/12/2026 · nhánh `feat/trien-khai-k4-k3-k7` · site `ckklt.localhost` (ERPNext/Frappe v16.35.0).
Thiết kế gốc: `thiet-ke.md` (mục 3 bảng ③, mục 5 kịch bản, mục 6 quyết định). Nhật ký thao tác: `../../4-trien-khai/NhatKy_ThucHien.md` mục "09/12/2026 — Triển khai K3".
Số trong kịch bản là **Nguồn thật** (tồn 98 và 29, lịch 24 + 24 + 24 + 24 + 4, −87 kg, −0,5 thùng, −2 tủ…) hoặc **Giả định** (G20 2,5 chuyến/ngày, G21 24 tủ/chuyến, K6 3.000.000 đ/chuyến xe thuê, thùng bột sơn 25 kg) theo thiết kế. Số "máy ra" dưới đây là **đo thật** từ `scripts/1_ERPNext/trien_khai/k3_nghiem_thu.py` (kết quả thô: `k3_nghiem_thu_ket_qua.json`, 50 mục, 50 khớp).

## 1. Yêu cầu ← bằng chứng

| Yêu cầu | Bằng chứng (kiểm cái gì) | Trạng thái |
|---|---|---|
| KB-1: lịch 5 chuyến cho Đơn 1 (24 + 24 + 24 + 24 + 4), báo cáo xe còn trống, ghi xuất 72 rồi 28 tủ bằng **thủ kho** `kho@`, tồn 98 → 26 → 29 → 1 | Đơn thử `SAL-ORD-2026-00024`; phiếu giao `MAT-DN-2026-00008` (72), `MAT-DN-2026-00010` (28); chuyến `MAT-DT-2026-00001…00003`, `…00006`, `…00005`; tồn đọc từ dòng sổ kho của từng phiếu (26, 29, 1); báo cáo "CKKLT Xe còn trống" ra 11/11 = 3 chuyến "Vượt", 12/11 = 2 chuyến còn trống 0,5 | Khớp (24 mục) |
| KB-1 phần xe thuê Đơn 3: 2 chuyến (24 + 8) xe thuê, 2 × 3.000.000 gắn dự án | `MAT-DT-2026-00007`, `…00008` (xe `XE-THUE-CHUNG`, lái xe hãng xe), phiếu giao `MAT-DN-2026-00011`; hóa đơn xe thuê `ACC-PINV-2026-00005` (K4) gắn `PROJ-0002`, 6.000.000; báo cáo "Chuyến xe theo đơn" nối 2 chuyến với dự án và hóa đơn | Khớp |
| Workflow xuất hàng K1: bước thủ kho "Ghi xuất kho" chạy bằng user thật | `kho@` bấm "CKKLT Ghi xuất kho" cho 3 phiếu giao (K1 nghiệm thu chỉ có Administrator thay); chuỗi kinh doanh gửi → kế toán xác nhận → thủ kho ghi xuất đủ ba user khác nhau | Khớp |
| M8: kinh doanh không tự ghi xuất | `kinhdoanh@` `PUT docstatus = 1` trên phiếu giao: **ban đầu qua được** (vì Sales User và Stock User đều có Submit); sau khi tắt Submit của Sales User và bỏ Stock User khỏi `kinhdoanh@` thì bị chặn | Khớp sau sửa (mục 5 số 1) |
| KB-2: nhận 5.702 kg thép (đơn 5.695), kiểm nghiệm sau khi đã nhập, nhận 5.800 bị chặn | Đơn thép thay K4 `DH-26-1209-04`; phiếu nhập `MAT-PRE-2026-00011`: giá trị 130.575.800, tồn thép tăng đúng 5.702; nhận 5.800 báo `OverAllowanceError` (vượt 48,05 kg so với 5.751,95); phiếu kiểm nghiệm `MAT-QA-2026-00001` Accepted lập sau khi phiếu nhập đã Submit; thủ kho không tạo được phiếu kiểm nghiệm | Khớp |
| KB-2: khóa không đạt → thông báo → trả 5, nhập đổi 5, tồn và tiền không đổi | `MAT-PRE-2026-00012` (200 khóa, số lô minh họa), `MAT-QA-2026-00002` Rejected `sample_size` 45, thông báo cho `ketoan@`; trả `MAT-PRE-2026-00013` (−5, −225.000), nhập đổi `MAT-PRE-2026-00014` (+5, +225.000): tồn và giá trị thay đổi 0 | Khớp |
| KB-3: kiểm kê 30/11, thủ kho không tự điều chỉnh, giám đốc duyệt mới đổi tồn | Phiếu `MAT-RECO-2026-00001`: chênh −87 kg, −12,5 kg, 6V −1, 1T −1, vật tư −2.867.300; trước duyệt tồn thép 9.412, sau duyệt 9.325; `kho@` Submit bị chặn | Khớp |
| Mẫu in 01-VT, 02-VT, 05-VT | Đọc HTML in của phiếu nhập, phiếu giao, phiếu kiểm kê: ra tiêu đề, tên NCC / khách, số liệu | Khớp về nội dung; chưa xem giấy (chỗ còn nghi 5) |
| Mã MISA duy nhất trên vật tư | `Item.ckklt_ma_misa` đặt cho `NVL-KHOA` rồi cho `NVL-BANLE` cùng mã: lần hai bị chặn; sau đó xóa mã thử | Khớp |

**Chỗ còn nghi**
1. Chưa bấm trên giao diện (form), chỉ chạy REST bằng user mẫu (`kho@`, `kinhdoanh@`, `ketoan@`, `giamdoc@`, `quandoc@`). Quyền và logic phía máy chủ được kiểm thật; hiệu ứng riêng của form (nút Workflow, chọn chuyến, tick đã giao, đính kèm bằng chuột) chưa chụp. Danh sách màn hình Lập cần tự bấm ở mục 4.
2. Mọi số tồn nền là **dữ liệu thử**: kho thử riêng ("Kho thử K3 giao hàng", "Kho thử K3 kiểm kê"), khách thử ("Khách thử K3 Đơn 1", "Khách thử K3 Đơn 3", có `Address` thử), tồn 6N thay K2 (`MAT-STE-2026-00052`, `…53`, `…54`), đơn mua thép / khóa thay K4 (Administrator Submit). KB-1 và KB-3 dùng kho thử, không gắn `Project` (để không đổi số K7); KB-2 nhập thép và khóa vào **kho nguyên vật liệu thật** (thép +5.702 kg, khóa +200 cái, cộng với phần của K4), cần biết khi đọc tồn kho. Lô khóa 200 cái và giá thành phẩm 1.000.000 đ trong kho kiểm kê là **minh họa** (kịch bản không ghi).
3. "Biên bản giao nhận ký tay" chỉ kiểm cơ chế đính kèm: tệp văn bản thử gắn vào từng phiếu giao (3 + 2 tệp); chưa chụp / tải ảnh scan thật.
4. Rủi ro còn lại M8: `Stock User` vẫn Submit được phiếu giao ngoài Workflow (qua REST hoặc mã), vì chính bước "Ghi xuất kho" cần quyền này. Chỉ chặn được kinh doanh. Muốn khóa hẳn phải thêm mã kiểm trạng thái trước khi Submit (Code) — chưa làm.
5. Mẫu in mới kiểm nội dung HTML, chưa xuất PDF xem bố cục.
6. Kinh doanh bỏ `Stock User` (mục 5 số 1): chạy lại `k1_nghiem_thu.py` sau thay đổi vẫn 40/40, nhưng bước tạo chứng từ của K1 và K2 chỉ chạy lại được từ site sạch; việc kinh doanh tạo đơn, phiếu giao, gửi yêu cầu xuất bằng vai trò mới được kiểm trong K3 (các chứng từ `SAL-ORD-2026-00024…26`, `MAT-DN-2026-00008…12`).
7. Khâu C4 (lĩnh vật tư) và C5 (nhập thành phẩm) đã được `kho@` chạy ở K2 nghiệm thu (`../K2-ke-hoach-san-xuat/trien-khai.md`, mục 3); K3 không lặp lại vì thiết kế K3 mục 5 chỉ có 3 kịch bản.
8. "Giao dồn 30/11–04/12" (14,6 chuyến so với 12,5) chỉ là phép tính tay trong bảng, không có chứng từ.

## 2. Dòng thiết kế ③ → đã dựng gì → nằm ở đâu

Mức xây: Có sẵn · Thêm trường · Cấu hình · Code (đúng như cột "Mức" của thiết kế). Nơi: **fixture** = tạo trên site, Claude chính xuất bằng `export-fixtures` · **script** = `scripts/1_ERPNext/trien_khai/k3_cau_hinh.py` / `k3_du_lieu.py` dựng lại từ site sạch.

| Dòng ③ | Đã dựng gì | Nằm ở đâu | Mức |
|---|---|---|---|
| C1 #1, #3 | Dùng lại `Item`, `Warehouse` đã dựng 04/12; `kho@` mang `Item Manager` (K4 `k4_du_lieu.py`) | — | Có sẵn |
| C1 #2 | `Custom Field` `Item.ckklt_ma_misa` (Data, duy nhất) | fixture (`Custom Field`) | Thêm trường |
| C1 #4 | `UOM Conversion Detail` `NVL-BOTSON`: 1 Thùng = 25 kg (Giả định, M6) | script `k3_du_lieu.py` | Có sẵn (dữ liệu) |
| C2 #1, #3 | Tạo → Purchase Receipt từ đơn mua, Submit; `kho@` chạy được sau khi cấp đọc `Account`, `Cost Center`, mẫu thuế (K4) | — | Có sẵn |
| C2 #2 | `Stock Settings.over_delivery_receipt_allowance` = 1% (K4 `k4_du_lieu.py`); nhận 5.800 bị chặn | script K4 | Cấu hình |
| C2 #4 | `Print Format` "CKKLT 01-VT Phiếu nhập kho" (Jinja) | fixture (`Print Format`) | Cấu hình |
| C3 #1 | `Stock Settings.allow_to_make_quality_inspection_after_purchase_or_delivery` = 1; `inspection_required_before_purchase` giữ tắt | script `k3_du_lieu.py` | Cấu hình |
| C3 #2 | Quản đốc thêm `Quality Manager`; `Quality Inspection` `manual_inspection` = 1 | script `k3_du_lieu.py` (User) | Có sẵn + vai trò |
| C3 #3 | `Notification` "CKKLT Kiểm nghiệm không đạt": sự kiện Submit, điều kiện `status` = Rejected → vai trò Purchase User | fixture (`Notification`) | Cấu hình |
| C3 #4 | `make_purchase_return` (trả −5) và Purchase Receipt mới từ đơn (+5) | — | Có sẵn |
| C4, C5 | Đã dựng và nghiệm thu ở K2 | K2 | Có sẵn |
| C6 #1–#4 | Báo cáo `Stock Balance`, `Bin` có sẵn; `allow_negative_stock` = 0 (script) | script `k3_du_lieu.py` | Có sẵn + cấu hình |
| C7 #1, #2 | `Custom DocPerm` `Stock Reconciliation`: `Stock User` thêm create, write (không submit) | fixture (`Custom DocPerm`) | Cấu hình |
| C7 #3 | Workflow "CKKLT Kiểm kê" trên `Stock Reconciliation`: 4 trạng thái (nháp, chờ giám đốc xử lý, đã điều chỉnh docstatus 1, đã hủy docstatus 2), 4 hành động; giám đốc `Stock Manager` (K4 `k4_du_lieu.py`) | fixture (`Workflow`, `Workflow State` ×4, `Workflow Action Master` ×4, `Custom Field` `Stock Reconciliation-workflow_state`) | Cấu hình |
| C7 #4 | `Print Format` "CKKLT 05-VT Biên bản kiểm kê" | fixture (`Print Format`) | Cấu hình |
| C8 #1 | `Vehicle` `XE-CONG-TY-01` (2,5 chuyến/ngày, 24 tủ/chuyến, G20, G21) và `XE-THUE-CHUNG` (xe thuê chung); 2 `Driver` ("Lái xe công ty (mẫu)", "Tài xế hãng xe (mẫu)") | script `k3_du_lieu.py` | Có sẵn (dữ liệu) |
| C8 #2 | `Custom Field` `Vehicle.ckklt_chuyen_moi_ngay`, `ckklt_so_tu_moi_chuyen`, `ckklt_xe_thue` (+ 1 Section Break) | fixture (`Custom Field`) | Thêm trường |
| C8 #3 | `Custom Field` `Delivery Stop.ckklt_so_luong`; `Custom DocPerm` `Address` read cho `Stock User` | fixture | Thêm trường + Cấu hình |
| C8 #4 | `Report` (Query Report) "CKKLT Xe còn trống"; `Custom DocPerm` `Delivery Trip` read, report cho `Sales User`, `Accounts User` | fixture (`Report`, `Custom DocPerm`) | Cấu hình |
| C9 #1, #2 | Phiếu giao ở trạng thái "Đã xác nhận xuất" (K1) | — | Có sẵn |
| C9 #3 | Hành động "CKKLT Ghi xuất kho" (K1 đã khai) chạy bằng `kho@`. Thêm `Custom DocPerm` tắt `submit` của `Sales User` trên `Delivery Note`; `kinhdoanh@` bỏ `Stock User` | fixture (`Custom DocPerm`); script (User) | Cấu hình |
| C9 #4 | `Print Format` "CKKLT 02-VT Phiếu xuất kho" | fixture (`Print Format`) | Cấu hình |
| C9 #5 | Submit `Delivery Trip` → tick `visited` → Completed (có sẵn) | — | Có sẵn |
| C9 #6 | Tệp đính kèm có sẵn trên phiếu giao | — | Có sẵn |
| C10 #1 | `Custom Field` `Delivery Trip.ckklt_phi_chuyen`, `ckklt_hoa_don_xe` (cả hai `allow_on_submit` để sửa sau khi chuyến Submit) | fixture (`Custom Field`) | Thêm trường |
| C10 #2, #3 | Chọn xe thuê + tài xế hãng xe; hóa đơn xe thuê do K4 lập (`DV-XE-THUE`, `project`), ghi số hóa đơn lên chuyến | K4 + fixture | Có sẵn + Thêm trường |
| C10 #4 | `Report` (Query Report) "CKKLT Chuyến xe theo đơn" | fixture (`Report`) | Cấu hình |

### 2.1 Số lượng cấu hình đã tạo trên site (để Claude chính xuất fixtures)

Custom Field 8 (Item 1, Vehicle 4 gồm 1 Section Break, Delivery Trip 2, Delivery Stop 1) + 1 `Stock Reconciliation-workflow_state` (tự sinh theo Workflow) · Workflow 1 mới ("CKKLT Kiểm kê"; "CKKLT Xuất hàng" của K1 giữ nguyên) · Workflow State 4 · Workflow Action Master 4 · Notification 1 · Print Format 3 · Report 2 (Query Report, module CKKLT) · Custom DocPerm: `Stock Reconciliation` (Stock User), `Delivery Note` (Sales User tắt submit), `Address` (Stock User read), `Delivery Trip` (Sales User, Accounts User read + report) — mỗi DocType có kèm các dòng quyền chuẩn được máy chép · không có `Property Setter` mới.
Con số trên đếm theo script; Claude chính xác nhận lại bằng `git diff` sau `export-fixtures`.

## 3. Kết quả nghiệm thu

Ngày chứng từ theo kịch bản tháng 11/2026. Đăng nhập đúng user: `kho@` (thủ kho), `kinhdoanh@`, `ketoan@`, `giamdoc@`, `quandoc@`; Administrator chỉ làm phần "thay khối khác" (tồn đầu, đơn mua thép / khóa), tạo kho thử và khách thử, hủy / xóa chứng từ thử.
Tổng: **50/50 mục khớp** (KB-1 24, KB-2 14, KB-3 12). Tồn sau từng phiếu đọc từ dòng sổ kho (`qty_after_transaction`), nên chạy lại vẫn đo được.

### KB-1 — Giao Đơn 1 (11–12/11) kèm chuyến xe, xe thuê Đơn 3 (02/12)

| Mục | Mong đợi | Máy ra | Chứng từ | Khớp? |
|---|---|---|---|---|
| Số Delivery Trip nháp lập trước ngày giao | 5 | 5 | MAT-DT-2026-00001, MAT-DT-2026-00002, MAT-DT-2026-00003, MAT-DT-2026-00006, MAT-DT-2026-00005 | Khớp |
| Báo cáo 11/11 (xe công ty): số chuyến · số tủ · còn trống · tình trạng | 3; 72; -0.50; Vượt | 3; 72; -0.50; Vượt | CKKLT Xe còn trống | Khớp |
| Báo cáo 12/11: số chuyến · số tủ · còn trống · tình trạng | 2; 28; 0.50; Còn trống | 2; 28; 0.50; Còn trống | CKKLT Xe còn trống | Khớp |
| Hai ngày 11–12/11: 5 chuyến so với 2 × 2,5 = 5,0 → trống | 0 | 0 | CKKLT Xe còn trống | Khớp |
| Sales User (kinhdoanh@) mở được báo cáo xe còn trống | có | có | CKKLT Xe còn trống | Khớp |
| Kinh doanh tự Submit phiếu giao (qua REST) bị chặn — Workflow là cửa duy nhất với Sales User | có | có | MAT-DN-2026-00010 | Khớp |
| Submit chuyến khi phiếu giao còn nháp bị chặn ('should not be in draft state') | có | có | MAT-DN-2026-00012 | Khớp |
| Thủ kho (kho@) ghi xuất phiếu 72 tủ: trạng thái Workflow, docstatus | CKKLT Đã ghi xuất; 1 | CKKLT Đã ghi xuất; 1 | MAT-DN-2026-00008 | Khớp |
| Tồn 6N kho thử sau ghi xuất 11/11 (98 − 72; đọc từ dòng sổ kho của phiếu) | 26 | 26 | MAT-DN-2026-00008 | Khớp |
| 3 chuyến 11/11: trạng thái | Completed; Completed; Completed | Completed; Completed; Completed | MAT-DT-2026-00001, MAT-DT-2026-00002, MAT-DT-2026-00003 | Khớp |
| Biên bản đính kèm vào phiếu giao 11/11 | 3 | 3 | MAT-DN-2026-00008 | Khớp |
| Máy ghi chuyến và lái xe ngược lên phiếu giao (chuyến nào là chuyến Submit sau cùng, A1) | có | có | MAT-DN-2026-00008 | Khớp |
| Tồn 6N đầu 12/11 sau 3 tủ nhập trong ngày (kịch bản 29) | 29 | 29 | MAT-STE-2026-00053 | Khớp |
| Tồn 6N sau ghi xuất 12/11 (29 − 28) | 1 | 1 | MAT-DN-2026-00010 | Khớp |
| 2 chuyến 12/11: trạng thái | Completed; Completed | Completed; Completed | MAT-DT-2026-00006, MAT-DT-2026-00005 | Khớp |
| Phiếu giao Đơn 1: 72 + 28 | 100 | 100 | MAT-DN-2026-00008, MAT-DN-2026-00010 | Khớp |
| Chuyến Đơn 1: 24 + 24 + 24 + 24 + 4 | 100 | 100 | MAT-DT-2026-00001, MAT-DT-2026-00002, MAT-DT-2026-00003, MAT-DT-2026-00006, MAT-DT-2026-00005 | Khớp |
| Sales Order Đơn 1: per_delivered | 100 | 100 | SAL-ORD-2026-00024 | Khớp |
| 2 chuyến xe thuê (24 + 8): trạng thái | Completed; Completed | Completed; Completed | MAT-DT-2026-00007, MAT-DT-2026-00008 | Khớp |
| Số tủ trên 2 chuyến xe thuê | 32 | 32 | MAT-DT-2026-00007, MAT-DT-2026-00008 | Khớp |
| Hóa đơn xe thuê HD-X-0231: 2 chuyến × 3.000.000 | 6.000.000 | 6.000.000 | ACC-PINV-2026-00005 | Khớp |
| Hóa đơn xe thuê gắn dự án Đơn 3 | PROJ-0002 | PROJ-0002 | ACC-PINV-2026-00005 | Khớp |
| Báo cáo 'Chuyến xe theo đơn' (ketoan@): 2 chuyến → dự án, tổng tủ, hóa đơn | PROJ-0002; 32; ACC-PINV-2026-00005 | PROJ-0002; 32; ACC-PINV-2026-00005 | CKKLT Chuyến xe theo đơn | Khớp |
| Giao dồn 30/11–04/12 (tính tay): nhu cầu − xe công ty | 2.10 | 2.10 | tính tay | Khớp |

### KB-2 — Nhập thép 06/11 có kiểm nghiệm, đổi khóa lỗi

| Mục | Mong đợi | Máy ra | Chứng từ | Khớp? |
|---|---|---|---|---|
| Đơn thép (thay K4): thành tiền 5.695 × 22.900 | 130.415.500 | 130.415.500 | DH-26-1209-04 | Khớp |
| Nhận 5.800 kg (> 5.695 × 1,01 = 5.751,95) bị chặn | có | có | DH-26-1209-04 | Khớp |
| Nhận 5.702 kg (≤ 5.751,95): Submit được, giá trị 5.702 × 22.900 | 130.575.800 | 130.575.800 | MAT-PRE-2026-00011 | Khớp |
| Tồn thép kho NVL tăng đúng (đo lúc chạy lần đầu) | 5702 | 5.702 | MAT-PRE-2026-00011 | Khớp |
| Thủ kho không tạo được phiếu kiểm nghiệm (chỉ Quality Manager) | có | có | MAT-PRE-2026-00011 | Khớp |
| Phiếu kiểm nghiệm thép (lập sau khi phiếu nhập đã Submit): trạng thái, gắn phiếu nhập | Accepted; MAT-PRE-2026-00011; 1 | Accepted; MAT-PRE-2026-00011; 1 | MAT-QA-2026-00001 | Khớp |
| Phiếu kiểm nghiệm khóa: Rejected, sample_size 45 | Rejected; 45 | Rejected; 45 | MAT-QA-2026-00002 | Khớp |
| Kế toán kiêm mua hàng nhận thông báo khóa không đạt | có | có | MAT-QA-2026-00002 | Khớp |
| Trả hàng 5 khóa: tồn giảm | -5 | -5 | MAT-PRE-2026-00013 | Khớp |
| Phiếu nhập đổi 5 khóa: tồn tăng | 5 | 5 | MAT-PRE-2026-00014 | Khớp |
| Giá trị sổ kho: trả 5 khóa ra −225.000 (5 × 45.000), nhập đổi vào +225.000 | -225000; 225.000 | -225.000; 225.000 | MAT-PRE-2026-00013, MAT-PRE-2026-00014 | Khớp |
| Sau đổi hàng: tồn thay đổi 0 và giá trị thay đổi 0 | 0; 0 | 0; 0 | MAT-PRE-2026-00013 | Khớp |
| Mẫu 01-VT ra đủ tiêu đề, NCC, 5.702 | có | có | MAT-PRE-2026-00011 | Khớp |
| Mã MISA trùng giữa hai vật tư bị chặn (thủ kho nhập, Item Manager) | có | có | NVL-KHOA, NVL-BANLE | Khớp |

### KB-3 — Kiểm kê cuối tháng 11 (30/11)

| Mục | Mong đợi | Máy ra | Chứng từ | Khớp? |
|---|---|---|---|---|
| Thép: chênh lệch (kg) | -87 | -87 | MAT-RECO-2026-00001 | Khớp |
| Bột sơn: chênh lệch (kg) = −0,5 thùng × 25 | -12.50 | -12.50 | MAT-RECO-2026-00001 | Khớp |
| Thành phẩm: tổng chênh lệch (6V −1, 1T −1) | -2 | -2 | MAT-RECO-2026-00001 | Khớp |
| Thành phẩm: 6V và 1T | -1; -1 | -1; -1 | MAT-RECO-2026-00001 | Khớp |
| Dòng không lệch (6N, 4N, 3N, 2K) máy bỏ khỏi phiếu: số dòng còn lại (thép, bột sơn, 6V, 1T) | 4 | 4 | MAT-RECO-2026-00001 | Khớp |
| Giá trị vật tư lệch (minh họa): −87 × 22.900 − 12,5 × 70.000 | -2867300 | -2.867.300 | MAT-RECO-2026-00001 | Khớp |
| Thủ kho tự Submit phiếu kiểm kê (qua REST) bị chặn | có | có | MAT-RECO-2026-00001 | Khớp |
| Trước giám đốc duyệt: tồn thép trong máy vẫn 9.412 (đo lúc chạy lần đầu) | 9412 | 9.412 | MAT-RECO-2026-00001 | Khớp |
| Sau giám đốc duyệt (Submit): tồn thép = số đếm 9.325 | 9325 | 9.325 | MAT-RECO-2026-00001 | Khớp |
| Sau duyệt: tồn bột sơn 337,5 kg; thành phẩm 6V 13, 1T 7 | 337.50; 13; 7 | 337.50; 13; 7 | MAT-RECO-2026-00001 | Khớp |
| Mẫu 05-VT ra đủ tiêu đề và số đếm thép 9,325 | có | có | MAT-RECO-2026-00001 | Khớp |
| Mẫu 02-VT ra đủ tiêu đề và khách | có | có | MAT-DN-2026-00008 | Khớp |

## 4. Màn hình Lập cần tự bấm và chụp khi bảo vệ

Địa chỉ `http://localhost:8100`. Mật khẩu user mẫu: `USER_MAU_PASSWORD` trong `dev/.env`.

| # | User | Mở đâu | Thấy gì (chụp) |
|---|---|---|---|
| 1 | `kho@` | Menu → Delivery Trip, mở `MAT-DT-2026-00001` | Xe `XE-CONG-TY-01`, lái xe, một điểm giao trỏ phiếu giao, ô "Số tủ chở chuyến này" = 24 |
| 2 | `kho@`, `kinhdoanh@` | Báo cáo "CKKLT Xe còn trống" | Dòng 11/11 (3 chuyến, 72 tủ, "Vượt"), 12/11 (2 chuyến, "Còn trống") |
| 3 | `kinhdoanh@` | Phiếu giao `MAT-DN-2026-00010` hoặc phiếu mới ở "Đã xác nhận xuất" | **Không** có nút Submit / Ghi xuất kho (chỉ thủ kho có) |
| 4 | `kho@` | Phiếu giao "Đã xác nhận xuất" | Nút **Ghi xuất kho**; sau bấm trạng thái "Đã ghi xuất", tồn 6N giảm |
| 5 | `kho@` | Phiếu giao đã ghi xuất → Tạo → Delivery Trip, hoặc mở chuyến | Chuyến Submit được, tick "Visited" → trạng thái Completed |
| 6 | `kho@` | Phiếu giao `MAT-DN-2026-00008` → mục đính kèm | 3 tệp biên bản chuyến |
| 7 | `kho@` | Phiếu giao → In → chọn "CKKLT 02-VT Phiếu xuất kho" | Bản in 3 liên có khách, hàng, chuyến xe, lái xe |
| 8 | `ketoan@` | Báo cáo "CKKLT Chuyến xe theo đơn" | 2 chuyến xe thuê → `PROJ-0002`, 32 tủ, hóa đơn `ACC-PINV-2026-00005` |
| 9 | `kho@` | Đơn mua thép đã duyệt → Tạo → Purchase Receipt, nhập 5.800 | Máy chặn "vượt giới hạn"; nhập 5.702 thì Submit được |
| 10 | `kho@` | Phiếu nhập → In → "CKKLT 01-VT Phiếu nhập kho" | Bản in phiếu nhập có NCC, số lượng |
| 11 | `quandoc@` | Phiếu nhập đã Submit → Tạo → Quality Inspection | Nút hiện được dù phiếu đã Submit (nhờ cờ Stock Settings); chọn Accepted / Rejected |
| 12 | `ketoan@` | Chuông thông báo sau khi quản đốc Submit phiếu Rejected | "CKKLT Kiểm nghiệm không đạt" |
| 13 | `kho@` | Phiếu nhập `MAT-PRE-2026-00012` → Tạo → Purchase Return | Trả 5 khóa; rồi Tạo → Purchase Receipt mới từ đơn, nhập 5 |
| 14 | `kho@` | Kiểm kê (Stock Reconciliation) mới → Gửi giám đốc xử lý chênh lệch | Cột chênh lệch tự tính; thủ kho không có nút Submit |
| 15 | `giamdoc@` | Phiếu kiểm kê chờ xử lý | Nút **Điều chỉnh tồn theo số đếm** (hoặc **Trả lại kiểm kê**); chụp tồn thép trước và sau |
| 16 | `kho@` | Phiếu kiểm kê → In → "CKKLT 05-VT Biên bản kiểm kê" | Bảng số sổ, số đếm, chênh lệch, chỗ ký 4 người |
| 17 | Quản trị | Workflow "CKKLT Kiểm kê", "CKKLT Xuất hàng" | Sơ đồ trạng thái (dùng khi giải thích luồng) |

## 5. Lệch so với thiết kế và lý do

1. **Workflow xuất hàng không phải "cửa duy nhất" (M8, kiểm khi dựng).** Cùng lỗi như K4: Workflow không chặn Submit qua REST. Lần chạy đầu, `kinhdoanh@` Submit được phiếu giao ghi xuất (`MAT-DN-2026-00009` bị Submit sai ngày, phải hủy cả chuyến đã Submit theo nó và lập lại). Nguyên nhân kép: `Sales User` có `submit` trên `Delivery Note` và user `kinhdoanh@` mang thêm `Stock User` (từ dữ liệu thử). Xử lý: `Custom DocPerm` tắt `submit` của `Sales User`; bỏ `Stock User` khỏi `kinhdoanh@` (`Sales User` vẫn đọc `Bin`, `Stock Reservation Entry`). Rủi ro còn lại ở chỗ còn nghi 4. Cần sửa `K1/trien-khai.md` mục 6 (K1 ghi nhận thủ kho do Administrator thay) và ghi nhận kinh doanh không còn `Stock User`.
2. **Chuyến xe chỉ lập được khi phiếu giao đã "Đã xác nhận xuất" (thiết kế C8 #3 ghi "trỏ phiếu giao nháp").** Mỗi lần lưu chuyến máy lưu lại phiếu giao để ghi xe, lái xe; Workflow K1 chỉ cho Sales User sửa phiếu ở "Phiếu nháp", nên thủ kho lập chuyến bị `PermissionError`. Theo C8 #1 lịch vốn lập sau khi kế toán xác nhận, nên K3 nghiệm thu đi đúng thứ tự đó (xác nhận 10/11, lập chuyến, ghi xuất ngày giao). Không đổi Workflow K1.
3. **Thủ kho thiếu quyền đọc `Address`.** Lỗi cùng chỗ (dựng địa chỉ giao khi lưu phiếu): thêm `Custom DocPerm` `Address` read cho `Stock User`. Khách đại lý / dự án có giao tận nơi phải có `Address` (thiết kế M4), nghiệm thu tạo địa chỉ thử cho 2 khách thử.
4. **Sales User, Accounts User cần quyền `report` trên `Delivery Trip` mới chạy được hai báo cáo xe.** Báo cáo "Xe còn trống" cho kinh doanh (K1.C3.3) và "Chuyến xe theo đơn" cho kế toán đòi quyền `report` trên DocType gốc; thêm `Custom DocPerm` read + report. Việc ghép báo cáo vào màn hình báo giá K1.C3.3 chưa làm (K3 chỉ dựng báo cáo; kinh doanh mở báo cáo riêng).
5. **Báo cáo "Xe còn trống" ghi chữ thay cho tô vàng.** Query Report cấu hình không có định dạng màu nếu không thêm JS; cột "Tình trạng" ghi Vượt / Kín / Còn trống. Ngày không có chuyến nào không hiện dòng (xe trống nguyên ngày).
6. **Báo cáo "Chuyến xe theo đơn" lấy dự án qua hóa đơn xe thuê.** Thiết kế nối chuyến → phiếu giao → `Delivery Note.project`. Phiếu giao thử không gắn dự án (gắn sẽ cộng giá vốn vào `Project` của K7), nên báo cáo lấy dự án từ `Delivery Note.project`, nếu trống thì từ dòng hóa đơn xe thuê (`ckklt_hoa_don_xe`). Với dữ liệu thật, phiếu giao đơn dự án mang `project` thì cột lấy từ phiếu.
7. **Phiếu kiểm kê máy bỏ dòng không lệch.** Phiếu 8 dòng (thép, bột sơn, 6N, 4N, 3N, 6V, 1T, 2K) còn 4 dòng (thép, bột sơn, 6V, 1T) vì 6N, 4N, 3N, 2K đếm bằng số sổ. Khi in biên bản 05-VT chỉ thấy các dòng lệch; muốn đủ phải in kèm báo cáo tồn.
8. **`quantity_difference` của dòng kiểm kê là chuỗi (Data), không phải số.** Nghiệm thu đổi sang số trước khi so; ảnh hưởng mẫu in 05-VT (không định dạng số).
9. **Giá trị tồn của một vật tư đọc từ dòng sổ kho, không từ `Bin.stock_value`.** `Bin.stock_value` của `NVL-KHOA` ở kho NVL hiện 0 dù tồn 200; bằng chứng "tiền không đổi" lấy từ `stock_value_difference` của hai phiếu trả / nhập đổi (−225.000, +225.000). Chưa tìm nguyên nhân `Bin.stock_value` = 0.
10. **Kịch bản gốc dùng số lô `PN-26/1110-02` và hóa đơn `HD-X-0231`.** Số lô thật (200 khóa) và ngày nhập 10/11 là minh họa; số chứng từ do máy tự sinh (`MAT-PRE-2026-00012`…). Hóa đơn `HD-X-0231` là chứng từ của K4 (K4 lập hóa đơn xe, quyết 09/12).
11. **Nhiều chuyến cùng trỏ một phiếu giao (A1) chạy được.** Máy ghi `delivery_trip` và lái xe của chuyến **Submit sau cùng** lên phiếu (đo: phiếu 72 tủ → `MAT-DT-2026-00003`, phiếu 28 tủ → `MAT-DT-2026-00005`, phiếu xe thuê → `MAT-DT-2026-00008`).

## 6. Chưa làm / việc còn lại

- Bấm và chụp 17 màn hình ở mục 4; kiểm hiệu ứng form.
- Khóa hẳn Submit phiếu giao ngoài Workflow (Code, chỗ còn nghi 4) — nếu Lập / Claude chính muốn.
- Nối báo cáo "Xe còn trống" vào màn hình báo giá K1.C3.3 (hiện chỉ mở riêng).
- K9: đối chiếu tồn MISA với tồn ERPNext sau kiểm kê (M7); xuất file kiểm kê.
- `KICH-BAN-DEMO.md` (M9) cần cập nhật: giao 2 phiếu (72 + 28) thay một phiếu 100, thêm chuyến xe.
- Thiết kế K1 mục 6 / `K1/trien-khai.md`: thủ kho đã chạy "Ghi xuất kho"; kinh doanh bỏ `Stock User`.
- **Phiếu giao từ đơn có dòng phụ phí (10/12, luồng trọn):** để nguyên dòng `PHU-PHI-DON-GAP` ở phiếu đợt 1 (số lượng 1, dịch vụ không ra kho); xóa dòng này thì đơn bán kẹt "To Deliver" 99%. Phiếu đợt 2 máy tự bỏ dòng đã giao đủ. Thủ kho dặn: chỉ sửa số lượng dòng tủ. Xem `K7/trien-khai.md` mục 6 và `docs/4-trien-khai/LUONG-TRON.md`.
- **Phép thử mã MISA trùng (10/12):** `k3_nghiem_thu.py` từng ghi `""` vào `ckklt_ma_misa` của `NVL-KHOA` khi dọn, làm Excel xuất vật tư (K9) có dòng thiếu mã. Đã sửa: trả lại mã cũ (`MS-NVL-KHOA`); 50/50.
