# K1 — Bán hàng & công nợ khách

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Claude làm 09/12 — **chờ Lập duyệt** |
| Tiêu chí chấp nhận · ② · ③ · ④ | Agent làm 09/12 — **chờ Claude rà** (mục 5, 2, 3, 4; chỗ cần Lập quyết ở mục 6) |
| Fit-gap thô | Đã có ở `../../2-kien-truc-tong-the/FIT-GAP.md` (mục B dòng K1, mục C) — mục ③ dưới đây làm tinh, không đổi quyết định thô |
| Triển khai · nghiệm thu | chưa làm |

Nguồn: `../../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 3.3 (khâu Bán hàng, Giao hàng, Kế toán), mục 4 (dòng K1) ·
`../../1-ho-so-doanh-nghiep/BoChungTu/BoChungTu.md` mục 2.1, 2.2, 2.7 · `../../1-ho-so-doanh-nghiep/NhuCau.md` (1.1, 1.2, 1.3, 2.1, 3.2, 3.3).

## 0. Vai trò trong hệ thống

Đầu của mọi luồng tiền vào: khách hỏi → báo giá → đơn → cho xuất → hóa đơn → tiền về. Chủ quản danh mục **khách hàng** (nhóm, kênh, hạn mức) và **công nợ theo khách**.

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | K7 Giá thành | Bảng giá theo kênh; lãi dự kiến, phụ phí cho đơn lớn/gấp |
| Nhận | K3 Kho | Tồn khả dụng (hứa lần 1, giữ hàng lần 2); chuyến còn trống; đã giao (phiếu xuất) |
| Nhận | K2 Sản xuất | Phần trống kế hoạch tuần (hứa ngày giao); hàng theo đơn đã làm đủ |
| Nhận | K9 MISA | Số + ngày hóa đơn điện tử |
| Giao | K2 Sản xuất | Đơn đã chốt (vào kế hoạch tuần) |
| Giao | K3 Kho | Yêu cầu xuất đã được cho phép |
| Giao | K7 Giá thành | Doanh thu, chi phí bảo hành của đơn (lãi thực) |
| Giao | K8 Báo cáo | Công nợ theo khách, số bán theo mẫu × kênh |
| Giao | K9 MISA | Hóa đơn bán (để phát hành hóa đơn điện tử ở MISA) |

## 1. ① Phân rã

| Mã | Việc con | Ai làm | Giấy tờ | Yêu cầu con | Kết quả rõ |
|---|---|---|---|---|---|
| C1 | Giữ danh mục khách hàng (nhóm, kênh, hạn mức, điều kiện thanh toán) | Kinh doanh | ND1 | 3.1 | Mỗi khách một mã, không trùng; hạn mức do giám đốc đặt |
| C2 | Ghi yêu cầu của khách | Kinh doanh | BH1 | — | Yêu cầu có khách, mẫu, số lượng, hạn mong muốn |
| C3 | Lập báo giá, hứa ngày giao dự kiến (hứa lần 1) | Kinh doanh | BH2, BH4 | 2.1, 1.1, 1.2 | Báo giá có giá theo kênh, ngày dự kiến có căn cứ (tồn + phần trống) |
| C4 | Duyệt báo giá đơn gấp | Giám đốc | BH2 | 2.1 | Báo giá được duyệt hoặc trả lại, có lãi dự kiến khi đơn gấp |
| C5 | Chốt đơn, hứa ngày chốt, giữ hàng / chỗ (hứa lần 2) | Kinh doanh | BH3, BH4 | 1.1, 1.2, 1.3 | Đơn bán đã xác nhận, hợp đồng ký đính kèm, hàng / chỗ được giữ |
| C6 | Yêu cầu xuất hàng cho đơn | Kinh doanh | BH14 | 3.3, 1.3 | Yêu cầu xuất gắn đơn, gửi kho cùng lúc |
| C7 | Xác nhận điều kiện thanh toán trước khi cho xuất | Kế toán | BH14 | 3.2, 3.3 | Đơn được phép xuất (cọc đủ / trong hạn mức) hoặc chờ giám đốc |
| C8 | Lập hóa đơn bán | Kế toán | BH7 | 3.2 | Hóa đơn bán trong hệ thống, có số hóa đơn điện tử chép từ MISA |
| C9 | Ghi tiền khách trả | Kế toán | KT1, KT3 | 3.2 | Tiền về gắn hóa đơn / đơn; công nợ giảm |
| C10 | Đối chiếu công nợ khách, đại lý | Kế toán | BH8, BH9 | 3.2 | Số dư từng khách, biên bản đối chiếu đại lý tháng |
| C11 | Tiếp nhận yêu cầu bảo hành | Kinh doanh | BH10 | — | Yêu cầu bảo hành gắn hóa đơn, mẫu; chuyển K2 sửa |

Luồng: C1 → C2 → C3 → (C4 khi đơn gấp) → C5 → C6 → C7 → giao (K3) → C8 → C9 → C10 · C11 khi có bảo hành.

## 2. ② Quy trình nghiệp vụ từng việc con (làm cái gì — không phụ thuộc máy tính)

Số liệu lấy từ `KichBan_Thang11.md`; mọi con số của mô hình doanh nghiệp là **Giả định** (nhãn Gn / Kn ở `NguonThamKhao.md` và đầu kịch bản) kèm phép tính;
ngày giờ, số giấy là ví dụ (G30). Ba đơn xuyên suốt: **Đơn 1** Trường THPT B (100 tủ 6N, dự án, lấy từ kho) · **Đơn 2** Nhà máy C (200 tủ 2K, 2 đợt) · **Đơn 3** Bệnh viện D (80 tủ 6N, đơn gấp) · **Đại lý E** (24 tủ 6N, hạn mức).
Khi bảo vệ, **Demo** chạy hai chuỗi: *Đơn 3* (C2 → C5, rồi cọc ở C9) và *Đại lý E* (C5 → C8, thấy hạn mức ở C1 / C5 / C7); **Trình bày** chỉ nói.

### C1 — Giữ danh mục khách hàng

**Neo:** ngày ④ 03–06/11 (hạn mức Đại lý E) và ngày ⑦ 17/11 (khách mới Bệnh viện D); dữ liệu nền ND1 ở mục 0 kịch bản · **Demo** (ghép với C7: mở hồ sơ Đại lý E thấy hạn mức)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | KD phụ trách khách | Khách mới gọi lần đầu: ghi vào danh mục tên, kênh (lẻ / đại lý / dự án), người liên hệ | BH1 | ND1 | Hiện mỗi KD một Excel, **không ai kiểm trùng** (ND1). Ví dụ: Phòng gym Z (lẻ, mới 03/11), Bệnh viện D (dự án, mới 17/11). Trước khi thêm, tìm tên khách |
| 2 | KD | Ghi điều kiện thanh toán theo kênh | ND1 | ND1 | Lẻ: trả trước hoặc thu khi giao · đại lý: nợ 30 ngày · dự án: cọc 30%, 70% sau nghiệm thu 15–30 ngày (Giả định, ND1 mục 0 kịch bản; K14) |
| 3 | Giám đốc | Đặt hạn mức công nợ đại lý | ND1 | ND1 (cột hạn mức) | Đại lý E = **100.000.000 đ** (Giả định K17). Dự án, lẻ không có hạn mức — điều kiện xuất là cọc / trả trước (K18) |
| 4 | Kế toán | Khi lập hóa đơn: kiểm mã số thuế khách | ND1 | — | Thiếu MST thì hỏi KD (ND1 "Ai kiểm") |

### C2 — Ghi yêu cầu của khách

**Neo:** ngày ① 03/11 08:40 (khách lẻ Phòng gym Z), ngày ④ 03/11 09:20 (Đơn 1), ngày ⑦ 17/11 08:40 (Đơn 3) · **Demo** (là màn hình đầu của C3)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Khách | Gọi hoặc nhắn Zalo cho KD | — | — | ~6 yêu cầu/ngày (BoChungTu 2.2) |
| 2 | KD nhận | Ghi lại: khách, mẫu, số lượng, nơi giao, hạn mong muốn, có VAT không | — | BH1 | Đơn 3, 17/11 08:40: "80 tủ locker 6 ngăn, khai trương 03/12, giao trước 02/12, có VAT". Hiện chỉ nằm ở Zalo / điện thoại của KD, không ai kiểm |
| 3 | KD | Khách chưa có trong danh mục thì làm C1 | BH1 | ND1 | — |

### C3 — Lập báo giá, hứa ngày giao dự kiến (hứa lần 1)

**Neo:** ngày ④ 03/11 15:30 (Đơn 1) và 04/11 14:00 (Đại lý E), ngày ⑦ 17/11 (Đơn 3), ngày ① 03/11 (lẻ) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | KD | Xem **tồn khả dụng** của mẫu = tồn thực − hàng đã hứa khách chưa giao | BH1, KHO4 | — | Hiện gộp từ ba chỗ (ảnh Excel kho + tin Zalo "Kho – Giao hàng" + Excel KD; V3). Đơn 3, 17/11: Excel 21 − 11 khách lẻ đang chờ = **10** khả dụng (Giả định K1/K2, tính trong kịch bản ⑦) |
| 2 | KD → quản đốc | Số lượng vượt khả dụng thì hỏi tải trạm và ngày giao | BH1 | BH4 | Đơn 2: hỏi 03/11 14:00, trả 04/11 08:10 (≈ 18 giờ, V2). Đơn 3: hỏi 17/11 09:10, trả 11:30 — "thiếu 58 tủ = 80 − 22; dồn 40 tủ, tăng ca 18 tủ". KD không mở được file kế hoạch tuần của quản đốc |
| 3 | KD | Lập báo giá theo bảng giá giám đốc | BH1, ND3 | BH2 | Giá = niêm yết × (1 − giảm kênh): Đơn 1 = 2.230.000 × 0,90 = **2.007.000** (Giả định G1, G3) → 100 × 2.007.000 = 200.700.000 + VAT 10% 20.070.000 = **220.770.000**. Đại lý E = 2.230.000 × 0,84 = **1.873.200** (K15). Đơn 2 (2K): 1.720.000 × 0,90 = 1.548.000. Lẻ: áp niêm yết (xem mục 6, mâu thuẫn M3) |
| 4 | KD | Hứa ngày giao dự kiến (hứa lần 1) | BH4 | BH2 (ngày giao) | Phải có căn cứ: tồn khả dụng (K3) + phần trống tuần (K2) + xe còn trống (K3; V12). Đơn 3: "giao 01–02/12" |
| 5 | KD | Gửi báo giá cho khách (Zalo, email) | BH2 | BH2 | Đơn thường (lẻ, đại lý, dự án hạn ≥ 3 tuần) báo giá theo bảng là đủ — **Ổn** (BoChungTu mục 4); đơn gấp sang C4 |

### C4 — Duyệt báo giá đơn gấp

**Neo:** ngày ⑦ 17/11 13:00–14:00 (Đơn 3: giám đốc cộng phụ phí ~12%, KD Q gửi báo giá) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | KD | Xác định đơn gấp | BH1, BH4 | — | **Hạn < 3 tuần và số lượng vượt phần năng lực còn trống** (Lập chốt 09/11, K7 ②C4). Đơn 3: 17/11 → 02/12 = 15 ngày, thiếu 58 tủ → gấp. Đơn 2: hạn ~25 ngày, vừa phần dự án → không gấp |
| 2 | KD (hỏi quản đốc, thủ kho) | Cộng mọi chi phí phát sinh lường trước được: tăng ca · xe thuê · cước lô thép nhỏ | BH4 | BH2 (nháp) | Đơn 3: tăng ca 40 giờ-người × 76.000 = **3.040.000** (K8); xe thuê 2 chuyến × 3.000.000 = **6.000.000** (K6). Danh mục cố định chặn lỗi hiện trạng sót cước, xe (V1) |
| 3 | Tính | Lãi theo bảng, lãi không phụ phí, phụ phí hòa vốn | BH2 | BH2 | Công thức của K7.C4. Số kịch bản gốc: 5.243.680 − 9.040.000 = **−3.796.320**, hòa vốn **2,4%** (Giả định G1, G7, G9, K6–K8) — hệ thống tính theo giá thành đầy đủ hiện có, lệch nhỏ: xem mục 5 |
| 4 | Giám đốc | Chọn phụ phí ≥ hòa vốn rồi duyệt; trả lại nếu chưa hợp lý | BH2 | BH2 đã duyệt | Chọn **12%** (K7) = 12% × 160.560.000 = 19.267.200 → lãi cuối +15.470.880 (8,6%) theo kịch bản gốc. Dưới hòa vốn thì phải có lý do |
| 5 | KD | Gửi báo giá đã duyệt cho khách; khách "đồng ý" 17:30 | BH2 | BH2 | Khách không nhận → hạ phụ phí (không dưới hòa vốn) hoặc đổi hạn |

### C5 — Chốt đơn, hứa ngày chốt, giữ hàng (hứa lần 2)

**Neo:** ngày ④ 05/11 (ký Đơn 1 sáng, Đơn 2 chiều; phiếu đặt hàng Đại lý E 09:00), ngày ⑦ 18/11 08:30 (ký Đơn 3) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | KD | Khách đồng ý → soạn hợp đồng (dự án, Word) / nhận phiếu đặt hàng (đại lý, PDF `E-1105`) / tin xác nhận (lẻ) | BH2 | BH3 (nháp) | Đại lý có hợp đồng nguyên tắc ký từ năm trước (G30) |
| 2 | Giám đốc | Dự án: kiểm giá, mức giảm, cọc, mức phạt trễ rồi ký; khách ký, đóng dấu, gửi scan | BH3 | BH3 đã ký (giấy) | Đơn 1 ký 05/11 sáng; Đơn 2 05/11 chiều (200 × 1.548.000 = 309.600.000 + VAT 30.960.000 = 340.560.000); Đơn 3 18/11 08:30 (80 × 2.247.840 = 179.827.200 + VAT = 197.809.920) |
| 3 | KD | **Số hóa điều khoản**: giá, SL, ngày giao từng đợt, mốc thanh toán, mức phạt | BH3 | BH3 | Cọc 30% + 70% sau nghiệm thu; phạt trễ 0,1%/ngày, tối đa 5% giá trị phần trễ (K14): Đơn 2 đợt 1 = 120 × 1.548.000 = 185.760.000 → 185.760 đ/ngày, trần 9.288.000 đ |
| 4 | KD | Hứa ngày chốt = ngày giao từng đợt; hàng có tồn thì báo giữ tồn, hàng chưa làm thì quản đốc xếp vào kế hoạch tuần | BH3, BH4 | BH3 | Đơn 1: giao 11–12/11 lấy từ kho 6N, giữ tồn (báo Zalo 05/11 16:00). Đơn 2: 120 tủ 28/11 + 80 tủ 03/12, **không điều kiện**, có phạt. Đơn 3: 01–02/12 (khai trương 03/12, mốc cứng) |
| 5 | KD | Báo kế toán (theo dõi cọc), quản đốc (xếp tải) | BH3 | — | Cọc 30% trong 3 ngày kể từ ký (Đơn 1: 66.231.000) |

### C6 — Yêu cầu xuất hàng cho đơn

**Neo:** ngày ⑥ 10/11 09:00 (Đơn 1), 26/11 08:30 (Đơn 2 đợt 1); ngày ⑦ 30/11 17:00 (Đơn 3); ngày ① 03/11 08:40 (lẻ) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Quản đốc | Xác nhận hàng làm theo đơn **đã đủ** (nhập kho thành phẩm đủ số đợt) trước khi KD hẹn ngày | SX9, KHO4 | trả lời KD | Đơn 1 10/11 08:30: tồn 6N cuối 09/11 = 98 (11/11 giao 72, 12/11 giao 28). Đơn 2 đợt 1 25/11 17:00: 10 + 110 = 120 tủ 2K. Đơn 3 30/11 16:30: 80 tủ (K18) |
| 2 | KD phụ trách đơn | Yêu cầu xuất mỗi đợt: khách / số hợp đồng, hàng, ngày giao, số chuyến, người nhận | BH3 | BH14 | Đơn 1: 11/11 72 tủ 3 chuyến, 12/11 28 tủ 2 chuyến (24 tủ/chuyến, K6). Đơn 3: 01/12 48 tủ 2 xe công ty; 02/12 32 tủ 2 xe thuê. Mỗi đợt một tin |
| 3 | KD | Báo khách lịch giao | BH14 | — | Gọi, nhắn Zalo |
| 4 | — | Cả nhóm thấy cùng một tin: thủ kho, lái xe, kế toán, quản đốc, giám đốc | BH14 | — | Hiện tin Zalo trôi, **không số phiếu** nối với dòng Excel / hóa đơn (V8) |

### C7 — Xác nhận điều kiện thanh toán trước khi cho xuất

**Neo:** ngày ④ 06/11 07:30 (Đại lý E, hạn mức), ngày ⑥ 10/11 09:30 (Đơn 1, cọc), ngày ⑦ 30/11 17:20 (Đơn 3) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Kế toán | Đọc yêu cầu xuất; xác định kênh; kiểm điều kiện | BH14, ND1, KT3, BH8 | — | Dự án: cọc đúng hợp đồng đã về · đại lý: dư nợ + đơn mới ≤ hạn mức · lẻ: đã chuyển khoản hoặc thu khi giao (K18) |
| 2 | Kế toán | Đủ điều kiện → trả lời "ok" trong nhóm; thủ kho chỉ soạn khi có "ok" | BH14 | BH14 (đã xác nhận) | Đại lý E 06/11 07:30: 42.710.976 (hóa đơn `00001540`) + 49.452.480 = **92.163.456 ≤ 100.000.000** → đủ (K17). Đơn 1: cọc 66.231.000 → đủ. Đơn 3: cọc 59.342.976 → đủ |
| 3 | Giám đốc | **Vượt hạn mức hoặc giao trước cọc** → duyệt | BH14 | BH14 (duyệt) | Chưa xảy ra trong kịch bản tháng 11 (4 lần đều "không cần"). Thử (Giả định): đơn đại lý thứ hai 24 tủ 6N cùng ngày → 92.163.456 + 49.452.480 = 141.615.936 > 100.000.000 |
| 4 | Thủ kho | Soạn, lập phiếu xuất | BH14 | BH5 | Phần của K3.C9 |

### C8 — Lập hóa đơn bán

**Neo:** ngày ⑥ 13/11 (Đơn 1, sau nghiệm thu 100/100), ngày ④ 06/11 (Đại lý E sau giao), ngày ① 03/11 16:30 (hóa đơn cuối ngày) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Kế toán | Nhận biên bản giao nhận / nghiệm thu; kiểm có chữ ký khách, số lượng khớp phiếu xuất | BH6, BH5 | — | Dự án: biên bản nghiệm thu 13/11 `BB-26/1113-01`. Lẻ, đại lý: khách ký tại chỗ |
| 2 | Kế toán | Lập hóa đơn bán: dự án **sau nghiệm thu**; lẻ, đại lý cuối ngày sau giao | BH3, BH5, BH6 | BH7 | Đơn 1 13/11: 200.700.000 + 20.070.000 = **220.770.000**, còn nợ 70% = 154.539.000. Đại lý E 06/11: 44.956.800 + 4.495.680 = **49.452.480**, hạn 06/12 (nợ 30 ngày) |
| 3 | Kế toán | Gửi khách (email); ghi dòng công nợ | BH7 | BH8 | Phát hành hóa đơn điện tử ở MISA và chép số về hệ thống là **K9.C2** (Lập chốt 23/11, H4). Thời điểm lập cho đơn dự án còn một chỗ nghi pháp lý (BoChungTu mục 7, dòng 4) |

### C9 — Ghi tiền khách trả

**Neo:** ngày ④ 05/11 15:42 (cọc Đơn 1) và 06/11 08:30 (xác nhận), ngày ⑥ 03/12 (70% Đơn 1), ngày ① 03/11 15:50 (tiền mặt, hiếm) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Khách | Chuyển khoản | — | KT3 | Nội dung không có số đơn (Ổn, BoChungTu mục 4) |
| 2 | Kế toán | Xem giấy báo Có; đối chiếu **tên người chuyển + số tiền** với hợp đồng / hóa đơn; không rõ thì hỏi KD trong nhóm | KT3, BH3 | — | Cọc Đơn 1 = 30% × 220.770.000 = **66.231.000**, về 05/11 15:42, xác nhận 06/11 08:30 |
| 3 | Kế toán | Ghi tiền về vào đơn / hóa đơn: công nợ giảm | KT3, BH7 | KT3 (đã ghi) | 70% Đơn 1 = 154.539.000, về 03/12 → còn nợ 0 |
| 4 | Kế toán, giám đốc | Tiền mặt (hiếm): kế toán lập phiếu thu, giám đốc (thủ quỹ) nhận tiền, ký | BH7 | KT1 | 03/11 15:50 khách L5 trả tiền mặt (G30 — thực tế khách lẻ thường chuyển khoản) |
| 5 | KD | Cập nhật sổ công nợ riêng khi được báo | KT3 | BH8 | Hai sổ ghi lệch thời điểm (V6) |

### C10 — Đối chiếu công nợ khách, đại lý

**Neo:** ngày ⑧ 30/11 (đối chiếu Đại lý E), ngày ⑥ 13/11 và 30/11 (dòng công nợ 70% Đơn 1, KD nhắc khách) · **Trình bày** (số dư từng khách đã hiện ở kịch bản mục 5 nên không cần màn hình riêng)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | KD | Ghi sổ công nợ của mình khi giao / báo | BH3, KT3 | BH8 | Excel từng KD; kế toán ghi MISA khi có hóa đơn hoặc tiền về |
| 2 | Kế toán | Cuối tháng lấy số MISA đối chiếu sổ KD từng đại lý | BH8 | BH9 | Đại lý E 30/11: MISA 49.452.480 + 41.225.184 = **90.677.664**; Excel KD **94.113.096**; lệch **3.435.432** = 2 tủ 3N giao 28/11 (2 × 1.561.560 = 3.123.120 + VAT 312.312) chưa có hóa đơn (xuất 01/12) |
| 3 | Đại lý | Kiểm số, ký xác nhận số MISA | BH9 | BH9 đã ký | Lệch do thời điểm ghi, không do sai số (V6) |
| 4 | KD | Cập nhật sổ; nhắc khách đến hạn | BH9 | BH8 | 30/11 KD P nhắc khách trả 70% Đơn 1 (hạn dự kiến 28/11–13/12) |

### C11 — Tiếp nhận yêu cầu bảo hành

**Neo:** ngày ⑩ 26/11 14:20 (Công ty V: 3 tủ 4N, hóa đơn `00001203` tháng 08/2026) · **Trình bày** (sự kiện hiếm, 1 trong 7 ở loại ngày ⑩)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Khách | Báo lỗi: 2 khóa kẹt, 1 bản lề lệch | — | — | — |
| 2 | KD S | Ghi yêu cầu; tra hạn bảo hành theo số hóa đơn | BH7 | BH10 | Tủ **không serial** (G30) → tra bằng hóa đơn; hạn 12 tháng kể từ giao (Nguồn [1]); 08/2026 + 12 tháng → còn hạn. Hiện không ai kiểm hạn (V13) |
| 3 | Quản đốc | Xác nhận trong hạn, giao thợ lắp | BH10 | — | 26/11 15:00 |
| 4 | Thợ lắp, thủ kho | Đến xử lý (30/11); thủ kho ghi xuất vật tư "bảo hành"; khách ký phần xử lý trên phiếu | BH10 | BH10 | 2 khóa × 45.000 = **90.000 đ** (Nguồn [23]). Sửa là K2.C7, vật tư là K3.C4, chi phí về K7 (lãi thực) |

---

## 3. ③ Tin học hóa + fit-gap tinh

Đi đúng luồng màn hình có sẵn của ERPNext (nút **Tạo →** sinh chứng từ sau), không thêm bước người thật không làm. `Mức` ghi mức cao nhất mà bước đó cần (thứ tự: Có sẵn → Thêm trường → Cấu hình → Code).
Ghi `[đã dựng 04/12]` = MVP đã có (`../../4-trien-khai/03-anh-xa-doctype.md`); `[mới]` = chưa dựng. Bằng chứng: `E/` = `ma-nguon-doc/erpnext/erpnext/` (tag v16.35.0); `F/` = `ma-nguon-doc/frappe/frappe/` (nhánh develop — chỉ để hiểu cơ chế, không dùng để cài).
Kênh khách dùng 3 `Customer Group` đã dựng: Khách lẻ, Đại lý, Dự án.

| Việc con | # | Bước trên hệ thống | DocType | Trường / kiểm tra | Trạng thái / duyệt | Vai trò | Mức |
|---|---|---|---|---|---|---|---|
| C1 | 1 | KD tạo khách mới: tên, nhóm kênh, MST, liên hệ | `Customer` | `customer_name`, `customer_group`, `tax_id`. Trùng tên: máy **không chặn**, tự đổi thành "Tên - 1" và báo vàng (`E/selling/doctype/customer/customer.py:123-166`) → KD thấy cảnh báo thì mở khách cũ. Có lịch sử sửa (`customer.json:784` `track_changes`) | Lưu thường | Sales User | Có sẵn |
| C1 | 2 | Điều kiện thanh toán theo kênh: chọn mẫu ở khách | `Customer`, `Payment Terms Template` | `Customer.payment_terms` (`customer.json:384`) ← 2 mẫu: "Nợ 30 ngày" (đại lý); "Cọc 30% – 70% sau nghiệm thu" (dự án: 30% hạn 0 ngày, 70% cộng 30 ngày — cận trên 15–30 ngày, Giả định). Lẻ không mẫu. [mới: 2 mẫu là dữ liệu] | — | Sales User chọn · Accounts Manager dựng mẫu | Có sẵn |
| C1 | 3 | Giám đốc đặt hạn mức đại lý | `Customer` | Bảng `credit_limits` → `Customer Credit Limit`: `company`, `credit_limit` = 100.000.000 (`E/selling/doctype/customer_credit_limit/customer_credit_limit.json:17`); để trống `bypass_credit_limit_check`. Không khóa riêng quyền sửa (xem mục 6, Đ9) | Lưu thường | Sales Master Manager | Có sẵn |
| C2 | 1 | KD mở **Báo giá mới** khi nhận yêu cầu: chọn khách (tạo khách ngay tại ô nếu mới), thêm dòng mẫu × SL; hạn khách mong muốn ghi vào ô ngày giao hứa. Lưu nháp = ghi yêu cầu (không dùng `Lead`, `Opportunity` — FIT-GAP: CRM bỏ) | `Quotation` | `quotation_to` = Customer, `party_name`, bảng `Quotation Item` (`item_code`, `qty`), `ckklt_ngay_giao_hua` [đã dựng 04/12] | Nháp | Sales User | Thêm trường |
| C3 | 1 | Dòng báo giá **tự hiện tồn khả dụng** của mẫu | `Quotation` | `Quotation Item.actual_qty`, `projected_qty` (`E/selling/doctype/quotation_item/quotation_item.json:472,463`); `projected_qty` = tồn + đã đặt mua + sắp làm − đã giữ cho đơn (`E/stock/doctype/bin/bin.py:79-88`) → gộp ba chỗ của V3 thành một. Đúng khi 11 khách lẻ đang chờ đã có đơn bán trong máy | — | Sales User | Có sẵn |
| C3 | 2 | Chọn khách → **giá và mức giảm tự áp** theo nhóm; thuế mặc định | `Quotation`, `Customer Group`, `Pricing Rule`, `Sales Taxes and Charges Template` | `Customer Group.default_price_list` (`customer_group.json:65`) → bảng "Niêm yết"; 3 `Pricing Rule` giảm 4 / 16 / 10% [đã dựng 04/12]; mẫu thuế "CKKLT VAT 10%" đặt `is_default` để KD khỏi chọn [mới: bật cờ] | — | Sales User dùng · Sales Manager đổi quy tắc | Có sẵn |
| C3 | 3 | KD điền **ngày giao hứa lần 1** sau khi xem phần trống K2 và xe K3 | `Quotation` | `ckklt_ngay_giao_hua` [đã dựng 04/12]. Căn cứ phần trống: báo cáo của K2.C1 [chờ K2]; xe: `Delivery Trip` của K3.C8 [chờ K3]. Thay tin hỏi BH4 qua Zalo (chờ 18 giờ, V2) | — | Sales User | Thêm trường |
| C3 | 4 | Gửi báo giá cho khách: **In / Email** từ báo giá đã duyệt | `Quotation` | Nút In, Email có sẵn; chỉ gửi khi đã duyệt | Đã duyệt (docstatus 1) | Sales User | Có sẵn |
| C4 | 1 | KD tick **Đơn lớn/gấp** | `Quotation` | `ckklt_don_gap`; nhắc khi ngày giao hứa − ngày báo giá < 21 ngày mà chưa tick (`apps/ckklt/ckklt/bao_gia.py:49`). **Chưa tự xét "vượt phần trống"** — cần K2 [đã dựng 04/12, tick tay] | Nháp | Sales User | Thêm trường |
| C4 | 2 | KD nhập chi phí phát sinh dự kiến | `Quotation` | `ckklt_cp_tang_ca`, `ckklt_cp_xe_thue`, `ckklt_cp_cuoc_thep`; hiện khi tick đơn gấp [đã dựng 04/12] | Nháp | Sales User | Thêm trường |
| C4 | 3 | Máy tính lãi theo bảng, lãi không phụ phí, % hòa vốn; thêm **một dòng phụ phí** vào báo giá | `Quotation` | `ckklt_lai_theo_bang`, `ckklt_lai_khong_phu_phi`, `ckklt_hoa_von_pct`, `ckklt_lai_du_kien` (chỉ đọc); mặt hàng dịch vụ `PHU-PHI-DON-GAP`; hook `Quotation.validate` (`hooks.py:286`, `bao_gia.tinh_lai_du_kien`) [đã dựng 04/12] | — | máy | Code |
| C4 | 4 | KD gửi → **giám đốc nhập phụ phí và duyệt** hoặc trả lại | `Quotation`, `Workflow` | Workflow "CKKLT Duyệt báo giá đơn gấp": `condition` `doc.ckklt_don_gap == 1` đi qua giám đốc, đơn thường duyệt thẳng; `ckklt_phu_phi_pct`; chặn duyệt khi phụ phí < hòa vốn mà không có `ckklt_ly_do_duoi_hoa_von` [đã dựng 04/12] | Nháp → Chờ GĐ duyệt → Đã duyệt (docstatus 1) | Sales User gửi · Sales Manager duyệt | Cấu hình |
| C5 | 1 | Khách đồng ý → KD bấm **Tạo → Đơn bán hàng** từ báo giá đã duyệt; mỗi đợt giao một dòng hàng | `Sales Order` | `Sales Order Item.delivery_date` mỗi dòng = ngày hứa lần 2 (Đơn 2: dòng 120 → 28/11, dòng 80 → 03/12; `sales_order_item.json:187`); `po_no` ← số hợp đồng / phiếu đặt hàng của khách (`HĐ-26/118/THPT-B`, `E-1105`; `sales_order.json:320`, sửa được sau Submit) | Nháp → Đã xác nhận (Submit) | Sales User | Có sẵn |
| C5 | 2 | **Đính kèm hợp đồng đã ký** (scan) | `Sales Order` | Đính kèm tệp có sẵn trên mọi chứng từ; không bắt buộc (xem Hướng phát triển) | — | Sales User | Có sẵn |
| C5 | 3 | **Số hóa điều khoản hợp đồng**: mốc thanh toán, mức phạt trễ | `Sales Order` | `payment_terms_template` → `payment_schedule` (cọc 30% / 70%); **hai trường mới** `ckklt_phat_tre_pct_ngay` (0,1) và `ckklt_phat_tre_tran_pct` (5) — Giả định K14, chỉ ghi số, chưa tự tính phạt [mới] | Nháp | Sales User | Thêm trường |
| C5 | 4 | Máy **kiểm hạn mức** khi xác nhận đơn | `Sales Order` | Khi Submit: dư nợ + đơn chưa hóa đơn + đơn này > `credit_limit` thì chặn (`E/selling/doctype/sales_order/sales_order.py:521`; `customer.py:619-684`). Người có vai trò credit controller vẫn Submit được — **phải đặt** `Accounts Settings.credit_controller` = `Sales Master Manager` (giám đốc); để trống thì không ai vượt được (sửa 09/12 khi dựng, `trien-khai.md` mục 5); người khác bấm "Send Email" báo giám đốc. Đây là cách **giám đốc duyệt vượt hạn mức** | Bị chặn → GĐ Submit | Sales User · Sales Master Manager | Có sẵn |
| C5 | 5 | **Giữ hàng** cho hàng có tồn (hứa lần 2) | `Sales Order`, `Stock Settings`, `Stock Reservation Entry` | Bật `enable_stock_reservation`, `auto_reserve_stock`, `allow_partial_reservation` ở Stock Settings (`stock_settings.json:347,469,359`) → ô `reserve_stock` trên đơn (`sales_order.json:1583`) sinh `Stock Reservation Entry`. Hàng chưa làm (Đơn 2, 3): không giữ được → ngày giao = `delivery_date`, K2 xếp lịch (FIT-GAP mục C) | — | Sales User | Cấu hình |
| C5 | 6 | Đơn dự án / đơn gấp **mở hồ sơ lãi đơn** (K7.C5 bước 1) | `Project` | `Project.sales_order`; lưu `Project` thì máy ghi ngược `Sales Order.project` (`E/projects/doctype/project/project.py:207-208`). 04/12 tạo bằng script; đề xuất hook `Sales Order.on_submit` tự tạo cho đơn có báo giá `ckklt_don_gap` hoặc nhóm Dự án (đọc báo giá nguồn qua `Sales Order Item.prevdoc_docname`). Phương án không mã: nút **Tạo → Project** (`sales_order.js:1137`) | — | máy (hoặc kế toán bấm nút) | Code |
| C6 | 1 | KD kiểm hàng đủ rồi bấm **Tạo → Giao hàng** từ đơn; mỗi đợt một phiếu: SL, ngày giao, người nhận. **Phiếu nháp = tin báo xuất BH14** | `Delivery Note` | `posting_date` = ngày giao đợt, `Delivery Note Item.qty` và `actual_qty` (tồn lúc lập, `delivery_note_item.json:526`), `po_no` ← hợp đồng; số phiếu tự sinh nối với đơn (hết V8) | Nháp | Sales User | Có sẵn |
| C6 | 2 | KD bấm **Gửi yêu cầu xuất**; thủ kho, kế toán, quản đốc, giám đốc cùng được báo | `Delivery Note`, `Workflow`, `Notification` | Workflow "CKKLT Xuất hàng" trên `Delivery Note`: Nháp → **Chờ kế toán xác nhận**; `Notification` khi chuyển trạng thái → Accounts User, Stock User (thay nhóm Zalo "Kho – Giao hàng"). KD là người tạo nên transition cần `allow_self_approval` = 1 (`F/model/workflow.py:301-302`). [mới] | Nháp → Chờ kế toán xác nhận | Sales User | Cấu hình |
| C7 | 1 | Kế toán xem điều kiện: dư nợ so hạn mức trên hồ sơ khách; **cọc đã về** trên đơn | `Customer`, `Sales Order` | `Sales Order.advance_paid`, `advance_payment_status` (`sales_order.json:1012,1591`), `per_billed`; báo cáo Customer Credit Balance / Accounts Receivable cho dư nợ. Máy **không tự chặn** theo cọc (dự án không có hạn mức) — kế toán xem và quyết | — | Accounts User | Có sẵn |
| C7 | 2 | Kế toán bấm **Xác nhận đủ điều kiện xuất** hoặc **Chưa đủ — trả KD** | `Delivery Note`, `Workflow`, `Custom DocPerm` | Transition của Workflow "CKKLT Xuất hàng": Chờ kế toán → **Đã xác nhận xuất** (docstatus 0). Accounts User mặc định chỉ đọc `Delivery Note` (`delivery_note.json:1517`) mà chuyển trạng thái lúc nháp là `doc.save()` (`F/model/workflow.py:204-205`) → thêm `Custom DocPerm` write cho Accounts User [mới] | Chờ kế toán → Đã xác nhận xuất / Nháp | Accounts User | Cấu hình |
| C7 | 3 | **Giám đốc duyệt ngoại lệ**: giao trước cọc (hoặc vượt hạn mức đã qua C5.4) | `Delivery Note`, `Workflow` | Thêm transition Chờ kế toán → Đã xác nhận xuất cho vai trò `Sales Manager`, ghi lý do vào ô nhận xét. Bước **ghi xuất** (Submit, lập 02-VT) sau trạng thái này do thủ kho — thuộc K3.C9 [mới] | Chờ kế toán → Đã xác nhận xuất | Sales Manager | Cấu hình |
| C8 | 1 | Kế toán mở phiếu giao, **kiểm biên bản có chữ ký khách** (đính kèm) và số lượng | `Delivery Note` | Tệp đính kèm (K3.C9 gắn scan biên bản); lọc danh sách `status` = To Bill (`delivery_note.json:1073`) | — | Accounts User | Có sẵn |
| C8 | 2 | Bấm **Tạo → Hóa đơn bán hàng** (từ phiếu giao với lẻ, đại lý; từ đơn với dự án sau nghiệm thu); **cọc tự trừ** | `Sales Invoice`, `Property Setter` | Đặt mặc định `allocate_advances_automatically` = 1 (`sales_invoice.json:1285`) để dòng "Advances" tự điền (`sales_order.py:1418`, `accounts_controller.py:337`) — nếu không phải bấm tay "Get Advances". `payment_terms_template` → `due_date`; thuế mặc định VAT 10% [mới: Property Setter] | Nháp → Submit | Accounts User | Thêm trường |
| C9 | 1 | Tiền về: **Tạo → Thanh toán** từ đơn (cọc) hoặc từ hóa đơn (70%, đại lý) | `Payment Entry`, `Payment Entry Reference` | `payment_type` = Receive, `mode_of_payment` (Chuyển khoản / Tiền mặt — tiền mặt là KT1), `reference_no` (nội dung chuyển khoản), `reference_date`, số tiền (`payment_entry.json:122,162,417,430`); đính kèm ảnh giấy báo Có. Kế toán tự đối chiếu tên + số tiền như hiện nay | Nháp → Submit | Accounts User | Có sẵn |
| C9 | 2 | Công nợ tự giảm; đơn hiện đã thu | `Sales Invoice`, `Sales Order` | `Sales Invoice.outstanding_amount`, `status` (`sales_invoice.json:1260`); `Sales Order.advance_paid` | — | Accounts User | Có sẵn |
| C10 | 1 | KD và kế toán xem **một** sổ công nợ từng khách (thay Excel KD, BH8) | — | Báo cáo Accounts Receivable (lọc khách, tuổi nợ theo `due_date`) và Customer Ledger Summary (`E/accounts/report/accounts_receivable`). Hết lệch hai sổ khi hóa đơn lập cùng lúc với giao hàng; trong lúc chưa lập hóa đơn, phần đã giao lọc ở danh sách phiếu giao To Bill | — | Accounts User · Sales User (đọc) | Có sẵn |
| C10 | 2 | Biên bản đối chiếu đại lý hằng tháng | `Process Statement Of Accounts` | `report` = General Ledger hoặc Accounts Receivable (`process_statement_of_accounts.json:325-328`), `customers` = Đại lý E, `from_date`, `to_date`; in PDF cho đại lý ký (ký ngoài hệ thống) | — | Accounts User | Có sẵn |
| C11 | 1 | KD ghi yêu cầu bảo hành gắn hóa đơn | `Warranty Claim`, `Custom Field` | `customer`, `item_code`, `complaint`, `complaint_date`, `status` (Open → Work In Progress → Closed). Tủ không serial nên **không dùng** `serial_no`. Thêm `ckklt_hoa_don` (Link `Sales Invoice`) và `ckklt_ngay_hoa_don` (lấy `posting_date`, chỉ đọc) để KD thấy hạn (FIT-GAP mục C) [mới] | Open | Sales User | Thêm trường |
| C11 | 2 | Cho KD tạo / sửa yêu cầu bảo hành | `Custom DocPerm` | `Warranty Claim` mặc định chỉ `Maintenance User` có quyền (`warranty_claim.json:396`) → thêm quyền read, create, write cho Sales User [mới] | — | Sales User | Cấu hình |
| C11 | 3 | Báo quản đốc khi có yêu cầu mới (chuyển K2.C7) | `Notification` | Sự kiện New trên `Warranty Claim` → vai trò Manufacturing Manager [mới] | — | Manufacturing Manager nhận | Cấu hình |

### Vai trò hệ thống rút ra từ K1 (cho bảng vai trò chung)

Không cần tạo vai trò mới. Vai trò dùng toàn là vai trò có sẵn của ERPNext (kể cả `Maintenance User`, `Manufacturing Manager`, `Stock User` ở các việc nối khối khác).

| Người thật | Vai trò hệ thống (có sẵn) | Làm gì trong K1 |
|---|---|---|
| Kinh doanh (4 người) | `Sales User` (user mẫu có thêm `Stock User` để xem tồn) | Khách, báo giá, đơn bán, yêu cầu xuất, yêu cầu bảo hành |
| Giám đốc | `Sales Manager` (duyệt báo giá đơn gấp, duyệt ngoại lệ xuất) · `Sales Master Manager` (credit controller mặc định: duyệt vượt hạn mức; Pricing Rule, Item Price của K7) · `Accounts User` (xem) | Duyệt, đặt hạn mức |
| Kế toán kiêm mua hàng (**một người, hai vai trò**) | Phần bán hàng: `Accounts User` + `Accounts Manager` (xác nhận xuất, hóa đơn bán, tiền về, đối chiếu). Phần mua hàng: `Purchase User` thuộc K4. User mẫu `ketoan@` còn `Sales User` — chỉ để xem báo giá, không cần cho K1 | Xác nhận điều kiện thanh toán, hóa đơn, tiền về, công nợ |
| Thủ kho | `Stock User` — ghi xuất phiếu giao đã được kế toán xác nhận | Phần K3.C9 |
| Quản đốc | `Manufacturing Manager` — nhận thông báo bảo hành; xác nhận hàng đủ ở K2 | Nhận yêu cầu bảo hành |

---

## 4. ④ Luồng chứng từ của khối

```
[Customer Group: Lẻ / Đại lý / Dự án] ── bảng giá "Niêm yết" + Pricing Rule giảm kênh (K7.C3) ──┐
[Customer] ── hạn mức (Customer Credit Limit) · mẫu thanh toán (Payment Terms Template) ───────┤
   (C1)                                                                                          ▼
 tồn khả dụng ◀── K3.C6 (Bin) · phần trống tuần ◀── K2.C1 · xe trống ◀── K3.C8        [Quotation nháp = yêu cầu khách]  (C2, C3)
                         └───────────── hứa lần 1: ngày giao hứa ─────────────────────────▶   │
                                                                                               │ đơn gấp: máy tính lãi, hòa vốn, dòng phụ phí  (K7.C4)
                                                                                               ▼
                                              Workflow "Duyệt báo giá đơn gấp": giám đốc duyệt ──▶ [Quotation đã duyệt]  (C4)
                                                                                               │ khách đồng ý — Tạo →
                                                                                               ▼
   máy kiểm hạn mức khi Submit ◀───────────────────────────────────────────────  [Sales Order]  (C5: ngày giao từng đợt, po_no,
   (vượt: giám đốc Submit)                                                          │   │   │      mẫu thanh toán, phạt trễ, hợp đồng đính kèm)
                                                          ┌─────────────────────────┘   │   └──────────────▶ [Project] hồ sơ lãi đơn (K7.C5)
                                          [Payment Entry] cọc ◀── Tạo → Thanh toán      │
                                          (C9)  ghi advance_paid ngược lên đơn          ├──▶ [Stock Reservation Entry] giữ tồn (K3)
                                                                                         ├──▶ Production Plan / Work Order có sales_order (K2)
                                                                                         │ mỗi đợt — Tạo →
                                                                                         ▼
 K3.C9 thủ kho ghi xuất ◀── Đã xác nhận xuất ◀── [Delivery Note nháp = tin báo xuất BH14]  (C6)
 (Submit, 02-VT, biên bản)        ▲                 Workflow "Xuất hàng": KD gửi → kế toán xác nhận (C7)
                                  └── giám đốc duyệt ngoại lệ (giao trước cọc)
                                                                                         │ sau giao / nghiệm thu — Tạo →
                                                                                         ▼
 K9.C2 xuất Excel, MISA phát hành, chép số + ngày ──▶ [Sales Invoice]  (C8: cọc tự trừ nhờ Property Setter)
                                                          │ Tạo → Thanh toán
                                                          ▼
                                                    [Payment Entry] 70% / đại lý (C9) ──▶ Accounts Receivable, Process Statement Of Accounts (C10)
                                                                                                  │
                       K8: công nợ theo khách ◀───────────────────────────────────────────────────┘
 [Warranty Claim] (C11) ◀── tra bằng [Sales Invoice] ──▶ K2.C7 làm lại · vật tư K3.C4 · chi phí → K7 (lãi thực)
