# Luồng trọn: một đơn gấp 100 tủ `LOCKER-6N` qua K1 → K9 bằng chứng từ thật

Ngày làm: 10/12/2026 · nhánh `feat/trien-khai-k4-k3-k7` · site `ckklt.localhost` (ERPNext/Frappe v16.35.0, hrms v16.49.0).
Script: `scripts/1_ERPNext/trien_khai/luong_tron.py` (chạy lại không nhân đôi; trạng thái ở `luong_tron_trang_thai.json`, kết quả thô ở `luong_tron_ket_qua.json`).
Số "thực tế" dưới đây là **đo thật** từ script, mỗi bước đăng nhập đúng user vai trò (`kinhdoanh@`, `giamdoc@`, `ketoan@`, `quandoc@`, `totruong@`, `kho@`, `hanhchinh@`). Administrator chỉ đọc đối chiếu độc lập và dọn ô thử của K9.
Đây là đầu vào cho phiên viết kịch bản demo bấm giao diện: mọi mã chứng từ dưới đây mở được trên `http://localhost:8100`.

## 1. Yêu cầu ← bằng chứng

| Yêu cầu | Bằng chứng (kiểm cái gì) | Trạng thái |
|---|---|---|
| Một đơn MỚI đi đủ chuỗi K1 → K2 → K4 → K3 → K6 → K1 → K7 → K8 → K9 bằng chứng từ thật, không chứng từ thử | `luong_tron.py` tạo `SAL-QTN-2026-00011` … `ACC-SINV-2026-00008`; chạy lại lần 2 không tạo thêm chứng từ nào (không có dòng "Tạo" trong log); đơn cũ `PROJ-0002`, `PROJ-0015` không bị đụng | Khớp |
| Mỗi bước có kỳ vọng ghi nguồn và thực tế | Bảng mục 3: **96/96 bước khớp** | Khớp |
| Lãi thực dùng chứng từ thật của K6 (tăng ca), K4 (xe thuê), K3 (phiếu giao) thay chứng từ thử (K7 "Chỗ còn nghi" 4) | Mục 4: 10 `Timesheet` từ Attendance của máy chấm công; `ACC-PINV-2026-00012` gắn Project; 2 phiếu giao qua Workflow xuất hàng; "Lãi đơn" `PROJ-0016` ra 21.791.003,99 đ so lãi dự kiến 21.790.950,50 đ | Khớp, chênh +53,49 đ (làm tròn) |
| Sửa chỗ nối gãy không làm hỏng khối nào | Mục 7: chạy lại nghiệm thu K1–K9, 526/528 mục khớp; 2 mục lệch đều có từ trước và không do sửa này | Khớp |

**Chỗ còn nghi (chi tiết mục 6):** chưa bấm trên giao diện (chỉ REST) · ngày bị nén vào 07–10/12 · 100 tủ thay vì 80 tủ của kịch bản · bảng lương tháng 12 chưa chạy nên tăng ca của đơn chưa nằm trong Excel lương gửi MISA · cột "Mã đơn" của phiếu lĩnh thân, cánh trống.

## 2. Sơ đồ luồng (mã chứng từ thật)

```
K1  Báo giá SAL-QTN-2026-00011 (kinhdoanh@, nháp → gửi) → giám đốc duyệt, phụ phí 12% (giamdoc@)
      → Đơn bán SAL-ORD-2026-00027 (HĐ-26/140/BVD)  ──tự mở──▶  Project PROJ-0016
      → Phiếu thu cọc 30% ACC-PAY-2026-00007 (ketoan@)
K2  Production Plan MFG-PP-2026-00047 (quandoc@) → 3 Work Order:
      tủ MFG-WO-2026-00045 · thân MFG-WO-2026-00046 · cánh MFG-WO-2026-00047   (78 Job Card: 24 + 36 + 18, chia lô)
K4  Đề nghị mua MAT-MR-2026-00005 (kho@) → Đơn mua DH-26-1210-01 (ketoan@ gửi, giamdoc@ duyệt)
      → Phiếu nhập MAT-PRE-2026-00015 (kho@) → Hóa đơn mua ACC-PINV-2026-00011 (ketoan@)
K3  Lĩnh vật tư theo lệnh MAT-STE-2026-00056 (thân), MAT-STE-2026-00057 (cánh) (quandoc@ lập, kho@ nộp)
      → Job Card thân, cánh (totruong@; mọi thẻ có trạm K5) → nhập bán thành phẩm MAT-STE-2026-00058, MAT-STE-2026-00059
K6  10 phiếu tăng ca HR-SHA-26-12-00102…00111 (hanhchinh@ lập, giamdoc@ duyệt) → 20 lượt quét Employee Checkin
      → 10 Attendance HR-ATT-2026-00098…00107 (4 giờ tăng ca thực) → 10 Timesheet TS-2026-00023…00032 ──vào──▶ Project
K3  Lĩnh bán thành phẩm + phụ kiện MAT-STE-2026-00060 → Job Card tủ (totruong@) → nhập thành phẩm 100 tủ MAT-STE-2026-00061
      → Phiếu giao MAT-DN-2026-00014 (60 tủ) và MAT-DN-2026-00015 (40 tủ): kinhdoanh@ gửi → ketoan@ xác nhận → kho@ ghi xuất
K4  Hóa đơn xe thuê ACC-PINV-2026-00012 (ketoan@, 2 × 3.000.000, gắn Project)
K1  Hóa đơn bán ACC-SINV-2026-00008 (ketoan@, từ đơn bán) → thu 70% ACC-PAY-2026-00008 → hóa đơn Paid, đơn bán Completed
K7  Báo cáo "Lãi đơn" lọc PROJ-0016 (giamdoc@)
K8  Thẻ số quý/tháng, công nợ khách, Workspace "CKKLT Tổng kết quý"
K9  Excel cho MISA: hóa đơn bán, xuất vật tư, hóa đơn mua; điền ô "đã xuất" thì báo cáo hết dòng, rồi dọn ô
```

Ngày: kịch bản Đơn 3 trải 16 ngày (17/11 → 03/12). Sổ kho đã có chứng từ đến 05/12, hôm nay 10/12 và lượt quét chấm công tăng ca phải là lượt đã xảy ra, nên nén vào 07–10/12 giữ thứ tự bước (06/12 là Chủ nhật, xưởng nghỉ). Lùi ngày kho thì ERPNext tính lại giá tồn (K7 L13), nên mọi phiếu kho của đơn nằm sau phiếu cuối cùng cũ (05/12).

