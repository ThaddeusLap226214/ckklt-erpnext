# K2 — Triển khai và nghiệm thu (bước ⑦ Dựng, bước ⑧ Nghiệm thu)

Ngày làm: 09/12/2026 · nhánh `feat/trien-khai-k1-k2` · site `ckklt.localhost` (ERPNext/Frappe v16.35.0).
Thiết kế gốc: `thiet-ke.md` (mục 3 bảng ③, mục 5 kịch bản, mục 6 quyết định) và `../BAO-CAO-THIET-KE-09-12.md` (phần "Phải đổi so với MVP"). Nhật ký thao tác: `../../4-trien-khai/NhatKy_ThucHien.md` mục "09/12/2026 — Triển khai K2".
Mọi số đầu vào của kịch bản là **Giả định** của mô hình doanh nghiệp (nhãn G, K ở thiết kế). Số "máy ra" dưới đây là **đo thật** từ `scripts/1_ERPNext/trien_khai/k2_nghiem_thu.py` (kết quả thô: `k2_nghiem_thu_ket_qua.json`, 52 mục, 51 khớp, 1 lệch có chủ ý — xem mục 3.2).

## 1. Yêu cầu ← bằng chứng

| Yêu cầu | Bằng chứng (kiểm cái gì) | Trạng thái |
|---|---|---|
| KB-1: Đơn 3 (80 tủ 6N, giao 01/12): khả dụng 22, thiếu 58 | Báo cáo "CKKLT Tủ thiếu cho đơn" đọc `Bin` (tồn 21, khách chờ 11 qua `reserved_qty`), `Production Plan Item` làm sẵn 104, bán thường 92 → 22 và 58; `kinhdoanh@` (Sales User) cũng chạy ra 58 | Khớp |
| KB-1: dồn làm sẵn 40 tủ 6N, bớt 4 mẫu 40 tủ, còn thiếu 18; tải hàn MIG tăng 216,9 phút; giờ tăng ca 2,47 | Báo cáo "CKKLT Năng lực còn trống theo tuần" đo tải MIG hai tuần trước và sau (kế hoạch bổ sung + hủy / lập lại + sửa kế hoạch nháp): chênh đúng 216,9; "Tủ thiếu" sau dồn = 18; giờ tăng ca = 18 × 21 ÷ (3 × 60 × 0,85) = 2,47 | Khớp |
| KB-1: nhu cầu thép 58 tủ; Đơn 2 không vỡ | `get_items_for_material_requests` ra 1.309,2 kg (58 × 22,573); lệnh 2K tuần 47 (63 / 63 / 126) giữ nguyên số lượng và ngày sau khi dồn | Khớp |
| KB-2: lệnh tuần 45, việc ngày, tổ trưởng ghi sản lượng, nhập kho | Lệnh 6N 110 sinh Job Card theo lô 6 × 18 + 1 × 2 mỗi công đoạn; tổ trưởng ghi 8 rồi 18 cho thẻ đột, Submit; thủ kho nhập kho 18 (thử 19 bị chặn); giá nhập kho 1.487.545 = giá thành BOM | Khớp (chỉ mẫu 6N) |
| KB-3: làm lại 14 tủ rỗ sơn | Job Card sửa (corrective) 14 tủ nộp được, phiếu Material Issue 16,8 kg bột sơn = 1.176.000 đ, không gắn dự án, tồn 6N không đổi, giá tồn không cộng công làm lại | Khớp (dùng 6N đại diện, cùng 1,2 kg bột/tủ) |
| Phiếu công đoạn chỉ ghi số lượng (Lập 09/12) | Thẻ chỉ có `completed_qty`, không giờ; Submit và nhập kho chạy được; nhập kho vẫn cộng chi phí giờ trạm theo định mức | Khớp, cần 1 cấu hình thêm (mục 5, L7) |
| Phải đổi so với MVP: bỏ 2 hook gắn dự án, giờ trạm hiệu dụng, tách kế hoạch làm sẵn / theo đơn | Hai hook gỡ khỏi `hooks.py` (`kho.py` xóa; `san_xuat.py` nay chỉ chứa mixin chia lô); Workstation 391 phút/ca (Hàn MIG: 12 ngày × (3 × 391 − 30) = 13.716); kế hoạch gắn Đơn 2 không bị tính là làm sẵn; cờ `update_consumed_material_cost_in_project` mặc định 0 trên lệnh mới | Khớp |
| Quyền Tổ trưởng | `totruong@` ghi sản lượng, Submit thẻ được; không tạo được Production Plan, Work Order, Downtime Entry, phiếu kho (PermissionError) | Khớp, quyền Work Order rộng hơn thiết kế (mục 5, L5) |

