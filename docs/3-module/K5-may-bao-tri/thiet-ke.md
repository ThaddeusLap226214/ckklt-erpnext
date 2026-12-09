# K5 — Máy & bảo trì

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Bản nháp 22/11 (4 việc con) → Claude làm lại 09/12 theo khung chung — **chờ Lập duyệt** |
| Fit-gap thô (`../../2-kien-truc-tong-the/FIT-GAP.md`) · tiêu chí chấp nhận · ② · ③ · ④ | Claude làm 09/12 — **chờ Lập duyệt**; còn chờ rà ở mục 6 |
| Triển khai · nghiệm thu | Đã dựng và nghiệm thu 09/12 (56/56 khớp) — `trien-khai.md`; chỗ dựng chứng minh thiết kế sai đã sửa và ghi "(sửa 09/12 khi dựng)" |

Nguồn: `../../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 3.3 (máy hỏng, bảo trì), mục 4 (dòng K5) · `../../1-ho-so-doanh-nghiep/BoChungTu/BoChungTu.md` ND5, SX7, SX8 · `NhuCau.md` (1.2, 3.4).

## 0. Vai trò trong hệ thống

Năng lực máy và trạm — nền của kế hoạch tuần. Chủ quản danh mục **máy / trạm** (năng lực, chi phí giờ), kế hoạch **lịch bảo trì**; số tự tính **giờ dừng theo máy**.

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | K9 MISA | Khấu hao, điện, thuê (chi phí giờ trạm) |
| Nhận | K4 Mua | Phụ tùng mua khi sửa |
| Giao | K2 Sản xuất | Trạm, năng lực; giờ dừng → năng lực thực |
| Giao | K7 Giá thành | Chi phí giờ trạm (giá thành chuẩn — K7 H1 phương án C, Lập 23/11) |
| Giao | K8 Báo cáo | Sự cố, giờ dừng, chi phí bảo trì (báo cáo quý) |
| Giao | K10 Tài liệu | Danh sách máy (để gắn tài liệu, quy trình vận hành theo máy) |

## 1. ① Phân rã

| Mã | Việc con | Ai làm | Giấy tờ | Yêu cầu con | Kết quả rõ |
|---|---|---|---|---|---|
| C1 | Giữ danh sách máy, trạm và năng lực | Kỹ thuật | ND5 | 1.2 | Mỗi máy thuộc trạm nào, làm được bao nhiêu (cái hoặc mẻ) |
| C2 | Giữ chi phí giờ trạm theo từng khoản (đầu quý) | Kế toán | ND5 | 2.1, 2.3 | Chi phí giờ từng trạm: lương, khấu hao, điện, thuê |
| C3 | Bảo trì định kỳ | Bảo trì | SX8 | 3.4 | Máy đã bảo trì theo lịch thứ Bảy, có nhật ký |
| C4 | Báo máy hỏng | Thợ | SX7 | 1.2, 3.4 | Yêu cầu sửa: máy, lúc hỏng, hiện tượng |
| C5 | Sửa máy, ghi giờ dừng | Bảo trì | SX8 | 1.2, 3.4 | Máy chạy lại; giờ dừng, phụ tùng, chi phí |

Luồng: C1 → C2 · C1 → C3 theo lịch · C4 → C5 → giờ dừng → K2 (năng lực giảm), K8.

## 2. ② Quy trình nghiệp vụ từng việc con (làm cái gì — không phụ thuộc máy tính)

Số liệu lấy từ `KichBan_Thang11.md`; ngày giờ, số giấy là ví dụ (Giả định G30; chu kỳ bảo trì, tần suất hỏng: K11). Giá máy, số máy: `NguonLuc_ChiTiet.md` mục 2.1 (Giả định G10–G12; số máy, kW, kiểu máy theo Nguồn [29]–[32]).
Hai chuỗi xuyên suốt: **bảo trì thứ Bảy 07/11** (C3) và **máy chấn 30 t số 2 hỏng 12/11** (C4 → C5). Khi bảo vệ, **Demo** chạy chuỗi C4 → C5 rồi mở báo cáo năng lực của K2; **Trình bày** chỉ nói.
Máy có 19 chiếc ở 9 trạm (cắt 1, đột 2, chấn 3 = 1 máy 110 t + 2 máy 30 t, hàn điểm 2, hàn MIG 3, phosphat 1, sơn 2, lò 1, bàn lắp 4) cộng trạm mài thủ công không có máy; mã máy theo mẫu `MC-CH30-02` (chấn 30 t số 2).

### C1 — Giữ danh sách máy, trạm và năng lực

**Neo:** dữ liệu nền ND5 ở mục 0 kịch bản; ngày ⑩ T5 12/11 mở máy `MC-CH30-02` thấy thuộc trạm Chấn · **Trình bày** (việc làm khi mua / thanh lý máy; Demo của C4–C5 đã mở lại hồ sơ máy)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Kỹ thuật | Máy mới mua (hoặc thanh lý): ghi mã máy, kiểu máy, thuộc trạm nào | ND5 | ND5 | Hiện nằm trong Excel kỹ thuật và MISA (tài sản cố định), hai chỗ không nối với nhau (ND5). Chỉ ghi máy sản xuất; trạm mài làm tay không có máy |
| 2 | Kỹ thuật | Ghi năng lực trạm: số máy chạy song song, giờ làm (ca 1; hoặc ca 1 + ca 2), ngày nghỉ | ND5 | ND5 | Ca 2 chạy đột, chấn, sơn, lò (cấu hình chốt); trạm Chấn có 3 máy, giờ làm 07:30–22:00 (Giả định G5, G6) |
| 3 | Kế toán | Đối chiếu danh sách máy với bảng khấu hao: thiếu máy, thừa máy, nguyên giá | ND5 | ND5 | Khấu hao chính thức và sổ tài sản chỉ ở MISA (K9); K5 giữ nguyên giá để đối chiếu, **không tính khấu hao** |
| 4 | Kỹ thuật | Cả trạm bỏ không dùng nữa: đánh dấu ngừng, giữ lịch sử | ND5 | ND5 | Việc hiếm (khi thanh lý); không xóa vì giờ dừng và chi phí cũ vẫn cần cho báo cáo |

### C2 — Giữ chi phí giờ trạm theo từng khoản (đầu quý)

**Neo:** đầu quý (cùng thao tác K9.C5 và K7.C2; kịch bản ⑨ cuối quý 28/12 là lúc kế toán tính lại) · **Trình bày**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Kế toán | Đầu quý, lấy chi phí tháng từ MISA: khấu hao, điện, gas, thuê, chi chung | ND5 | ND5 | MISA là nguồn; K5 chỉ nhận số (K9 Giao K5) |
| 2 | Kế toán | Chia cho từng trạm theo sáu khoản: khấu hao máy · điện · gas · bảo trì · lương thợ trực tiếp · chi phí chung xưởng | ND5 | ND5 | Cách chia là **Giả định D4** (khấu hao theo bảng máy; điện theo kW × giờ; gas dồn cho lò; bảo trì theo nguyên giá; lương theo phút/tủ; chung theo giờ-máy). Khoản "bảo trì" là dự phòng 3%/năm nguyên giá (Giả định G12), **không phải** tiền sửa thật |
| 3 | Kế toán | Chi phí giờ-máy của trạm = chi phí tháng của trạm ÷ (số máy × giờ chạy một máy một tháng); báo K7 giá giờ mới | ND5 | ND5 | Đổi số thì K7 tính lại giá thành chuẩn (K7.C2). Tiền sửa thật (C5) không cộng vào đây — xem Đ6 |

### C3 — Bảo trì định kỳ

**Neo:** T7 07/11/2026 08:00 (loại ③ cuối tuần: bảo trì 2 người kiểm dầu, bôi trơn, mài dao); tổng hợp T2 04/01 → T3 05/01 (13 thứ Bảy) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Bảo trì | Lập lịch mỗi thứ Bảy cho từng máy: việc kiểm (mức dầu, bôi trơn, dao, khuôn), người làm | — | SX8 (lịch) | Hiện lịch cố định nhưng chỉ nằm trong đầu và sổ tay (V9). Lịch có trong SX8 mẫu: chấn 110 t, chấn 30 t, đột CNC; máy khác chờ SX8 thật (Đ2) |
| 2 | Bảo trì | Thứ Bảy 08:00 làm từng máy, ghi vào nhật ký: máy, việc, người, nghe tiếng, bất thường | SX8 (lịch) | SX8 | Ví dụ 07/11: chấn 30 t số 2 "kêu nhẹ khi gập nếp dài", chưa thấy rò, hẹn kiểm kỹ lần sau (sổ giao ca ghi từ 03/11). Thợ tự xem dầu đầu ca, tự thay dây — không ghi nhật ký (NguonLuc) |
| 3 | Bảo trì | Bất thường chưa hỏng: ghi rõ trong nhật ký, hẹn kiểm lại; hỏng thật thì sang C4 | SX8 | SX8 → SX7 | Máy chưa hỏng nên chưa có giờ dừng, chưa có yêu cầu sửa |
| 4 | Bảo trì | Cuối quý tổng hợp: số thứ Bảy đã làm trên số thứ Bảy | SX8 | → QL3 | Quý IV có **13** thứ Bảy (03/10 → 26/12; phép tính: 5 + 4 + 4); kịch bản ghi "13/13" |

### C4 — Báo máy hỏng

**Neo:** T5 12/11/2026 14:10 (loại ⑩ khi phát sinh: chấn 30 t số 2 rò dầu) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Thợ đứng máy | Thấy máy hỏng: dừng máy, gọi bảo trì, nhắn nhóm Zalo xưởng | — | SX7 | 14:10 rò dầu thủy lực ở xi lanh, kêu khi gập nếp dài. Quản đốc cùng thấy trong nhóm (SX7 mục "Ai kiểm") |
| 2 | Quản đốc | Ghi yêu cầu sửa: máy, lúc hỏng, hiện tượng, mức ảnh hưởng | SX7 | SX7 | Hiện không ai tổng hợp (V9). Mẫu điền: máy `MC-CH30-02`, 12/11 14:10, "dừng máy, chấn dồn sang chấn 110 t và chấn 30 t số 1" |
| 3 | Quản đốc | Chuyển việc chấn còn lại sang máy khác, ghi bảng trắng 14:30 | SX10 | SX10 | Thuộc K2 (C3.3), không làm ở đây |
| 4 | Bảo trì | Nhận việc, đến xem máy | SX7 | SX7 | Ca 2 không có bảo trì cơ–điện: hỏng sau 16:30 thì chờ sáng hôm sau (NguonLuc mục 2.1) |

### C5 — Sửa máy, ghi giờ dừng

**Neo:** T5 12/11 14:40 → T6 13/11 11:00 (loại ⑩: tháo xi lanh, mua phớt, thay phớt, giao máy) · **Demo** (chuỗi C4 → C5, rồi mở báo cáo năng lực K2)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Bảo trì | Tháo xi lanh, xác định hỏng gì, cần phụ tùng gì | SX7 | SX8 | 14:40 hỏng phớt; cần bộ phớt + dầu. Đề nghị tạm ứng 3.500.000 (tiền mặt: kế toán lập phiếu KT2, giám đốc duyệt — ngoài K5) |
| 2 | Bảo trì | Mua bộ phớt + dầu, lấy hóa đơn điện tử | MUA4 | MUA4 | 17:00 cửa hàng thủy lực; hóa đơn 3.200.000. Hoàn ứng 13/11 08:00: 3.500.000 − 3.200.000 = 300.000 (KT1 — ngoài K5) |
| 3 | Bảo trì | Thay phớt, châm dầu, chạy thử, giao máy cho quản đốc | SX7 | SX8 | 13/11 11:00. Giờ dừng thực = từ lúc hỏng đến lúc giao máy |
| 4 | Bảo trì | Ghi nhật ký sửa: máy, việc, người, giờ hỏng, giờ giao, phụ tùng, tiền | SX8 | SX8 | Hiện nằm trong sổ tay, muốn cộng giờ dừng phải lật sổ (V9) |
| 5 | Quản đốc | Nhận máy; ghi giờ máy không chạy được trong giờ làm của trạm | SX8 | SX8 | Chỉ tính giờ trạm **làm việc**: 12/11 từ 14:10 đến 22:00, 13/11 từ 07:30 đến 11:00; đêm không tính (Đ4) |

## 3. ③ Tin học hóa + fit-gap tinh

Đi đúng luồng màn hình có sẵn của ERPNext, không thêm bước người thật không làm. `Mức` ghi mức cao nhất mà bước đó cần. Ghi `[đã dựng 04/12]` = MVP đã có (`../../4-trien-khai/03-anh-xa-doctype.md`, `BAO-CAO-MoiTruong-DuLieuNen-04-12.md`: 10 trạm có `Workstation Cost`); `[mới]` = chưa dựng. Bằng chứng: `E/` = `ma-nguon-doc/erpnext/erpnext/` (tag v16.35.0).
**Dùng `Asset` chỉ để bảo trì, không để khấu hao:** `calculate_depreciation` mặc định 0 (`E/assets/doctype/asset/asset.json:237`); Asset dựng tay không gắn hóa đơn mua thì không ghi bút toán (`E/assets/doctype/asset/asset.py:933`, kiểm lại khi dựng); `capitalize_repair_cost` giữ 0 (`asset_repair.py:206`). Khấu hao, sổ tài sản: MISA (K9).
`Workstation` không có trường nối máy (đã grep `workstation.json`, `asset.json`) → thêm `ckklt_tram` trên `Asset` (một trạm có nhiều máy nên trường nằm ở phía máy).

| Việc con | # | Bước trên hệ thống | DocType | Trường / kiểm tra | Trạng thái / duyệt | Vai trò | Mức |
|---|---|---|---|---|---|---|---|
| C1 | 1 | Kỹ thuật tạo / sửa trạm: tên, số máy, giờ làm, ngày nghỉ | `Workstation` | `workstation_name` (`E/manufacturing/doctype/workstation/workstation.json:44`), `production_capacity` = số máy (:97), `working_hours` (:83; ca 1: 07:30–16:30, ca 1 + 2: 07:30–22:00), `holiday_list` (:89), `total_working_hours` (tự tính, :172) [đã dựng 04/12: 10 trạm, `scripts/1_ERPNext/nap_du_lieu.py:83-88`] | Lưu thường | Manufacturing User | Có sẵn |
| C1 | 2 | Kế toán dựng hạng mục nền cho tài sản: nhóm "Máy sản xuất", vị trí "Xưởng", mặt hàng loại tài sản cho từng kiểu máy | `Asset Category`, `Location`, `Item` | `Item.is_fixed_asset` = 1 (`E/stock/doctype/item/item.json:23`); Asset bắt buộc `item_code` (`asset.json:107`), `location` (:180). Kiểm lúc dựng: nhóm tài sản có đòi tài khoản kế toán không [mới: dữ liệu] | — | Accounts Manager | Có sẵn |
| C1 | 3 | Kế toán tạo `Asset` cho mỗi máy M01–M15 (Đ1): mã máy, nguyên giá, ngày mua; **tắt khấu hao**; gắn trạm | `Asset`, `Custom Field` | `asset_name` (`asset.json:100`) = mã máy (`MC-CH30-02`), `company` (:170), `purchase_date` (:207), `available_for_use_date` (:230), `net_purchase_amount` (:533, nguyên giá — Giả định G10), `calculate_depreciation` = 0 (:237), `maintenance_required` = 1 (:334, máy có lịch C3), `status` (:340); Custom Field `ckklt_tram` (Link `Workstation`) [mới]. Phải **Submit** thì mới chọn được ở yêu cầu sửa (`asset_repair.json:133`: `link_filters` loại tài sản đang Work In Progress, Capitalized, Sold, Scrapped, Cancelled) | Nháp → Submit | Accounts User | Thêm trường |
| C1 | 4 | Kế toán đối chiếu danh sách máy với bảng khấu hao MISA | `Report` | Báo cáo "Fixed Asset Register" (`E/assets/report/fixed_asset_register`) so với bảng khấu hao MISA; lệch thì hỏi kỹ thuật | — | Accounts User | Có sẵn |
| C1 | 5 | Cả trạm bỏ dùng: đánh dấu ngừng | `Workstation` | `disabled` (`workstation.json:205`); giữ bản ghi để giờ dừng cũ còn xem được | — | Manufacturing User | Có sẵn |
| C2 | 1 | Kế toán nhập chi phí giờ theo khoản vào từng trạm | `Workstation`, `Workstation Cost` | Bảng `workstation_costs` (`workstation.json:215`) → `operating_component`, `operating_cost` (`E/manufacturing/doctype/workstation_cost/workstation_cost.json:21,14`); `hour_rate` (:70) tự = tổng. Sáu khoản: Khấu hao máy, Điện, Gas, Bảo trì, Lương thợ trực tiếp, Chi phí chung xưởng [đã dựng 04/12, `scripts/1_ERPNext/du_lieu_xuong.py:141-143`]. Cùng một thao tác với K9.C5.1 | Lưu thường | Accounts Manager | Có sẵn |
| C2 | 2 | Cho kế toán sửa trạm (mặc định chỉ kỹ thuật) | `Custom DocPerm` | `Workstation`: thêm quyền read, write cho Accounts Manager (mặc định chỉ Manufacturing User: `workstation.json:240`) [mới] | — | Accounts Manager | Cấu hình |
| C3 | 1 | Dựng đội bảo trì: người quản lý, hai người bảo trì cơ–điện | `Asset Maintenance Team`, `Maintenance Team Member` | `maintenance_team_name`, `maintenance_manager` (User, `E/assets/doctype/asset_maintenance_team/asset_maintenance_team.json:27`), bảng `maintenance_team_members` (:55) → `team_member`, `maintenance_role` [mới: dữ liệu; cần tài khoản người dùng cho 2 người bảo trì] | Lưu thường | Manufacturing User | Có sẵn |
| C3 | 2 | Lập lịch bảo trì tuần cho từng máy có lịch (Đ2) | `Asset Maintenance` | `asset_name` (`E/assets/doctype/asset_maintenance/asset_maintenance.json:25`, **mỗi máy một bản**), `maintenance_team` (:67), bảng `asset_maintenance_tasks` (:98): `maintenance_task` = "Kiểm dầu, bôi trơn, kiểm dao", `maintenance_type` = Preventive Maintenance, `periodicity` = Weekly, `start_date` = **T7 31/10/2026** (hạn đầu = `start_date` + 7 ngày = 07/11; **sửa 09/12 khi dựng**, trước ghi 03/10), `assign_to` (bắt buộc, `asset_maintenance.py:40`). Lưu thì máy tự giao việc (`assign_tasks`, :71) và tự sinh `Asset Maintenance Log` mỗi kỳ (`sync_maintenance_tasks`, :53) | Lưu thường | Manufacturing User | Có sẵn |
| C3 | 3 | Thứ Bảy làm xong từng máy: mở log tới hạn, ghi đã làm gì, bất thường gì | `Asset Maintenance Log` | `maintenance_status` Planned → Completed (`E/assets/doctype/asset_maintenance_log/asset_maintenance_log.json:119`), `completion_date` (:113; bắt buộc khi Completed, `asset_maintenance_log.py:50-51`), `actions_performed` (:152) ghi việc + nghe tiếng ("kêu nhẹ khi gập nếp dài"). Submit chỉ khi Completed hoặc Cancelled (`.py:57-60`); Submit xong máy tự đẩy kỳ sau = ngày hoàn thành + 7 ngày (`asset_maintenance.py:102-103`) — hoàn thành trễ thì lịch trôi theo | Planned → Completed (Submit) | Manufacturing User | Có sẵn |
| C3 | 4 | Quá hạn thì máy tự đánh dấu, quản đốc thấy | `Asset Maintenance Log` | `maintenance_status` → Overdue khi `due_date` (:106) đã qua và chưa hoàn thành (`asset_maintenance_log.py:44-49`; tác vụ hằng ngày `update_asset_maintenance_log_status`, `E/hooks.py:484`) | Overdue | máy | Có sẵn |
| C3 | 5 | Cuối quý xem số thứ Bảy đã làm trên số phải làm → gộp báo cáo quý (K8.C3.5) | `Report` | Báo cáo chuẩn "Asset Maintenance" (`E/assets/report/asset_maintenance`) **chỉ mở cho System Manager** (sửa 09/12 khi dựng) → dựng Query Report "CKKLT Bảo trì định kỳ theo máy" trên `Asset Maintenance Log` | — | Manufacturing User | Cấu hình |
| C4 | 1 | Quản đốc mở **Yêu cầu sửa mới**: máy, lúc hỏng, hiện tượng, mức ảnh hưởng. **Lưu nháp = tin báo máy hỏng SX7** | `Asset Repair` | `asset` (`E/assets/doctype/asset_repair/asset_repair.json:129`), `failure_date` (Datetime, :63) = 12/11 14:10, `description` (:91) = hiện tượng + mức ảnh hưởng; `repair_status` mặc định Pending (:78) | Nháp (Pending) | Manufacturing Manager | Có sẵn |
| C4 | 2 | Giao việc cho bảo trì (thay tin Zalo gọi bảo trì; vẫn gọi điện khi gấp) | `ToDo` | Nút "Assign to" trên yêu cầu sửa → `allocated_to` = người bảo trì; người đó thấy việc ở trang của mình | — | Manufacturing Manager | Có sẵn |
| C4 | 3 | Cho bảo trì tạo / sửa yêu cầu sửa và xem tài sản | `Custom DocPerm` | `Asset Repair`: read, create, write, submit cho Manufacturing User **và read, write, submit cho Accounts User** (mặc định chỉ Manufacturing Manager, Quality Manager: `asset_repair.json:296,312`; Accounts User thêm 09/12 khi dựng, để chọn hóa đơn mua); `Asset`: read cho Manufacturing User (mặc định chỉ Accounts User, Quality Manager: `asset.json:648,662`) [mới] | — | Manufacturing User | Cấu hình |
| C5 | 1 | Bảo trì ghi việc đã làm và **giờ giao máy** | `Asset Repair` | `actions_performed` (`asset_repair.json:100`) = "tháo xi lanh, hỏng phớt; thay phớt, châm dầu, chạy thử"; `completion_date` (:70) = 13/11 11:00 (không được trước `failure_date`, `asset_repair.py:84-88`) → máy tự tính `downtime` (chỉ đọc, :105; `asset_repair.py:243-248` ra dạng "20.83 Hrs") | Pending | Manufacturing User | Có sẵn |
| C5 | 2 | Phụ tùng mua ngoài: kế toán nhập hóa đơn mua (K4.C5); **kế toán** chọn hóa đơn đó vào yêu cầu sửa (không phải bảo trì, xem cột Vai trò) | `Purchase Invoice`, `Asset Repair`, `Asset Repair Purchase Invoice` | Hóa đơn phải **đã Submit** (`asset_repair.py:119`) và dòng hàng là hàng **không nhập kho**, tài khoản chi phí hợp lệ (:145). Bảng `invoices` (`asset_repair.json:207`): `purchase_invoice`, `expense_account`, `repair_cost`; ô `repair_cost` (:113, chỉ đọc) = tổng các dòng (`asset_repair.py:197-198`). Mặt hàng dịch vụ "Phụ tùng sửa máy" không kho [mới: dữ liệu] | Nháp → Submit (hóa đơn) | Accounts User (lập hóa đơn **và chọn vào yêu cầu sửa** — **sửa 09/12 khi dựng**: `asset_repair.py:569` đòi quyền đọc `Purchase Invoice` mỗi lần lưu, bảo trì không có) | Có sẵn |
| C5 | 3 | Phụ tùng lấy từ kho (nếu có; kịch bản 12/11 không dùng): chọn mã, số lượng | `Asset Repair Consumed Item` | Bảng `stock_items` (`asset_repair.json:156`) → `item_code`, `consumed_quantity`, `total_value` (`E/assets/doctype/asset_repair_consumed_item/asset_repair_consumed_item.json:46,26,32`); Submit tự lập phiếu xuất kho (`asset_repair.py:270-301`) → kho thuộc K3 (Đ9) | — | Manufacturing User | Có sẵn |
| C5 | 4 | Ghi giờ dừng theo giờ làm của trạm: **một dòng mỗi ngày làm việc bị dừng** | `Downtime Entry` | `workstation` (`E/manufacturing/doctype/downtime_entry/downtime_entry.json:24`) = trạm Chấn, `from_time` (:31), `to_time` (:38), `downtime` (phút, chỉ đọc, :63; `downtime_entry.py:37-39`), `stop_reason` (:69, bắt buộc) = Machine malfunction, `remarks` (:80) = mã máy + số yêu cầu sửa. 12/11: 14:10 → 22:00; 13/11: 07:30 → 11:00. Không có trường nối máy: mã máy ghi ở `remarks` | Lưu thường | Manufacturing Manager | Có sẵn |
| C5 | 5 | Hoàn tất: đổi **Completed**, Submit; **không** vốn hóa chi phí | `Asset Repair` | `repair_status` = Completed (:78); `capitalize_repair_cost` giữ 0 (:146 — vốn hóa sẽ ghi bút toán và dời khấu hao, việc của MISA); `total_repair_cost` (:187) = `repair_cost` + giá trị phụ tùng kho | Pending → Completed (Submit) | Manufacturing User | Có sẵn |
| C5 | 6 | Danh sách sửa chữa theo máy / tháng / quý: giờ dừng, chi phí | `Report` | Query Report "CKKLT Sửa chữa theo máy" (thay Report view vì cần nối `Asset.ckklt_tram`; sửa 09/12 khi dựng): `asset`, `failure_date`, `downtime`, `total_repair_cost`; K2 đọc giờ dừng ở `Downtime Entry` (báo cáo "Phần năng lực còn trống"), K8 gộp quý (K8.C3.5) | — | Manufacturing Manager | Cấu hình |

### Vai trò hệ thống rút ra từ K5 (cho bảng vai trò chung)

Không tạo vai trò mới; chỉ **bốn** thêm quyền (`Custom DocPerm`): Accounts Manager sửa `Workstation`; Manufacturing User tạo / nộp `Asset Repair` và đọc `Asset`; Accounts User sửa / nộp `Asset Repair` (sửa 09/12 khi dựng).

| Người thật | Vai trò hệ thống (có sẵn) | Làm gì trong K5 |
|---|---|---|
| Kỹ thuật | `Manufacturing User` | Trạm, số máy, giờ làm (C1) |
| Kế toán kiêm mua hàng | `Accounts User` (Asset, hóa đơn mua) · `Accounts Manager` (chi phí giờ trạm) | Tài sản, đối chiếu MISA, chi phí giờ trạm (C1, C2); hóa đơn phụ tùng (C5.2) |
| Bảo trì (2 người) | `Manufacturing User` (có tài khoản riêng, nằm trong đội bảo trì) | Lịch và nhật ký bảo trì, ghi việc đã sửa và giờ giao máy (C3, C5) |
| Quản đốc | `Manufacturing Manager` | Báo máy hỏng, ghi giờ dừng, nhận máy (C4, C5) |
| Thợ đứng máy | (chưa có tài khoản — Đ8) | Báo miệng / Zalo cho quản đốc, bảo trì |

---

## 4. ④ Luồng chứng từ của khối

```
[MISA: khấu hao, điện, thuê] ──đầu quý, nhập tay (K9.C5)──▶ [Workstation] bảng workstation_costs ──▶ hour_rate ──▶ K7 giá thành chuẩn
                                     (C2, kế toán)               ▲                  (giá giờ trạm)