| Ngày | Việc (đối chiếu ngày kịch bản) |
|---|---|
| 07/12 (T2) | Báo giá, duyệt, đơn bán, cọc, kế hoạch, lệnh, đề nghị mua, đơn mua (kịch bản 17–18/11) |
| 08/12 (T3) | Nhận vật tư, hóa đơn mua, lĩnh vật tư thân/cánh, Job Card, tăng ca nhóm hàn–mài 6 người, nhập bán thành phẩm (kịch bản 19–21/11) |
| 09/12 (T4) | Lĩnh tủ, Job Card tủ, tăng ca nhóm lắp 4 người, nhập kho 100 tủ (kịch bản 20–21/11) |
| 10/12 (T5) | Giao 2 đợt, xe thuê, hóa đơn bán, thu 70%, "Lãi đơn", K8, K9 (kịch bản 01–03/12) |

## 3. Bảng từng bước (khối · user · chứng từ · kỳ vọng · thực tế · khớp)

Kỳ vọng lấy từ thiết kế / kịch bản (cột Nguồn). Chỗ "tính tay" là phép tính độc lập từ các chứng từ, không đọc qua báo cáo đang kiểm.

| # | Khối | User | Chứng từ | Bước | Kỳ vọng | Thực tế | Khớp | Nguồn kỳ vọng |
|---|---|---|---|---|---|---|---|---|
| 1 | K1 | kinhdoanh@ | SAL-QTN-2026-00011 | Đơn giá sau giảm kênh dự án (niêm yết 2.230.000 − 10%) | 2.007.000 | 2.007.000 | Khớp | KichBan_Thang11.md ⑦ + K7 thiết kế mục 2 C4 (công thức) + K1 nghiệm thu A, nhân từ 80 lên 100 tủ |
| 2 | K1 | kinhdoanh@ | SAL-QTN-2026-00011 | Tiền hàng trước phụ phí (100 × 2.007.000) | 200.700.000 | 200.700.000 | Khớp | KichBan_Thang11.md ⑦ + K7 thiết kế mục 2 C4 (công thức) + K1 nghiệm thu A, nhân từ 80 lên 100 tủ |
| 3 | K1 | kinhdoanh@ | SAL-QTN-2026-00011 | Giá thành đầy đủ × SL (100 × 1.939.530,495) | 193.953.049,50 | 193.953.049,50 | Khớp | K7 trien-khai A1 |
| 4 | K1 | kinhdoanh@ | SAL-QTN-2026-00011 | Lãi theo bảng = doanh thu − giá thành đầy đủ | 6.746.950,50 | 6.746.950,50 | Khớp | KichBan_Thang11.md ⑦ + K7 thiết kế mục 2 C4 (công thức) + K1 nghiệm thu A, nhân từ 80 lên 100 tủ |
| 5 | K1 | kinhdoanh@ | SAL-QTN-2026-00011 | Lãi không phụ phí = lãi bảng − tăng ca 3.040.000 − xe 6.000.000 | -2.293.049,50 | -2.293.049,50 | Khớp | KichBan_Thang11.md ⑦ + K7 thiết kế mục 2 C4 (công thức) + K1 nghiệm thu A, nhân từ 80 lên 100 tủ |
| 6 | K1 | kinhdoanh@ | SAL-QTN-2026-00011 | Phụ phí hòa vốn (%) = lỗ ÷ doanh thu | 1,14 | 1,14 | Khớp | KichBan_Thang11.md ⑦ + K7 thiết kế mục 2 C4 (công thức) + K1 nghiệm thu A, nhân từ 80 lên 100 tủ |
| 7 | K1 | giamdoc@ | SAL-QTN-2026-00011 | Trạng thái báo giá sau Workflow giám đốc duyệt | CKKLT Đã duyệt | CKKLT Đã duyệt | Khớp | K1 thiết kế (Workflow duyệt đơn gấp) |
| 8 | K1 | giamdoc@ | SAL-QTN-2026-00011 | Dòng phụ phí 12% = 12% × 200.700.000 | 24.084.000 | 24.084.000 | Khớp | KichBan_Thang11.md ⑦ + K7 thiết kế mục 2 C4 (công thức) + K1 nghiệm thu A, nhân từ 80 lên 100 tủ |
| 9 | K1 | giamdoc@ | SAL-QTN-2026-00011 | Lãi dự kiến cuối = lãi không phụ phí + phụ phí | 21.790.950,50 | 21.790.950,50 | Khớp | KichBan_Thang11.md ⑦ + K7 thiết kế mục 2 C4 (công thức) + K1 nghiệm thu A, nhân từ 80 lên 100 tủ |
| 10 | K1 | giamdoc@ | SAL-QTN-2026-00011 | Tổng cộng báo giá có VAT 10% (= đơn MVP 100 tủ cùng giá) | 247.262.400 | 247.262.400 | Khớp | BAO-CAO-LuongMVP.md (SAL-ORD-2026-00002) |
| 11 | K1 | kinhdoanh@ | SAL-ORD-2026-00027 | Tổng đơn bán | 247.262.400 | 247.262.400 | Khớp | K1 nghiệm thu A (mẫu thanh toán Cọc 30% – 70%) |
| 12 | K1 | kinhdoanh@ | SAL-ORD-2026-00027 | Cọc 30% (dòng 1 lịch thanh toán) | 74.178.720 | 74.178.720 | Khớp | K1 nghiệm thu A (mẫu thanh toán Cọc 30% – 70%) |
| 13 | K1 | kinhdoanh@ | SAL-ORD-2026-00027 | Hồ sơ lãi đơn (Project) tự mở khi Submit | có | có | Khớp | K1/K7 `du_an.tu_tao_project` |
| 14 | K1 | ketoan@ | ACC-PAY-2026-00007 | advance_paid của đơn sau thu cọc | 74.178.720 | 74.178.720 | Khớp | K1 nghiệm thu A (mẫu thanh toán Cọc 30% – 70%) |
| 15 | K2 | quandoc@ | MFG-PP-2026-00047 | Kế hoạch gắn đơn bán: số dòng sản phẩm · số dòng bán thành phẩm (thân, cánh) | 1; 2 | 1; 2 | Khớp | K2 thiết kế (kế hoạch theo đơn) |
| 16 | K2 | quandoc@ | MFG-WO-2026-00046 | Work Order THAN-01: số lượng | 100 | 100 | Khớp | BOM 3 cấp: 6N = THAN-01 × 1 + CANH-01 × 6 + phụ kiện (CLAUDE.md, K2 thiết kế) |
| 17 | K2 | quandoc@ | MFG-WO-2026-00047 | Work Order CANH-01: số lượng | 600 | 600 | Khớp | BOM 3 cấp: 6N = THAN-01 × 1 + CANH-01 × 6 + phụ kiện (CLAUDE.md, K2 thiết kế) |
| 18 | K2 | quandoc@ | MFG-WO-2026-00045 | Work Order LOCKER-6N: số lượng | 100 | 100 | Khớp | BOM 3 cấp: 6N = THAN-01 × 1 + CANH-01 × 6 + phụ kiện (CLAUDE.md, K2 thiết kế) |
| 19 | K2 | quandoc@ | MFG-PP-2026-00047 | Lệnh sản xuất gắn Project của đơn (để chi phí dồn về một hồ sơ) | PROJ-0016 | PROJ-0016 | Khớp | K7 thiết kế C5 (Project gắn đơn) |
| 20 | K4 | kho@ | MAT-MR-2026-00005 | Đề nghị mua: số mặt hàng thiếu (thép đủ tồn nên không mua) | 12 | 12 | Khớp | BOM 6N × 100 − tồn Kho nguyên vật liệu (nút Get Raw Materials for Purchase của Production Plan) |
| 21 | K4 | kho@ | MAT-MR-2026-00005 | Đề nghị mua không có dòng thép (tồn 13.027 kg ≥ nhu cầu 2.257 kg) | không | không | Khớp | BOM 6N × 100 − tồn Kho nguyên vật liệu (nút Get Raw Materials for Purchase của Production Plan) |
| 22 | K4 | ketoan@ | DH-26-1210-01 | Đơn mua: thành tiền = Σ SL × giá bảng 'Standard Buying' | 34.533.088 | 34.533.088 | Khớp | K4 thiết kế (giá mua) |
| 23 | K4 | giamdoc@ | DH-26-1210-01 | Đơn mua đã qua giám đốc duyệt (docstatus 1) | 1 | 1 | Khớp | K4 Workflow 'CKKLT Duyệt đơn mua' |
| 24 | K4 | kho@ | MAT-PRE-2026-00015 | Phiếu nhập vật tư: giá trị = đơn mua | 34.533.088 | 34.533.088 | Khớp | K4 (nhận đủ theo đơn) |
| 25 | K4 | ketoan@ | ACC-PINV-2026-00011 | Hóa đơn mua vật tư: thành tiền = phiếu nhập | 34.533.088 | 34.533.088 | Khớp | K4 |
| 26 | K4 | ketoan@ | ACC-PINV-2026-00011 | Hóa đơn vật tư không gắn Project (chi phí vật tư đi qua giá vốn xuất kho, không cộng hai lần) | (trống) | (trống) | Khớp | K7 thiết kế C5 (vật tư tính một lần, qua giá vốn) |
| 27 | K4 | ketoan@ | ACC-PINV-2026-00012 | Hóa đơn xe thuê (không qua đơn mua), gắn Project: thành tiền | 6.000.000 | 6.000.000 | Khớp | K6 kịch bản (2 × 3.000.000) |
| 28 | K4 | ketoan@ | ACC-PINV-2026-00012 | Project của đơn: total_purchase_cost = tiền xe | 6.000.000 | 6.000.000 | Khớp | K4 trien-khai (Project nhận hóa đơn mua có project) |
| 29 | K3 | kho@ | MAT-STE-2026-00056 | Lĩnh vật tư cho lệnh THAN-01: phiếu Material Transfer for Manufacture đã nộp (docstatus 1) | 1 | 1 | Khớp | K3 thiết kế (lĩnh theo lệnh) |
| 30 | K3 | kho@ | MAT-STE-2026-00057 | Lĩnh vật tư cho lệnh CANH-01: phiếu Material Transfer for Manufacture đã nộp (docstatus 1) | 1 | 1 | Khớp | K3 thiết kế (lĩnh theo lệnh) |
| 31 | K2 | totruong@ | MFG-WO-2026-00046 | Job Card THAN-01: tất cả đã nộp (36 thẻ, 6 công đoạn × SL lệnh) | có | có | Khớp | K2 thiết kế C3 (Job Card chia lô) |
| 32 | K5 | totruong@ | MFG-WO-2026-00046 | Job Card THAN-01: mọi thẻ có trạm (Workstation) từ K5 | có | có | Khớp | K5 trien-khai (Workstation) |
| 33 | K2 | totruong@ | MFG-WO-2026-00047 | Job Card CANH-01: tất cả đã nộp (18 thẻ, 3 công đoạn × SL lệnh) | có | có | Khớp | K2 thiết kế C3 (Job Card chia lô) |
| 34 | K5 | totruong@ | MFG-WO-2026-00047 | Job Card CANH-01: mọi thẻ có trạm (Workstation) từ K5 | có | có | Khớp | K5 trien-khai (Workstation) |
| 35 | K3 | kho@ | MAT-STE-2026-00058 | Nhập bán thành phẩm THAN-01: lệnh produced_qty | 100 | 100 | Khớp | K3 thiết kế (nhập BTP theo lệnh) |
| 36 | K3 | kho@ | MAT-STE-2026-00059 | Nhập bán thành phẩm CANH-01: lệnh produced_qty | 600 | 600 | Khớp | K3 thiết kế (nhập BTP theo lệnh) |
| 37 | K6 | hanhchinh@ + giamdoc@ | 10 Shift Assignment | 10 phiếu đã duyệt (docstatus 1), gắn Project của đơn | 10 | 10 | Khớp | KichBan_Thang11.md ⑦ Bước 2 (10 người × 4 giờ), K6 thiết kế C5 |
| 38 | K6 | quandoc@ | 10 Shift Assignment | K2: quản đốc lọc được phiếu đã duyệt của đơn = 40 giờ-người | 40 | 40 | Khớp | KichBan_Thang11.md ⑦ Bước 2 (10 người × 4 giờ), K6 thiết kế C5 |
| 39 | K6 | hệ thống (máy chấm công) | Attendance | 10 người có giờ tăng ca thực = 4 (13 giờ làm − 9 giờ chuẩn) | 10 giá trị, giống nhau: 4 | 10 giá trị, giống nhau: 4 | Khớp | K6 nghiệm thu A (H3) |
| 40 | K6 | hệ thống (server script K6) | TS-2026-00023 … TS-2026-00032 | Timesheet vào Project: 10 Timesheet (mỗi người một) | 10 | 10 | Khớp | K6 H3 |
| 41 | K6 | hệ thống | Timesheet | Chi phí tăng ca của Project = 40 giờ × 76.000 | 3.040.000 | 3.040.000 | Khớp | K8 (76.000 đ/giờ, Giả định) |
| 42 | K6 | hệ thống | PROJ-0016 | Project.total_costing_amount = tăng ca | 3.040.000 | 3.040.000 | Khớp | K6 H3 (kiểm Project) |
| 43 | K3 | kho@ | MAT-STE-2026-00060 | Lĩnh thân + cánh + phụ kiện cho lệnh tủ: phiếu đã nộp | 1 | 1 | Khớp | K3 thiết kế |
| 44 | K2 | totruong@ | MFG-WO-2026-00045 | Job Card tủ: tất cả đã nộp (24 thẻ) | có | có | Khớp | K2 thiết kế C3 |
| 45 | K5 | totruong@ | MFG-WO-2026-00045 | Job Card tủ: mọi thẻ có trạm | có | có | Khớp | K5 trien-khai |
| 46 | K3 | kho@ | MAT-STE-2026-00061 | Nhập kho thành phẩm 100 tủ 6N: produced_qty | 100 | 100 | Khớp | K3 thiết kế (nhập kho theo lệnh) |
| 47 | K3 | kho@ | MAT-STE-2026-00061 | Lệnh tủ ở trạng thái Completed | Completed | Completed | Khớp | ERPNext Work Order |
| 48 | K3 | kho@ | MAT-STE-2026-00061 | Giá nhập kho 1 tủ (FIFO + giờ trạm theo BOM) so giá thành BOM 1.487.544,5 | 1.487.544,50 | 1.487.544,50 | Khớp | K2 nghiệm thu KB-2 (giá nhập = giá thành BOM); lệch nếu lớp tồn thép/vật tư có giá khác bảng giá |
| 49 | K3 | kinhdoanh@ → ketoan@ → kho@ | MAT-DN-2026-00014 | Đợt 1 (60 tủ, xe công ty): trạng thái sau 'Ghi xuất kho' | CKKLT Đã ghi xuất | CKKLT Đã ghi xuất | Khớp | K3 thiết kế C9 (thủ kho ghi xuất); KichBan ⑦: 3 chuyến xe công ty + 2 chuyến xe thuê |
| 50 | K3 | kinhdoanh@ → ketoan@ → kho@ | MAT-DN-2026-00015 | Đợt 2 (40 tủ, xe thuê): trạng thái sau 'Ghi xuất kho' | CKKLT Đã ghi xuất | CKKLT Đã ghi xuất | Khớp | K3 thiết kế C9 (thủ kho ghi xuất); KichBan ⑦: 3 chuyến xe công ty + 2 chuyến xe thuê |
| 51 | K3 | kho@ | MAT-DN-2026-00014, MAT-DN-2026-00015 | Tổng tủ giao = 100 (dòng phụ phí là dịch vụ, không ra kho) | 100 | 100 | Khớp | K3 thiết kế C9 (thủ kho ghi xuất); KichBan ⑦: 3 chuyến xe công ty + 2 chuyến xe thuê |
| 52 | K3 | hệ thống | SAL-ORD-2026-00027 | Đơn bán sau giao đủ 2 đợt: trạng thái Completed (phụ phí nằm ở phiếu đợt 1) | Completed | Completed | Khớp | ERPNext Sales Order; sửa 10/12 (K7 L7) |
| 53 | K3 | hệ thống | MAT-DN-2026-00014, MAT-DN-2026-00015 | Giá vốn xuất kho 100 tủ (sổ kho) so BOM 100 × 1.487.544,5 | 148.754.449,50 | 148.754.393,77 | Khớp | K2 giá thành BOM; lệch = giá FIFO thực của lớp tồn 6N |
| 54 | K1 | ketoan@ | ACC-SINV-2026-00008 | Hóa đơn bán: tổng có VAT | 247.262.400 | 247.262.400 | Khớp | K1 nghiệm thu A/C |
| 55 | K1 | ketoan@ | ACC-SINV-2026-00008 | Cọc 30% tự trừ (total_advance) | 74.178.720 | 74.178.720 | Khớp | K1 nghiệm thu A/C |
| 56 | K1 | ketoan@ | ACC-PAY-2026-00008 | Thu 70% (sau nghiệm thu): còn nợ của hóa đơn | 0 | 0 | Khớp | K1 nghiệm thu A/C |
| 57 | K1 | ketoan@ | ACC-PAY-2026-00008 | Trạng thái hóa đơn bán | Paid | Paid | Khớp | K1 nghiệm thu A/C |
| 58 | K1 | ketoan@ | ACC-PAY-2026-00008 | Số 70% thu = tổng − cọc | 173.083.680 | 173.083.680 | Khớp | K1 nghiệm thu A/C |
| 59 | K7 | giamdoc@ | PROJ-0016 | Doanh thu = 200.700.000 + phụ phí 24.084.000 | 224.784.000 | 224.784.000 | Khớp | K7 thiết kế C5 #7 + trien-khai mục 3 B |
| 60 | K7 | giamdoc@ | PROJ-0016 | Giá vốn xuất kho = giá vốn trong sổ kho của 2 phiếu giao (đối chiếu độc lập; Gross Profit làm tròn từng dòng) | 148.754.393,77 | 148.754.396,01 | Khớp | K7 thiết kế C5 #7 + trien-khai mục 3 B |
| 61 | K7 | giamdoc@ | PROJ-0016 | Xe thuê = hóa đơn mua có project | 6.000.000 | 6.000.000 | Khớp | K7 thiết kế C5 #7 + trien-khai mục 3 B |
| 62 | K7 | giamdoc@ | PROJ-0016 | Tăng ca = 40 giờ × 76.000 (Timesheet từ K6) | 3.040.000 | 3.040.000 | Khớp | K7 thiết kế C5 #7 + trien-khai mục 3 B |
| 63 | K7 | giamdoc@ | PROJ-0016 | Làm lại, bảo hành = 0 | 0 | 0 | Khớp | K7 thiết kế C5 #7 + trien-khai mục 3 B |
| 64 | K7 | giamdoc@ | PROJ-0016 | Phụ phí ngoài SX = 100 × 248.357 | 24.835.700 | 24.835.700 | Khớp | K7 thiết kế C5 #7 + trien-khai mục 3 B |
| 65 | K7 | giamdoc@ | PROJ-0016 | Phụ phí công suất = 100 × 203.629 | 20.362.900 | 20.362.900 | Khớp | K7 thiết kế C5 #7 + trien-khai mục 3 B |
| 66 | K7 | giamdoc@ | PROJ-0016 | Lãi thực = doanh thu − giá vốn − xe − tăng ca − 2 phụ phí (tính tay từ các chứng từ) | 21.791.006,23 | 21.791.003,99 | Khớp | K7 thiết kế C5 #7 + trien-khai mục 3 B |
| 67 | K7 | giamdoc@ | PROJ-0016 | Lãi dự kiến của báo giá (K1) hiển thị trong báo cáo | 21.790.950,50 | 21.790.950,50 | Khớp | K7 thiết kế C5 #7 + trien-khai mục 3 B |
| 68 | K7 | giamdoc@ | PROJ-0016 | Chênh lãi thực − lãi dự kiến ≈ 0 khi giá vốn thực = giá thành BOM (lệch làm tròn) | 0 | 53,49 | Khớp | K7 trien-khai mục 3 B (+39,97 do làm tròn) |
| 69 | K7 | kinhdoanh@ | PROJ-0016 | kinhdoanh@ mở 'Lãi đơn' bị chặn (chỉ giám đốc, kế toán) | có | có | Khớp | K7 thiết kế (quyền) |
| 70 | K8 | giamdoc@ | CKKLT Số đơn bán trong quý | Thẻ 'Số đơn bán trong quý' = số đơn đã Submit từ 01/10 | 15 | 15 | Khớp | K8 trien-khai C2/C3 (thẻ số = tổng độc lập từ chứng từ) |
| 71 | K8 | giamdoc@ | CKKLT Doanh thu bán trong quý | Thẻ doanh thu quý = Σ base_net_total hóa đơn bán từ 01/10 (có hóa đơn 224.784.000 của đơn) | 913.880.160 | 913.880.160 | Khớp | K8 trien-khai C2/C3 (thẻ số = tổng độc lập từ chứng từ) |
| 72 | K8 | giamdoc@ | ACC-SINV-2026-00008 | Hóa đơn của đơn nằm trong tổng của thẻ doanh thu quý | có | có | Khớp | K8 trien-khai C2/C3 (thẻ số = tổng độc lập từ chứng từ) |
| 73 | K8 | giamdoc@ | CKKLT Tiền thu trong tháng | Thẻ tiền thu tháng 12 = Σ phiếu thu (gồm cọc và 70% của đơn) | 649.063.800 | 649.063.800 | Khớp | K8 trien-khai C2/C3 (thẻ số = tổng độc lập từ chứng từ) |
| 74 | K8 | giamdoc@ | ACC-PAY-2026-00007, ACC-PAY-2026-00008 | Hai phiếu thu của đơn đã nằm trong thẻ tiền thu tháng (cọc + 70%) | 247.262.400 | 247.262.400 | Khớp | K8 trien-khai C2/C3 (thẻ số = tổng độc lập từ chứng từ) |
| 75 | K8 | giamdoc@ | CKKLT Lệnh sản xuất đang chạy | Thẻ lệnh đang chạy = số lệnh chưa xong (3 lệnh của đơn đã Completed nên không tính) | 16 | 16 | Khớp | K8 trien-khai C2/C3 (thẻ số = tổng độc lập từ chứng từ) |
| 76 | K8 | giamdoc@ | MFG-WO-2026-00045, MFG-WO-2026-00046, MFG-WO-2026-00047 | 3 lệnh của đơn đều Completed (không còn trong thẻ 'đang chạy') | Completed; Completed; Completed | Completed; Completed; Completed | Khớp | K8 trien-khai C2/C3 (thẻ số = tổng độc lập từ chứng từ) |
| 77 | K8 | giamdoc@ | CKKLT Công nợ khách tóm tắt | Công nợ Bệnh viện D ngày 2026-12-10 = Σ còn nợ các hóa đơn của khách; hóa đơn của đơn mới đã thu đủ nên không góp nợ (nợ còn là 70% Đơn 3 cũ) | 138.466.944 | 138.466.944 | Khớp | K8 trien-khai C2/C3 (thẻ số = tổng độc lập từ chứng từ) |
| 78 | K8 | ketoan@ | ACC-SINV-2026-00008 | Hóa đơn bán của đơn: tuổi nợ — đã thanh toán đủ, không còn trong công nợ | 0 | 0 | Khớp | K8 trien-khai C2/C3 (thẻ số = tổng độc lập từ chứng từ) |
| 79 | K8 | giamdoc@ | Workspace 'CKKLT Tổng kết quý' → Lãi đơn | Báo cáo Lãi đơn (liên kết trong workspace quý) liệt kê Project của đơn | PROJ-0016 | PROJ-0016 | Khớp | K8 trien-khai C2/C3 (thẻ số = tổng độc lập từ chứng từ) |
| 80 | K8 | giamdoc@ | Workspace 'CKKLT Tổng kết quý' | Có liên kết 'Lãi đơn' (giám đốc mở thấy) | có | có | Khớp | K8 trien-khai C2/C3 (thẻ số = tổng độc lập từ chứng từ) |
| 81 | K9 | ketoan@ | ACC-SINV-2026-00008 | Hóa đơn bán: số dòng = số dòng hàng (tủ + phụ phí) | 2 | 2 | Khớp | K9 thiết kế (báo cáo xuất Excel, ô 'đã xuất') |
| 82 | K9 | ketoan@ | ACC-SINV-2026-00008 | Hóa đơn bán: Σ Thành tiền = net_total 224.784.000 | 224.784.000 | 224.784.000 | Khớp | K9 thiết kế (báo cáo xuất Excel, ô 'đã xuất') |
| 83 | K9 | ketoan@ | ACC-SINV-2026-00008 | Hóa đơn bán: Σ Thuế GTGT = 22.478.400 | 22.478.400 | 22.478.400 | Khớp | K9 thiết kế (báo cáo xuất Excel, ô 'đã xuất') |
| 84 | K9 | ketoan@ | ACC-SINV-2026-00008 | Excel hóa đơn bán tải về: số dòng khớp báo cáo | 2 | 2 | Khớp | K9 thiết kế (báo cáo xuất Excel, ô 'đã xuất') |
| 85 | K9 | ketoan@ | ACC-SINV-2026-00008 | Chống xuất trùng: sau khi chép số hóa đơn MISA, báo cáo không còn hóa đơn này | 0 | 0 | Khớp | K9 thiết kế (báo cáo xuất Excel, ô 'đã xuất') |
| 86 | K9 | ketoan@ | ACC-SINV-2026-00008 | Sau dọn số thử: hóa đơn trở lại báo cáo (để Lập tự bấm khi demo) | 2 | 2 | Khớp | K9 thiết kế (báo cáo xuất Excel, ô 'đã xuất') |
| 87 | K9 | ketoan@ | MAT-STE-2026-00056, MAT-STE-2026-00057, MAT-STE-2026-00060 | Xuất vật tư: số dòng = số dòng nguyên vật liệu của 3 phiếu lĩnh theo lệnh (bỏ thân, cánh) | 14 | 14 | Khớp | K9 thiết kế (báo cáo xuất Excel, ô 'đã xuất') |
| 88 | K9 | ketoan@ | MAT-STE-2026-00056, MAT-STE-2026-00057, MAT-STE-2026-00060 | Xuất vật tư: Σ Thành tiền = Σ amount các phiếu (đọc từ chứng từ) | 105.555.370 | 105.555.370 | Khớp | K9 thiết kế (báo cáo xuất Excel, ô 'đã xuất') |
| 89 | K9 | ketoan@ | MAT-STE-2026-00056, MAT-STE-2026-00057, MAT-STE-2026-00060 | Xuất vật tư: Σ nguyên vật liệu = 100 tủ × vật tư 1.055.554 (K7 A1, tài liệu DinhMuc_CongDoan_7Mau mục 5.1), không đếm thân, cánh hai lần | 105.555.400 | 105.555.370 | Khớp | K7 trien-khai A1 |
| 90 | K9 | ketoan@ | MAT-STE-2026-00056, MAT-STE-2026-00057, MAT-STE-2026-00060 | Xuất vật tư: không dòng nào thiếu mã vật tư MISA | 0 | 0 | Khớp | K9 thiết kế (báo cáo xuất Excel, ô 'đã xuất') |
| 91 | K9 | ketoan@ | Excel xuất vật tư | Excel xuất vật tư tải về: số dòng khớp báo cáo | 14 | 14 | Khớp | K9 thiết kế (báo cáo xuất Excel, ô 'đã xuất') |
| 92 | K9 | ketoan@ | MAT-STE-2026-00056, MAT-STE-2026-00057, MAT-STE-2026-00060 | Chống xuất trùng: sau điền ô 'đã xuất', báo cáo không còn 3 phiếu này | 0 | 0 | Khớp | K9 thiết kế (báo cáo xuất Excel, ô 'đã xuất') |
| 93 | K9 | ketoan@ | ACC-PINV-2026-00011, ACC-PINV-2026-00012 | Hóa đơn mua: số dòng = Σ dòng hàng của 2 hóa đơn (vật tư, xe thuê) | 13 | 13 | Khớp | K9 thiết kế (báo cáo xuất Excel, ô 'đã xuất') |
| 94 | K9 | ketoan@ | ACC-PINV-2026-00011, ACC-PINV-2026-00012 | Hóa đơn mua: Σ Thành tiền = Σ net_total | 40.533.088 | 40.533.088 | Khớp | K9 thiết kế (báo cáo xuất Excel, ô 'đã xuất') |
| 95 | K9 | ketoan@ | ACC-PINV-2026-00012 | Cước xe thuê xếp 'Không qua kho' (mẫu MISA mua hàng không qua kho) | có | có | Khớp | K9 thiết kế (báo cáo xuất Excel, ô 'đã xuất') |
| 96 | K9 | ketoan@ | ACC-PINV-2026-00011, ACC-PINV-2026-00012 | Chống xuất trùng: sau điền ô 'đã xuất', báo cáo không còn hóa đơn mua của đơn | 0 | 0 | Khớp | K9 thiết kế (báo cáo xuất Excel, ô 'đã xuất') |