**Chỗ còn nghi**
1. Chưa bấm trên giao diện (form), chỉ chạy REST bằng user mẫu (`quandoc@`, `kho@`, `kinhdoanh@`, `totruong@`). Quyền và logic phía máy chủ được kiểm thật; riêng giao diện (nút "Make Work Order", chọn ngày lọc báo cáo, màn hình Gantt của Job Card) cần Lập bấm lại (mục 4).
2. Báo cáo "Năng lực còn trống" tính thời gian theo phút BOM (phút định mức, Giả định G6 ngoại suy cho 4N, 3N, 6V, 1T, 2K — chưa bấm giờ thật). Số tuyệt đối "trống" phụ thuộc phút này; chênh lệch trước / sau thì chính xác theo định mức.
3. KB-2 chỉ chạy máy cho 6N. Tổng nhập 5 mẫu 18 + 10 + 7 + 4 + 3 = 42 chỉ là phép tính tay; 4N, 3N, 6V, 1T chưa chạy chuỗi lĩnh → ghi → nhập kho (cùng cơ chế, khác số).
4. Mọi chứng từ thử ghi tay ngày tháng 11/2026 (hậu kiểm); "Việc ngày hôm nay" dùng kế hoạch lập đúng ngày chạy (09/12/2026), chạy lại ngày khác thì bước đó tự bỏ qua.
5. Phút / tủ 4N, 3N, 6V, 1T, 2K lấy từ `DinhMuc_CongDoan_7Mau.md` (mục 3, hồi quy hai điểm), BOM ba cấp nạp tạm cho K2 (K7 sở hữu, cần xem lại).

## 2. Dòng thiết kế ③ → đã dựng gì → nằm ở đâu

Mức xây: Có sẵn · Cấu hình · Code (cột "Mức" của thiết kế). Nơi: **fixture** = đã tạo trên site, Claude chính xuất bằng `export-fixtures` · **script** = `scripts/1_ERPNext/trien_khai/k2_du_lieu.py` dựng lại từ site sạch · **app** = mã trong `apps/ckklt/`.