[Item loại tài sản] ──▶ [Asset] M01–M15 ── ckklt_tram ───────────┘── production_capacity, total_working_hours ──▶ K2 (năng lực)
        (C1)             │  (khấu hao tắt)                  (C1, kỹ thuật)
                         ├──▶ K10 (danh sách máy: gắn tài liệu, quy trình theo máy)
                         ▼
   C3: [Asset Maintenance] mỗi máy 1 bản ── mỗi thứ Bảy ──▶ [Asset Maintenance Log] Planned → Completed ──▶ K8 (13/13 thứ Bảy)
                                                                        └─ Overdue: máy tự đánh dấu
   C4: thợ báo ──▶ quản đốc lập [Asset Repair nháp] (asset, failure_date, description) ──giao việc (ToDo)──▶ bảo trì
   C5: bảo trì sửa ──▶ completion_date ──▶ downtime liền (Asset Repair) ───────────────────────────────────▶ K8 (sự cố, giờ dừng liền)
         │  ◀── [Purchase Invoice] phụ tùng (K4.C5; tiền mặt tạm ứng: kế toán) ── invoices ──▶ repair_cost ──▶ K8 (chi phí sửa)
         └──▶ [Downtime Entry] mỗi ngày làm việc 1 dòng ──▶ K2: Dừng máy trừ khỏi "Trống" · K8: downtime_analysis