## 4. Lãi thực so lãi dự kiến

| Khoản (đ) | Lãi dự kiến (báo giá `SAL-QTN-2026-00011`) | Lãi thực ("Lãi đơn" `PROJ-0016`) | Nguồn của số thực |
|---|---|---|---|
| Doanh thu chưa VAT (200.700.000 + phụ phí 12%) | 224.784.000 | 224.784.000 | `ACC-SINV-2026-00008` |
| Giá vốn xuất kho | 148.754.449 (100 × giá thành BOM 1.487.544,5) | 148.754.393,77 | Sổ kho 2 phiếu giao `MAT-DN-2026-00014`, `MAT-DN-2026-00015` |
| Xe thuê | 6.000.000 | 6.000.000 | `ACC-PINV-2026-00012` (K4) |
| Tăng ca | 3.040.000 (40 giờ × 76.000) | 3.040.000 | 10 Timesheet từ Attendance (K6) |
| Phụ phí ngoài sản xuất (chuẩn 100 × 248.357) | 24.835.700 | 24.835.700 | `Item.LOCKER-6N` |
| Phụ phí công suất (chuẩn 100 × 203.629) | 20.362.900 | 20.362.900 | `Item.LOCKER-6N` |
| **Lãi** | **21.790.950,50** | **21.791.003,99** (9,69% doanh thu) | |
| Chênh thực − dự kiến | | **+53,49** | |