| Dòng ③ | Đã dựng gì | Nằm ở đâu | Mức |
|---|---|---|---|
| C1 #1 | Xem số bán tuần trước (`Sales Analytics`, có sẵn) và tồn khả dụng (`Bin`); kiểm `quandoc@` chạy được `Sales Analytics` (Sales Order, theo mẫu, theo tuần) | có sẵn | Có sẵn |
| C1 #2, #3, #6 | Hai loại `Production Plan`: "làm sẵn tuần n" (không đơn) và "theo đơn" (dòng mang `sales_order`); tuần chưa tới để Draft, tuần này Submitted; dồn cộng = kế hoạch bổ sung. Kiểm: kế hoạch gắn Đơn 2 không bị báo cáo tủ thiếu tính là làm sẵn | không cần dựng; kiểm trong `k2_nghiem_thu.py` | Có sẵn |
| C1 #4 | Báo cáo "CKKLT Tủ thiếu cho đơn" (Script Report): bộ lọc đơn bán, kho, tới ngày, bán thường; cột tồn, khách chờ (trừ chính đơn đang xét), làm sẵn còn phải làm, khả dụng, thiếu | app `apps/ckklt/ckklt/ckklt/report/ckklt_tủ_thiếu_cho_đơn/` (.json/.py/.js) | Code (thiết kế ghi Cấu hình, xem L1) |
| C1 #5 | Báo cáo "CKKLT Năng lực còn trống theo tuần": trạm × tuần: ngày làm (không thuộc Holiday List), khả dụng, đã xếp (Job Card còn phải làm), chưa có lệnh (dòng kế hoạch × phút / tủ qua 3 cấp BOM), dừng máy (`Downtime Entry`), trống, tải %, quy ra tủ mẫu M, giờ tăng ca cần (hệ số 0,85); bộ lọc "phút cố định mỗi ngày mỗi trạm" | app `.../report/ckklt_năng_lực_còn_trống_theo_tuần/` | Code (Script Report như rủi ro đã nêu) |
| C1 #7 | Nút "Get Raw Materials for Purchase": ra 1.309,2 kg thép cho 58 tủ | có sẵn (kiểm bằng hàm của nút) | Có sẵn |
| C1 #8 | `Notification` "CKKLT Kế hoạch sản xuất đã nộp": nộp Production Plan → thông báo hệ thống cho vai trò Sales User, Stock User, Accounts User | fixture (`Notification`) + script `k2_du_lieu.py` | Cấu hình |
| C2 #1 | "Make Work Order": mỗi dòng mẫu thành lệnh, cụm thân / cánh thành lệnh riêng; nộp lệnh tự sinh Job Card từng lô | có sẵn | Có sẵn |
| C2 #2 | Lệnh gắn `sales_order` (có sẵn). Hai hook gắn dự án **đã bỏ**; thêm Property Setter `Work Order.update_consumed_material_cost_in_project` mặc định 0 để vật tư không cộng vào `Project` | app `hooks.py` (gỡ), `kho.py` + `san_xuat.py` cũ (xóa); fixture (`Property Setter`) | Cấu hình |
| C2 #3 | Quản đốc dời `planned_start_date` lệnh tủ sau khi nộp: được | có sẵn | Có sẵn |
| C2 #4 | `Manufacturing Settings`: lập lịch theo công suất 30 ngày, không tăng ca tự xếp (`allow_overtime` = 0), không bắt giờ Job Card | script | Cấu hình |
| C2 #5 | Bớt = dừng lệnh (A6 đã kiểm, xem 3.4); cộng = kế hoạch bổ sung | có sẵn | Có sẵn |
| C3 #1 | Report view lưu "CKKLT Việc ngày theo trạm" trên Job Card: lọc `expected_start_date` = hôm nay (Timespan "today"), sắp theo trạm | fixture (`Report`) + script | Cấu hình |
| C3 #2 | `Operation.create_job_card_based_on_batch_size` = 1 (10 công đoạn); lô theo ngày đặt ở `BOM Operation.batch_size`: 6N 18, 4N 10, 3N 7, 6V 4, 1T 3, 2K 11 (cánh = lô × số cánh); **mixin `LenhSanXuatMixin`** để mỗi thẻ xếp lịch theo giờ của lô | script (Operation, BOM); app `san_xuat.py` + `hooks.py` (`extend_doctype_class`) | Cấu hình + Code (xem L2, L3) |
| C3 #3 | Đổi trạm của thẻ nháp: làm được ở thẻ đầu chuỗi; thẻ sau bị chặn khi công đoạn trước chưa xong (L4) | có sẵn | Có sẵn |
| C4 #1 | Vai trò `CKKLT Tổ trưởng` + user mẫu `totruong@ckklt.local`; Custom DocPerm Job Card (đọc, sửa, nộp, báo cáo, in), Work Order (đọc, sửa, nộp, báo cáo), Workstation và Downtime Entry (đọc). Thẻ ghi dòng `time_logs` chỉ có `completed_qty` | fixture (`Role`, `Custom DocPerm`) + script | Cấu hình |
| C4 #2 | Thủ kho nhập kho Manufacture ≤ số công đoạn cuối đã Submit (19 khi mới xong 18 bị chặn). Thiết lập `Company.default_operating_cost_account` để phiếu cộng chi phí giờ trạm theo định mức khi thẻ không ghi giờ | script | Có sẵn + Cấu hình (L7) |
| C4 #3, #4, #5 | `process_loss_qty` (có sẵn, thấy hiện tượng L6); tăng ca ghi vào cùng thẻ; báo cáo `Job Card Summary` / `Work Order Summary` có sẵn (chưa mở) | có sẵn | Có sẵn |
| C5 #1, #3 | Report view lưu "CKKLT Giao ca - việc dở": thẻ Open / Work In Progress / On Hold, nháp, có `remarks`; ghi chú do tổ trưởng nhập | fixture (`Report`) + script | Cấu hình |
| C5 #2 | `Downtime Entry` do quản đốc ghi (K5 M3); báo cáo năng lực trừ đúng 470 + 210 = 680 phút ở tuần 46 | có sẵn | Có sẵn |
| C6 #1, #2 | Phiếu lĩnh `Material Transfer for Manufacture` từ nút của Work Order (số tủ của lô); quản đốc tạo nháp, thủ kho nộp; phiếu mang `work_order`. Phiếu **không** gắn dự án (hook đã bỏ) | có sẵn | Có sẵn |
| C7 #1 | Công đoạn `Operation` "Mài và sơn lại" (`is_corrective_operation` = 1, trạm Buồng phun sơn); Job Card sửa tạo bằng `make_corrective_job_card` | script | Cấu hình |
| C7 #2 | `add_corrective_operation_cost_in_finished_good_valuation` giữ 0: kiểm `corrective_operation_cost` của lệnh = 0 | script | Cấu hình |
| C7 #3 | Phiếu `Material Issue` 16,8 kg bột sơn, remark ghi mã phiếu LL, không `project` (hàng làm sẵn) | có sẵn | Có sẵn |
| Phải đổi MVP: giờ trạm hiệu dụng (A5) | `Workstation.working_hours` một khung 07:30 → 14:01 (391 phút) cho trạm ca 1; trạm có ca 2 thêm 263,5 phút (đến 18:24:30) | script | Cấu hình |
| Dữ liệu K2 cần | `NVL-SUOTTREO`, 10 bán thành phẩm `THAN-02…06` / `CANH-02…06`; 5 BOM tủ (4N, 3N, 6V, 1T, 2K) và bản 002 của BOM 6N có lô | script | Dữ liệu |