```

Chỗ nối (khớp mục 0):

| Khối | Chiều | Chứng từ / dữ liệu | Khớp hai đầu |
|---|---|---|---|
| K9 → K5 | Nhận | Chi phí chung (khấu hao, điện, thuê) vào `workstation_costs` (K9.C5.1) | Khớp. K5 **xác nhận** chọn `workstation_costs`, nhưng cần thêm quyền cho Accounts Manager (mục 6, M1) |
| K4 → K5 | Nhận | `Purchase Invoice` phụ tùng (K4.C5) → `invoices` của `Asset Repair` | K4 mục 0 ghi Giao K5 "Phụ tùng mua cho sửa máy"; K4.C5.6 lập hóa đơn mua dịch vụ nhưng cờ không qua đơn mua chỉ bật cho NCC xe thuê (M4) |
| K5 → K2 | Giao | `Workstation` (số máy, giờ làm), `Downtime Entry` → năng lực thực | Khớp K2 mục 0 và công thức "Dừng máy" (K2 ③ khung công thức). Thước giờ dừng: trong giờ làm của trạm (Đ4); K2.C5.2 ghi thợ ghi `Downtime Entry` — cần thống nhất người ghi (M3) |
| K5 → K7 | Giao | `Workstation.hour_rate` (giá giờ trạm; K7 H1 phương án C, Lập 23/11) | Khớp K7 mục 0 và K7.C2.2 |
| K5 → K8 | Giao | `Asset Maintenance Log` (lịch đã làm), `Downtime Entry`, `Asset Repair` (sự cố, chi phí sửa) | K8.C3.5 chưa có nguồn chi phí sửa (M2) |
| K5 → K10 | Giao | Danh sách `Asset` (tên máy) để gắn tài liệu | Khớp K10 mục 0 |

---

## 5. Tiêu chí chấp nhận

Hai kịch bản lấy từ `KichBan_Thang11.md`. Mọi số đầu vào là **Giả định** (ngày giờ G30; chu kỳ, tần suất K11; giá máy G10; cấu hình trạm G5, G6; mã G là mã trong `NguonThamKhao.md`); số kết quả là **phép tính tay** để so với số ERPNext hiện ra khi nghiệm thu. Số đo thật: `trien-khai.md` mục 3 (09/12, 56/56 khớp).
Tuần 45 bắt đầu T2 02/11 (kịch bản) → tuần 46 = T2 09/11 → T7 14/11; không có ngày lễ trong tuần.

### Kịch bản A — Bảo trì thứ Bảy 07/11 (ngày ③; C1, C3) · Demo

**Dữ liệu vào:** 5 máy có lịch: đột CNC số 1, 2 (M02–M03) và chấn 110 t, chấn 30 t số 1, số 2 (M04–M06; số 2 = `MC-CH30-02`); mỗi máy một công việc "Kiểm dầu, bôi trơn, kiểm dao" chu kỳ **Weekly**, `start_date` = T7 31/10/2026 (hạn đầu 07/11; sửa 09/12 khi dựng, trước ghi 03/10); bảo trì 1 làm xong các máy ngày 07/11, riêng chấn 30 t số 2 ghi "kêu nhẹ khi gập nếp dài".

**Các bước bấm:**
1. Kế toán: tạo `Asset` `MC-CH30-02` (nhóm Máy sản xuất, `ckklt_tram` = Chấn CNC, `calculate_depreciation` = 0) → Submit.
2. Bảo trì: **Asset Maintenance** mới → `asset_name` = `MC-CH30-02`, đội bảo trì, nhiệm vụ Weekly, `assign_to` = bảo trì 1 → Lưu (máy sinh các log).
3. Bảo trì 1: mở log hạn 07/11 của `MC-CH30-02` → `maintenance_status` Completed, `completion_date` 07/11, `actions_performed` = "Kiểm dầu, nghe tiếng; kêu nhẹ khi gập nếp dài; chưa thấy rò, hẹn kiểm kỹ" → Submit.
4. Mở lại bản Asset Maintenance của `MC-CH30-02`: xem ngày hạn kế tiếp.

**Kết quả mong đợi (tính tay):**

| Mục | Phép tính | Số |
|---|---|---|
| Hạn kế tiếp sau khi hoàn thành 07/11 | 07/11 + 7 ngày (`asset_maintenance.py:102-103`) | **14/11** (T7) |
| Số thứ Bảy trong quý IV (03/10 → 26/12) | 5 (tháng 10) + 4 (tháng 11) + 4 (tháng 12) | **13** (khớp "13/13 thứ Bảy" ở kịch bản quý) |
| Log đã hoàn thành của một máy cuối quý, nếu làm đủ | 13 × 1 | **13**; cả 5 máy: 13 × 5 = **65** |
| Log hạn 14/11 chưa làm, mở ngày 16/11 | `due_date` < ngày mở, chưa Completed | **Overdue** (`asset_maintenance_log.py:44-49`) |
| Asset: bút toán khi Submit | không gắn hóa đơn mua → không ghi | **0 dòng** (kiểm ở Sổ cái khi nghiệm thu) |

### Kịch bản B — Máy chấn 30 t số 2 hỏng 12/11 (ngày ⑩; C4, C5 → K2) · Demo

**Dữ liệu vào:** `MC-CH30-02` rò dầu **12/11 14:10**, giao máy **13/11 11:00**; hiện tượng "rò dầu thủy lực ở xi lanh; kêu khi gập nếp dài"; hỏng phớt; mua bộ phớt + dầu **3.200.000** (hóa đơn điện tử, NCC cửa hàng thủy lực); tạm ứng 3.500.000; trạm Chấn có **3 máy**, giờ làm **07:30–22:00** (14,5 giờ; cấu hình MVP `nap_du_lieu.py:83`); chấn 6N **24 phút/tủ** (Giả định G6, `du_lieu_xuong.py:106`).

**Các bước bấm:**
1. Quản đốc: **Asset Repair** mới → `asset` = `MC-CH30-02`, `failure_date` 12/11 14:10, `description` = hiện tượng + "chấn dồn sang chấn 110 t và chấn 30 t số 1" → Lưu nháp; **Assign to** bảo trì 1.
2. Kế toán (13/11): lập `Purchase Invoice` 3.200.000, mặt hàng dịch vụ "Phụ tùng sửa máy" → Submit (K4.C5.6).
3. Bảo trì 1: mở yêu cầu sửa → `actions_performed`, `completion_date` 13/11 11:00. **Kế toán** (sửa 09/12 khi dựng): bảng `invoices` chọn hóa đơn bước 2.
4. Quản đốc: **Downtime Entry** hai dòng, trạm Chấn CNC, `stop_reason` Machine malfunction, `remarks` = `MC-CH30-02` + số yêu cầu sửa: (12/11 14:10 → 22:00) và (13/11 07:30 → 11:00).
5. **Kế toán** (sửa 09/12 khi dựng; đã có hóa đơn thì chỉ ai đọc được hóa đơn mới lưu được): `repair_status` = Completed → Submit.
6. Quản đốc: mở báo cáo "Phần năng lực còn trống theo tuần" (K2.C1.5), trạm Chấn, tuần 46.

**Kết quả mong đợi (tính tay):**

| Mục | Phép tính | Số |
|---|---|---|
| Giờ dừng liền (ô `downtime` của yêu cầu sửa) | 12/11 14:10 → 13/11 11:00 = 9 giờ 50 + 11 giờ 00 | **20 giờ 50 phút = 20,83 giờ** (kịch bản ghi "≈ 21 giờ") |
| Phút mất trong giờ làm, 12/11 | 22:00 − 14:10 = 7 giờ 50 | **470 phút** (`downtime` dòng 1) |
| Phút mất trong giờ làm, 13/11 | 11:00 − 07:30 = 3 giờ 30 | **210 phút** (`downtime` dòng 2) |
| Σ `Downtime Entry` | 470 + 210 | **680 phút** (11 giờ 20) |
| Đối chiếu với thời gian liền | 1.250 phút − đêm 22:00 → 07:30 (570 phút) = 680 | Khớp (nếu ghi một dòng 1.250 phút thì K2 trừ dư 570 phút) |
| Khả dụng trạm Chấn tuần 46 (công thức K2, giờ hiệu dụng) | 6 ngày × 654 phút × 3 máy (sửa 09/12 khi dựng; trước ghi 15.660 theo giờ treo tường 14,5 giờ) | **11.772 phút-máy** |
| Sau khi trừ dừng máy | 11.772 − 680 | **11.092**; giảm 680 ÷ 11.772 = **5,78%** (trước ghi 14.980 và 4,34%) |
| Quy ra tủ 6N ở chấn | 680 ÷ 24 | **≈ 28,3 tủ** (năng lực mất, chưa phải sản lượng mất; kịch bản chấn bù 20 bộ ca 2) |
| Tiền sửa (`repair_cost`, `total_repair_cost`) | 1 hóa đơn 3.200.000; phụ tùng kho 0 | **3.200.000** |
| Đối chiếu tạm ứng | 3.500.000 − 3.200.000 | **300.000** (khớp phiếu thu hoàn ứng 13/11) |

Sau bước 5: yêu cầu sửa ở "Completed", `capitalize_repair_cost` = 0 (không bút toán tài sản).

## 6. Chỗ hở, Claude quyết

- Claude quyết (09/12) — trả lời câu chờ Lập ở bản 22/11 ("C1 có hai vai trò, có nên tách"): **tách** thành C1 (kỹ thuật) và C2 (kế toán) theo nguyên tắc một việc, một vai trò.
- "Tính năng lực thực" không là việc con riêng: số tự tính từ giờ dừng (C5). Dồn việc sang máy khác khi máy hỏng là việc quản đốc → K2.
- Mua phụ tùng khi sửa → K4; K5 chỉ ghi phụ tùng đã dùng, chi phí. Sổ tài sản, khấu hao chính thức ở MISA → K9.
- Lưu ý từ 06/10 (`KienTruc_TongThe.md` mục 5.1): bảo trì của ERPNext phần Hỗ trợ là bảo trì cho khách → dùng phân hệ Tài sản — kiểm lại ở bước fit-gap.
- Claude quyết (09/12) — đã kiểm lưu ý 06/10 ở trên: dùng phân hệ **Tài sản** (`Asset`, `Asset Maintenance`, `Asset Repair`), không dùng bảo trì cho khách (`Maintenance Visit`, `Maintenance Schedule`; chỉ `Warranty Claim` của K1.C11). Không dùng `Workstation Type` (không cần phân loại trạm).
- Claude quyết (09/12): thợ không có tài khoản; **quản đốc** lập yêu cầu sửa nháp thay tin nhóm Zalo (C4.1) — quản đốc vốn đã thấy tin trong nhóm.
- Claude quyết (09/12): bảo trì thứ Bảy **không ghi giờ dừng** (kịch bản không ghi giờ máy dừng khi bảo trì; Giả định G30) — xem Đ7.

**Agent đề xuất (09/12) — chờ Claude rà** (đánh mã Đ để nhắc lại):

- **Đ1.** `Asset` chỉ cho **15 máy M01–M15**; bàn lắp M16–M19 là công cụ dụng cụ khấu hao 3 năm, "thợ tự chăm, thay mới khi hỏng" (`NguonLuc_ChiTiet.md` mục 2.1) nên không có lịch bảo trì. Năng lực trạm Lắp (4 máy) vẫn nằm ở `production_capacity`. Lệch nhẹ với ND5 "19 máy" — nêu để Lập biết.
- **Đ2.** Lịch bảo trì tuần chỉ dựng cho **5 máy chấn và đột** (có trong SX8 mẫu 07/11 và dòng 08:00 của kịch bản); máy khác (cắt, hàn, phosphat, sơn, lò) **chờ SX8 thật** của bảo trì — không bịa lịch.
- **Đ3.** `Asset` là bản sao nhập tay để bảo trì; nguyên giá có thể lệch MISA. Chống lệch bằng C1.4 (kế toán đối chiếu "Fixed Asset Register" với bảng khấu hao). Khấu hao tắt, không vốn hóa tiền sửa.
- **Đ4.** **Hai thước giờ dừng, không thay thế nhau:** (a) ô `downtime` của yêu cầu sửa = thời gian liền, **20,83 giờ** (khớp "≈ 21 giờ" ở kịch bản quý và K8); (b) `Downtime Entry` = phút trong giờ làm của trạm, **680 phút**. K2 trừ năng lực bằng (b); ghi một dòng 1.250 phút thì K2 trừ dư 570 phút (đêm). Hệ quả K8: `downtime_analysis` đọc `Downtime Entry` sẽ ra 11,3 giờ, không phải 21 — K8 cần ghi rõ đang báo thước nào.
- **Đ5.** Giờ hỏng / giờ giao máy nhập **hai lần** (yêu cầu sửa, rồi `Downtime Entry`). Cách chống nhập đôi là hook `Asset Repair.on_submit` tự sinh `Downtime Entry` cắt theo giờ làm (mức Code). Đề xuất **hoãn**: demo ≤ 2 màn hình, hai dòng nhập tay đủ; làm hook nếu Lập thấy nhập đôi vướng.
- **Đ6.** Tiền sửa thật (3,2 triệu) **không** cộng vào khoản "bảo trì" của `workstation_costs` (khoản đó là dự phòng 3%/năm nguyên giá, G12) — tránh tính hai lần vào giá thành. Đầu quý kế toán so thực chi (`Asset Repair`) với dự phòng rồi mới chỉnh khoản nếu lệch.
- **Đ7.** Bảo trì T7 08:00 xưởng đang làm 6 ngày (K2 công thức: 6 − ngày nghỉ): nếu máy dừng thật lúc bảo trì thì năng lực T7 giảm mà K5 chưa ghi. `stop_reason` của `Downtime Entry` chỉ có "Unplanned machine maintenance", không có lựa chọn "bảo trì có kế hoạch". Cần số giờ dừng thật từ bảo trì.
- **Đ8.** Muốn thợ tự báo máy hỏng trên hệ thống thì phải có tài khoản thợ + quyền (K6); hiện làm qua quản đốc để không thêm bước người thật không làm.
- **Đ9.** `stock_items` (phụ tùng lấy từ kho) tạo phiếu xuất kho → nối K3; mục 0 của K5 chưa ghi K3. Kịch bản 12/11 không dùng; giữ dòng C5.3 và thêm K3 vào mục 0 nếu Lập đồng ý.

**Mâu thuẫn / chỗ nối cần khối khác trả lời:**

- **M1.** K9.C5.1 ghi Accounts Manager sửa `Workstation`, nhưng mặc định chỉ Manufacturing User có quyền (`workstation.json:240`). K5.C2.2 thêm `Custom DocPerm`. K9 mục 6 ("chờ K5 xác nhận" `workstation_costs`): **K5 xác nhận**, kèm quyền này.
- **M2.** K8.C3.5 lấy sự cố / giờ dừng / chi phí từ `Downtime Entry` và `Asset Maintenance Log`, **không có nguồn chi phí sửa** (nằm ở `Asset Repair.total_repair_cost`) và dùng vai trò đọc "Maintenance Manager" (K5 dùng Manufacturing User / Manager). K8 cần thêm báo cáo trên `Asset Repair` (C5.6) và thống nhất vai trò ở bước ④ chung.
- **M3.** K2.C5.2 ghi **thợ** phụ trách ca ghi `Downtime Entry` cuối ca; K5.C5.4 ghi **quản đốc** theo giờ làm sau khi có yêu cầu sửa. Cùng sự cố ghi hai lần thì K2 trừ năng lực hai lần. Đề xuất: sự cố máy hỏng ghi ở K5; K2.C5.2 chỉ giữ `Comment` cho nhận xét chưa thành sự cố (máy kêu).
- **M4.** K4: phụ tùng mua ở cửa hàng thủy lực là hóa đơn mua **không qua đơn mua**; K4 Đ6 chỉ bật cờ `allow_purchase_invoice_creation_without_purchase_order` cho NCC xe thuê. K4 cần thêm NCC phụ tùng vào cờ đó (và mặt hàng dịch vụ "Phụ tùng sửa máy").
- **M5.** K2 ③ nói "Máy hỏng: K5 ghi `Downtime Entry`" — khớp; riêng việc dồn việc sang máy khác nằm ở K2.C3.3 (không làm ở K5).
- **Claude rà 09/12:** Đ1–Đ9 **đồng ý** (`Asset` chỉ để bảo trì, `calculate_depreciation` = 0 — khấu hao chính thức ở MISA; `ckklt_tram` nối máy ↔ trạm; lịch bảo trì dựng cho 5 máy có SX8 mẫu).
  - Đ4 hai thước giờ dừng → **quyết:** năng lực K2 trừ theo **giờ dừng trong giờ làm** (`Downtime Entry`, 680 phút); thời gian dừng liền (≈ 21 giờ, `Asset Repair`) chỉ để thống kê sửa chữa. K8 `downtime_analysis` đọc `Downtime Entry` là đúng thước năng lực.
  - M1 → đồng ý thêm quyền sửa `Workstation` cho kế toán (Custom DocPerm) — K9.C5 cần.
  - M2 → K8.C3 bảo trì lấy chi phí sửa từ `Asset Repair` (ghi ở K8 mục 6).
  - M3 → **một người ghi**: chỉ quản đốc lập `Downtime Entry` (K5.C5); thợ / tổ trưởng chỉ báo hỏng (K5.C4) và ghi sổ giao ca (K2.C5) — không ghi giờ dừng (ghi ở K2 mục 6).
  - M4 → phụ tùng mua tiền tạm ứng: hóa đơn mua không qua đơn mua → bật cờ cho NCC phụ tùng như NCC xe thuê (ghi ở K4 mục 6).
- **Sửa sau phản biện 09/12:** kịch bản B dùng 14,5 giờ treo tường của cấu hình MVP; K2 A5 đổi sang giờ hiệu dụng (391 phút/ca) → **tính lại 15.660 và 4,34% khi dựng** theo giờ hiệu dụng đã nạp. Kết luận (năng lực trạm chấn giảm vài %) không đổi. `Asset` nhập tay cho máy đã có: đặt `asset_type` = "Existing Asset" (v16 không còn ô `is_existing_asset`; đã dựng đúng, kèm `Asset Category` `non_depreciable_category` = 1).