Giải thích chênh +53,49 đ: (a) giá vốn sổ kho 148.754.393,77 thấp hơn 100 × 1.487.544,5 = 148.754.450 khoảng 56 đ do FIFO làm tròn từng lớp; (b) `Gross Profit` làm tròn từng dòng nên giá vốn trên báo cáo cao hơn sổ kho 2,24 đ. Chênh **không** chứa phát sinh thật nào.

**Đọc đúng ý nghĩa:** lãi thực = lãi dự kiến vì báo giá đã nhập đúng Giả định tăng ca 40 giờ × 76.000 và xe thuê 6.000.000 (kịch bản ⑦) và thực hiện đúng bấy nhiêu. Phần kiểm được là **chuỗi chứng từ không làm lệch số**: giá nhập tủ ra 1.487.544,5 đúng giá thành BOM vì mọi lớp tồn vật tư đều theo bảng giá mua `Standard Buying` (Giả định K4). Khi giá mua thật khác bảng giá hoặc tăng ca / xe khác kế hoạch, "Chênh" sẽ lớn lên đúng bằng phần đó (K7 B2 đã minh họa −3,6 triệu cho `PROJ-0002`).

So với đơn MVP cùng cỡ (`PROJ-0001`, lãi thực 20.231.000, lãi dự kiến 21.030.950, K7 mục 5 L11): hai đơn cùng giá 2.007.000 và cùng phụ phí 12%; khác ở chi phí phát sinh (xe, tăng ca) theo từng kịch bản.