**Cấu hình đã tạo trên site, chờ Claude chính xuất fixtures** (tên tìm trong `bench export-fixtures`):
`Role` "CKKLT Tổ trưởng" · `Custom DocPerm` của Job Card, Work Order, Workstation, Downtime Entry (hàm Permission Manager chép **cả quyền chuẩn** sang Custom DocPerm khi thêm vai trò mới, nên mỗi DocType này có 4–5 dòng) · `Property Setter` "Work Order-update_consumed_material_cost_in_project-default" (module CKKLT) · `Notification` "CKKLT Kế hoạch sản xuất đã nộp" · `Report` (Report Builder, module CKKLT, `is_standard` = No) "CKKLT Việc ngày theo trạm", "CKKLT Giao ca - việc dở". Hai báo cáo Script Report **không** vào fixtures: đã là chuẩn (`is_standard` = Yes) nằm trong app, `bench migrate` tự đồng bộ. Không có `Custom Field` mới.

## 3. Kết quả nghiệm thu

Chạy: `python -X utf8 scripts/1_ERPNext/trien_khai/k2_nghiem_thu.py` (sau `k2_du_lieu.py`). Chạy trong **kho thử** riêng ("Kho thử K2 lần 4" ở site này; site sạch dùng "Kho thử K2" mặc định) vì K1 nhập và giao 6N ở "Kho thành phẩm" cùng lúc, trộn thì tồn 21 và chờ 11 của kịch bản sai. Mỗi bước chạy bằng user đúng vai trò: quản đốc lập kế hoạch / lệnh / phiếu lĩnh nháp; thủ kho nộp phiếu; tổ trưởng ghi và nộp Job Card; kinh doanh xem báo cáo.

### 3.1 KB-1 — Đơn 3 gấp (loại ngày ⑦)

| Mục | Số mong đợi | Số máy ra | Chứng từ | Khớp? |
|---|---|---|---|---|
| Khả dụng tới 01/12 | 22 | 22 | `MFG-PP-2026-00036` (kế hoạch làm sẵn tuần 47), `SAL-ORD-2026-00019` (khách chờ 11) | Khớp |
| Tủ thiếu | 58 | 58 | `SAL-ORD-2026-00020` (Đơn 3) | Khớp |
| Kinh doanh xem được cùng số | 58 | 58 | user `kinhdoanh@` | Khớp |
| Thông báo khi nộp kế hoạch: KD, thủ kho, kế toán nhận | có | có | Notification Log của `MFG-PP-2026-00036` | Khớp |
| Khả dụng MIG 12 ngày (hai tuần) | 13.716 | 13.716 | Workstation Hàn MIG (391 × 3 − 30 phút cố định) | Khớp |
| Tải MIG do kịch bản, trước dồn (phút, tính tay từ phút từng mẫu) | 10.958 | 10.958 | Job Card Đơn 2 + dòng kế hoạch | Khớp |
| Tổng 5 mẫu hai tuần giữ nguyên khi +40 6N, −40 bốn mẫu | 498 | 498 | tính tay | Khớp |
| Tải MIG tăng do dồn (phút) | 216,9 | 216,9 | báo cáo trước / sau dồn | Khớp |
| Trống MIG hai tuần sau dồn còn dương | > 0 | 2.541 phút (18,5%) | báo cáo năng lực | Khớp |
| Dồn làm sẵn 6N (tuần 47 +20, tuần 48 +20) | 40 | 40 | `MFG-PP-2026-00041` (bổ sung), `MFG-PP-2026-00037` (tuần 48, sửa số khi nháp) | Khớp |
| Còn thiếu sau dồn | 18 | 18 | `SAL-ORD-2026-00020` | Khớp |
| Tồn bốn mẫu sau dồn ÷ bán ngày (ngày) | 3,3 | 3,3 | `Bin` Kho thử + tính tay | Khớp |
| Giờ tăng ca cần, hàn MIG, 18 tủ 6N | 2,47 | 2,47 | `MFG-PP-2026-00042` (theo đơn 18 tủ) | Khớp |
| Ca 4 giờ đủ (4 × 7,29 ≥ 18) | có | có | tính tay | Khớp |
| Nhu cầu thép 58 tủ (kg) | 1.309 (1.309,3) | 1.309,2 | `get_items_for_material_requests` | Khớp (lệch 0,1 kg do làm tròn) |
| Đơn 2 không vỡ: 3 lệnh 2K tuần 47 giữ số lượng, ngày | 63 / 63 / 126, 16/11 | 63 / 63 / 126, 16/11 | `MFG-WO-2026-00036…38` | Khớp |
| Kế hoạch gắn Đơn 2 không bị tính là làm sẵn | 0 | 0 | báo cáo tủ thiếu cho `SAL-ORD-2026-00021` | Khớp |

Ghi chú: số tay "trống MIG tuần 47–48 = 880 phút (6,4%)" **không** khớp số máy 2.541 phút (18,5%) — không phải lỗi dựng: số 880 dùng tải gộp 92% (bình quân ~20 phút/tủ, G6), còn máy cộng phút từng mẫu (10.958 + 216,9 = 11.174,9 phút = 81,5%). Phần **chênh** trước / sau dồn (216,9) khớp chính xác (xem L9).