```

**Chỗ máy tự chuyển tiếp:** khách → bảng giá, mức giảm, thuế (báo giá) · báo giá → đơn (khách, dòng hàng, giá) · đơn → phiếu giao (dòng còn lại, ngày giao) · phiếu giao / đơn → hóa đơn (dòng hàng, hạn thanh toán từ mẫu thanh toán, cọc tự trừ) ·
tiền về → `advance_paid` của đơn và `outstanding_amount` của hóa đơn · đơn → kiểm hạn mức khi Submit · đơn → `Stock Reservation Entry` · `Project` lưu → ghi ngược `Sales Order.project` · đơn → lô đơn vào `Production Plan` (K2) · Workflow `Delivery Note` → thông báo thủ kho, kế toán.
**Chỗ người bấm:** báo giá → đơn, đơn → phiếu giao, phiếu giao → hóa đơn, hóa đơn / đơn → thanh toán (nút **Tạo →**) · kế toán xác nhận xuất · giám đốc duyệt.

**Điểm nối với khối khác (khớp hai đầu với mục 0):**

| Khối | Chiều | Chứng từ / dữ liệu đi qua | Khớp mục 0 |
|---|---|---|---|
| K7 | Nhận | `Item Price`, `Pricing Rule` (bảng giá theo kênh); phần tính lãi và dòng phụ phí trên `Quotation` (K7.C4) | Nhận: bảng giá, lãi dự kiến, phụ phí |
| K7 | Giao | `Sales Order` (đơn đã ký) → `Project`; `Sales Invoice` (doanh thu); `Warranty Claim` → hóa đơn (chi phí bảo hành) | Giao: doanh thu, chi phí bảo hành |
| K3 | Nhận | `Bin.projected_qty` hiện ở dòng báo giá; `Delivery Trip` còn trống; `Delivery Note` đã ghi xuất | Nhận: tồn khả dụng, chuyến trống, đã giao |
| K3 | Giao | `Delivery Note` ở trạng thái **Đã xác nhận xuất** → thủ kho ghi xuất (K3.C9); `Stock Reservation Entry` giữ tồn | Giao: yêu cầu xuất đã được cho phép |
| K2 | Nhận | Báo cáo phần trống tuần (K2.C1) để hứa ngày; `Work Order` / nhập kho thành phẩm theo đơn để biết hàng đủ | Nhận: phần trống tuần, hàng theo đơn đã đủ |
| K2 | Giao | `Sales Order` đã xác nhận → `Production Plan` (Get Sales Orders), `Work Order.sales_order`; `Warranty Claim` → K2.C7 | Giao: đơn đã chốt |
| K9 | Nhận | `Sales Invoice.ckklt_so_hoa_don_misa`, `ckklt_ngay_hoa_don_misa` [đã dựng 04/12] — K9.C2 chép về | Nhận: số + ngày hóa đơn điện tử |
| K9 | Giao | Báo cáo Excel hóa đơn bán từ `Sales Invoice` (K9.C2) | — mục 0 chưa ghi chiều này; "tiền về" ở dòng Nhận K9 không có việc K9 tương ứng → mục 6, M2 |
| K8 | Giao | Accounts Receivable (công nợ theo khách) · Sales Analytics (số bán theo mẫu × kênh) | Giao: công nợ theo khách, số bán theo mẫu × kênh |

---

## 5. Tiêu chí chấp nhận

Ba kịch bản lấy từ `KichBan_Thang11.md`. Mọi số đầu vào là **Giả định** (G1, G2, G3, K6–K8, K14, K15, K17; ngày giờ G30); số "đo thật" chỉ có ở dòng ghi rõ.
Giá thành đầy đủ 6N: máy đang cho **1.939.530 đ/tủ** (đo thật 04/12, `../../4-trien-khai/KICH-BAN-DEMO.md` dòng 18); thiết kế K7 ra 1.939.284 (lệch 246 đ do làm tròn khi nạp phút); kịch bản gốc dùng chi phí chuyển đổi 885.910 (ghi chú 27/10) nên ra 1.941.454.
**Trước khi nghiệm thu, đọc ô "Giá thành đầy đủ" trên `Item LOCKER-6N` và tính lại bằng số đó** — các số dưới đây dùng 1.939.530.

### Kịch bản A — Đơn 3, đơn gấp (ngày ⑦ 17–18/11; C2 → C5, C9)

**Dữ liệu vào:** khách mới "Bệnh viện D", nhóm Dự án · 80 × `LOCKER-6N` · niêm yết 2.230.000 (G1, G2) · giảm dự án 10% (G3) · báo giá ngày 17/11, giao hứa 02/12 (15 ngày < 21) · tăng ca 40 giờ-người × 76.000 (K8) · xe thuê 2 × 3.000.000 (K6) · phụ phí giám đốc chọn 12% (K7) · VAT 10% · cọc 30%.

**Các bước bấm:**
1. `kinhdoanh@`: Báo giá mới → khách Bệnh viện D (tạo ngay tại ô) → thêm 80 `LOCKER-6N` → xem cột tồn khả dụng, giá tự hiện.
2. Tick **Đơn lớn/gấp**; ngày giao hứa 02/12; tăng ca 3.040.000; xe thuê 6.000.000; cước 0 → Lưu → bấm **Gửi giám đốc duyệt**.
3. `giamdoc@`: nhập phụ phí 0,5% → bấm Duyệt → bị chặn. Đổi 12% → Lưu → Duyệt.
4. `kinhdoanh@`: báo giá đã duyệt → **Tạo → Đơn bán hàng** → ngày giao 02/12, `po_no` = `HĐ-26/130/BVD`, mẫu thanh toán "Cọc 30% – 70%" → Submit.
5. `ketoan@`: đơn bán → **Tạo → Thanh toán** → 59.342.976 → Submit.

**Kết quả mong đợi (tính tay):**

| Mục | Phép tính | Số |
|---|---|---|
| Đơn giá sau giảm | 2.230.000 × (1 − 10%) | 2.007.000 |
| Tiền hàng | 80 × 2.007.000 | 160.560.000 |
| Giá thành đầy đủ × SL | 80 × 1.939.530 | 155.162.400 |
| Lãi theo bảng | 160.560.000 − 155.162.400 | 5.397.600 |
| Lãi không phụ phí | 5.397.600 − 3.040.000 − 6.000.000 | **−3.642.400** |
| Phụ phí hòa vốn | 3.642.400 ÷ 160.560.000 | **2,27%** |
| Phụ phí 0,5% (< 2,27%, không lý do) | — | **Duyệt bị chặn** |
| Phụ phí 12% | 12% × 160.560.000 | 19.267.200 (khớp dòng phụ phí BH2 kịch bản) |
| Lãi dự kiến cuối | −3.642.400 + 19.267.200 | **+15.624.800** |
| Cộng tiền hàng + phụ phí; VAT; tổng | 160.560.000 + 19.267.200 = 179.827.200; × 10% = 17.982.720 | **197.809.920** (khớp kịch bản) |
| Cọc 30% | 197.809.920 × 30% | **59.342.976** (khớp KT3 18/11) |
| Còn 70% | 197.809.920 − 59.342.976 | 138.466.944 |

Sau bước 5: `Sales Order.advance_paid` = 59.342.976; báo giá ở "CKKLT Đã duyệt".
Đối chiếu kịch bản gốc (−3.796.320; hòa vốn 2,4%; +15.470.880): chênh đúng 80 × (1.941.454 − 1.939.530) = 153.920 → −3.796.320 + 153.920 = −3.642.400 và 15.470.880 + 153.920 = 15.624.800 ✓.

### Kịch bản B — Đại lý E có hạn mức (ngày ④ 04–06/11; C1, C3, C5 → C8)

**Dữ liệu vào:** khách Đại lý E, nhóm Đại lý, mẫu "Nợ 30 ngày", **hạn mức 100.000.000** (K17) · dư nợ đầu: hóa đơn `00001540` (24 tủ 4N × 1.617.840 = 38.828.160 + VAT 3.882.816) còn nợ **42.710.976** (nạp trước làm dữ liệu nền) · đơn mới 24 × `LOCKER-6N`, niêm yết 2.230.000, giảm đại lý 16% (K15) · `po_no` = `E-1105`.

**Các bước bấm:**
1. `kinhdoanh@`: Báo giá mới cho Đại lý E, 24 `LOCKER-6N` → giá tự hiện → **Gửi khách** (M4) → **Tạo → Đơn bán hàng** → Submit.
2. Nhìn thông báo hạn mức: Submit qua.
3. `kinhdoanh@`: đơn bán → **Tạo → Giao hàng** (ngày 06/11) → **Gửi yêu cầu xuất**. `ketoan@`: mở phiếu → xem dư nợ, hạn mức → **Xác nhận đủ điều kiện xuất**.
4. `ketoan@`: (sau khi thủ kho ghi xuất, K3) phiếu giao → **Tạo → Hóa đơn bán hàng**.
5. **Thử vượt hạn mức** (Giả định, không có trong kịch bản): `kinhdoanh@` làm đơn thứ hai 24 × `LOCKER-6N` cùng ngày → Submit. Rồi `giamdoc@` mở đơn đó → Submit.

**Kết quả mong đợi (tính tay):**

| Mục | Phép tính | Số |
|---|---|---|
| Đơn giá đại lý | 2.230.000 × (1 − 16%) | 1.873.200 |
| Tiền hàng | 24 × 1.873.200 | 44.956.800 |
| VAT 10%; tổng | 44.956.800 × 10% = 4.495.680 | **49.452.480** (khớp BH2, BH7 kịch bản) |
| Dư nợ khi Submit đơn #1 | 42.710.976 + 49.452.480 | 92.163.456 |
| So hạn mức | 100.000.000 − 92.163.456 | còn 7.836.544 → **Submit qua**, không cần giám đốc (khớp K17, ngày ④ 06/11 07:30) |
| Hạn thanh toán hóa đơn | 06/11 + 30 ngày | 06/12 |
| Dư nợ khi Submit đơn #2 (thử) | 92.163.456 + 49.452.480 | 141.615.936 |
| So hạn mức (thử) | 141.615.936 − 100.000.000 | vượt **41.615.936** → `kinhdoanh@` **bị chặn**, `giamdoc@` Submit qua |

Sau bước 4: báo cáo Accounts Receivable lọc Đại lý E cho dư nợ **92.163.456** = 42.710.976 + 49.452.480 (khớp dòng BH8 ngày 06/11).

### Kịch bản C — Đơn 1, cọc rồi 70% sau nghiệm thu (ngày ④ 05/11 → ⑥ 13/11 → 03/12; C5, C7 → C9)

**Dữ liệu vào:** khách Trường THPT B, nhóm Dự án · 100 × `LOCKER-6N` giá 2.007.000 · mẫu "Cọc 30% – 70%" · cọc về 05/11 · giao 11/11 (72 tủ) và 12/11 (28 tủ) · nghiệm thu 13/11 · 70% về 03/12.

**Các bước bấm:** đơn bán (Submit) → `ketoan@` **Tạo → Thanh toán** cọc → `kinhdoanh@` hai phiếu giao nháp 72 và 28 → **Gửi yêu cầu xuất** → `ketoan@` **Xác nhận** (thấy `advance_paid` = 66.231.000) → (K3 ghi xuất) → ngày 13/11 `ketoan@` **Tạo → Hóa đơn bán hàng** từ đơn → **Tạo → Thanh toán** ngày 03/12.

**Kết quả mong đợi (tính tay):**

| Mục | Phép tính | Số |
|---|---|---|
| Tiền hàng; VAT; tổng | 100 × 2.007.000 = 200.700.000; × 10% = 20.070.000 | **220.770.000** (khớp BH2) |
| Cọc 30% | 220.770.000 × 30% | **66.231.000** (khớp KT3 05/11) |
| Hai phiếu giao | 72 + 28 | 100 (khớp BH14: 11/11 72 tủ, 12/11 28 tủ) |
| Hóa đơn 13/11: tổng; trừ cọc tự động | 220.770.000 − 66.231.000 | còn nợ **154.539.000** (khớp BH8 13/11) |
| Hạn thanh toán (giả định cận trên) | 13/11 + 30 ngày | 13/12 (kịch bản: 28/11–13/12) |
| Sau thanh toán 03/12 | 154.539.000 − 154.539.000 | **0**, trạng thái Paid |

---

## 6. Chỗ hở, Claude quyết

- Claude quyết (09/12): tách **duyệt báo giá** (C4, giám đốc) và **xác nhận thanh toán** (C7, kế toán) thành việc riêng — khác người với việc lập. Giám đốc duyệt khi vượt hạn mức là bước trong C7, không tách.
- Claude quyết (09/12): **phát hành** hóa đơn điện tử nằm ở K9 (H4, Lập 23/11); K1.C8 chỉ lập hóa đơn bán trong hệ thống.
- Claude quyết (09/12): bảo hành — K1 chỉ tiếp nhận; sửa nằm ở K2.C7 (làm lại); chi phí về K7 (lãi thực).

**Agent đề xuất (09/12) — chờ Claude rà** (đánh mã Đ để nhắc lại):

- **Đ1.** C2 không dùng `Lead`, `Opportunity`: báo giá nháp = ghi yêu cầu. Theo FIT-GAP (CRM bỏ); `BoChungTu.md` mục 5 dòng BH1 còn ghi `Lead`, `Opportunity` → lệch, nên sửa mục 5 sau.
- **Đ2.** Hạn khách mong muốn và ngày giao hứa lần 1 dùng chung một ô `ckklt_ngay_giao_hua` (không thêm trường). Mất dấu "khách muốn gì" khi KD hứa khác — chấp nhận vì demo gọn.
- **Đ3.** Thêm **Workflow "CKKLT Xuất hàng" trên `Delivery Note`** (KD gửi → kế toán xác nhận → [K3 thủ kho ghi xuất]), kèm `Custom DocPerm` write cho Accounts User và `Notification`. Lý do: dự án không có hạn mức nên máy không tự chặn "giao trước cọc"; xác nhận của kế toán hiện nằm ở tin Zalo. Tác động K3.C9: thủ kho chỉ ghi xuất phiếu ở trạng thái "Đã xác nhận xuất"; kế toán vắng thì xe không chạy — giống hiện trạng.
- **Đ4.** "Giám đốc duyệt vượt hạn mức" dùng cơ chế credit controller **có sẵn**, không tự xây. Hệ quả: máy kiểm lúc **xác nhận đơn** (Submit `Sales Order`, 05/11 trong kịch bản), không kiểm lại lúc xuất vì phiếu giao tạo từ đơn bỏ qua kiểm tra (`delivery_note.py:553-583`); kịch bản kiểm lúc xuất (06/11 07:30). Dư nợ có thể đổi giữa hai thời điểm → bước C7.2 kế toán vẫn xem lại.
- **Đ5.** Điều kiện **cọc** do kế toán đọc `advance_paid`, máy không tự chặn (tránh Code). Muốn chặn: Hướng phát triển.
- **Đ6.** `Property Setter` đặt `Sales Invoice.allocate_advances_automatically` mặc định = 1 để cọc tự trừ khi tạo hóa đơn; không có thì kế toán bấm tay "Get Advances".
- **Đ7.** Hồ sơ lãi đơn (`Project`) tự mở khi Submit đơn dự án / đơn gấp bằng hook (Code); 04/12 chạy bằng script. Phương án nhẹ hơn: nút **Tạo → Project** có sẵn (thêm một lần bấm cho kế toán). Cần K7 xác nhận vì K7.C5 ghi "máy tự tạo".
- **Đ8.** Hai trường `ckklt_phat_tre_pct_ngay`, `ckklt_phat_tre_tran_pct` trên `Sales Order` chỉ **ghi** điều khoản phạt (Giả định K14: 0,1%/ngày, tối đa 5%), chưa tự tính.
- **Đ9.** Không khóa quyền sửa `credit_limits` riêng cho giám đốc (cần Property Setter permlevel + `Custom DocPerm`); thay bằng lịch sử sửa của `Customer` (`track_changes`). Đổi hạn mức do giám đốc đặt giữ ở mức quy ước.
- **Đ10.** Số hợp đồng / số phiếu đặt hàng của khách ghi vào `po_no` có sẵn; hợp đồng ký là tệp đính kèm, **không bắt buộc** đính kèm khi Submit.
- **Đ11.** C10 dùng báo cáo Accounts Receivable thay sổ Excel KD (BH8); BH9 bằng `Process Statement Of Accounts`, đại lý ký ngoài hệ thống. Chênh lệch "do thời điểm" chỉ hết khi kế toán lập hóa đơn ngay sau giao.
- **Đ12.** C11 thêm `ckklt_hoa_don`, `ckklt_ngay_hoa_don` trên `Warranty Claim` (theo FIT-GAP), cho KD quyền tạo, báo quản đốc bằng `Notification`. Hạn bảo hành do KD đọc ngày hóa đơn rồi cộng 12 tháng — chưa tự tính.
- **Đ13.** BH4 (hỏi tải / ngày giao): không tạo chứng từ; KD tự xem `projected_qty` trên báo giá và báo cáo phần trống của K2.C1. Phụ thuộc K2.C1 và K3.C6 (chưa làm) — đến khi đó KD vẫn hỏi quản đốc và đơn gấp vẫn tick tay.
- **Đ14.** Số nghiệm thu dùng giá thành đầy đủ **hiện có trong máy** (1.939.530) thay số kịch bản gốc (885.910) — chênh 153.920 đ trên Đơn 3 đã giải thích ở mục 5.
- **Đ15.** Chỗ lệch so với MVP 04/12 (cần làm thêm cho K1): Workflow `Delivery Note`, `Custom DocPerm`, `Notification` (Đ3) · 2 trường phạt trễ (Đ8) · Property Setter cọc tự trừ (Đ6) · Stock Settings giữ hàng · hook tự mở `Project` (Đ7) · 3 trường và quyền `Warranty Claim` · 2 `Payment Terms Template` + hạn mức Đại lý E · mẫu thuế `is_default`. Chỗ MVP đã làm khác thiết kế K7: phụ phí là **một dòng riêng** `PHU-PHI-DON-GAP` (SL 1) chứ không phải `margin_type`; kịch bản BH2 ghi dòng phụ phí SL 80 × 240.840 — cùng 19.267.200.

**Mâu thuẫn / cần Lập quyết:**

- **M1.** ① C4 ghi "duyệt báo giá đơn gấp / **đại lý / dự án**", nhưng K7 ① (Lập duyệt), kịch bản (Đại lý E không qua giám đốc; Đơn 1 giám đốc ký ở hợp đồng 05/11, không ở báo giá 03/11) và MVP chỉ bắt giám đốc duyệt **đơn gấp**. Đề xuất: sửa ① C4 thành "đơn gấp"; đại lý, dự án thường dùng bảng giá đã duyệt (Pricing Rule), giám đốc ký hợp đồng dự án trên giấy rồi KD đính kèm scan vào đơn.
- **M2.** Mục 0 dòng "Nhận K9: số + ngày hóa đơn điện tử; **tiền về**": K9 ① không có việc con nào đưa "tiền về" sang K1; thiết kế này kế toán ghi tiền thẳng ở K1.C9 (`Payment Entry`). Đề xuất bỏ "tiền về" khỏi dòng Nhận K9; nếu MISA cần phiếu thu thì K9 xuất Excel (chiều Giao K9).
- **M3.** Báo giá **lẻ**: kịch bản BH2 (L1, ngày ①) áp niêm yết, không giảm; MVP có `Pricing Rule` lẻ −4% (K7 C3, G3 — bình quân thực trả ~96%, Giả định BoChungTu mục 7 dòng 12) → hệ thống tự giảm 4% mọi đơn lẻ, lệch kịch bản. Chọn: giữ −4% (đúng bình quân) hay bỏ rule lẻ (đúng từng đơn kịch bản)? Kịch bản chấp nhận ở mục 5 tránh đơn lẻ.
- **M4.** (Gom từ mục 2 C3) Đơn thường vẫn phải bấm **Duyệt (đơn thường)** một lần trong Workflow MVP — người thật không có bước này. Nếu Lập muốn bỏ: cho đơn thường tự sang "Đã duyệt" khi Lưu (cần Code nhỏ) hoặc đổi Workflow chỉ áp khi `ckklt_don_gap`.
- **Claude rà 09/12 — quyết M1–M4 + các Agent đề xuất:**
  - M1 → sửa ① C4 thành "Duyệt báo giá đơn gấp" (khớp K7 ① Lập duyệt 09/11, kịch bản, MVP). Đại lý / dự án theo bảng giá kênh, giám đốc ký ở hợp đồng (C5), không duyệt báo giá.
  - M2 → bỏ "tiền về" khỏi dòng Nhận K9 ở mục 0; tiền về ghi ở K1.C9.
  - M3 → G3 ghi "thực trả **bình quân** ~96% niêm yết" (khách mua nhiều được bớt) — không phải giảm 4% mọi đơn lẻ. Quyết: đơn lẻ mặc định niêm yết (khớp kịch bản BH2);
    `Pricing Rule` lẻ −4% chỉ áp khi số lượng ≥ 5 tủ (`min_qty`) — **Giả định G52**: "mua nhiều" ≈ từ 5 tủ, gần gấp đôi bình quân ~3 tủ/đơn lẻ (`BucTranh_DoanhNghiep.md` dòng Kênh). Sửa cấu hình MVP ở bước triển khai.
  - M4 → không thêm bước duyệt cho đơn thường: hành động Workflow của đơn thường đặt tên **"Gửi khách"** = đúng bước thật C3.5 (KD gửi báo giá) — không phải bước thừa.
  - Đ3 (Workflow xuất hàng trên `Delivery Note`), Đ4 (giám đốc vượt hạn mức qua `credit_controller` có sẵn), Đ6, Đ14: **đồng ý** — đều dùng cái có sẵn / đúng việc thật.
  - Đ7 (hook tự tạo `Project` khi chốt đơn dự án / gấp): đồng ý, xác nhận lại khi rà K7 (lãi thực).

**Hướng phát triển** (không làm trong đợt này): tự tính phạt trễ từ hai trường K14 · tự tính hạn bảo hành · chặn Submit đơn dự án khi chưa đính kèm hợp đồng · tự chặn xuất theo cọc · khóa quyền sửa hạn mức chỉ giám đốc · nhắc đến hạn thu 70% bằng `Notification` "Days Before" · nhắc nợ đại lý (`Dunning`) · tự xét "đơn gấp" khi K2 có báo cáo phần trống.
  - (từ K3 M4, 09/12) K1.C1: khách đại lý / dự án giao tận nơi phải có **địa chỉ giao** (`Address`) — `Delivery Stop` bắt buộc địa chỉ.