## 5. Chỗ nối đã sửa và chỗ nối không cần sửa

| # | Chỗ nối | Triệu chứng lúc chạy | Cách sửa (thứ tự ưu tiên) | Ghi ở |
|---|---|---|---|---|
| 1 | K2/K3 → K9: báo cáo "Xuất vật tư tháng cho MISA" | Phiếu lĩnh của lệnh tủ chứa thân, cánh (bán thành phẩm) nên báo cáo xuất 216.907.598 đ thay vì 105.555.370 đ (đếm hai lần thép; lần đầu báo cáo khớp với chính nó nên chỉ lộ khi so với vật tư 100 tủ × 1.055.554 của K7 A1) | **Code (một điều kiện SQL):** bỏ dòng có nhóm hàng "Bán thành phẩm". Sửa `k9_cau_hinh.py`, `fixtures/report.json`, báo cáo trên site; sửa phép đối chiếu của `k9_nghiem_thu.py` theo cùng quy tắc (46/46) | K9 `trien-khai.md` L5, `thiet-ke.md` C1 #1 |
| 2 | K3 → K1 (đơn bán không về "Completed") | Làm theo K7 L7 (bỏ dòng phụ phí khỏi phiếu giao) thì đơn bán kẹt "To Deliver" 99%. Phát hiện khi đọc trạng thái đơn sau giao; đã hủy 2 phiếu giao (`MAT-DN-2026-00012`, `…00013`, của chính luồng này), lập lại `MAT-DN-2026-00014`, `MAT-DN-2026-00015` | **Quy trình (không đổi hệ thống):** giữ dòng phụ phí ở phiếu đợt 1; đơn về "Completed" | K7 `trien-khai.md` mục 6, K3 `trien-khai.md` mục 6 |
| 3 | `k6_nghiem_thu.py` (chỉ phép kiểm) | Phép "mỗi người một Timesheet 304.000" đếm mọi Timesheet của người đó nên hỏng khi luồng trọn chấm tăng ca tháng 12 cho cùng 10 người | Chỉ lấy Timesheet đến 30/11 (hành vi K6 không đổi, 76/76) | K6 `trien-khai.md` mục 6 |
| 4 | Hủy phiếu giao → `Repost Item Valuation` chờ | Hủy / lập lại phiếu tạo hàng đợi tính lại giá tồn, chạy mỗi giờ (K7 L13) | Chạy `repost_entries` ngay (đã làm, hàng đợi về 0) rồi mới lập lại phiếu | Nhật ký |
| 5 | `k3_nghiem_thu.py` → K9 (mã MISA) | Chạy nghiệm thu K3 xong thì `NVL-KHOA` bị để **trống** mã MISA (phép thử "mã trùng" ghi `""` thay vì trả mã cũ); Excel xuất vật tư lần sau có 1 dòng thiếu mã (lộ ở lần chạy lại `luong_tron.py`: 95/96) | Phép thử trả lại mã cũ; điền lại bằng `k9_du_lieu.py` (`MS-NVL-KHOA`) | K3 `trien-khai.md` mục 6 |