### 3.2 KB-2 — Ngày thường 03/11 (mẫu 6N)

| Mục | Số mong đợi | Số máy ra | Chứng từ | Khớp? |
|---|---|---|---|---|
| Lô 6N của lệnh 110 (mỗi công đoạn) | 6 thẻ × 18 + 1 thẻ × 2 | 6 thẻ × 18 + 1 thẻ × 2 | `MFG-WO-2026-00039` | Khớp |
| Thép lĩnh cho lô 18 tủ (kg) | 406,3 (18 × 22,573) | 406,3 | phiếu lĩnh `MAT-STE-2026-00040/41/44` | Khớp |
| Cuối ca 1 nhập 8 vào thẻ đột | total_completed_qty 8 | 8 | `PO-JOB00752` | Khớp |
| Ca 2 nhập đủ → đột cả ngày 18, Submit được | 18 | 18 | `PO-JOB00752` | Khớp |
| Thử nhập kho 19 khi mới xong 18 | báo lỗi | `OperationsNotCompleteError` | `make_stock_entry` | Khớp |
| Nhập kho 6N theo lệnh | Bin tăng 18 | +18 | `MAT-STE-2026-00045` | Khớp |
| Giá nhập kho 6N = giá thành BOM | 1.487.544 | 1.487.545 | `MAT-STE-2026-00045` | Khớp |
| Phôi lĩnh cả ngày 52,5 tủ (kg) | 1.165,5 (52,5 × 22,2) | 1.185,1 (52,5 × 22,573) | tính từ BOM | **Lệch có chủ ý** (L8) |
| Tồn 6N cuối ngày 92 (KHO8); tổng nhập 5 mẫu 42 | 92; 42 | chưa chạy máy | — | Không đo (L10) |

### 3.3 KB-3 — Làm lại 25/11 (dùng 6N đại diện, cùng 1,2 kg bột/tủ)

| Mục | Số mong đợi | Số máy ra | Chứng từ | Khớp? |
|---|---|---|---|---|
| Job Card sửa nộp được, 14 tủ | corrective, 14, Submitted | 1, 14, 1 | `PO-JOB00808` | Khớp |
| Bột sơn bù (kg) | 16,8 | 16,8 | `MAT-STE-2026-00046` | Khớp |
| Vật tư làm lại (đ) | 1.176.000 | 1.176.000 | `MAT-STE-2026-00046` | Khớp |
| Phiếu xuất không gắn dự án | không | không | `MAT-STE-2026-00046` | Khớp |
| Tồn 6N không tăng thêm | 39 | 39 | `Bin` Kho thử | Khớp |
| Công làm lại không cộng vào giá tồn | 0 | 0 | `corrective_operation_cost` của `MFG-WO-2026-00039` | Khớp |
| Công làm lại 317.328 đ | không tính riêng (thiết kế sửa 09/12) | — | — | Theo thiết kế |

### 3.4 Điểm "chưa kiểm" trong thiết kế (A6, C3.3, C4) và các kiểm phụ

| Mục | Kết quả | Chứng từ | Khớp? |
|---|---|---|---|
| A6: dừng lệnh → status | `Stopped` | `MFG-WO-2026-00040` (thân 6N) | Khớp |
| A6: báo cáo năng lực bỏ phần còn lại của lệnh đã dừng (92 tủ × 21 phút) | giảm 1.932 phút | báo cáo năng lực | Khớp |
| A6: lệnh đã dừng thì tổ trưởng không nộp được thẻ lô sau | "You can't make any changes to Job Card since Work Order is closed" | thẻ lô 2 | Khớp |
| A6: lệnh đã dừng thì không nhập kho thêm | chặn ở bước nộp phiếu (`stock_entry.py:2515`) — **đọc mã, không chạy riêng** | — | Chưa chạy |
| A6: mở lại lệnh | `In Process` | `MFG-WO-2026-00040` | Khớp |
| C3.1 "Việc ngày hôm nay" hiện đúng các thẻ xếp lịch hôm nay (6 thẻ, 09/12) | khớp | `MFG-PP-2026-00044` | Khớp |
| C5.3 "Giao ca" hiện thẻ có ghi chú của tổ trưởng | hiện | `PO-JOB00813` | Khớp |
| C2.3 dời `planned_start_date` lệnh tủ sau khi nộp | được | `MFG-WO-2026-00042` | Khớp |
| C3.3 đổi trạm thẻ đầu chuỗi (nháp) được; thẻ Chấn (công đoạn trước chưa xong) bị chặn | đúng như vậy | `PO-JOB00813`, thẻ Chấn cùng lệnh | Khớp, lệch thiết kế (L4) |
| Hai `Downtime Entry` 12–13/11 (470 + 210) hiện 680 phút ở tuần 46 và trừ vào Trống | 680; trống = khả dụng − đã xếp − chưa lệnh − 680 | `DT-00001`, `DT-00002` | Khớp |
| Quyền Tổ trưởng: không tạo Production Plan, Work Order, Downtime Entry, phiếu kho | PermissionError cả bốn | user `totruong@` | Khớp |

## 4. Màn hình Lập cần tự bấm và chụp khi bảo vệ

Đăng nhập `quandoc@ckklt.local`, `kho@ckklt.local`, `totruong@ckklt.local`, `kinhdoanh@ckklt.local` (mật khẩu ở `dev/.env`, dòng `USER_MAU_PASSWORD`). Chứng từ KB-1/2/3 nằm ở "Kho thử K2 lần 4". **Thứ tự chụp:** màn #2 trước, rồi mới chạy lệnh dựng demo cho màn #1 (kế hoạch demo cũng tính vào năng lực tuần 47), chụp xong hủy kế hoạch demo `MFG-PP-…` mà lệnh in ra.

| # | Màn hình | Đường đi | Chụp gì |
|---|---|---|---|
| 1 | **Tủ thiếu cho đơn** | Chạy `python -X utf8 scripts_ERPNext	rien_khai\k2_nghiem_thu.py demo` (dựng kho riêng "Kho thử K2 demo": tồn 21, khách chờ 11, kế hoạch làm sẵn tuần 47 có 104 tủ 6N; in sẵn tên đơn). Tìm "CKKLT Tủ thiếu cho đơn" → Đơn bán `SAL-ORD-2026-00023`, Kho "Kho thử K2 demo - CKKLT", Bán thường 92 | Hàng LOCKER-6N: tồn 21, khách khác chờ 11, làm sẵn 104, bán thường 92, khả dụng **22**, thiếu **58** |
| 2 | **Năng lực còn trống theo tuần** | Tìm "CKKLT Năng lực còn trống theo tuần" → từ 16/11/2026 đến 29/11/2026, Trạm "Hàn MIG", Phút cố định 30, Mẫu LOCKER-6N, Số tủ thiếu 18 (trạng thái sau dồn) | Mỗi tuần khả dụng 6.858 phút; tuần 47 chưa có lệnh 4.892 (tải 71,3%), tuần 48 5.653 (tải 82,4%); giờ tăng ca cần 2,47 |
| 3 | **Production Plan làm sẵn tuần 47** | Production Plan → `MFG-PP-2026-00040` | Hai loại kế hoạch: làm sẵn (không đơn) và theo đơn (`MFG-PP-2026-00038`); nút "Make Work Order", "Get Raw Materials for Purchase" |
| 4 | **Thông báo nộp kế hoạch** | Đăng nhập `kinhdoanh@` → chuông thông báo | "Kế hoạch sản xuất MFG-PP-… đã nộp" |
| 5 | **Việc ngày theo trạm** | Job Card → Report view "CKKLT Việc ngày theo trạm" (hoặc dạng Lịch / Gantt) | Các thẻ xếp lịch hôm nay, nhóm theo trạm |
| 6 | **Job Card của tổ trưởng** | `totruong@` → mở `PO-JOB00752` (đột lô 1 của thân 6N): bảng Time Logs có hai dòng 8 và 10, không giờ | `total_completed_qty` 18, nút Submit; trước khi ca 2 nhập, ô "Process Loss Qty" hiện 10 |
| 7 | **Giao ca** | Job Card → Report view "CKKLT Giao ca - việc dở" | Thẻ dở kèm ghi chú "CNC-6N-r03" |
| 8 | **Nhập kho thành phẩm** | `kho@` → Stock Entry `MAT-STE-2026-00045`; thử nhập 19 | Lỗi "Operation … is not completed for 19" |
| 9 | **Job Card sửa** | `PO-JOB00808` → tab đầu, ô "Is Corrective Job Card" | 14 tủ, công đoạn "Mài và sơn lại" |
| 10 | **Dừng lệnh** | Work Order `MFG-WO-2026-00040` → nút Stop | Status Stopped, thẻ lô sau không sửa được |
| 11 | **Downtime Entry** | `DT-00001`, `DT-00002` | Hai dòng 470 và 210 phút; sau đó báo cáo #2 (Chấn CNC, tuần 46) cột "Dừng máy" 680 |

## 5. Lệch so với thiết kế và lý do