**Đã đi thông không cần sửa (kiểm bằng chứng từ thật):** K1 → Project tự mở khi Submit · Project nhận 6.000.000 từ hóa đơn xe (`total_purchase_cost`) và 3.040.000 từ Timesheet (`total_costing_amount`) · K6: phiếu duyệt → Attendance → Timesheet vào đúng Project (ba Server Script chạy, trần 4 giờ/ngày không chặn) · K2: 3 lệnh, 78 Job Card chia lô, mọi thẻ có trạm K5 · K4: đề nghị mua tự tính 12 mặt hàng thiếu từ BOM, thép đủ tồn nên không mua · K3 Workflow xuất hàng 3 user · K7 "Lãi đơn" đọc đủ mọi cột · K8 thẻ số khớp tổng độc lập (thẻ doanh thu quý đọc `Sales Invoice`, không phải `Sales Order`) · K9 chống xuất trùng cả 3 loại.

**Thiết kế đã sửa:** K9 `thiet-ke.md` C1 #1 (bỏ bán thành phẩm). K2 `trien-khai.md` ghi thêm: lệnh tủ mang `project` (ERPNext chép từ đơn) trái dòng "lệnh không mang `project`" của thiết kế K2, **không gây cộng hai lần** vì "Lãi đơn" chỉ cộng phiếu `Material Issue`.