| # | Thiết kế | Thực tế dựng | Lý do |
|---|---|---|---|
| L1 | Báo cáo tủ thiếu: Query Report (Cấu hình) | Script Report trong app (Code) | Cần loại trừ chính đơn đang xét khỏi "khách chờ", cộng theo từng mẫu của đơn; Python dễ kiểm hơn SQL. Cả hai báo cáo cùng là Script Report |
| L2 | C3.2: bật `create_job_card_based_on_batch_size` là đủ (Cấu hình) | Phải thêm `LenhSanXuatMixin` (Code, ~12 dòng) | ERPNext xếp lịch **mỗi** Job Card theo `time_in_mins` của **cả lệnh** (`job_card.py` `schedule_time_logs`), dù thẻ chỉ làm một lô: lệnh 63 tủ 2K 6 lô → MIG của thân bị xếp lùi tới 04/12, `time_required` gấp 6. Mixin nhân giờ theo `job_card_qty ÷ qty` khi tạo thẻ rồi trả lại `time_in_mins` của lệnh. Sau sửa: tải MIG đo 10.958 = số tay |
| L3 | BOM giữ phút / tủ | BOM có lô: `time_in_mins` = phút / tủ × lô, `batch_size` = lô, `set_cost_based_on_bom_qty` = 1; BOM 6N đổi thành bản 002 | Khi bật chia lô ERPNext hiểu phút BOM là phút **một lô** (`work_order.py` dòng 1495–1497: chia cho `batch_size`). Cờ giá theo `quantity` giữ giá thành cũ: BOM 6N 1.487.544 trước và sau. **K7 lưu ý:** `BOM Operation.time_in_mins` không còn là phút / tủ; báo cáo năng lực đã chia lại cho `batch_size`; BOM 001 của 6N còn nhưng không mặc định |
| L4 | C3.3: đổi trạm hoặc người của Job Card nháp để thay họp lại | Chỉ làm được ở thẻ công đoạn đầu; thẻ sau bị `OperationSequenceError` khi công đoạn trước chưa Submit (mọi lần lưu, kể cả đổi trạm) | Ràng buộc thứ tự công đoạn của ERPNext. Máy hỏng giữa chuỗi: ghi `Downtime Entry` (trạm trống trừ) và đổi trạm khi thẻ tới lượt |
| L5 | A4: tổ trưởng chỉ đọc Work Order | Work Order: đọc, **sửa, nộp**, báo cáo (không tạo, không hủy) | Job Card Submit gọi `wo.save()` (`job_card.py:1094`); lưu lệnh đã nộp đòi cả quyền write và submit (`document.py` `check_docstatus_transition`). Hệ quả: tổ trưởng sửa được các trường cho phép sau khi nộp (vd `planned_start_date`); chưa thu hẹp |
| L6 | C4: xong khi total + loss + pending = for_quantity | Nháp cuối ca 1 (nhập 8 / 18) tự hiện "hao hụt 10" (`before_save` → `set_process_loss`); về 0 khi ca 2 nhập đủ | Hành vi có sẵn. Nếu quản đốc đọc `process_loss_qty` giữa ca sẽ thấy hao hụt giả; nên đọc sau khi thẻ Submit |
| L7 | Không nói | `Company.default_operating_cost_account` = "Expenses Included In Valuation" | Thẻ không ghi giờ (Lập 09/12) nên `actual_operation_time` = 0, ERPNext cộng một dòng "Operating Cost as per Work Order / BOM" (chi phí giờ trạm **định mức**) và dòng đó cần tài khoản; thiếu thì Submit phiếu nhập kho báo "Account is required". Kết quả: giá nhập kho 6N = giá thành BOM (đúng ý "giá thành dùng phút định mức") |
| L8 | KB-2: phôi lĩnh cả ngày 1.165,5 kg (22,2 kg / tủ) | 1.185,1 kg (22,573 kg / tủ) | Thiết kế dùng 22,2 kg; BOM nạp 22,573 kg (G7). Lệch 1,7%, không phải lỗi dựng; sửa số trong thiết kế hoặc BOM |
| L9 | KB-1: khả dụng MIG 1.143 / ngày, tải 92% → trống 880 phút | Khả dụng 1.143 / ngày (cùng); tải theo phút từng mẫu 81,5% → trống 2.541 phút | Số 880 dùng tải bình quân gộp; số chênh 216,9 khớp. Công thức "ngày làm" của thiết kế `(6 − số ngày nghỉ)` trừ cả Chủ nhật (nằm trong Holiday List) nên ra 5; báo cáo đếm ngày **không thuộc Holiday List** trong tuần (T2–T7 = 6) |
| L10 | KB-2: tồn 6N 92, tổng nhập 5 mẫu 42 | Chỉ nhập kho 6N; kho thử riêng nên tồn 6N 21 + 18 = 39 | Cần 4 chuỗi lĩnh / ghi / nhập kho nữa cho 4 mẫu còn lại (cùng cơ chế); chưa làm |
| L11 | C1.6, C2.5: "kế hoạch đã nộp không sửa dòng" | Sửa kế hoạch đã nộp chưa có lệnh = **hủy rồi lập lại** (`MFG-PP-2026-00036` → `…40`); sửa kế hoạch nháp = sửa thẳng | `po_items` không cho sửa sau nộp (đúng thiết kế); hủy kéo theo thông báo nộp lần nữa |
| L12 | K5 / K6 | `Downtime Entry.operator` bắt buộc là `Employee`; tạo 1 nhân viên thử "Thợ máy chấn (K2 thử)" | Frappe HR chưa cài, K5 / K6 sẽ có dữ liệu nhân viên thật; xóa nhân viên thử khi đó |
| L13 | Thông báo gửi cả email | Chỉ thông báo hệ thống (`System Notification`) | Site chưa cấu hình email gửi đi; người nhận theo vai trò Sales User, Stock User, Accounts User nên cả 5 user mẫu đều nhận (user mẫu nào cũng có Stock User) |

**Ảnh hưởng tới K7 (lãi thực) khi bỏ hook gắn dự án**
- Lệnh `THAN-*`, `CANH-*` không còn `project` (hook cũ bỏ). Lệnh **tủ** vẫn mang `project` vì ERPNext chép từ đơn bán của kế hoạch (vd `MFG-WO-2026-00036`, `PROJ-0013`); cờ `update_consumed_material_cost_in_project` mặc định 0 (Property Setter) nên phiếu của lệnh **không** cộng vật tư vào `Project.total_consumed_material_cost`.
- Báo cáo `Lãi đơn` (K7) hiện đọc `total_consumed_material_cost` lấy vật tư sản xuất (`cau_hinh_ckklt.py`, `SQL_LAI_DON`): với đơn mới cột này bằng 0 cho tới khi K7 đổi sang giá vốn xuất kho (`Gross Profit`) như đã quyết 09/12. Đơn cũ của MVP (cờ = 1 lúc đó) giữ nguyên số.
- Phiếu làm lại theo đơn / bảo hành: gắn `project` bằng tay ở phiếu `Material Issue` (K7); làm lại hàng làm sẵn (KB-3) là chi phí kỳ, không gắn.
- Giá thành chuẩn: BOM 6N bản 002 và BOM mới của 4N, 3N, 6V, 1T, 2K có `set_cost_based_on_bom_qty`; hook `gia_thanh.cap_nhat_tu_bom` đã chạy: `ckklt_gia_thanh_san_xuat` 6N = 1.487.544 (cũ), 4N 1.254.618, 2K 1.156.519, 1T 845.491. Hai phụ phí (ngoài sản xuất, công suất chưa dùng) của 4N, 3N, 6V, 1T, 2K chưa nạp (K7).

**Ghi thêm 10/12 (luồng trọn đơn gấp 100 tủ, `docs/4-trien-khai/LUONG-TRON.md`):** thiết kế K2 nói lệnh và phiếu lĩnh không mang `project` (tránh cộng vật tư hai lần vào lãi đơn, K7 mục 6). Thực tế ERPNext chép `project` từ đơn bán xuống **lệnh tủ** (và phiếu lĩnh, phiếu nhập kho của lệnh đó) khi đơn đã có Project (K1 tự mở); **lệnh thân, cánh do Production Plan sinh thì không có**. Không gây cộng hai lần vì báo cáo "Lãi đơn" chỉ cộng phiếu `Material Issue` có `project` (lãi thực khớp lãi dự kiến, chênh +53 đ); giữ nguyên, không thêm hook.

## 6. Chưa làm / việc còn lại

| Việc | Ai | Ghi chú |
|---|---|---|
| Xuất fixtures (danh sách ở cuối mục 2) | Claude chính | Cả K1 và K2 xong thì xuất một lần |
| Chuỗi lĩnh / ghi / nhập kho cho 4N, 3N, 6V, 1T (KB-2 tổng 42) | K2 sau | Cùng cơ chế đã kiểm với 6N |
| Quyết L5 (quyền Work Order của tổ trưởng) | Claude chính / Lập | Chấp nhận quyền rộng hơn, hoặc làm hook chặn sửa trường lệnh khi người nộp thẻ là tổ trưởng (Code) |
| Sửa thiết kế: L1, L2, L3, L8, L9 | Claude chính | `thiet-ke.md` mục 3 (Mức C1 #4, #5; C3 #2) và mục 5 (22,2 → 22,573; 880 → 2.541) |
| BOM 5 mẫu nạp tạm, phụ phí giá thành của chúng, Báo cáo `Lãi đơn` đổi cột | K7 | Mục 5, phần ảnh hưởng K7 |
| Nhân viên thử "Thợ máy chấn (K2 thử)", `Downtime Entry` `DT-00001/2` | K5 / K6 | Thay bằng dữ liệu thật khi cài Frappe HR |
| Chứng từ thử K2 trên site (nhiều đợt chạy thử) | Lập | Nằm ở kho "Kho thử K2", "… lần 2/3/4" và tên có remark "K2"; không ảnh hưởng "Kho thành phẩm" của K1 |