**Fixtures / quyền mới cần xuất:** không thêm Custom Field, Workflow, Server Script, Custom DocPerm nào. Chỉ đổi nội dung Query Report "CKKLT Xuất vật tư tháng cho MISA" (đã nằm trong bộ lọc `Report`, module CKKLT, `is_standard` No); `fixtures/report.json` đã sửa tay đúng một dòng khớp site, phiên chính nên `export-fixtures` để đồng bộ lại.

## 6. Chỗ còn nghi

1. **Chưa bấm trên giao diện.** Mọi bước chạy bằng REST với user vai trò: quyền và logic server kiểm thật; bố cục màn hình, nút hiện / ẩn theo Workflow chưa chụp.
2. **Số lượng 100 tủ, khách Bệnh viện D** theo đề bài của phiên này; kịch bản Đơn 3 gốc là 80 tủ (xe 4 chuyến) và đơn MVP là 100 tủ. Số tăng ca (40 giờ-người) và xe thuê (6.000.000) giữ nguyên số kịch bản dù đơn lớn hơn 25%: hai số này là Giả định, kịch bản không nói cho 100 tủ.
3. **Thép không phải mua bổ sung.** Kịch bản có "mua thép bổ sung 1.318 kg"; trên site tồn thép 13.027 kg (từ dữ liệu thử các khối) nên đề nghị mua chỉ gồm 12 loại phụ kiện, bao bì, bột sơn (34.533.088 đ, NCC Phụ kiện B). Kịch bản B của K4 (thép bổ sung) vì vậy không lặp lại trong luồng này.
4. **Bảng lương tháng 12 chưa chạy.** Tăng ca của đơn vào `Attendance` và `Timesheet` ngay, nhưng tiền tăng ca đi vào phiếu lương khi chạy kỳ lương 12; vì vậy Excel "Bảng lương" cho MISA (K9.C3) không có dòng nào của đơn này lúc này. Chi phí tăng ca của **lãi đơn** lấy từ `Timesheet` (76.000 đ/giờ, Giả định K8), không từ phiếu lương.
5. **Cột "Mã đơn (dự án)" của Excel xuất vật tư** trống ở phiếu lĩnh thân và cánh (lệnh thân / cánh do Production Plan sinh không có `project`); không ảnh hưởng tiền. Nếu muốn thì thêm hook gắn `project` từ `sales_order` vào lệnh, nhưng phải kiểm lại "không cộng hai lần" (K2 thiết kế mục 6).
6. **Hóa đơn bán lập từ đơn bán, không từ phiếu giao**, nên cột "Phiếu giao" của Excel hóa đơn bán trống (K9 trien-khai chỗ còn nghi 5). Kết quả tiền và giá vốn vẫn đúng (kiểm bằng sổ kho 2 phiếu giao).
7. **Hóa đơn mua vật tư `ACC-PINV-2026-00011` (34.533.088 đ) và xe `ACC-PINV-2026-00012` (6.000.000 đ) chưa trả NCC**: công nợ phải trả ở thẻ K8; chưa chạy bước K4.C6 trả tiền để giữ số công nợ cho demo.
8. **Hai mục lệch của nghiệm thu cũ không do luồng này:** K2 KB-2 "phôi 52,5 tủ" (thiết kế 22,2 kg/tủ, BOM 22,573, đã ghi từ K2) và K4 "tên đơn mua theo ngày" (kiểm so với ngày hôm nay, chạy sau 09/12 thì lệch; đơn mua của luồng này tên `DH-26-1210-01` đúng ngày 10/12).
9. **Chưa cập nhật** `KICH-BAN-DEMO.md` và `BAO-CAO-LuongMVP.md` (bản 04/12): đơn mới thay cho `SAL-ORD-2026-00002` làm đơn demo chính, giao 2 đợt, có tăng ca thật. Việc của phiên viết kịch bản demo.

## 7. Nghiệm thu lại K1–K9 sau khi sửa chỗ nối

Chạy lại ngày 10/12 (không phá dữ liệu: mọi script dùng lại chứng từ đã có):

| Khối | Script | Kết quả |
|---|---|---|
| K1 | `k1_nghiem_thu.py` | 40/40 |
| K2 | `k2_nghiem_thu.py` | 51/52 (1 lệch cũ: phôi 22,2 so 22,573 kg/tủ) |
| K3 | `k3_nghiem_thu.py` | 50/50 |
| K4 | `k4_nghiem_thu.py` | 58/59 (1 lệch do tên đơn mua so với ngày hôm nay) |
| K5 | `k5_nghiem_thu.py` | 56/56 |
| K6 | `k6_nghiem_thu.py` | 76/76 (sau sửa phép kiểm Timesheet) |
| K7 | `k7_nghiem_thu.py` | 71/71 |
| K8 | `k8_nghiem_thu.py` | 65/65 |
| K9 | `k9_nghiem_thu.py` + `k9_nghiem_thu_c3.py` | 46/46 + 13/13 |
| Luồng trọn | `luong_tron.py` | 96/96 |

Cộng K1–K9: 526/528 (gồm K9.C3). K10 không thuộc luồng, không chạy.

## 8. Màn hình Lập mở trên giao diện (đầu vào kịch bản demo)

Địa chỉ `http://localhost:8100`; mật khẩu user mẫu là `USER_MAU_PASSWORD` trong `dev/.env`.

| # | User | Mở đâu | Thấy gì |
|---|---|---|---|
| 1 | `kinhdoanh@` | Báo giá `SAL-QTN-2026-00011` | Đơn gấp, lãi dự kiến 21.790.950, phụ phí 12%, trạng thái "CKKLT Đã duyệt" |
| 2 | `kinhdoanh@` | Đơn bán `SAL-ORD-2026-00027` | Mẫu thanh toán Cọc 30% – 70%, ô Project `PROJ-0016`, trạng thái Completed |
| 3 | `ketoan@` | Phiếu thu `ACC-PAY-2026-00007` và `ACC-PAY-2026-00008` | 74.178.720 và 173.083.680 |
| 4 | `quandoc@` | Production Plan `MFG-PP-2026-00047` → Work Order `MFG-WO-2026-00045`, `MFG-WO-2026-00046`, `MFG-WO-2026-00047` | 3 lệnh Completed; Job Card chia 6 lô |
| 5 | `kho@` | Đề nghị mua `MAT-MR-2026-00005` → đơn mua `DH-26-1210-01` → phiếu nhập `MAT-PRE-2026-00015` | 12 dòng phụ kiện; đơn mua đã qua giám đốc duyệt |
| 6 | `ketoan@` | Hóa đơn mua `ACC-PINV-2026-00011` và hóa đơn xe `ACC-PINV-2026-00012` | Xe: dòng `DV-XE-THUE`, ô Project `PROJ-0016` |
| 7 | `kho@` | Phiếu lĩnh `MAT-STE-2026-00056`, `MAT-STE-2026-00057`, `MAT-STE-2026-00060`; phiếu nhập `MAT-STE-2026-00058`, `MAT-STE-2026-00059`, `MAT-STE-2026-00061` | Phiếu tủ mang `PROJ-0016` |
| 8 | `hanhchinh@`, `giamdoc@` | Shift Assignment lọc Đơn (dự án) = `PROJ-0016` | 10 phiếu "CKKLT Tăng ca đã duyệt"; 6 người ngày 08/12, 4 người ngày 09/12 |
| 9 | `ketoan@` | Timesheet `TS-2026-00023…00032`; Project `PROJ-0016` | 4 giờ × 76.000 mỗi người; chi phí 3.040.000 |
| 10 | `kinhdoanh@` → `ketoan@` → `kho@` | Phiếu giao `MAT-DN-2026-00014` (60 tủ, có dòng phụ phí) và `MAT-DN-2026-00015` (40 tủ) | Nút Workflow 3 bước; "CKKLT Đã ghi xuất" |
| 11 | `ketoan@` | Hóa đơn bán `ACC-SINV-2026-00008` | 247.262.400; cọc đã trừ; Paid |
| 12 | `giamdoc@` | Báo cáo "Lãi đơn" lọc Dự án `PROJ-0016` | Doanh thu 224.784.000 … lãi thực 21.791.003,99 so dự kiến 21.790.950,50 |
| 13 | `giamdoc@` | Workspace "CKKLT Tổng kết quý" | Thẻ số đơn quý 15, doanh thu quý gồm 224.784.000, lệnh đang chạy 16 |
| 14 | `ketoan@` | Báo cáo "CKKLT Xuất Excel cho MISA - Hóa đơn bán", kỳ 07–10/12, rồi Menu → Export → Excel | 2 dòng (tủ, phụ phí), Σ thành tiền 224.784.000, thuế 22.478.400. Mẫu: `docs/3-module/K9-dong-bo-misa/mau/luong-tron-hoa-don-ban.xlsx` |
| 15 | `ketoan@` | "CKKLT Xuất vật tư tháng cho MISA", kỳ 07–10/12 | 14 dòng nguyên vật liệu, Σ 105.555.370, không có thân / cánh. Mẫu: `luong-tron-xuat-vat-tu.xlsx` |
| 16 | `ketoan@` | "CKKLT Xuất Excel cho MISA - Hóa đơn mua", kỳ 07–10/12 | 13 dòng, xe thuê xếp "Không qua kho". Mẫu: `luong-tron-hoa-don-mua.xlsx` |

Ô "đã xuất sang MISA" và số hóa đơn MISA của đơn đang **để trống** (script điền để thử chống xuất trùng rồi xóa), nên bước 14–16 làm lại được; sau khi điền, báo cáo hết dòng.

## 9. Chạy lại

```
python -X utf8 scripts/1_ERPNext/trien_khai/luong_tron.py          # cả chuỗi, không nhân đôi chứng từ
python -X utf8 scripts/1_ERPNext/trien_khai/luong_tron.py k7 k8    # chỉ một số bước (k1 k2 k4 k3 k6 k3b giao ban k7 k8 k9)
```

Dựng lại đơn khác: xóa `luong_tron_trang_thai.json` và đổi `PO_NO`, `N_*` đầu script (chạy khi ngày kho còn mới hơn phiếu cuối cùng của site). Gỡ nhẹ: hủy từng chứng từ theo thứ tự ngược sơ đồ mục 2, không xóa hàng loạt; khôi phục toàn bộ chỉ khi Lập quyết (`_luu-tru\saoluu-site-2026-12-10-truoc-k6\` làm mất mọi thứ sau 08:44 ngày 10/12).
