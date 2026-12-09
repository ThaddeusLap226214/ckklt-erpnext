# Kịch bản vận hành tháng 11/2026 — CKKLT (hiện trạng, chưa có hệ thống mới)

Phần của bộ chứng từ hiện trạng ([BoChungTu.md](BoChungTu.md) là file chính; [TruongDuLieu.md](TruongDuLieu.md) là danh sách trường dữ liệu). File này là **mức 3**: giấy tờ điền số thật, theo từng loại ngày.

## Cách đọc

- Tháng 11/2026 có **25 ngày làm việc** (Thứ Hai–Thứ Bảy; nghỉ Chủ nhật 01, 08, 15, 22, 29; không có ngày lễ trong tháng). Tuần đánh số theo kế hoạch xưởng: tuần 45 = 02–07/11, tuần 46 = 09–14/11, tuần 47 = 16–21/11, tuần 48 = 23–28/11, tuần 49 = 30/11–05/12.
- Mười loại ngày, **mỗi loại viết một lần** (dòng thời gian theo giờ). Mỗi giấy tờ **chỉ điền đầy đủ một lần**, ở loại ngày đầu tiên nó xuất hiện (thứ tự ①→⑩ trong file này); lần sau chỉ ghi "khác số ở đâu".
- Mã giấy tờ (BH1, SX2, KHO1…) theo bảng mức 1 trong [BoChungTu.md](BoChungTu.md) mục 2. Tên viết tắt: KD = kinh doanh (4 người: P, Q, R, S); LSX = lệnh sản xuất; K1 = kế hoạch sản xuất tuần.
- Nhãn số: `Nguồn [n]` = nguồn trong [NguonThamKhao.md](../BucTranh_DoanhNghiep/NguonThamKhao.md) mục A (và [88]–[94] ở [BoChungTu.md](BoChungTu.md) mục 8); `Giả định Gn` = mục B của file đó; `Giả định Kn` = giả định riêng của kịch bản (bảng dưới). Số tính từ ít nhất một giả định là Giả định. Ngày giờ, số giấy, tên người trong mẫu là **ví dụ minh họa** (Giả định G30), không phải số liệu thật.
- Đối tác dùng tên trung tính: Trường THPT B, Nhà máy C, Bệnh viện D, Đại lý E, NCC Thép tấm A, NCC Phụ kiện B, NCC Sơn và vật tư hàn C.
- **Lưu ý 27/10:** mô hình chạy lại (bỏ IT thuê ngoài) → chi phí chuyển đổi 883.740 đ/tủ quy đổi; bảng lãi Đơn 1–3 trong file này **giữ 885.910** (lãi mỗi đơn chỉ cao hơn ≤ ~0,33 tr: Đơn 3 +173.600, Đơn 2 +329.840, Đơn 1 +217.000). Báo cáo tháng ⑧ đã cập nhật tiền dư 97,4.

### Giả định riêng của kịch bản (K)

| Mã | Giả định | Căn cứ |
|---|---|---|
| K1 | Tồn thành phẩm cuối 31/10: 6N **92** · 4N 50 · 3N 33 · 6V 22 · 1T 13 · 2K 10 = **220** tủ | Giả định G24 (~220 tủ), G28 (tuần mẫu 110/60/40/27/15) + phép tính: tồn = 5/6 tuần sản lượng làm sẵn, 6N 110 × 5/6 = 91,7 |
| K2 | Bán thường 6N = 110 tủ/tuần (lẻ, đại lý, dự án nhỏ); **Đơn 1 (100 tủ) và Đơn 3 (80 tủ) là hai đơn dự án lấy từ kho nằm ngoài mức thường** | Giả định G28; hai đơn lớn trong một tháng nhiều hơn bình quân (G4: dự án lấy từ kho ≈ 20% sản lượng) |
| K3 | Đột, chấn, sơn (ca 1 + ca 2) còn trống ≥ 30% ≈ **16 tủ/ngày** để làm bán thành phẩm thêm | Giả định G6, G31 (chưa bấm giờ; 30% × 52,5 ≈ 16) |
| K4 | Năng suất khi tăng ca ở nút hàn MIG: 3 máy × 60 phút × 85% ÷ 21 phút/tủ = **7,29 tủ 6N/giờ**; lắp ráp 4 bàn × 60 × 85% ÷ 28 = 7,29 | Giả định G6 (phút/tủ), 85% = hệ số ca hiệu dụng G6 |
| K5 | Tổ tăng ca **10 người** (3 hàn MIG + 2 hàn điểm + 1 mài + 4 lắp ráp) | Giả định G16, G31 |
| K6 | **Xe tải 2,5 t của công ty + 1 lái xe lương cứng** (10 tr/tháng, trong 47 người); xe công ty 2,5 chuyến/ngày, 24 tủ/chuyến, bình quân dùng 2,2 chuyến/ngày (52,5 ÷ 24); **vượt thì thuê xe ngoài 3.000.000 đ/chuyến** (trọn gói xe + tài xế) | Giả định G20, G21; chưa có báo giá xe |
| K7 | Phụ phí gấp **12%** trên giá dự án cho hạn 2 tuần (giám đốc quyết định); **15%** là phương án so sánh cho hạn dưới 10 ngày | Giả định (định hướng của giám đốc: 8–10% cho hạn 3 tuần, hạn 2 tuần cao hơn — BucTranh mục 7) |
| K8 | VAT 10% (có thể 8%); tăng ca **76.000 đ/giờ** (= 10,5 tr ÷ 208 giờ × 150% = 75.721, làm tròn) | Hệ số 150% ngày thường: Nguồn [51]; 208 giờ = 26 ngày × 8 (Giả định G13) |
| K9 | Lương tháng chia 26 ngày × ngày công; ăn ca 25.000 đ × ngày công; người lao động đóng 10,5% | Giả định G13, G15; 10,5% phía người lao động = 8% + 1,5% + 1% (Giả định; phía doanh nghiệp 21,5% là Nguồn [56]) |
| K10 | Phôi thép 6N: hông 4,211 kg · lưng 3,543 · khay 0,956 · cánh 0,579; tổng 22,13 kg × 1,02 hao = 22,57 kg/tủ; 2K: 4,271 · 3,543 · 0,969 · 1,717 | Giả định G7 + phép tính (diện tích phôi × 4,71 kg/m²) |
| K11 | Chu kỳ bảo trì, báo hỏng, lỗi sơn, bảo hành ở loại ngày ⑩ là ví dụ; chưa có số liệu thật về tần suất | Giả định G30 |
| K12 | **Chính sách tồn thép phôi** (quyết định 26/10/2026): kho giữ **tồn đầu tuần ≈ mức sản xuất tối đa kể cả tăng ca** = 315 × 1,31 = 412,65 tủ quy đổi/tuần × 22,57 kg/tủ ≈ **9.314 kg** (≈ 213 tr chưa VAT ở 22.900 đ/kg); **đề nghị mua thứ Hai tuần n = đúng lượng thép đã xuất tuần n−1** (cộng các dòng `Xuat`), hàng về T6 tuần n nên tồn đầu tuần giữ phẳng quanh mức này; quản đốc chỉ báo nhu cầu, thủ kho + kế toán tính và đặt, giám đốc "ok"; đơn dự án lớn (như Đơn 2) đặt riêng, **ngoài** mức tồn | Giả định G5 (315 = 52,5 × 6), G31 (tăng ca +31%), K10 (22,57 kg/tủ 6N lấy làm đại diện, G4), G8 (22.900 đ/kg) + phép tính: 412,65 × 22,57 = 9.313,6; 9.314 × 22.900 = 213,3 tr |
| K13 | **Dòng công nợ ổn định** để dựng QL1: số dư phải thu đầu tuần = cuối tuần = 1.538,1 tr (904,8 đại lý + 633,3 dự án); tiền thu từ công nợ trong tuần = phát sinh trong tuần = doanh thu tuần ≈ **603 tr** (chia đại lý/dự án theo tỷ trọng số dư: 354,7 và 248,3) | Giả định G22 (số dư), G1, G5 + phép tính: 2.614 ÷ 26 × 6 = 603,2; 603 × 904,8 ÷ 1.538,1 = 354,7. Bỏ qua VAT và khách lẻ trả ngay |
| K14 | **Phạt trễ hợp đồng dự án** (Đơn 1, 2, 3): **0,1%/ngày** trên giá trị phần giao trễ (chưa VAT), **tối đa 5%** giá trị phần đó. Bản hợp đồng ký là **giấy** (scan đính kèm); điều khoản số liệu (giá, SL, ngày giao từng đợt, mốc thanh toán, mức phạt, trần phạt) cần **số hóa** thành trường dữ liệu | Giả định (mức do người dựng kịch bản chọn, chưa có nguồn thị trường) |
| K15 | **Chiết khấu đại lý 16% cho mọi mẫu** (giám đốc điều chỉnh, thay 20%): giá đại lý = niêm yết CKKLT × 0,84; 6N 2.230.000 × 0,84 = **1.873.200** đ/tủ; 4N 1.926.000 × 0,84 = **1.617.840**; 3N 1.859.000 × 0,84 = **1.561.560**. Giám đốc **biết** đơn đại lý 6N vẫn lỗ nhẹ sau phân bổ chi phí cố định (≈ −3,6%) nhưng **chấp nhận có chủ đích** vì **lãi góp** dương (+817.656 đ/tủ) và giữ đại lý, giữ sản lượng | Giả định G3 điều chỉnh + phép tính: 1.873.200 − 1.055.544 = 817.656; chưa chạy lại mô hình giá bình quân (G1) |
| K16 | **Giám đốc có bảng Excel giá thành – lãi theo mẫu × kênh** (lẻ, đại lý, dự án): đơn thường báo giá theo bảng, không phải tính lại | Mô tả của người dùng 26/10/2026 (GhiChu_Duyet, ngày ④); chưa có file thật |
| K17 | **Hạn mức công nợ Đại lý E = 100.000.000 đ** (giám đốc đặt, ghi ở ND1); dư nợ tính theo hóa đơn chưa thu. Dư nợ trong tháng: 06/11 = 42.710.976 (`00001540`) + 49.452.480 (`00001631`) = 92.163.456; 20/11 = 49.452.480 + 41.225.184 = 90.677.664 (sau khi `00001540` thu 18/11); 28/11 = 90.677.664 + 3.435.432 = 94.113.096. Cả ba mốc **≤ hạn mức** nên kế toán xác nhận được, không cần giám đốc duyệt | Giả định (mức hạn mức do người dựng kịch bản chọn, chưa có hợp đồng đại lý) + phép tính từ số đã duyệt (K15, BH9) |
| K18 | **Quy tắc xuất kho từng đợt** (hiện trạng hợp lý): **KD phụ trách** đơn yêu cầu xuất (BH14, nhóm Zalo "Kho – Giao hàng") theo hợp đồng/đơn và báo khách lịch giao · **Kế toán xác nhận điều kiện thanh toán** trước khi cho xuất (dự án: đã nhận cọc đúng hợp đồng · đại lý: còn trong hạn mức K17 · lẻ: đã chuyển khoản hoặc thu khi giao) · **vượt hạn mức hoặc giao trước khi nhận cọc → giám đốc duyệt** trong nhóm Zalo · **quản đốc xác nhận hàng làm theo đơn đã đủ** (nhập kho thành phẩm đủ số đợt) trước khi KD hẹn ngày giao · **thủ kho** soạn, lập 02-VT, ghi xuất Excel · **lái xe** nhận lịch chuyến (BH12) · **khách** ký biên bản · **kế toán** xuất hóa đơn sau nghiệm thu, theo dõi thu 70% | Mô tả của người dùng 26/10/2026 (GhiChu_Duyet, ngày ⑥); ví dụ giờ và số phiếu là Giả định G30 |
| K19 | **Quản đốc chỉnh kế hoạch tuần trước, tăng ca sau** (Đơn 3): dồn **40 tủ 6N** vào phần làm sẵn tuần 47–48 (tuần 47 +20, tuần 48 +20), bớt 4N −15 · 3N −12 · 6V −8 · 1T −5; tồn bốn mẫu này 118 → ~78 tủ ≈ 3,3 ngày bán (bán ~24 tủ/ngày = (60 + 40 + 27 + 15) ÷ 6 = 23,7); tải hàn MIG tăng ~1%, trong dự phòng 8% (phép tính ở ⑦); phần còn thiếu **18 tủ** mới tăng ca; sau Đơn 3 bù lại 40 tủ bốn mẫu kia ở tuần 49–50 | Giả định G6 (phút MIG: 6N 21; bốn mẫu kia bình quân ~18, chưa bấm giờ), G28 (tuần mẫu) + phép tính |
| K20 | **Lương trả ngày 15 tháng sau** (thay ngày 10; quyết định 26/10/2026): giữ chân thợ, tránh nghỉ đột ngột ngay sau khi nhận lương. Bảng công chốt đầu tháng, bảng lương làm xong 03–05/12 rồi **chờ giám đốc ký và chuyển khoản T3 15/12**. Hệ quả: tại một ngày bình thường, lương và bảo hiểm chưa trả = **30 ngày lương ≈ 686,8 tr** (bản cũ ghi 572 tr) | Giả định (căn cứ: lý do giữ chân thợ do người dùng nêu; số tiền: phép tính của `giam_doc_nhin_dn.py`, bản in `kq_giam_doc_nhin_dn.md` mục B) |
| K21 | **MISA nhập khẩu từ Excel theo mẫu**: kế toán **không gõ tay toàn bộ**; chuẩn hóa file Excel (bảng công, phiếu nhập, bảng tổng hợp xuất vật tư) theo mẫu của MISA rồi nhập khẩu; mã vật tư/khách phải khớp danh mục MISA (ND4) | Nguồn [95] (AMIS Kế toán, chưa mở trang); **MISA SME có chức năng nhập khẩu từ Excel — Giả định, chưa kiểm chứng bản đang dùng** |

## Lịch tháng 11/2026

Mọi ngày làm việc đều có nền ① (ngày thường); các mã khác là sự kiện cộng thêm.

| Tuần | T2 | T3 | T4 | T5 | T6 | T7 |
|---|---|---|---|---|---|---|
| 45 | 02 **②** | 03 ① ④ | 04 ① ④ | 05 ① ④ ⑤ | 06 ① ④ ⑤ lặp | 07 **③** |
| 46 | 09 **②** | 10 **⑤** | 11 **⑥** | 12 ⑥ ⑩ | 13 ⑥ (nghiệm thu) | 14 **③** ⑩ |
| 47 | 16 ② ⑩ | 17 **⑦** | 18 ⑦ | 19 ⑦ | 20 ⑦ | 21 ③ ⑦ |
| 48 | 23 **②** ⑩ | 24 ① ⑩ | 25 ⑩ | 26 ⑩ | 27 **⑥** | 28 ③ ⑥ |
| 49 | 30 ② ⑧ | 01/12 ⑧ | 02/12 ⑧ | 03/12 ⑥ ⑧ | 04/12 ⑧ | 05/12 ③ ⑧ (họp tổng kết tháng 11) |
| 50 | 07/12 ⑧ | 08/12 ⑧ | 09/12 ⑧ | 10/12 ⑧ | | |
| 51 | 14/12 | 15/12 ⑧ (trả lương) | | | | |
| 53 | 28/12 **⑨** (gửi mẫu báo cáo quý) | 29/12 | 30/12 | 31/12 ⑧ ⑨ ⑨b (kiểm kê năm) | 01/01 nghỉ Tết | 02/01 ③ |
| 1/2027 | 04/01 ② ⑧ ⑨ | 05/01 ⑧ ⑨ | 06/01 ⑧ ⑨ | 07/01 ⑧ ⑨ | 08/01 ⑧ ⑨ (báo cáo tháng 12, báo cáo quý) | 09/01 ③ ⑧ (họp tháng 12) — **CN 10/01 ⑨ ⑨b** (họp quý, năm) |

| Loại ngày | Mã | Ví dụ viết trong file | Lặp ở các ngày |
|---|---|---|---|
| Ngày thường | ① | T3 03/11 | Mọi ngày làm việc (25 ngày) |
| Thứ Hai đầu tuần | ② | T2 02/11 | 02, 09, 16, 23, 30/11 |
| Thứ Bảy cuối tuần | ③ | T7 07/11 | 07, 14, 21, 28/11, 05/12 |
| Nhận đơn, ký kết | ④ | 03–06/11 | Mỗi đơn dự án/đại lý mới (Đơn 3: 17–18/11 viết ở ⑦) |
| Nhận vật liệu | ⑤ | T3 10/11 | Thép tuần ~1 chuyến/tuần, nhập kho T6 (06/11 = đơn tuần `DH-26/1102-01`, ghi "⑤ lặp"; các T6 khác lặp cùng cách); đơn bổ sung 21/11 (viết ở ⑦); phụ kiện tháng 1 lần. **Mọi đơn mua đều có ngày nhập kho** |
| Giao hàng lớn | ⑥ | 11–12/11; 28/11 | Đơn 1: 11–12/11; Đơn 2: 27–28/11, 03/12; Đơn 3: 01–02/12 (viết ở ⑦) |
| Đơn gấp, tăng ca | ⑦ | 17–21/11 (giao 01–02/12) | Một lần trong tháng |
| Cuối tháng, đầu tháng sau | ⑧ | 30/11 → 15/12 (họp tổng kết tháng **T7 05/12**) | Mỗi tháng; họp tổng kết vào **T7 đầu tiên của tháng sau**, khi đã có kiểm kê, bảng công (tháng 12/2026: T7 09/01 vì 01/01 nghỉ, 02/01 chưa có số) |
| Cuối quý | ⑨ | 28/12/2026 → cuối 01/2027 (họp **CN 10/01/2027**) | Mỗi quý; họp vào **CN ngay sau họp tổng kết tháng cuối quý** |
| Cuối năm | ⑨b | chỉ mô tả (31/12 kiểm kê, CN 10/01 chiều họp năm → 31/03/2027) | Mỗi năm, nối sau ⑨ quý IV |
| Khi phát sinh | ⑩ | rải trong tháng (7 sự kiện) | Ngẫu nhiên |

---

## 0. Dữ liệu nền dùng trong tháng (ND1–ND6)

Mức 3 của dữ liệu nền: một dòng thật cho mỗi danh mục (các giấy tờ phía sau tra cứu vào đây).

**ND1 Khách hàng**

| Mã KH | Tên | Loại / kênh | Liên hệ | Hạn thanh toán | Hạn mức công nợ | Ghi chú |
|---|---|---|---|---|---|---|
| KH-D007 | Trường THPT B | Trường học / dự án | Thầy phụ trách thiết bị | Cọc 30%, 70% sau nghiệm thu 15–30 ngày | — (dự án: điều kiện xuất là đã nhận cọc) | KD P giữ |
| KH-D011 | Nhà máy C | Khu công nghiệp / dự án | Hành chính nhà máy | Cọc 30%, 70% sau nghiệm thu | — (như trên) | KD Q giữ |
| KH-D012 | Bệnh viện D | Bệnh viện / dự án | Phòng vật tư | Cọc 30%, 70% sau nghiệm thu | — (như trên) | KD Q giữ; mới 17/11 |
| KH-A003 | Đại lý E | Đại lý | Chủ đại lý | Nợ 30 ngày, giảm 16% mọi mẫu (K15) | **100.000.000 đ** (Giả định K17; giám đốc đặt) | KD R giữ |
| KH-L231 | Phòng gym Z | Lẻ | Anh chủ | Trả trước khi giao | — (trả trước / thu khi giao) | mới 03/11 |

**ND2 Nhà cung cấp**

| Mã NCC | Tên | Hàng | Giao | Hạn trả |
|---|---|---|---|---|
| NCC-001 | NCC Thép tấm A | Phôi thép SPCC 0,6 mm cắt đúng khổ | 3–5 ngày, tối đa 7 | 11 ngày sau hóa đơn |
| NCC-002 | NCC Phụ kiện B | Khóa, bản lề, suốt treo | 3–5 ngày | 30 ngày |
| NCC-003 | NCC Sơn và vật tư hàn C | Bột sơn, dây hàn, hóa chất | 3–5 ngày (màu pha: 7–10) | 30 ngày |
| NCC-009 | Hãng xe thuê ngoài | Xe tải 2,5 t theo chuyến | Trong ngày/trước 1 ngày | Sau chuyến |

**ND3 Mẫu tủ, định mức vật tư, bản vẽ** (hai mẫu đào sâu)

| Mục | `LOCKER-6N` (6 ngăn) | `LOCKER-2K` (2 khoang) |
|---|---|---|
| Kích thước, thép | W378 × D450 × H1830 mm, SPCC 0,6 mm (Nguồn [1]) | W378 × D457 × H1830 mm, 0,6 mm (Nguồn [5]) |
| Niêm yết CKKLT | 2.230.000 đ (Giả định G1, G2) | 1.720.000 đ (Giả định G2) |
| 4 cỡ phôi / tủ | hông 492,6×1815 (2) · lưng 414,4×1815 (1) · khay 409,6×495,4 (7) · cánh 377,6×325,6 (6) | hông 499,6×1815 (2) · lưng 414,4×1815 (1, **trùng cỡ lưng 6N**) · khay 409,6×502,4 (5) · cánh 387,6×940,6 (2) |
| Thép mua / tủ | 22,57 kg (K10) | 20,58 kg (K10) |
| Phụ kiện / tủ | khóa 6 · bản lề 12 · tai khóa 6 · chân 4 · đinh rút 36 · nhãn 6; bột sơn 1,2 kg | khóa 2 · suốt treo 2 · bản lề 6 · tai khóa 2 · chân 4 · đinh rút 16 · nhãn 2; bột sơn ~1,1 kg |
| Vật tư / tủ | 1.055.544 đ (Giả định G7) | 751.000 đ (Giả định G7) |
| Phút / tủ | cắt 2 · đột 16 · chấn 24 · hàn điểm 13 · MIG 21 · sơn 17 · lắp 28 (Giả định G6) | hàn điểm 11 · MIG 16 (hệ số 0,76 — G9) |
| Bản vẽ | `BV-6N-r03.pdf`, chương trình đột `CNC-6N-r03` (máy kỹ thuật) | `BV-2K-r01.pdf`, `CNC-2K-r01` |

Bốn mẫu còn lại (4N, 3N, 6V, 1T) **chưa bóc phôi chi tiết** (định mức nội suy — Giả định G7), nên các bảng kê phôi dưới đây chỉ có 6N và 2K đầy đủ.

**ND4 Vật tư** (sheet `DanhMuc` của Excel kho)

| Mã | Tên | ĐVT | Đơn giá |
|---|---|---|---|
| VT-6N-HONG | Phôi hông 6N 492,6×1815 | cái (4,211 kg) | 22.900 đ/kg (Giả định G8) |
| VT-KHOA | Khóa locker tay nắm, 2 chìa | bộ | 45.000 đ (Nguồn [23]) |
| VT-BOTSON-GS | Bột sơn tĩnh điện ghi sáng, thùng 25 kg | thùng | 1.750.000 đ (70.000 đ/kg — Nguồn [25] + phép tính) |
| VT-DAYHAN | Dây hàn MIG 0,8 mm, cuộn 15 kg | cuộn | 1.170.000 đ (78.000 đ/kg — Nguồn [28] + phép tính) |

**ND5 Máy và trạm**

| Trạm | Số máy | Phút khả dụng/ca | Tải | Ghi chú |
|---|---|---|---|---|
| Hàn MIG | 3 | 1.173 − 30 cố định = 1.143 | 92% (Giả định G6) | Nút thắt |
| Chấn CNC 30 t số 2 | máy `MC-CH30-02` | — | — | Nguyên giá 450 tr, khấu hao 10 năm (Giả định G10, G12) |

**ND6 Nhân viên**

| Mã | Vai trò | Ca | Lương hợp đồng | Mã chấm công |
|---|---|---|---|---|
| NV-014 | Thợ CNC (Thợ A) | 1 | 11.500.000 | vân tay 014 |
| NV-022 | Thợ hàn MIG (Thợ B) | 1 | 420.000 đ/ngày | vân tay 022 |
| NV-038 | Thợ CNC, phụ trách ca 2 (Thợ C) | 2 | 7.906.250 + 1.500.000 phụ cấp | vân tay 038 |

---

## ① Ngày thường — T3 03/11/2026

Họp đầu ngày 5 phút; sản xuất theo lệnh tuần và việc ngày trên bảng trắng; lĩnh phôi, phụ kiện hằng ngày; ~5 đơn lẻ; giao đơn thường; theo dõi công đoạn; sổ giao ca; báo cáo tồn cuối ngày; chấm công. Hôm nay cũng là ngày KD nhận hai yêu cầu dự án (09:20 và 10:20) — xem ④.

### Dòng thời gian

| Giờ | Ai | Làm gì | Giấy lập / chuyển / kiểm |
|---|---|---|---|
| 07:25 | Bảo vệ | Mở cổng | — |
| 07:30 | 40 người (ca 1 + gián tiếp; bảo vệ ca ngày đã vào) | Quét vân tay/khuôn mặt vào ca | **NS2** (máy chấm công) |
| 07:40 | Quản đốc | Đọc sổ giao ca ca 2 tối 02/11; xem bảng trắng (kế hoạch tuần 45; bảng việc ngày 03/11 quản đốc/tổ trưởng viết lúc 07:35 theo khuôn của ②) | Đọc **SX5**, **SX10**; kiểm: sản lượng ca 2 có đúng bảng trắng không (đọc bằng mắt) |
| 07:42 | Quản đốc, tổ trưởng ca 1, thợ từng máy | **Họp đầu ngày 5 phút** trước bảng trắng: quản đốc/tổ trưởng giao tên việc cho thợ từng máy (đột: 6N, 4N…; thợ CNC đủ trình độ tự chọn chương trình, bấm máy); chỉnh bảng việc ngày nếu thiếu người, hỏng máy | **SX10** (không giấy mới); kiểm: tổ trưởng theo dõi tại máy, việc ngày đã ghi sẵn trên bảng |
| 07:45 | Thủ kho | Mở Excel nhập–xuất–tồn (file lưu theo ngày: tồn đầu hôm nay = tồn cuối hôm qua ở sheet `Ton`) | **KHO3** |
| 07:50 | Quản đốc → thủ kho | **Lĩnh phôi hằng ngày** cho trạm đầu (cắt, đột) theo việc ngày; lĩnh phụ kiện cho bàn lắp theo số tủ lắp trong ngày. Các khâu sau lấy từ bãi bán thành phẩm giữa các máy | **SX3** (điền ở ②, hôm nay khác số: xem KHO2) |
| 08:00 | Thợ từng khâu | Làm đúng việc ngày được giao ở họp 07:42; ghi **SX4** (phiếu đi kèm) mỗi khi xong mẻ | **SX4**; kiểm: quản đốc thu cuối ca |
| 08:40 | KD P | Khách lẻ L1 (Phòng gym Z): 3 tủ 6V; P phụ trách đơn, chốt xong **yêu cầu xuất** bằng tin báo xuất hàng vào nhóm Zalo "Kho – Giao hàng" (thủ kho, lái xe, kế toán, quản đốc, giám đốc cùng thấy) và báo khách lịch giao (chuyến 10:30) | **BH1** → **BH2** → **BH3** → **BH14** |
| 09:20 | KD P | Yêu cầu dự án Trường THPT B | xem ④ |
| 09:40 | Khách L1 | Chuyển khoản trước khi giao | **KT3** (app ngân hàng) |
| 09:45 | Kế toán | **Xác nhận điều kiện thanh toán** L1 trong nhóm Zalo: đã nhận 7.359.000 → đủ điều kiện xuất (khách lẻ trả trước, không cần giám đốc duyệt); thủ kho thấy tin | KT3, BH14 (trả lời trong nhóm) |
| 09:50 | KD P | Khách L2 (Văn phòng Y): 3 tủ 4N, thu khi nhận; P báo xuất hàng (ghi "thu khi giao"); kế toán xác nhận điều kiện | BH1 → BH2 → BH3 → BH14 |
| 10:20 | KD Q | Yêu cầu dự án Nhà máy C | xem ④ |
| 10:30 | Thủ kho + lái xe | Thủ kho (sau tin BH14 và xác nhận của kế toán) soạn, ghi xuất 3 tủ 6V vào sheet thành phẩm, lập phiếu xuất và lịch chuyến; lái xe nhận chuyến 1, giao L1; khách ký biên bản | **BH5** (02-VT), **KHO3**, **BH12**, **BH6** (khách ký 10:42) |
| 11:10 | KD R | Khách L3 (Siêu thị M): 4 tủ 6N, tự lấy tại kho 13:00; R báo xuất hàng và báo khách giờ lấy; kế toán xác nhận đã nhận chuyển khoản 12:30 (12:35 trong nhóm); thủ kho soạn, khách ký nhận | BH1 → BH2 → BH3 → BH14 → KT3 → BH5 → BH6 |
| 13:30 | KD S | Khách L4 (Công ty N): 2 tủ 3N, thu khi nhận; S báo xuất hàng và ghi "thu khi giao"; kế toán xác nhận điều kiện "thu khi giao" (khách lẻ, giá trị nhỏ — không cần giám đốc) | BH1 → BH2 → BH3 → BH14 |
| 14:30 | Lái xe | Chuyến 2: giao L2 + L4 (5 tủ) theo lịch chuyến thủ kho đã lập; khách ký, thu chuyển khoản khi nhận (14:50, 15:05) — lái xe báo kế toán | BH5, BH6, BH12 |
| 15:20 | KD P | Khách L5 (anh K) mua 3 tủ 1T tại phòng trưng bày tầng 1, **trả tiền mặt 15:50**; P báo xuất hàng; kế toán lập phiếu thu, giám đốc (thủ quỹ) nhận tiền vào két rồi thủ kho xuất cho khách mang đi | BH14, **KT1** (01-TT), BH5 |
| 16:00 | Quản đốc | Thu phiếu đi kèm, chép vào sổ tay; thủ kho đếm tồn | SX4 → sổ tay quản đốc |
| 16:25 | Tổ trưởng ca 1 | Bàn giao ca 2 (sổ giao ca); 7 thợ ca 2 + bảo vệ ca chiều tối quét vào | **SX5**, NS2 |
| 16:30 | Kế toán | Xuất 5 hóa đơn điện tử trên MISA; ghi giấy báo Có | **BH7**, KT3 → MISA |
| 16:45 | Thủ kho | Ghi dòng xuất vật tư theo phiếu lĩnh ngày (gộp các phiếu trong ngày); sau 17:00 nhập kho thành phẩm | **KHO2**, **SX9**, KHO3 |
| 17:15 | Thủ kho | Chụp ảnh bảng tồn trong Excel gửi nhóm Zalo quản lý (file nằm 1 máy kho, người khác không mở được) | **KHO4** |
| 21:50 | Thợ C (phụ trách ca 2) | Ghi sổ giao ca ca 2 | SX5 |
| 22:00 | Ca 2 ra; bảo vệ khóa cổng | Quét ra | NS2 |

**Ai yêu cầu · ai duyệt · ai làm · ai nhận / được báo (ngày ①)**

| Việc | Yêu cầu | Duyệt / xác nhận | Làm | Nhận / được báo |
|---|---|---|---|---|
| Xuất 1 đơn lẻ | KD phụ trách đơn (P, R, S) bằng tin BH14 | Kế toán xác nhận điều kiện thanh toán (đã chuyển khoản / thu khi giao / tiền mặt); không cần giám đốc vì không vượt | Thủ kho soạn, lập BH5, ghi KHO3; lái xe giao | Khách được KD báo lịch giao; lái xe nhận BH12; quản đốc, giám đốc thấy tin |
| Lĩnh phôi, phụ kiện hằng ngày | Quản đốc / tổ trưởng theo bảng việc ngày | Không (theo lệnh tuần quản đốc đã lập) | Thủ kho cấp; thợ nhận | Tổ trưởng; kế toán qua KHO2 cuối ngày |
| Thu tiền mặt | Khách (KD P nhận) | Kế toán lập phiếu thu, giám đốc nhận tiền | Giám đốc (thủ quỹ) | Kế toán ghi MISA; KD P |
| Xuất hóa đơn | Đơn đã giao | Kế toán đối chiếu giấy báo Có | Kế toán trên MISA | Khách (email), KD |

Các điểm kiểm tra: báo giá lẻ **áp giá niêm yết theo bảng giá của giám đốc** nên không cần ai kiểm riêng; thủ kho kiểm số lượng soạn so với **tin báo xuất hàng (BH14)** bằng mắt và chỉ soạn khi kế toán đã xác nhận điều kiện thanh toán trong nhóm; ca 2 có sự cố thì thợ phụ trách gọi điện/Zalo quản đốc ngay, còn lại quản đốc đọc sổ giao ca sáng hôm sau; kế toán kiểm số tiền giấy báo Có so với hóa đơn lúc xuất (nội dung chuyển khoản không có số đơn — V6).

### Mẫu điền số (ngày ①)

**BH1 Yêu cầu của khách (L1)**

| Trường | Giá trị |
|---|---|
| Thời điểm, kênh | 03/11 08:40, Zalo |
| Khách | Phòng gym Z (KH-L231, mới) |
| Nội dung | 3 tủ locker 6 ngăn cánh thoáng (6V), cần giao trong ngày, xuất hóa đơn công ty |
| Giao đến | Quận Hải Châu, Đà Nẵng |
| Người nhận | KD P |

**BH2 Báo giá (L1 — lẻ, không giảm)**

| Dòng | Tên hàng | SL | Đơn giá niêm yết | Thành tiền |
|---|---|---|---|---|
| 1 | `LOCKER-6V`, W378×D457×H1830, thép 0,6 mm, sơn ghi sáng, cánh thoáng | 3 | 2.230.000 | 6.690.000 |
| | VAT 10% (K8) | | | 669.000 |
| | **Tổng** | | | **7.359.000** |

Số `BG-26/0311-01`; hiệu lực 7 ngày; trả trước khi giao; giao trong ngày (tồn 6V = 22 theo ảnh Excel 02/11); phí giao nội thành không thu (Giả định G30). Giá lẻ = niêm yết (Giả định G3: kênh lẻ không giảm). Bốn báo giá lẻ khác trong ngày: `BG-26/0311-02…05` (xem bảng "5 đơn lẻ" dưới).

**BH3 Đơn đặt hàng (kiểu lẻ: tin xác nhận Zalo + phiếu KD ghi lại)**

| Trường | Giá trị |
|---|---|
| Mã đơn | `ĐH-26/1103-01` (KD tự đặt) |
| Từ báo giá | `BG-26/0311-01` |
| Khách, người nhận | Phòng gym Z — anh chủ, SĐT ghi sẵn trong ND1 |
| Hàng | 3 × `LOCKER-6V`, nguồn: kho thành phẩm |
| Hạn giao | 03/11 trong ngày (chuyến 10:30) |
| Thanh toán | Chuyển khoản 100% trước khi giao |
| Xác nhận của khách | Tin Zalo 08:55 "Ok em, chuyển khoản rồi gửi giúp" |

**BH14 Tin báo xuất hàng (KD → nhóm Zalo "Kho – Giao hàng": thủ kho, lái xe, kế toán) — L1, 08:58**

| Trường | Giá trị |
|---|---|
| Mã đơn, từ báo giá | `ĐH-26/1103-01` · `BG-26/0311-01` |
| Khách, người nhận, SĐT, địa chỉ giao | Phòng gym Z — anh chủ — (ND1) — đường X, Hải Châu |
| Hàng | 3 × `LOCKER-6V` (lấy kho thành phẩm) |
| Giao / khách tự lấy | Giao, chuyến 10:30 hôm nay |
| Thanh toán | Chuyển khoản 100% trước khi giao, 7.359.000 (chờ kế toán xác nhận) |
| Hóa đơn | Xuất HĐĐT: tên, mã số thuế khách (ND1) |
| Người yêu cầu xuất (KD phụ trách đơn) | KD P — báo khách lịch giao 10:30 lúc 08:58 |
| Kế toán xác nhận điều kiện thanh toán | Kế toán, 09:45: đã nhận 7.359.000 trên app (KT3) → đủ điều kiện (trả lời trong nhóm) |
| Giám đốc duyệt nếu vượt hạn mức / giao trước cọc | Không cần (khách lẻ trả trước) |
| Quản đốc xác nhận hàng đủ | Không cần (lấy từ tồn kho thành phẩm: 6V = 22) |
| Người báo | KD P |

Thủ kho dựa vào tin này để ghi xuất vào sheet thành phẩm và lập phiếu xuất 02-VT; lái xe xếp chuyến; kế toán xác nhận điều kiện thanh toán trước khi cho xuất và xuất hóa đơn cuối ngày.
Kiểm: kế toán kiểm điều kiện thanh toán trước khi thủ kho soạn; thủ kho đối chiếu tin với số soạn; **không có số phiếu nối tin Zalo với dòng Excel** — tra lại phải lướt Zalo (V8).

**5 đơn lẻ trong ngày** (khác số ở BH1…BH7, BH14: hàng, tiền, cách thu)

| Đơn | Khách | Hàng | Tiền hàng | VAT 10% | Tổng | Thu | Số HĐĐT |
|---|---|---|---|---|---|---|---|
| L1 | Phòng gym Z | 3 × 6V | 6.690.000 | 669.000 | 7.359.000 | CK 09:42 | 00001612 |
| L2 | Văn phòng Y | 3 × 4N (1.926.000) | 5.778.000 | 577.800 | 6.355.800 | CK khi nhận 14:50 | 00001613 |
| L3 | Siêu thị M | 4 × 6N (2.230.000) | 8.920.000 | 892.000 | 9.812.000 | CK trước khi lấy 12:30 | 00001614 |
| L4 | Công ty N | 2 × 3N (1.859.000) | 3.718.000 | 371.800 | 4.089.800 | CK khi nhận 15:05 | 00001615 |
| L5 | anh K | 3 × 1T (1.644.000) | 4.932.000 | 493.200 | 5.425.200 | **Tiền mặt** 15:50 | 00001616 |
| **Cộng** | | **15 tủ** | **30.038.000** | **3.003.800** | **33.041.800** | | |

Giá niêm yết 4N, 3N, 1T: Giả định G1, G2 (SanPham_ChiTiet mục 2, 3, 5). Số HĐĐT: Giả định (dãy ~6 hóa đơn/ngày).

**BH5 Phiếu xuất kho 02-VT (L1)** — mẫu theo Nguồn [86]; 3 liên

| Trường | Giá trị |
|---|---|
| Số, ngày | `PX-26/1103-01`, 03/11/2026 |
| Người nhận | Lái xe giao nhận |
| Lý do xuất | Giao hàng cho Phòng gym Z theo `ĐH-26/1103-01` |
| Xuất tại | Kho thành phẩm |
| Mặt hàng | `LOCKER-6V`, cái; SL yêu cầu 3; **SL thực xuất 3** |
| Đơn giá, thành tiền | 955.839 → 2.867.517 (kế toán điền sau: giá vật tư theo định mức, chưa gồm nhân công — Giả định G7) |
| Chữ ký | Người lập (thủ kho), người nhận, thủ kho, kế toán trưởng/giám đốc |
| Luồng liên | Liên 1 nơi lập; liên 2 thủ kho ghi thẻ rồi chuyển kế toán; liên 3 lái xe/người nhận |

Bốn phiếu khác: `PX-26/1103-02…05` (6 cột như trên, hàng/số lượng theo bảng 5 đơn lẻ).

**BH6 Biên bản giao nhận (L1)**

| Trường | Giá trị |
|---|---|
| Số, giờ | `BB-26/1103-01`, giao 10:42 |
| Theo phiếu | `PX-26/1103-01` |
| Hàng, SL | 3 × `LOCKER-6V`, đủ, nguyên thùng, không móp |
| Người nhận | Anh chủ Phòng gym Z (ký) |
| Bên giao | Lái xe + thủ kho (ký) |
| Bản gốc | Về phòng kế toán (lái xe báo lại); khách giữ 1 bản |

**BH7 Hóa đơn điện tử bán ra (L1)** — Nguồn [83]

| Trường | Giá trị |
|---|---|
| Ký hiệu, số | `1C26TAA`, `00001612` (Giả định) |
| Người bán / mua | CKKLT (MST giả định `0400000001`) / Phòng gym Z (MST giả định `0400100231`) |
| Hàng | Tủ locker thép `LOCKER-6V`, cái, 3, 2.230.000 |
| Thành tiền, thuế | 6.690.000; VAT 10% — 669.000 |
| Tổng | **7.359.000** (bảy triệu ba trăm năm mươi chín nghìn đồng) |
| Lập lúc | 03/11 16:40 (sau giao) |
| Hình thức thanh toán | CK |

Đơn dự án lập hóa đơn sau nghiệm thu — xem ⑥.

**KT3 Giấy báo Có ngân hàng (đính kèm; DN lấy ra các trường)**

| Trường lấy ra | Giá trị |
|---|---|
| Ngày giờ | 03/11 09:42 |
| Số tiền | 7.359.000 |
| Người chuyển | Phòng gym Z |
| Nội dung chuyển khoản | "GYM Z thanh toan 3 tu locker" (không có số đơn; kế toán đối chiếu bằng tên và số tiền, hỏi KD trong nhóm Zalo khi chưa rõ) |
| Số tham chiếu giao dịch | `FT26307XXXXX` (ví dụ) |
| Tài khoản nhận | Tài khoản CKKLT |
| Kế toán ghi | MISA 16:35, đối chiếu với `ĐH-26/1103-01` bằng cách đọc tên và số tiền |

**KT1 Phiếu thu 01-TT (L5, tiền mặt)** — Nguồn [86] nhóm tiền

| Trường | Giá trị |
|---|---|
| Số, ngày | `PT-26/1103-01`, 03/11/2026 |
| Người nộp | Anh K |
| Lý do | Thu tiền bán 3 tủ `LOCKER-1T` theo HĐĐT `00001616` |
| Số tiền | **5.425.200** (năm triệu bốn trăm hai mươi lăm nghìn hai trăm đồng) |
| Kèm | 1 chứng từ gốc (HĐĐT) |
| Chữ ký | Người lập (kế toán), người nộp, thủ quỹ (= giám đốc), kế toán trưởng/giám đốc |
| Nơi cất | Két phòng giám đốc (giám đốc giữ tiền mặt — Giả định G30) |

Tiền mặt hiếm; khách lẻ thường chuyển khoản (Giả định G30).

**BH12 Lịch chuyến xe giao hàng (bảng trắng + tin Zalo cho lái xe)**

| Chuyến | Giờ | Đơn | Hàng | Điểm đến | Ai bốc xếp |
|---|---|---|---|---|---|
| 1 | 10:30 | L1 | 3 × 6V | Hải Châu | Lái xe + 1 LĐPT |
| 2 | 14:30 | L2 + L4 | 3 × 4N + 2 × 3N | Hải Châu, Thanh Khê | Lái xe + 1 LĐPT |
| (tự lấy) | 13:00 | L3 | 4 × 6N | Kho | Khách |

Ngày 03/11 xe chạy 2 chuyến ngắn (bình quân 2,2 chuyến/ngày — K6).

**KHO4 Báo cáo tồn cuối ngày (ảnh Excel gửi Zalo, cuối 03/11)**

| Mẫu | Tồn đầu | Nhập | Xuất | **Tồn cuối** | Xuất gồm |
|---|---|---|---|---|---|
| `LOCKER-6N` | 92 | 18 | 18 | **92** | L3 4 + đơn đại lý, dự án nhỏ 14 |
| `LOCKER-4N` | 50 | 10 | 10 | **50** | L2 3 + đơn khác 7 |
| `LOCKER-3N` | 33 | 7 | 7 | **33** | L4 2 + đơn khác 5 |
| `LOCKER-6V` | 22 | 4 | 4 | **22** | L1 3 + đơn khác 1 |
| `LOCKER-1T` | 13 | 3 | 3 | **13** | L5 3 |
| `LOCKER-2K` | 10 | 0 | 0 | **10** | — |
| **Cộng** | 220 | 42 | 42 | **220** | |

Căn cứ: K1; nhập 42 = 252 làm sẵn ÷ 6 ngày (Giả định G4, G5); phần dự án (~11 tủ/ngày) nhập theo lô dự án, không qua bảng này.

**KHO3 Sổ nhập–xuất–tồn (Excel kho, 4 sheet) — các dòng ngày 03/11**

| Sheet | Dòng |
|---|---|
| `Nhap` | (thành phẩm) 03/11 17:00 — 6N 18 · 4N 10 · 3N 7 · 6V 4 · 1T 3 |
| `Xuat` | xem KHO2 |
| `Ton` | công thức: tồn = đầu kỳ + tổng nhập − tổng xuất; 6N = 92 |

**KHO2 Dòng xuất vật tư gộp theo ngày (sheet `Xuat`, cuối ngày)**

| Ngày | Vật tư | ĐVT | SL | Ghi chú |
|---|---|---|---|---|
| 03/11 | Phôi thép các mẫu | kg | 1.166 | = tổng phiếu lĩnh SX3 ngày 03/11: làm sẵn 952 kg (≈ 1/6 của 5.695 kg tuần 45, cùng cách tính như SX3 ở ②) + dự án đã ký trước 214 kg (= 1.166 − 952); 1.166 = 52,5 tủ × 22,2 kg (Giả định G7); **không ghi mã đơn** (V7) |
| 03/11 | Bột sơn ghi sáng | thùng | 2,5 | = 52,5 × 1,2 kg ÷ 25 (Giả định G7) |
| 03/11 | Khóa locker | bộ | 200 | phụ kiện lĩnh theo ngày cho bàn lắp, theo số tủ lắp trong ngày (Giả định G30, số ví dụ) |

**SX9 Dòng nhập kho thành phẩm (Excel thủ kho, 17:00)**

| Ngày | Mẫu | Nhập | Tồn trước | Tồn sau | Ghi chú |
|---|---|---|---|---|---|
| 03/11 | 6N / 4N / 3N / 6V / 1T | 18 / 10 / 7 / 4 / 3 | 92 / 50 / 33 / 22 / 13 | 110 / 60 / 40 / 26 / 16 (trước trừ xuất) | Không lập 01-VT, không ghi mã đơn (Giả định G30) |

**SX4 Phiếu theo dõi công đoạn / phiếu đi kèm (A5 kẹp trên xe) — 03/11**

| Khâu | SL xong trong ngày | Ký tắt | Ghi chú |
|---|---|---|---|
| Cắt | 6N 18 bộ + mẫu khác 24 bộ | thợ cắt | theo việc ngày trên bảng trắng (SX10), thuộc LSX tuần 45 |
| Đột | 6N 18 | thợ đột | ca 1 + ca 2 |
| Chấn | 6N 18 | thợ chấn | ca 1 + ca 2 |
| Hàn điểm + MIG, mài | 6N 18 thân | thợ hàn | |
| Phosphat, sơn, lò | 6N 18 | thợ bề mặt | ca 1 + ca 2 |
| Lắp ráp, đóng gói | 6N 18 thùng | thợ lắp | quản đốc kiểm tủ cuối bằng mắt, **không có giấy kiểm** |

Cuối ca quản đốc thu phiếu, chép sổ tay lúc 16:00.

**SX5 Sổ giao ca (sổ bìa cứng)**

| Giờ | Người ghi | Nội dung |
|---|---|---|
| 16:25 | Tổ trưởng ca 1 | Giao ca 2: phôi còn chưa đột (6N 26 bộ, 4N 14); phần đã đột chưa chấn; mã chương trình `CNC-6N-r03`; màu bột ghi sáng |
| 21:50 | Thợ C | "Đột, chấn xong 20 bộ (6N 10, 4N 10); sơn xong 19 tủ, lò 1 mẻ; **máy chấn 30 t số 2 kêu bất thường khi gập nếp dài** (đã ghi)" |

Số ca 2 (Giả định G6: đột/chấn ~20 tủ, sơn ~19 tủ mỗi ca 2). Quản đốc chỉ đọc 07:40 hôm sau. Dòng "kêu bất thường" sẽ xuất hiện lại ở ⑩ (máy hỏng 12/11).

**NS2 Dữ liệu máy chấm công (file xuất, trích 03/11)**

| Mã vân tay | Họ tên (mã NV) | Vào | Ra | Ca | Ghi chú |
|---|---|---|---|---|---|
| 014 | Thợ A (NV-014) | 07:24 | 16:35 | 1 | |
| 022 | Thợ B (NV-022) | 07:28 | 16:31 | 1 | |
| 038 | Thợ C (NV-038) | 16:28 | 22:03 | 2 | |
| 031 | (thợ lắp E, NV-031) | 07:26 | — | 1 | **quên quét ra** — hành chính hỏi quản đốc đầu tháng sau |

47 người × ~2 lượt/ngày (Giả định G29: 3% quên quét).

---

## ② Thứ Hai đầu tuần — T2 02/11/2026

Họp đầu tuần 07:30 trước bảng trắng (**SX10**); phát lệnh sản xuất tuần (mẫu × số lượng); việc ngày thứ Hai theo trạm ghi lên bảng trắng; họp đầu ngày 5 phút; lĩnh phôi, phụ kiện hằng ngày; thủ kho + kế toán tính và đặt thép bù lượng đã xuất; báo cáo công nợ tuần cho giám đốc.

### Dòng thời gian

| Giờ | Ai | Làm gì | Giấy |
|---|---|---|---|
| 07:30 | Quản đốc, tổ trưởng, thủ kho, kỹ thuật, bảo trì, đại diện KD | **Họp đầu tuần** 15 phút trước bảng trắng: tuần này làm gì (mẫu × số lượng, chép từ **SX1** tuần 45, lập 31/10), ai thiếu người; ghi chú họp viết thẳng lên bảng | **SX10** (phần kế hoạch tuần + ghi chú họp) |
| 07:45 | Quản đốc | Phát **lệnh sản xuất tuần 45** (mẫu × số lượng; in 1 bản kẹp ở bảng trắng; tổ trưởng chép) | **SX2**; kiểm: tổ trưởng đối chiếu bảng trắng |
| 07:50 | Quản đốc | Viết **bảng việc ngày 02/11 theo trạm/máy** lên bảng trắng (đột: 6N, 4N…; chấn; hàn; sơn; lắp) | **SX10** (phần việc ngày) |
| 07:52 | Quản đốc, tổ trưởng, thợ từng máy | **Họp đầu ngày 5 phút** (thứ Hai nối ngay sau họp tuần): giao tên việc cho thợ từng máy; thợ CNC tự chọn chương trình, bấm máy | SX10 |
| 07:57 | Tổ trưởng | **Chụp ảnh bảng trắng gửi nhóm Zalo xưởng** để lưu vết (ảnh trôi theo tin nhắn, không có chỗ tra riêng) | SX10 (ảnh) |
| 08:00 | Quản đốc → thủ kho | **Lĩnh phôi ngày 02/11** cho trạm cắt, đột theo việc ngày; phụ kiện cho bàn lắp theo số tủ lắp trong ngày (không chuyển cả tuần) | **SX3** → dòng sheet `Xuat` |
| 09:30 | Thủ kho + kế toán | Thủ kho cộng thép đã xuất tuần 44 từ sheet `Xuat`, kế toán kiểm phép tính; đề nghị mua = đúng lượng đó (chính sách K12). Quản đốc không tham gia, không duyệt | **MUA1** |
| 11:00 | Kế toán (mua hàng) | Hỏi giá NCC Thép tấm A qua Zalo; lập đơn mua | **MUA2** |
| 11:30 | Giám đốc | Xem, trả lời "ok" trên Zalo (người trả tiền) | duyệt |
| 11:40 | Kế toán | Gửi đơn cho NCC qua Zalo; **gửi bản đơn vào nhóm Zalo "Mua hàng – Kho"** (kế toán, thủ kho, giám đốc) để thủ kho có bản trước ngày hàng về | MUA2 |
| 14:00 | Kế toán | Gửi giám đốc file Excel công nợ tuần: phải thu (khách nợ CKKLT) và phải trả (CKKLT nợ NCC) | **QL1** |
| 15:00 | Giám đốc | Xem; gọi KD nhắc đại lý nợ | — |

Kiểm tra: tổ trưởng đối chiếu bảng trắng với lệnh SX2 bằng mắt; thủ kho đếm phôi lĩnh đủ cỡ (đếm cái); **đơn mua do thủ kho + kế toán tự tính, giám đốc "ok" theo giá và khối lượng** — quản đốc chỉ báo nhu cầu, không duyệt; mức đặt = lượng xuất tuần trước nên không cần đối chiếu với K1 tuần sau (K12); quản đốc đối chiếu bảng việc ngày với số thực làm vào cuối ca (số tay trên bảng, không tổng hợp lại).

### Mẫu điền số (ngày ②)

**SX10 Bảng trắng xưởng (quản đốc/tổ trưởng viết; ảnh chụp gửi nhóm Zalo xưởng 07:57)**

| Phần | Nội dung |
|---|---|
| 1. Kế hoạch tuần 45 (02–07/11) | Mẫu × SL như SX2 bên dưới: 6N 110 · 4N 60 · 3N 40 · 6V 27 · 1T 15 · dự án đã ký trước 63 = 315 |
| 2. Việc ngày T2 02/11 theo trạm/máy | bảng dưới |
| 3. Ghi chú họp | "63 tủ dự án cũ phải xong 07/11"; thiếu 1 thợ lắp bàn 3 → tổ trưởng điều người từ đóng gói (ví dụ — Giả định G30) |
| 4. Lưu vết | Tổ trưởng chụp ảnh 07:57 gửi nhóm Zalo xưởng; bảng bị xóa viết lại ngày hôm sau |

Việc ngày 02/11 (tủ/bộ trong ngày; đã tính 42 làm sẵn + 11 dự án đã ký trước ≈ 52,5 tủ/ngày):

| Trạm (máy, ca) | 6N | 4N | 3N | 6V | 1T | Dự án cũ | Cộng |
|---|---|---|---|---|---|---|---|
| Cắt (1 máy cắt, ca 1) | 18 | 10 | 7 | 4 | 3 | 11 | 53 |
| Đột (CNC số 1, 2) — ca 1 | 8 | 0 | 7 | 4 | 3 | 11 | 33 |
| Đột — ca 2 | 10 | 10 | 0 | 0 | 0 | 0 | 20 |
| Chấn (110 t, 30 t số 1, 30 t số 2) — ca 1 | 8 | 0 | 7 | 4 | 3 | 11 | 33 |
| Chấn — ca 2 | 10 | 10 | 0 | 0 | 0 | 0 | 20 |
| Hàn điểm 2 máy + hàn MIG 3 máy + mài (ca 1) | 18 | 10 | 7 | 4 | 3 | 11 | 53 |
| Phosphat, sơn 2 buồng, lò — ca 1 | 9 | 0 | 7 | 4 | 3 | 11 | 34 |
| Phosphat, sơn, lò — ca 2 | 9 | 10 | 0 | 0 | 0 | 0 | 19 |
| Lắp ráp 4 bàn, đóng gói (ca 1) | 18 | 10 | 7 | 4 | 3 | 11 | 53 |

Căn cứ: tổng mỗi mẫu = SX2 ÷ 6 ngày làm việc (252 làm sẵn ÷ 6 = 42; 63 dự án ÷ 6 = 10,5 → ghi 11 ngày T2; 63 = 3 ngày × 11 + 3 ngày × 10) — Giả định G4, G5, G28; chia ca đột/chấn/sơn theo sổ giao ca ca 2 (đột, chấn ~20 tủ, sơn ~19 tủ — Giả định G6) và cách ghi SX4/SX5 ngày 03/11; số máy: ND5 và SX8. Dự án cũ = hợp đồng đã ký trước 02/11, chưa bóc theo mẫu. Số tay trên bảng, có thể đổi trong họp đầu ngày; không ai tổng hợp lại cuối ngày.

**SX2 Lệnh sản xuất tuần 45 + bảng kê phôi**

| Trường | Giá trị |
|---|---|
| Mã lệnh | `LSX-T45/2026` (09–14 → `LSX-T46/2026`…) |
| Tuần | 45 (02–07/11) |
| Căn cứ | K1 tuần 45 (lập T7 31/10) |
| Phát lúc | T2 02/11 07:50 |

| Mẫu | SL tuần | Nguồn | Cho đơn |
|---|---|---|---|
| `LOCKER-6N` | 110 | làm sẵn | — |
| `LOCKER-4N` | 60 | làm sẵn | — |
| `LOCKER-3N` | 40 | làm sẵn | — |
| `LOCKER-6V` | 27 | làm sẵn | — |
| `LOCKER-1T` | 15 | làm sẵn | — |
| Dự án đã ký trước | 63 | phần dự án | hợp đồng đã ký trước 02/11 (hoàn tất 07/11) |
| **Cộng** | **315** | = 52,5 × 6 | |

| Bảng kê phôi 6N (110 tủ) | SL/tủ | SL lệnh | Tổng lĩnh cả tuần (+2%, làm tròn lên; lĩnh thật chia theo ngày ở SX3) |
|---|---|---|---|
| Hông 492,6 × 1815 | 2 | 220 | 225 |
| Lưng 414,4 × 1815 | 1 | 110 | 113 |
| Khay 409,6 × 495,4 | 7 | 770 | 786 |
| Cánh 377,6 × 325,6 | 6 | 660 | 674 |
| **Cộng** | 16 | 1.760 | **1.798** |

Các mẫu 4N, 3N, 6V, 1T: bảng kê phôi theo định mức nội suy (ND3) — chưa bóc 4 cỡ. Kể từ tuần 46, lệnh tuần có thêm dòng 2K (xem ④/⑤) và lệnh không lập riêng cho đơn lấy từ kho.

**SX3 Phiếu lĩnh vật tư — hằng ngày (giấy; phiếu ngày 02/11)**

| Trường | Giá trị |
|---|---|
| Ngày, người lĩnh | 02/11 08:00, quản đốc (cho thợ cắt/đột — trạm đầu) |
| Từ | `LSX-T45/2026` + bảng việc ngày 02/11 (SX10) |
| Phôi thép 6N (18 tủ trong ngày) | hông 37 · lưng 19 · khay 129 · cánh 111 = 296 cái (18 tủ × bảng kê SX2, +2% hao, làm tròn lên) ≈ 411 kg (cộng 4 cỡ phôi theo K10: 37 × 4,211 + 19 × 3,543 + 129 × 0,956 + 111 × 0,579) |
| Phôi thép mẫu khác làm sẵn (4N 10 · 3N 7 · 6V 4 · 1T 3 = 24 tủ) | theo BOM nội suy ≈ 24 × 22,57 = 542 kg (đại diện 6N — Giả định G4) |
| **Cộng phôi làm sẵn trong ngày** | **≈ 952 kg ≈ 1/6 của 5.695 kg (= 2.489 + 3.206) tuần 45** — lệch ~3 kg do làm tròn tủ và hao |
| Phôi dự án đã ký trước (11 tủ) | ≈ 214 kg (= 1.166 − 952; 1.166 = 52,5 × 22,2, Giả định G7) |
| Phụ kiện cho bàn lắp | lĩnh theo số tủ lắp trong ngày (53 tủ): khóa 200 bộ (số ví dụ — G30), bản lề, tai khóa, chân, đinh rút, nhãn theo hộp đủ 53 tủ |
| Không lĩnh | Các khâu sau trạm đầu (chấn, hàn, sơn, lắp) lấy bán thành phẩm từ **bãi giữa các máy**, không có phiếu lĩnh |
| Người nhận, thủ kho | Quản đốc ký; thủ kho ký; cuối ngày thủ kho gõ **dòng xuất theo các phiếu lĩnh trong ngày** vào `Xuat` (KHO2; không gắn đơn — V7) |

Phiếu hằng ngày từ T2 đến T7 cùng khuôn; chỉ khác số theo bảng việc ngày. Tổng phôi 6 ngày = tổng lệnh tuần (SX2).

**MUA1 Đề nghị mua (tin Zalo thủ kho + kế toán tính → kế toán đặt)**

| Trường | Giá trị |
|---|---|
| Thời điểm, người | 02/11 09:30; thủ kho cộng từ sheet `Xuat`, kế toán kiểm phép tính. Quản đốc không đứng tên (chỉ báo nhu cầu đơn dự án khi có) |
| Lý do | **Đặt bù đúng lượng đã xuất tuần 44 (26–31/10)** theo chính sách tồn K12; tồn phôi đầu tuần 45 còn ~8.280 kg ≈ 7,1 ngày (Giả định G24), thấp hơn mức K12 (9.314 kg) ~1.034 kg |
| Hàng | Tuần 44 xuất như tuần mẫu (G28): phôi 6N × 110 tủ (hông 225 · lưng 113 · khay 786 · cánh 674 → 2.489 kg) + phôi 4N, 3N, 6V, 1T cho 142 tủ ≈ 3.206 kg |
| Tổng ước | **5.695 kg** |
| Cần về | T6 06/11 (nhập kho trước tuần 46) |
| Ghi chú | Không dựa K1 tuần sau (tuần 46 lập T7 07/11): mức đặt = xuất tuần trước. Đơn dự án lớn không nằm trong đề nghị này, đặt riêng (xem ⑤) |

**MUA2 Đơn đặt hàng — NCC Thép tấm A (thép tuần, nhập kho T6 06/11)**

| Trường | Giá trị |
|---|---|
| Số đơn, ngày | `DH-26/1102-01`, 02/11 11:00 |
| Người lập | Thủ kho + kế toán tính; kế toán đặt |
| Hàng | Phôi thép SPCC 0,6 mm cắt đúng khổ, theo danh mục cỡ phôi ND3 |
| Khối lượng ước | 5.695 kg |
| Đơn giá | 22.900 đ/kg (Giả định G8: thép cuộn 21.000 Nguồn [19] + xả băng 600 [21] + cắt 300 [20] + chở 1.000), tính theo kg cân thực tế |
| Thành tiền ước | 5.695 × 22.900 = **130.415.500**; VAT 10% 13.041.550; cộng **143.457.050** |
| Giao dự kiến, **nhập kho** | T6 06/11; nhập kho cùng ngày (phiếu `PN-26/1106-01`, "⑤ lặp" bên dưới) |
| Hạn trả | 11 ngày sau hóa đơn (Giả định G22) |
| Duyệt | Giám đốc "ok" Zalo 11:30 (người trả tiền); quản đốc không duyệt |
| Gửi | Kế toán gửi NCC qua Zalo 11:40 và **gửi bản đơn vào nhóm Zalo "Mua hàng – Kho"** (kế toán, thủ kho, giám đốc) |
| Người nhận hàng | Thủ kho (có bản trong nhóm trước ngày hàng về; tin trôi, khó tra khi đối chiếu — V8) |

**QL1 Báo cáo công nợ hằng tuần (Excel kế toán → giám đốc, T2 02/11 14:00; kỳ báo cáo tuần 44, 26–31/10)**

Phải thu = **khách (đại lý, dự án) nợ CKKLT**. Triệu đồng; quá hạn chia theo tuổi nợ (số ngày quá hạn).

| Khách nợ CKKLT | Số dư đầu tuần | Phát sinh trong tuần | Đã thu trong tuần | Số dư cuối tuần | Quá hạn 1–30 ngày | 31–60 | > 60 |
|---|---|---|---|---|---|---|---|
| Đại lý (nợ 30 ngày) | 904,8 | 354,7 | 354,7 | 904,8 | 0 | 0 | 0 |
| Dự án (cọc 30/70) | 633,3 | 248,3 | 248,3 | 633,3 | 0 | 0 | 0 |
| **Cộng phải thu** | **1.538,1** | **603** | **603** | **1.538,1** | 0 | 0 | 0 |

Phải trả = **CKKLT nợ nhà cung cấp** (số dư ~1.060 tr — Giả định G22, G24, chỉ tham khảo). Phát sinh, đã trả, quá hạn theo từng NCC kế toán chép tay từ MUA7, chưa tổng hợp thành bảng tuần.

Số dư ngân hàng: kế toán chép từ app; giám đốc xem trực tiếp trên app.

Căn cứ (Giả định K13): số dư 904,8 + 633,3 = 1.538,1 (Giả định G22 + phép tính của mô hình); thu = phát sinh = doanh thu tuần 2.614 ÷ 26 × 6 ≈ 603; cột quá hạn = 0 là số ví dụ (Giả định G30; hóa đơn đại lý `00001540` mới đến hạn 18/11). Số dư lấy từ MISA, không khớp sổ KD (xem ⑧ — BH9).

---

## ③ Thứ Bảy cuối tuần — T7 07/11/2026

Quản đốc lập kế hoạch tuần sau từ số bán + tồn + hợp đồng; thủ kho chốt tồn tuần; bảo trì định kỳ.

### Dòng thời gian

| Giờ | Ai | Làm gì | Giấy |
|---|---|---|---|
| 08:00 | Bảo trì (2 người) | Bảo trì định kỳ: kiểm dầu, bôi trơn máy chấn 110 t và 2 máy 30 t, kiểm dao máy đột | **SX8** |
| 10:00 | KD (người phụ trách tổng hợp) | Gộp file Excel đơn bán của 4 người kinh doanh thành bảng số bán tuần 45 theo mẫu, gửi file vào nhóm Zalo | **BH11** |
| 13:00 | Thủ kho | Đếm tồn thành phẩm + vật tư chính, chốt tồn tuần (thép đã gồm lô nhập T6 06/11, phiếu `PN-26/1106-01`) | **KHO8** |
| 14:30 | Quản đốc | Lập K1 tuần 46 và cập nhật các tuần tới hạn đơn đã ký: chia Đơn 2 vào phần dự án tuần 46–49, phần làm sẵn các tuần như nhau; đọc BH11 + KHO8 + hợp đồng | **SX1** |
| 16:00 | Quản đốc, tổ trưởng | Viết kế hoạch tuần 46 lên bảng trắng xưởng (phần kế hoạch tuần của **SX10**; việc từng ngày sẽ viết các sáng T2–T7); chép Excel; báo thủ kho, kế toán qua Zalo | SX1, SX10 |

Kiểm tra: quản đốc tự kiểm K1 với số bán (BH11) và tồn (KHO8); quản đốc gửi file K1 vào nhóm Zalo quản lý (KD, thủ kho, kế toán cùng xem) và ghi bảng trắng; **các tuần sau còn có thể đổi** nên KD vẫn hỏi quản đốc trước khi hứa ngày đơn dự án (V2).

### Mẫu điền số (ngày ③)

**BH11 Bảng số bán tuần 45 theo mẫu (Excel gộp từ file đơn bán của 4 KD, gửi Zalo → quản đốc)**

| Mẫu | Bán tuần 45 | Ghi chú |
|---|---|---|
| 6N | 110 | gồm lẻ, đại lý (Đại lý E 24 tủ 06/11) |
| 4N | 60 | |
| 3N | 40 | |
| 6V | 27 | |
| 1T | 15 | |
| **Cộng** | **252** | Khớp kế hoạch tuần (Giả định G28); gộp từ 4 file Excel riêng của từng KD — mỗi người một cách ghi, phải dò trùng đơn đại lý/dự án |

**KHO8 Bảng chốt tồn tuần (thủ kho, cuối T7 07/11)**

| Mục | Excel | Đếm thực tế | Lệch |
|---|---|---|---|
| Thành phẩm 6N / 4N / 3N / 6V / 1T / 2K | 92 / 50 / 33 / 22 / 13 / 10 | 92 / 50 / 33 / 22 / 13 / 10 | 0 |
| Phôi thép (kg) | 9.321 | 9.321 | 0 |
| Bột sơn ghi sáng (thùng) | 14 | 14 | 0 |
| Khóa locker (bộ) | 7.690 | 7.690 | 0 |

Đếm nhanh phôi theo kiện. Thép 9.321 kg = tồn đầu tuần 9.314 (K12) − xuất tuần 5.695 + nhập 06/11 5.702 (Giả định K12 + phép tính); vật tư khác là ví dụ (Giả định G24). Phôi 8.610 kg thấp hơn mức tồn đầu tuần theo chính sách K12 (9.314 kg) ~704 kg: chính sách mới áp từ đơn tuần 02/11, phần bù chưa đủ. Gửi Zalo nhóm quản lý.

**SX1 K1 Kế hoạch sản xuất tuần 46 (lập 07/11 14:30; Excel + bảng trắng)**

| Trường | Giá trị |
|---|---|
| Lập bởi, lúc | Quản đốc, T7 07/11 14:30 |
| Dữ liệu vào | BH11 (252 bán), KHO8 (tồn 220), hợp đồng `HĐ-26/118/THPT-B` (Đơn 1: 100 6N, giao 11–12/11, từ kho), `HĐ-26/121/NMC` (Đơn 2: 190 2K mới, thép về 10/11) |

| Tuần 46 (09–14/11) | Số tủ | Ghi chú của quản đốc |
|---|---|---|
| **Làm sẵn (252)** | 6N **125** · 4N 55 · 3N 35 · 6V 25 · 1T 12 | 6N tăng 15 để bù Đơn 1 sẽ lấy 100 từ kho 11–12/11 |
| **Dự án (63)** | **2K 42** (11–14/11, khi thép về) + 21 dự án đã ký trước (09–10/11) | 2 ngày đầu tuần phần dự án làm hợp đồng cũ |
| Giao | Đơn 1: 11/11 (72) + 12/11 (28) | Xe công ty |

| Tuần | Làm sẵn (252) | Dự án (63) | Ghi chú |
|---|---|---|---|
| 47 (16–21/11) | 6N 125 · 4N 55 · 3N 35 · 6V 25 · 1T 12 | 2K 63 | Hồi tồn 6N (lập 14/11) |
| 48 (23–28/11) | 6N 110 · 4N 60 · 3N 40 · 6V 27 · 1T 15 | 2K 63 | Đợt 1 Đơn 2 giao 27–28/11 (lập 21/11) |
| 49 (30/11–05/12) | 6N 110 · 4N 60 · 3N 40 · 6V 27 · 1T 15 | 2K 22 · **trống ~41** | Đợt 2 giao 03/12; khoảng trống chưa ai chào (lập 28/11) |

K1 có đủ các tuần tới hạn các đơn đã ký (Đơn 2 tới tuần 49); phần làm sẵn mỗi tuần gần như nhau. Phần dự án còn trống tuần 49 (~41 tủ) KD thấy trong file gửi nhóm, nhưng là số tại 07/11 — tuần sau có thể đổi (V2).

**SX8 Nhật ký bảo trì máy (sổ tay bảo trì, bảo trì ghi)**

| Ngày | Máy | Việc | Người | Ghi chú |
|---|---|---|---|---|
| 07/11 | Chấn 110 t | Kiểm mức dầu, bôi trơn; không bất thường | Bảo trì 1 | |
| 07/11 | Chấn 30 t số 2 `MC-CH30-02` | Kiểm dầu, nghe tiếng; "kêu nhẹ khi gập nếp dài" — sổ giao ca ghi từ 03/11, quản đốc nhắn bảo trì qua Zalo sáng 04/11; bảo trì xem nhanh chưa thấy rò, hẹn kiểm kỹ theo lịch thứ Bảy | Bảo trì 1 | Lịch định kỳ: **mỗi thứ Bảy**; sự cố giữa tuần thợ báo bảo trì, quản đốc qua nhóm Zalo xưởng/điện thoại; lịch sử máy ghi trong sổ tay bảo trì (giấy) (V9) |
| 07/11 | Đột CNC số 1 | Mài dao, kiểm khuôn | Bảo trì 2 | |

---

## ④ Ngày nhận đơn, ký kết — 03–06/11/2026

Ba đơn mới trong tuần 45: **Đơn 1** Trường THPT B (100 tủ `LOCKER-6N`, **lấy từ kho**, không lệnh sản xuất riêng) · **Đơn 2** Nhà máy C (200 tủ `LOCKER-2K`, hạn ~1 tháng, **xếp vào phần dự án** các tuần 46–49, giao 28/11 và 03/12) · **đơn đại lý** Đại lý E (24 tủ 6N, nợ 30 ngày). Chạy song song với ngày thường ① của từng ngày.

### Dòng thời gian

| Ngày giờ | Ai | Làm gì | Giấy |
|---|---|---|---|
| T3 03/11 09:20 | Thầy phụ trách thiết bị, Trường THPT B → KD P | Gọi + nhắn Zalo: 100 tủ 6N, cần trong 2 tuần | **BH1** |
| 03/11 09:35 | KD P → thủ kho | Hỏi tồn; thủ kho gửi ảnh Excel cuối ngày 02/11: 6N = 92. P ước tồn đủ sau các lô nhập thêm (tính trên ảnh Excel cuối ngày hôm trước, chưa hỏi quản đốc) | **KHO4** (ảnh hôm qua) |
| 03/11 15:30 | KD P | Báo giá Excel (giá niêm yết − 10%), gửi Zalo + email | **BH2** |
| 03/11 10:20 | Hành chính Nhà máy C → KD Q | Gọi: 200 tủ quần áo 2 khoang, công nhân vào làm đầu tháng 12, giao trước 04/12 | BH1 |
| 03/11 10:40 | KD Q → thủ kho | Tồn 2K = 10 → phải làm mới 190 | KHO4 |
| 03/11 14:00 | KD Q → quản đốc | Zalo "200 tủ 2K giao trước 04/12 xếp được không?" | **BH4** |
| T4 04/11 08:10 | Quản đốc | Mở file K1 (các tuần đã chia đơn dự án cũ), thấy phần dự án tuần 46–49 còn trống; trả lời Zalo (chờ ≈ 18 giờ: quản đốc ở xưởng chiều 03/11, mở K1 sáng hôm sau) | BH4 |
| 04/11 10:00 | KD Q | Báo giá Excel, gửi email + Zalo | BH2 |
| 04/11 14:00 | Đại lý E → KD R | Gọi đặt 24 tủ 6N, giao T6 06/11; báo giá 15:00 | BH1, BH2 |
| 04/11 | KD P | Khách đồng ý Đơn 1 qua Zalo; P soạn hợp đồng Word | **BH3** |
| T5 05/11 sáng | KD P → giám đốc | P trình hợp đồng Đơn 1; giám đốc duyệt giá (giảm 10% theo bảng K16) và ký (giấy); khách ký, đóng dấu, gửi scan cho P | BH3 |
| 05/11 09:00 | Đại lý E | Gửi phiếu đặt hàng (PDF) cho R | BH3 (đại lý) |
| 05/11 15:42 | Trường THPT B | Chuyển cọc 66.231.000; giám đốc thấy trên app | **KT3** |
| 05/11 chiều | KD Q → giám đốc | Q trình hợp đồng Đơn 2 (lô lớn, phần cước, xe cộng thêm — V1); giám đốc duyệt giá và ký | BH3 |
| 05/11 16:00 | KD P → quản đốc, thủ kho | Zalo: Đơn 1 giao 11–12/11, lấy từ kho (lịch dự kiến để giữ tồn; tin báo xuất chính thức BH14 gửi 10/11 — xem ⑥) | tin Zalo |
| 05/11 16:00 | Quản đốc → thủ kho, kế toán | Zalo **báo nhu cầu** 190 tủ 2K (bắt đầu 11/11); thủ kho + kế toán tự tính phôi và đặt, quản đốc không duyệt | xem ⑤ |
| 05/11 15:00 | KD R | Báo xuất hàng Đại lý E vào nhóm Zalo "Kho – Giao hàng": 24 tủ 6N, giao 06/11 08:00, nợ 30 ngày, xuất hóa đơn ngay sau giao; R báo đại lý giờ giao | **BH14** |
| T6 06/11 07:30 | Kế toán | **Xác nhận điều kiện thanh toán** Đại lý E: hạn mức công nợ 100.000.000 (ND1); dư nợ 42.710.976 (`00001540`, hạn 18/11) + đơn mới 49.452.480 = 92.163.456 ≤ hạn mức → đủ điều kiện, không cần giám đốc duyệt; trả lời trong nhóm | ND1, BH8, BH14 |
| T6 06/11 08:30 | Kế toán | Xác nhận cọc Đơn 1 (hôm qua) và cọc Đơn 2 trên app, ghi MISA | KT3, **BH8** |
| 06/11 08:00 | Thủ kho + lái xe | Thủ kho (sau xác nhận 07:30) soạn, ghi xuất 24 tủ 6N cho Đại lý E, lập 02-VT; lái xe nhận chuyến 1 giao; đại lý ký; kế toán xuất HĐĐT sau giao | BH5, BH6, BH7 |

**Ai yêu cầu · ai duyệt · ai làm · ai nhận / được báo (ngày ④)**

| Việc | Yêu cầu | Duyệt / xác nhận | Làm | Nhận / được báo |
|---|---|---|---|---|
| Báo giá dự án | KD (P, Q, R) theo yêu cầu khách | Giám đốc duyệt giá, mức giảm (bảng K16; đơn lô lớn tính thêm) | KD lập Excel | Khách (Zalo, email) |
| Hỏi tải/ngày giao | KD Q | Quản đốc trả lời trên K1 | Quản đốc | KD Q (rồi hẹn khách) |
| Ký hợp đồng | KD soạn Word | Giám đốc ký; khách ký, đóng dấu | KD gửi/nhận scan | Kế toán (để theo dõi cọc), quản đốc |
| Nhu cầu mua cho Đơn 2 | Quản đốc báo nhu cầu | Giám đốc "ok" (ở ⑤) | Thủ kho + kế toán tính, đặt | Thủ kho (bản đơn trong nhóm Zalo) |
| Xuất kho Đại lý E 06/11 | KD R (BH14) | Kế toán xác nhận trong hạn mức; giám đốc chỉ duyệt khi vượt | Thủ kho soạn, lái xe giao | Đại lý (R báo giờ giao), kế toán (HĐĐT) |
| Xác nhận cọc | Khách chuyển | Kế toán đối chiếu tên + số tiền; giám đốc thấy trên app | Kế toán ghi MISA | KD P, Q (biết đủ điều kiện xuất) |

Kiểm tra: **giám đốc đối chiếu giá và mức giảm 10% với bảng giá thành – lãi theo mẫu × kênh của mình** (Đơn 1 và Đại lý E nằm trong bảng; Đơn 2 mẫu 2K mới, lô lớn nên phần cước và xe phải cộng thêm tay — V1); KD kiểm tồn bằng ảnh Excel cuối ngày hôm trước (V3); quản đốc kiểm tải trạm trên K1 (KD có bản K1 gửi nhóm nhưng không tự tính được tải trạm và ngày thép về — V2); kế toán kiểm cọc bằng tên người chuyển và số tiền.

### Mẫu điền số (ngày ④)

**BH1 — khác ở**: Đơn 1: 03/11 09:20, Trường THPT B, "100 tủ locker 6 ngăn thép sơn ghi sáng, cần trong 2 tuần, báo giá có VAT", giao đến trường, Đà Nẵng, người nhận P (Zalo + điện thoại). Đơn 2: 03/11 10:20, Nhà máy C (KH-D011), "200 tủ quần áo 2 khoang cho công nhân xưởng mới, giao trước 04/12", khu công nghiệp, người nhận Q. Đại lý E: 04/11 14:00, "24 tủ 6N, giao 06/11", người nhận R.

**BH2 Báo giá dự án — Đơn 1** (`BG-26/0311-06`, KD P, 03/11 15:30)

| Dòng | Tên hàng | SL | Niêm yết | Giảm | Đơn giá | Thành tiền |
|---|---|---|---|---|---|---|
| 1 | `LOCKER-6N`, W378×D450×H1830, thép 0,6 mm, ghi sáng, khóa tay nắm | 100 | 2.230.000 | 10% | 2.007.000 | 200.700.000 |
| | VAT 10% | | | | | 20.070.000 |
| | **Tổng thanh toán** | | | | | **220.770.000** |

Điều kiện: cọc 30% khi ký (**66.231.000**), còn 70% (**154.539.000**) sau nghiệm thu 15–30 ngày; giao từ 11/11; bảo hành 12 tháng. Giảm 10% dự án: Giả định G3.
**Khác ở Đơn 2** (`BG-26/0411-03`): 200 × 1.720.000, giảm 10% → 1.548.000 → **309.600.000**; VAT 30.960.000; tổng **340.560.000**; cọc **102.168.000**; còn **238.392.000**; giao 28/11 (120) và 03/12 (80).
**Khác ở Đại lý E** (`BG-26/0411-04`): 24 × 1.873.200 (= 2.230.000 × 0,84, chiết khấu đại lý 6N 16% — K15) = 44.956.800; VAT 4.495.680; tổng **49.452.480**; nợ 30 ngày.

Lãi dự kiến theo bảng giá thành – lãi của giám đốc (K16); tính lại ở đây để đối chiếu:

| Lãi dự kiến (đồng) | Đơn 1 | Đơn 2 | Đại lý E |
|---|---|---|---|
| Doanh thu chưa VAT | 200.700.000 | 309.600.000 | 44.956.800 |
| − Vật tư | 105.554.400 (100 × 1.055.544) | 150.200.000 (200 × 751.000) | 25.333.056 (24 × 1.055.544) |
| = Lãi góp (giá − vật tư) | 95.145.600 | 159.400.000 | 19.623.744 (817.656 đ/tủ) |
| − Chi phí chuyển đổi 885.910 đ/tủ quy đổi (phần lớn cố định: lương, khấu hao, thuê) | 88.591.000 | 134.658.320 (200 × 0,76 × 885.910) | 21.261.840 |
| **= Lãi sau phân bổ** | **+6.554.600 (3,3%)** | **+24.741.680 (8,0%)** | **−1.638.096 (−3,6%)** |

Căn cứ: Giả định G1, G3, G7, G9, K15 + phép tính. **Lãi góp** = giá bán − vật tư: phần mỗi tủ đóng góp để trang trải chi phí cố định (lương, khấu hao, thuê — phải trả dù có nhận đơn hay không). **Lãi sau phân bổ** = lãi góp − phần chi phí chuyển đổi chia cho tủ đó. Đại lý E giá 1.873.200 vẫn thấp hơn điểm hòa vốn 6N (≈ 1.941.454 — G1) nên lãi sau phân bổ −1.638.096 (−3,6%), nhưng lãi góp +817.656 đ/tủ (= 1.873.200 − 1.055.544) vẫn dương: 24 tủ đóng góp 19.623.744 đ vào chi phí cố định và giữ đại lý, giữ sản lượng. **Giám đốc đã thấy con số này trong bảng của mình và chấp nhận có chủ đích** (không phải chỗ vướng).

**BH3 Hợp đồng bán hàng dự án (Word; giám đốc ký) — Đơn 1** (`HĐ-26/118/THPT-B`, ký 05/11)

| Điều khoản | Nội dung |
|---|---|
| Bên mua / bán | Trường THPT B / CKKLT |
| Hàng, SL, giá | 100 cái `LOCKER-6N`, 2.007.000 đ/cái; 200.700.000 + VAT 10% = 220.770.000 |
| Thanh toán | Cọc 30% = 66.231.000 trong 3 ngày kể từ ký; 70% = 154.539.000 trong 15–30 ngày sau nghiệm thu |
| Giao hàng | 11–12/11/2026 tại trường; nghiệm thu trong 2 ngày sau giao xong |
| Quyền sở hữu | Chuyển khi nghiệm thu (Giả định G30) |
| Bảo hành | 12 tháng kể từ ngày giao xong (Nguồn [1]) |
| Phạt trễ | 0,1%/ngày trên giá trị phần giao trễ (chưa VAT), tối đa 5% giá trị phần đó (K14) |

Bản hợp đồng ký là **giấy** (scan đính kèm); các điều khoản dạng số liệu (giá, SL, ngày giao từng đợt, mốc thanh toán, mức phạt trễ và trần phạt) phải **số hóa** thành trường dữ liệu (xem TruongDuLieu, BH3).

**Khác ở Đơn 2** (`HĐ-26/121/NMC`, ký 05/11 chiều): 200 cái `LOCKER-2K`, 1.548.000 đ/cái; 309.600.000 + VAT = 340.560.000; cọc 102.168.000; giao **2 đợt 28/11 (120) và 03/12 (80)**; **phạt trễ** 0,1%/ngày, tối đa 5% (K14), ví dụ đợt 1 (120 × 1.548.000 = 185.760.000 chưa VAT): trễ 1 ngày phạt 185.760 đ, trần 9.288.000 đ; không kèm điều kiện "nếu thép về 10/11".
**Khác ở Đại lý E** (phiếu đặt hàng `E-1105`, đại lý gửi PDF): 24 × 6N, giá đại lý 1.873.200, **công nợ 30 ngày kể từ ngày hóa đơn** (06/11 → 06/12), giao 06/11; không có hợp đồng Word riêng (hợp đồng nguyên tắc ký từ năm trước — Giả định G30).

**BH4 Hỏi tải/ngày giao (Zalo, Q → quản đốc, Đơn 2)**

| Trường | Giá trị |
|---|---|
| Hỏi | T3 03/11 14:00: "200 tủ 2K giao trước 04/12 xếp được không?" |
| Trả lời | T4 04/11 08:10 (≈ 18 giờ): "Phần dự án ~60 tủ/tuần, tuần 46–49 còn trống; thép về thì làm từ 11/11, giao 2 đợt 28/11 và 03/12" |
| Dựa vào | File K1 (Excel máy quản đốc): các tuần đã chia đơn dự án cũ; quản đốc thấy phần dự án tuần 46–49 còn trống. **KD không mở được file** nên phải hỏi Zalo và chờ quản đốc mở K1 |
| Hứa với khách | Hợp đồng: 28/11 và 03/12, không điều kiện, có phạt trễ (K14) |

**KT3 — khác ở**: cọc Đơn 1: 05/11 15:42, 66.231.000, "THPT B chuyen tien dat coc" (không số hợp đồng; kế toán đối chiếu tên + số tiền); kế toán xác nhận 06/11 08:30. Cọc Đơn 2: 06/11 08:12, 102.168.000, "Nha may C tam ung hop dong", kế toán xác nhận 08:30.

**BH5, BH6, BH7 Đại lý E (24 tủ 6N) — khác ở**: `PX-26/1106-01` (06/11 08:00), vật tư 24 × 1.055.544 = 25.333.056; `BB-26/1106-01` giao 09:20 đại lý ký; HĐĐT `00001631` ngày 06/11, 44.956.800 + VAT 4.495.680 = **49.452.480**, hạn thanh toán 06/12 (Chủ nhật → ghi nhận T2 07/12).

**BH8 Sổ công nợ khách (Excel KD, sheet `CongNo`, tại 06/11)**

| Khách | Kênh | Số HĐ | Ngày lập | Hạn | Phải thu | Đã thu | Còn nợ | Phụ trách |
|---|---|---|---|---|---|---|---|---|
| Đại lý E | đại lý | `00001540` | 19/10 | 18/11 | 42.710.976 | 0 | 42.710.976 | R |
| Đại lý E | đại lý | `00001631` | 06/11 | 06/12 | 49.452.480 | 0 | 49.452.480 | R |
| Trường THPT B | dự án | `HĐ-26/118/THPT-B` | 05/11 | 70% sau nghiệm thu | 220.770.000 | 66.231.000 | 154.539.000 | P |
| Nhà máy C | dự án | `HĐ-26/121/NMC` | 05/11 | 70% sau nghiệm thu | 340.560.000 | 102.168.000 | 238.392.000 | Q |

Ngoài 4 dòng này còn các khách khác (tổng đại lý 904,8 tr, dự án 633,3 tr — Giả định G22). Sổ này **riêng** với sổ công nợ trong MISA: KD ghi khi giao hàng, kế toán ghi khi có hóa đơn hoặc tiền về; hai bên báo nhau trong nhóm Zalo, cuối tháng đối chiếu (V6).

---

## ⑤ Ngày nhận vật liệu — T3 10/11/2026

Chuỗi mua cho Đơn 2 (**đơn dự án lớn, đặt riêng**, ngoài mức tồn K12): đề nghị mua → đơn mua → nhận, cân, đếm → phiếu nhập → hóa đơn → khớp 3 giấy → ủy nhiệm chi theo hạn. (Đề nghị và đơn mua lập từ 05/11; thép về 10/11.) Mọi đơn mua đều có nhập kho: đơn thép tuần `DH-26/1102-01` nhập T6 06/11 (dòng "⑤ lặp" bên dưới).

### Dòng thời gian

| Ngày giờ | Ai | Làm gì | Giấy |
|---|---|---|---|
| T5 05/11 16:00 | Quản đốc → thủ kho, kế toán | Quản đốc báo nhu cầu (190 tủ 2K); thủ kho + kế toán tính phôi 2K (+2% hao) và phụ kiện | **MUA1** |
| 05/11 17:00 | Kế toán (mua hàng) | Lập hai đơn: thép (NCC Thép tấm A) và phụ kiện (NCC Phụ kiện B) | **MUA2** |
| 05/11 17:30 | Giám đốc | "ok" trên Zalo (người trả tiền); quản đốc không duyệt | duyệt |
| T6 06/11 sáng | Kế toán | Gửi đơn cho hai NCC qua Zalo; gửi bản đơn vào nhóm Zalo "Mua hàng – Kho" (thủ kho có bản trước ngày hàng về) | MUA2 |
| **T6 06/11 08:30 (⑤ lặp)** | NCC Thép tấm A → thủ kho | **Thép tuần về** (đơn `DH-26/1102-01`): thủ kho cân sàn, đếm; quản đốc đo độ dày vài tấm; 17:00 phiếu nhập 01-VT, hóa đơn `HD-A-0441` về email | MUA3, **KHO1**, MUA4 |
| T3 10/11 08:30 | NCC Thép tấm A (chành xe) | Thép về: thủ kho cân sàn 3.956 kg, đếm 4 cỡ phôi; quản đốc đo độ dày vài tấm bằng panme | **MUA3** |
| 10/11 14:00 | NCC Phụ kiện B | Phụ kiện về: đếm theo thùng nguyên đai | MUA3 |
| 10/11 17:00 | Thủ kho | Lập phiếu nhập kho 01-VT thép, rồi phụ kiện (17:10); thêm dòng sheet `Nhap` | **KHO1** |
| 10/11 (email) | NCC | Hai hóa đơn điện tử về email kế toán | **MUA4** |
| T4 11/11 | Thủ kho → kế toán | Chuyển phiếu nhập + phiếu cân sang văn phòng | KHO1, MUA3 |
| T5 12/11 | Kế toán | **Chuẩn hóa** hai phiếu nhập theo mẫu Excel của MISA rồi **nhập khẩu** (1 dòng mã phụ kiện lệch mã MISA, sửa rồi nhập lại — K21); khớp 3 giấy; lập đề nghị thanh toán | **MUA5** |
| T6 20/11 | Giám đốc | Duyệt hồ sơ thép, ký UNC trên ngân hàng điện tử (hạn 21/11) | **MUA6**, **MUA7** |
| T5 10/12 | Giám đốc | UNC phụ kiện (hạn 10/12) | MUA6 |

Kiểm tra: **quản đốc kiểm chất lượng** (độ dày, gỉ), **không ghi số đo** (Giả định G30; chỉ khi không đạt mới lập 03-VT); **thủ kho kiểm số lượng** theo phiếu NCC; **kế toán kiểm 3 giấy** khớp; **giám đốc kiểm hồ sơ rồi trả**. Người tính–đặt (thủ kho + kế toán) ≠ người "ok" và trả (giám đốc); quản đốc kiểm chất lượng nhận, không duyệt đơn: **ổn**.

### Mẫu điền số (ngày ⑤)

**MUA1 — khác ở**: quản đốc báo nhu cầu 05/11 16:00 ("Đơn 2: 190 tủ 2K, bắt đầu 11/11"); thủ kho + kế toán tính, tin đề nghị 16:30: phôi 2K cho 190 tủ + 2% hao: hông 388 · lưng 194 · khay 969 · cánh 388 (cộng 1.939 cái ≈ 3.950 kg) và phụ kiện cho 190 tủ. Lý do: **đơn dự án lớn đặt riêng, không nằm trong mức đặt bù tuần (K12)**.

**MUA2 — khác ở**

| Trường | Đơn thép | Đơn phụ kiện |
|---|---|---|
| Số đơn | `DH-26/1105-01` | `DH-26/1105-02` |
| NCC | NCC Thép tấm A | NCC Phụ kiện B |
| Hàng | Phôi 2K hông 388 · lưng 194 · khay 969 · cánh 388 = 1.939 cái (≈ 3.950 kg) | Khóa 380 bộ × 45.000 = 17.100.000 · suốt treo 380 × 12.000 = 4.560.000 · bản lề 1.140 × 3.500 = 3.990.000 |
| Thành tiền ước | 3.950 × 22.900 = 90.455.000 + VAT 9.045.500 = **99.500.500** | 25.650.000 + VAT 2.565.000 = **28.215.000** |
| Giao dự kiến = nhập kho, hạn trả | 10/11 (phiếu `PN-26/1110-01`); 11 ngày sau hóa đơn | 10/11 (`PN-26/1110-02`); 30 ngày |
| Người lập, duyệt, gửi | Thủ kho + kế toán tính, kế toán đặt; giám đốc "ok" (quản đốc không duyệt); bản đơn gửi nhóm Zalo "Mua hàng – Kho" | như đơn thép |

Khóa 45.000 đ: Nguồn [23]; bản lề 3.500 đ: Nguồn [24] (khoảng 2.640–4.200); suốt treo áo 12.000 đ: Giả định G7. Tai khóa, chân, đinh rút, nhãn lấy từ tồn phụ kiện tháng. Lô ~4 t nhỏ hơn mức chuyến ≥ 5 t của giả định cước 1.000 đ/kg (G8): cước thực có thể cao hơn (chỗ nghi).

**MUA3 Phiếu cân + phiếu giao của NCC (đính kèm; DN lấy ra)**

| Trường lấy ra | Phiếu NCC | Thủ kho cân/đếm |
|---|---|---|
| Ngày giờ giao | 10/11 08:30 | 08:35 |
| Số đơn tham chiếu | `DH-26/1105-01` | (ghi tay lên phiếu) |
| Khối lượng | 3.956 kg | 3.956 kg (cân sàn) |
| Số cái hông / lưng / khay / cánh | 388 / 194 / 969 / 388 | 388 / 194 / 969 / 388 (khớp) |
| Biển số xe, người giao | `43C-xxxxx` (chành xe), lái xe | — |

3.956 kg là ví dụ (+6 kg so với ước). Phôi lưng 2K **cùng cỡ** lưng 6N: thủ kho xếp chung khu → từ đây không biết lưng nào của đơn nào (V7).

**KHO1 Phiếu nhập kho 01-VT (thép)** — mẫu theo Nguồn [86]; 2 liên

| Trường | Giá trị |
|---|---|
| Số, ngày | `PN-26/1110-01`, 10/11/2026 17:00 |
| Người giao / theo | Lái xe chành xe, đại diện NCC Thép tấm A / `DH-26/1105-01` |
| Nhập tại | Kho vật tư (khu thép) |
| Phôi hông 499,6×1815 | theo chứng từ 388 — **thực nhập 388** |
| Phôi lưng 414,4×1815 | 194 — **194** |
| Phôi khay 409,6×502,4 | 969 — **969** |
| Phôi cánh 387,6×940,6 | 388 — **388** |
| Cộng (kg cân) | 3.956 — **3.956**, đơn giá 22.900, **thành tiền 90.592.400** (theo hóa đơn MUA4; khác đơn 90.455.000 vì kg cân thực) |
| Luồng liên | Liên 1 nơi lập; liên 2 thủ kho giữ rồi chuyển kế toán 11/11 |
| Chữ ký | Người giao, thủ kho, kế toán |

**Khác ở phiếu phụ kiện** (`PN-26/1110-02`, 17:10): khóa 380 bộ (đếm thùng nguyên đai), suốt treo 380, bản lề 1.140 (đếm hộp); cộng **25.650.000**.

**MUA4 Hóa đơn điện tử mua vào (đính kèm; DN lấy ra)**

| Trường lấy ra | Hóa đơn thép | Hóa đơn phụ kiện |
|---|---|---|
| Số, ký hiệu | `HD-A-0457` | `HD-B-0112` |
| Ngày | 10/11 | 10/11 |
| Người bán | NCC Thép tấm A | NCC Phụ kiện B |
| Hàng | Phôi thép 3.956 kg × 22.900 | khóa, suốt treo, bản lề |
| Tiền hàng, VAT 10% | 90.592.400; 9.059.240 | 25.650.000; 2.565.000 |
| **Tổng** | **99.651.640** | **28.215.000** |
| Hạn trả | 21/11 (11 ngày) | 10/12 (30 ngày) |

Hóa đơn mua vào từ **5 triệu đồng** (gồm VAT) trở lên phải có chứng từ thanh toán không dùng tiền mặt mới được khấu trừ VAT: Nghị định 181/2025/NĐ-CP Điều 26 (Nguồn [93], chưa mở văn bản gốc).

**MUA5 Hồ sơ thanh toán — "3 giấy khớp" + đề nghị thanh toán (kế toán, 12/11)**

| Mặt hàng | Đơn | Phiếu nhập | Hóa đơn | Kết quả |
|---|---|---|---|---|
| Thép (kg) | 3.950 (ước) | 3.956 | 3.956 | **Lệch 6 kg = 137.400 đ** so với đơn; chấp nhận vì cân thực (kế toán ghi chú) |
| Thép (cái) | 1.939 | 1.939 | — (hóa đơn tính kg) | Khớp |
| Khóa / suốt treo / bản lề | 380 / 380 / 1.140 | 380 / 380 / 1.140 | 380 / 380 / 1.140 | Khớp |

Đề nghị thanh toán (mẫu 05-TT — Nguồn [90]; tài liệu hướng dẫn, DN được tự thiết kế nếu đủ nội dung — Nguồn [92]): số `DNTT-26/1112-01`, người đề nghị kế toán, người nhận NCC Thép tấm A, **99.651.640**, kèm đơn + phiếu nhập + hóa đơn, hạn 21/11; giám đốc ký.

**MUA6 Ủy nhiệm chi (giám đốc tự thao tác ngân hàng điện tử)**

| Lần | Ngày | Người nhận | Số tiền | Nội dung |
|---|---|---|---|---|
| 1 | T6 20/11 | NCC Thép tấm A | **99.651.640** | Thanh toán `HD-A-0457` |
| 2 | T5 10/12 | NCC Phụ kiện B | **28.215.000** | Thanh toán `HD-B-0112` |

Kế toán ghi giảm công nợ MISA sau khi giám đốc báo/đưa ảnh màn hình.

**MUA7 Sổ công nợ NCC (Excel kế toán + MISA)** — tại 12/11

| NCC | Hóa đơn | Ngày | Hạn | Phát sinh | Đã trả | Còn |
|---|---|---|---|---|---|---|
| NCC Thép tấm A | `HD-A-0441` (đơn tuần 46, cân 5.702 kg) | 06/11 | 17/11 | 143.633.380 | 0 | 143.633.380 |
| NCC Thép tấm A | `HD-A-0457` | 10/11 | 21/11 | 99.651.640 | 0 | 99.651.640 |
| NCC Phụ kiện B | `HD-B-0112` | 10/11 | 10/12 | 28.215.000 | 0 | 28.215.000 |

`HD-A-0441`: 5.702 kg × 22.900 = 130.575.800 + VAT 13.057.580. Hạn trả mỗi dòng là mốc để giám đốc ký UNC.

**⑤ lặp — T6 06/11, nhập thép tuần `DH-26/1102-01` (chỉ ghi khác số)**

| Giấy | Khác ở |
|---|---|
| MUA3 | Phiếu NCC 06/11 08:30; cân sàn **5.702 kg** (đơn ước 5.695; +7 kg); 6N: hông 225 · lưng 113 · khay 786 · cánh 674 = 1.798 cái, khớp; phôi mẫu khác tính theo kg (chưa bóc 4 cỡ — nội suy G7) |
| KHO1 | `PN-26/1106-01`, 06/11 17:00; thực nhập 5.702 kg × 22.900 = **130.575.800** (khác đơn 130.415.500 vì kg cân thực); liên 2 sang kế toán 09/11 |
| MUA4 | `HD-A-0441`, 06/11; 130.575.800 + VAT 13.057.580 = **143.633.380**; hạn trả 17/11 (11 ngày) |
| MUA5, MUA6, MUA7 | khớp 3 giấy cùng cách ngày 12/11; UNC 17/11 (ở ⑧ — MUA6); dòng sổ công nợ ở MUA7 bên trên |
| Gửi nhóm "Mua hàng – Kho" | Bản đơn đã có từ 02/11 11:40: thủ kho đối chiếu khối lượng ước với phiếu cân; thủ kho vẫn phải lướt tin để tìm đơn (V8) |

Các T6 sau (13, 20, 27/11, 04/12) lặp cùng cách: đơn đặt T2 = lượng xuất tuần trước, nhập T6.

**SX3 — khác ở** (lĩnh vật tư hằng ngày, ví dụ T4 11/11 07:50, quản đốc, theo bảng việc ngày SX10): phôi 2K cho 11 tủ trong ngày (42 tủ làm trong 4 ngày 11–14/11 ≈ 10,5 tủ/ngày; Giả định G30 — số ví dụ) — hông 23 · lưng 12 · khay 57 · cánh 23 (bảng kê ND3: 2 · 1 · 5 · 2 cái/tủ, +2% hao, làm tròn lên); phôi lưng 2K lẫn khu lưng 6N; tổng phôi 2K 42 tủ cả tuần = hông 86 · lưng 43 · khay 215 · cánh 86 lĩnh dần theo ngày. **SX2 — khác ở**: lệnh `LSX-T46/2026` (T2 09/11) thêm dòng `LOCKER-2K` 42 tủ cho `HĐ-26/121/NMC`, bắt đầu 11/11; các tuần 47, 48, 49: 63 · 63 · 22 (tổng 190, bảng kê phôi 1.939 cái lĩnh dần theo ngày).

---

## ⑥ Ngày giao hàng lớn — 11–12/11 (Đơn 1) và 27–28/11 (Đơn 2 đợt 1)

Phiếu xuất kho, chuyến xe, biên bản, nghiệm thu, hóa đơn, theo dõi thu 70%.

### Dòng thời gian Đơn 1

Quy tắc xuất kho từng đợt: K18. Đơn 1 là một đợt giao 100 tủ (11–12/11), lấy từ kho 6N.

| Ngày giờ | Ai | Làm gì | Giấy |
|---|---|---|---|
| T3 10/11 08:30 | Quản đốc + thủ kho | **Xác nhận hàng đủ** cho Đơn 1: lấy từ kho 6N, tồn cuối 09/11 là 98 (ảnh Excel trong nhóm Zalo); không có lệnh sản xuất riêng, chỉ phải giữ tồn | KHO4 (ảnh) |
| 10/11 09:00 | KD P | **Yêu cầu xuất**: tin báo xuất hàng vào nhóm "Kho – Giao hàng" theo `HĐ-26/118/THPT-B` (11/11: 72 tủ, 3 chuyến; 12/11: 28 tủ, 2 chuyến; người nhận thầy phụ trách); đồng thời gọi, nhắn Zalo **báo khách lịch giao** | **BH14** |
| 10/11 09:30 | Kế toán | **Xác nhận điều kiện thanh toán**: Đơn 1 đã nhận cọc 66.231.000 (05/11, đã xác nhận 06/11) đúng hợp đồng → đủ điều kiện xuất; không giao trước cọc nên không cần giám đốc duyệt; trả lời "ok" trong nhóm | KT3, BH14 |
| 10/11 16:30 | Thủ kho → lái xe | Lập lịch chuyến 11/11 (3 chuyến × 24) và 12/11 (24 + 4), gửi lái xe trong nhóm; lái xe nhận lịch | **BH12** |
| T4 11/11 07:45 | Thủ kho | Soạn 72 tủ 6N (tồn đầu ngày 98) theo BH14, ghi xuất sheet thành phẩm, lập 02-VT | **BH5** `PX-26/1111-01`, KHO3 |
| 11/11 | Lái xe (3 chuyến × 24) | Giao 72 tủ; khách ký biên bản mỗi chuyến; lái xe mang bản gốc về kế toán | BH6, BH12 |
| T5 12/11 07:45 | Thủ kho, lái xe (24 + 4) | Soạn 28 tủ (tồn đầu ngày 29), lập 02-VT, giao 2 chuyến; khách ký | BH5 `PX-26/1112-01`, BH6 |
| T6 13/11 | Trường (thầy phụ trách, hiệu trưởng) | Ký biên bản nghiệm thu 100/100; KD P báo kế toán trong nhóm | BH6 `BB-26/1113-01` |
| 13/11 | Kế toán | Kiểm biên bản có chữ ký khách, xuất HĐĐT 220.770.000, gửi khách qua email, ghi dòng công nợ 70% | BH7 `00001666`, **BH8** |
| 30/11 | KD P + kế toán | KD P nhắc khách thanh toán 70% (hạn dự kiến 28/11–13/12); kế toán theo dõi thu | BH8 |
| T5 03/12 | Trường → kế toán | Chuyển 154.539.000 (20 ngày sau nghiệm thu); kế toán xác nhận trên app, ghi MISA; KD P cập nhật Excel công nợ | KT3, BH8 |

Đơn 1 lấy 100 tủ từ kho 6N: tồn 98 đầu 11/11 ⇒ đủ 72; 12/11 tồn 29 ⇒ đủ 28 cho đơn nhưng **khách lẻ 6N phải chờ** (đến 20/11 mới hết chờ): kế hoạch tuần 46–47 tăng 6N lên 125 để hồi tồn (xem ⑦). Xe 11/11 chạy 3 chuyến nên 2 đơn lẻ trong ngày tự lấy hoặc dồn sang 12/11.

### Dòng thời gian Đơn 2 đợt 1 (giao 27–28/11, 120 tủ 2K)

| Ngày giờ | Ai | Làm gì | Giấy |
|---|---|---|---|
| T4 25/11 17:00 | Quản đốc + thủ kho | **Quản đốc xác nhận hàng làm theo đơn đã đủ cho đợt 1**: 2K đã nhập kho thành phẩm đủ (tồn 10 + 110 tủ mới làm từ 11/11; tuần 48 còn tiếp tục); thủ kho đối chiếu sheet thành phẩm | SX9, KHO3, KHO4 |
| T5 26/11 08:30 | KD Q | Sau xác nhận của quản đốc, **báo khách lịch giao** đợt 1 (27/11 72 tủ, 28/11 48 tủ, giao tại cổng nhà máy) và gửi **yêu cầu xuất** vào nhóm "Kho – Giao hàng" theo `HĐ-26/121/NMC` | **BH14** |
| 26/11 09:15 | Kế toán | **Xác nhận điều kiện thanh toán**: Đơn 2 đã nhận cọc 102.168.000 (06/11, đã xác nhận 08:30 cùng ngày) đúng hợp đồng → đủ điều kiện; không giao trước cọc nên không cần giám đốc duyệt | KT3, BH14 |
| 26/11 16:30 | Thủ kho → lái xe | Lập lịch 5 chuyến (27/11: 3; 28/11: 2) và báo phí bốc xếp tại cổng; lái xe nhận lịch | **BH12** |
| T6 27/11 07:30 | Thủ kho, lái xe (3 chuyến) | Soạn 72 tủ 2K (10 tồn + 62 mới), lập 02-VT, giao 3 chuyến; Nhà máy C (hành chính nhà máy) ký biên bản từng chuyến | **BH5** `PX-26/1127-01`, BH6 `BB-26/1127-01` |
| T7 28/11 07:30 | Kế toán + giám đốc | Phiếu chi tạm ứng 500.000 đ cho lái xe (bốc xếp tại cổng): kế toán lập, giám đốc duyệt và chi (thủ quỹ), lái xe nhận | **KT2** `PC-26/1128-01` |
| 28/11 | Thủ kho, lái xe (2 chuyến) | Soạn 48 tủ (đủ đợt 1: 120), lập 02-VT, giao; khách ký; lái xe nộp biên lai bốc xếp | BH5 `PX-26/1128-01`, BH6 `BB-26/1128-01` |
| 28/11 17:00 | KD Q | Báo giám đốc, kế toán, quản đốc trong nhóm: đợt 1 giao xong 120/120 (nghiệm thu một lần sau đợt 2); kế toán chưa xuất hóa đơn | BH14 (tin trả lời) |

### Dòng thời gian Đơn 2 đợt 2 (giao 03–04/12, 80 tủ 2K) và nghiệm thu

| Ngày giờ | Ai | Làm gì | Giấy |
|---|---|---|---|
| T4 02/12 08:00 | Quản đốc + thủ kho | **Quản đốc xác nhận hàng đủ cho đợt 2**: 80 tủ 2K mới còn lại đã làm xong (tuần 49 xong 22 tủ cuối) và nhập kho thành phẩm | SX9, KHO3, KHO4 |
| 02/12 09:00 | KD Q | **Báo khách lịch giao** đợt 2 (03/12 48 tủ, 04/12 32 tủ) và gửi **yêu cầu xuất** vào nhóm theo `HĐ-26/121/NMC` | **BH14** |
| 02/12 09:30 | Kế toán | **Xác nhận điều kiện thanh toán**: cọc 102.168.000 đã nhận, đợt 1 đã giao đủ; không vượt, không giao trước cọc → không cần giám đốc duyệt | KT3, BH14 |
| 02/12 16:30 | Thủ kho → lái xe | Lập lịch 4 chuyến (03/12: 24 + 24; 04/12: 24 + 8), xếp xe công ty cùng tuần Đơn 3 (xem ⑦); lái xe nhận lịch | **BH12** |
| T5 03/12 và T6 04/12 | Thủ kho, lái xe (2 + 2 chuyến) | Soạn từng ngày, lập 02-VT, giao; khách ký từng chuyến | BH5 `PX-26/1203-01`, `PX-26/1204-01`, BH6 `BB-26/1203-01`, `BB-26/1204-01` |
| T7 05/12 | Nhà máy C (hành chính + đại diện nhà máy) | Ký biên bản nghiệm thu 200/200 | BH6 `BB-26/1205-01` |
| 05/12 | Kế toán | Kiểm biên bản có chữ ký khách, xuất HĐĐT 340.560.000, gửi email; ghi dòng công nợ 70% | BH7 `00001780`, **BH8** |
| T2 28/12 | Nhà máy C → kế toán | Chuyển 70% = 238.392.000 (23 ngày sau nghiệm thu); kế toán xác nhận trên app, ghi MISA; KD Q cập nhật Excel công nợ | KT3, BH8 |

**Ai yêu cầu · ai duyệt · ai làm · ai nhận / được báo (ngày ⑥)**

| Việc | Yêu cầu | Duyệt / xác nhận | Làm | Nhận / được báo |
|---|---|---|---|---|
| Hàng đủ để hẹn giao | KD (P, Q) hỏi | Quản đốc xác nhận (hàng làm theo đơn đã nhập kho thành phẩm đủ số đợt) | Quản đốc, thủ kho đối chiếu sheet | KD hẹn khách; kế toán, giám đốc thấy trong nhóm |
| Xuất kho từng đợt | KD phụ trách đơn (BH14) | Kế toán xác nhận điều kiện thanh toán (cọc đúng hợp đồng / hạn mức); giám đốc chỉ duyệt khi vượt hạn mức hoặc giao trước cọc (K18) | Thủ kho soạn, lập 02-VT, ghi xuất Excel | Khách (KD báo lịch), lái xe (lịch chuyến BH12) |
| Giao hàng | BH12 của thủ kho | — | Lái xe | Khách ký biên bản; kế toán nhận bản gốc |
| Chi tạm ứng bốc xếp | Lái xe / thủ kho đề nghị | Giám đốc duyệt phiếu chi | Kế toán lập, giám đốc chi | Lái xe nhận, nộp biên lai |
| Hóa đơn + thu 70% | Kế toán sau nghiệm thu | Kế toán kiểm biên bản có chữ ký | Kế toán xuất HĐĐT, theo dõi thu; KD nhắc khách | Khách (email), giám đốc (MISA) |

Kiểm tra: thủ kho kiểm số lượng soạn so với tin BH14 và hợp đồng; kế toán xác nhận điều kiện thanh toán trước khi cho xuất; khách kiểm tại chỗ và ký; kế toán kiểm biên bản có chữ ký khách trước khi xuất hóa đơn (nghiệm thu chỉ có trong Word/giấy — V13: không lưu lô tủ nào của đơn nào).

### Mẫu điền số (ngày ⑥)

**BH14 — khác ở** (tin báo xuất hàng dự án, mỗi đợt một tin; không có số phiếu — V8)

| Trường | Đơn 1 (10/11 09:00) | Đơn 2 đợt 1 (26/11 08:30) | Đơn 2 đợt 2 (02/12 09:00) |
|---|---|---|---|
| Mã đơn / hợp đồng | `HĐ-26/118/THPT-B` | `HĐ-26/121/NMC` | `HĐ-26/121/NMC` |
| Người yêu cầu xuất (KD phụ trách) | KD P | KD Q | KD Q |
| Hàng, ngày giao, chuyến | 100 × 6N (kho): 11/11 72 tủ 3 chuyến; 12/11 28 tủ 2 chuyến | 120 × 2K: 27/11 72 tủ 3 chuyến; 28/11 48 tủ 2 chuyến | 80 × 2K: 03/12 48 tủ 2 chuyến; 04/12 32 tủ 2 chuyến |
| Người nhận, địa chỉ | Thầy phụ trách thiết bị, trường (Đà Nẵng) | Hành chính Nhà máy C, cổng khu công nghiệp | như đợt 1 |
| Hàng đủ (quản đốc xác nhận) | Tồn 6N cuối 09/11 = 98 | 25/11 17:00: 2K đã nhập kho đủ 120 (10 + 110) | 02/12 08:00: 80 tủ mới đã nhập kho |
| Thanh toán / điều kiện | Cọc 30% = 66.231.000 | Cọc 30% = 102.168.000 | Cọc đã nhận; đợt 1 giao đủ |
| Kế toán xác nhận điều kiện thanh toán | 10/11 09:30, đủ | 26/11 09:15, đủ | 02/12 09:30, đủ |
| Giám đốc duyệt nếu vượt hạn mức / giao trước cọc | Không cần | Không cần | Không cần |
| Hóa đơn | Sau nghiệm thu 13/11 | Sau nghiệm thu 05/12 | như đợt 1 |

**KT3 xác nhận cọc — khác ở** (kế toán đối chiếu tên người chuyển + số tiền với hợp đồng trước khi xác nhận điều kiện xuất): Đơn 1 `HĐ-26/118/THPT-B` cọc 66.231.000 nhận 05/11 15:42, xác nhận 06/11 08:30, dùng cho tin xuất 10/11 09:30; Đơn 2 `HĐ-26/121/NMC` cọc 102.168.000 nhận 06/11 08:12, xác nhận 06/11 08:30, dùng cho tin xuất 26/11 09:15 và 02/12 09:30.

**BH5 — khác ở**: `PX-26/1111-01` (11/11, 72 tủ 6N theo `HĐ-26/118/THPT-B`, vật tư 72 × 1.055.544 = 75.999.168); `PX-26/1112-01` (12/11, 28 tủ, 29.555.232); cộng vật tư 105.554.400. Đơn 2: `PX-26/1127-01` (27/11, 72 tủ 2K, 54.072.000), `PX-26/1128-01` (28/11, 48 tủ, 36.048.000), `PX-26/1203-01` (03/12, 48 tủ, 36.048.000), `PX-26/1204-01` (04/12, 32 tủ, 24.032.000); cộng 150.200.000.

**BH6 Biên bản giao nhận + nghiệm thu dự án (Word) — Đơn 1**

| Chuyến | Ngày | SL | Tình trạng | Người nhận |
|---|---|---|---|---|
| 1 | 11/11 | 24 | Đủ, nguyên thùng | Thầy phụ trách |
| 2 | 11/11 | 24 | Đủ | " |
| 3 | 11/11 | 24 | Đủ | " |
| 4 | 12/11 | 24 | Đủ | " |
| 5 | 12/11 | 4 | Đủ | " |
| **Cộng** | | **100** | Nghiệm thu 13/11: 100/100, không lỗi | Hiệu trưởng ký, đóng dấu |

Số `BB-26/1113-01`.

**BH6 — Đơn 2** (`HĐ-26/121/NMC`; bên nhận: hành chính Nhà máy C)

| Chuyến | Ngày | SL | Tình trạng | Số biên bản |
|---|---|---|---|---|
| 1, 2, 3 | 27/11 | 24 + 24 + 24 | Đủ | `BB-26/1127-01` |
| 4, 5 | 28/11 | 24 + 24 | Đủ (đợt 1: 120) | `BB-26/1128-01` |
| 6, 7 | 03/12 | 24 + 24 | Đủ | `BB-26/1203-01` |
| 8, 9 | 04/12 | 24 + 8 | Đủ (đợt 2: 80) | `BB-26/1204-01` |
| **Nghiệm thu** | T7 05/12 | **200/200** | Không lỗi; đại diện nhà máy ký, đóng dấu | `BB-26/1205-01` |

**BH7 — khác ở**: Đơn 1 lập sau nghiệm thu, 13/11, số `00001666`, 200.700.000 + 20.070.000 = **220.770.000**. Đơn 2 lập 05/12, số `00001780`, 309.600.000 + 30.960.000 = **340.560.000**. (Hợp đồng ghi chuyển quyền sở hữu khi nghiệm thu; theo NĐ 123/2020 Điều 9, hóa đơn lập khi chuyển giao quyền sở hữu hoặc sử dụng — nếu hợp đồng không ghi, phải lập từ ngày giao: chỗ còn nghi.)

**BH12 Lịch chuyến xe — 11/11 và 27–28/11** (thủ kho lập sau khi kế toán xác nhận điều kiện; gửi lái xe trong nhóm "Kho – Giao hàng"; lái xe nhận, quản đốc thấy để không xếp trùng ca)

| Ngày | Chuyến | Đơn | SL | Ghi chú |
|---|---|---|---|---|
| 11/11 | 1, 2, 3 | Đơn 1 | 24 + 24 + 24 | Xe công ty kín cả ngày |
| 12/11 | 4, 5 | Đơn 1 | 24 + 4 | + đơn lẻ dồn |
| 27/11 | 1, 2, 3 | Đơn 2 đợt 1 | 24 × 3 | Giao rải 2 ngày: xe công ty đủ (nằm trong bình quân 2,2 chuyến/ngày) |
| 28/11 | 4, 5 | Đơn 2 đợt 1 | 24 × 2 | |
| 03/12, 04/12 | 1–2, 3–4 | Đơn 2 đợt 2 | 24+24 \| 24+8 | Cùng tuần Đơn 3 giao 01–02/12: xem ⑦ (thuê xe ngoài) |

**KT2 Phiếu chi 02-TT (chi nhỏ tiền mặt)** — thủ kho / lái xe đề nghị, kế toán lập, giám đốc duyệt và chi — Nguồn [86]; mẫu mới theo Thông tư 99/2025 từ 01/01/2026 chưa xác minh (Nguồn [94])

| Trường | Giá trị |
|---|---|
| Số, ngày | `PC-26/1128-01`, 28/11/2026 07:30 |
| Họ tên người nhận | Lái xe giao nhận |
| Lý do chi | Tạm ứng phí bốc xếp tại cổng giao `LOCKER-2K` cho Nhà máy C |
| Số tiền | **500.000** (năm trăm nghìn đồng) |
| Chữ ký | Người lập (kế toán), kế toán trưởng/giám đốc (duyệt), thủ quỹ (= giám đốc), người nhận |
| Sau chuyến | Lái xe nộp hóa đơn/biên lai bốc xếp; kế toán ghi MISA |

**KT3 — khác ở**: 70% Đơn 1: 03/12, 154.539.000, "Thanh toan tien tu" (không số hợp đồng; kế toán đối chiếu tên + số tiền). 70% Đơn 2: 28/12, 238.392.000.

**BH8 — Đơn 2** (05/12): Nhà máy C, HĐĐT `00001780`, còn nợ 238.392.000, hạn dự kiến 20/12–04/01 (15–30 ngày sau nghiệm thu 05/12); chuyển thành "đã thu đủ" khi KD Q báo ngày 28/12 (kế toán xác nhận trên app trước).

**BH8 — khác ở** (13/11): Trường THPT B, HĐĐT `00001666`, còn nợ 154.539.000, hạn dự kiến 28/11–13/12 (15–30 ngày sau nghiệm thu); dòng chuyển thành "đã thu đủ" khi KD P báo ngày 03/12; kế toán MISA chỉ biết khi giấy báo Có về (khác thời điểm với Excel KD).

---

## ⑦ Đơn gấp và tăng ca — tuần 17–21/11/2026 (giao 01–02/12)

**Đơn 3: Bệnh viện D, 80 tủ `LOCKER-6N`, hạn 2 tuần** (khu khám mới khai trương 03/12, giao chậm nhất 02/12), phụ phí gấp ~12% trên giá dự án. Tồn 6N đang thấp vì Đơn 1 vừa lấy 100 tủ (11–12/11). Việc phải làm: báo giá có phụ phí, **quản đốc chỉnh kế hoạch tuần trước (dồn 40 tủ 6N vào phần làm sẵn), tăng ca phần còn thiếu 18 tủ**, mua thép bổ sung, **phiếu tăng ca**, thuê xe ngoài vì giao dồn. **Đơn 2 không được vỡ lịch.**

### Dòng thời gian

| Ngày giờ | Ai | Làm gì | Giấy |
|---|---|---|---|
| T3 17/11 08:40 | Phòng vật tư Bệnh viện D → KD Q | Gọi + Zalo: 80 tủ 6N, giao trước 02/12 | **BH1** |
| 17/11 08:55 | Q → thủ kho | Ảnh Excel cuối 16/11: 6N = 21. Q cộng thêm 11 khách lẻ đang chờ 6N trong nhóm Zalo "Kho – Giao hàng" → khả dụng 10 (gộp từ ảnh Excel 1 máy kho và nhóm Zalo) | KHO4 |
| 17/11 09:10 | Q → quản đốc | Zalo hỏi tải/ngày giao | **BH4** |
| 17/11 11:30 | Quản đốc → KD Q | Trả lời sau 2 giờ 20 phút: "6N tuần 47–48 chỉ đủ hàng thường, thiếu 58 tủ; tôi dồn 40 tủ vào làm sẵn (bớt 4N, 3N, 6V, 1T), 18 tủ còn lại phải tăng ca" (quản đốc tính trên K1 và bảng tồn); Q nhận để hẹn khách | BH4 |
| 17/11 13:00 | Giám đốc | Mở bảng giá thành – lãi của mình: dự án 6N giảm 10% lãi +3,3% theo bảng; đơn gấp nằm ngoài bảng nên tự cộng tăng ca, xe thuê rồi nói với Q: "đơn gấp thì cộng ~12%" (K7). **Chưa có công thức phụ phí**, tính thủ công trên Excel ngoài bảng | — |
| 17/11 14:00 | Q | Báo giá Excel có dòng phụ phí gấp, gửi Zalo + email | **BH2** |
| 17/11 15:00 | Quản đốc (làm); tổ trưởng, thủ kho, giám đốc được báo | **Chỉnh kế hoạch tuần trước, tăng ca sau**: sửa K1 tuần 47–48 trên bảng trắng, dồn **40 tủ 6N** vào làm sẵn (tuần 47 +20, tuần 48 +20), bớt 4N −15, 3N −12, 6V −8, 1T −5; **18 tủ còn lại tăng ca**: đột, chấn bán thành phẩm 18 thân 6N ở **ca 2 tối 17–18/11**; tổ trưởng chụp bảng gửi nhóm Zalo xưởng; thủ kho biết tồn bốn mẫu còn ~78; giám đốc xem ảnh bảng | **SX1**, **SX2**, SX10 |
| 17/11 15:30 | Thủ kho + kế toán (quản đốc đã báo nhu cầu 58 tủ lúc 15:00) | Tính phôi 6N cho 58 tủ 6N thêm (40 dồn + 18 tăng ca; phôi bốn mẫu kia bớt 40 tủ ở lại tồn); lấy từ tồn thép trước (tồn đầu tuần K12 đã tính cả tăng ca), đặt bù đúng lượng xuất thêm | **MUA1** |
| 17/11 16:30 | Kế toán | Đơn mua `DH-26/1117-01`; giám đốc "ok" Zalo 17:00; gửi NCC và nhóm Zalo "Mua hàng – Kho" | **MUA2** |
| 17/11 17:30 | Khách | Zalo "đồng ý" | — |
| T4 18/11 08:30 | Giám đốc | Ký hợp đồng Bệnh viện D | BH3 |
| 18/11 10:00 | Quản đốc (yêu cầu tăng ca) | Lập phiếu đề nghị tăng ca cho tối 19/11 (nhóm hàn – mài 6 người) và tối 20/11 (nhóm lắp 4 người), mỗi nhóm 4 giờ; tổ trưởng báo nhóm; người lao động ký đồng ý | **NS5** |
| 18/11 11:30 | Giám đốc | Duyệt phiếu (số giờ, số người); 12:00 nộp hành chính; hành chính báo lại quản đốc kết quả kiểm trần (14:00) | NS5 |
| 18/11 14:00 | Hành chính | Mở các file tháng đã xuất từ máy chấm công, gộp giờ làm thêm đã có của từng người để kiểm trần cho giờ dự kiến trong phiếu (≤ 40 giờ/tháng, ≤ 200 giờ/năm) | **NS6** |
| 18/11 15:20 | Bệnh viện D | Chuyển cọc 59.342.976 | KT3 |
| T5 19/11 16:30–20:30 | Nhóm hàn – mài 6 người (tổ trưởng báo, thợ làm); quản đốc nhận số thân | Tăng ca 4 giờ: hàn, mài **18 thân** 6N (bán thành phẩm đột, chấn ca 2 tối 17–18/11); tủ hàn qua phosphat ngay tối 19 | SX4, NS2 |
| T6 20/11 ca 1; 16:30–20:30 | Thợ sơn ca 1; nhóm lắp 4 người (tổ trưởng báo, thợ làm) | Sơn 18 tủ trong ca 1 ngày 20/11; tối 20/11 nhóm lắp tăng ca 4 giờ: **lắp 18 tủ** (nhóm hàn – mài không tăng ca tối này) | SX4, NS2 |
| T7 21/11 08:30 | NCC Thép tấm A | Thép bổ sung về: cân 1.318 kg, đếm 949 cái | MUA3, KHO1 |
| T7 21/11 08:00 | Thủ kho (nhận); quản đốc xác nhận số lắp | Nhập kho thành phẩm **18 tủ 6N** tăng ca (lắp xong tối 20/11); cùng tuần 47: 20 tủ 6N dồn làm sẵn nhập dần 17–21/11 theo từng ngày | SX9 |
| T2 23/11 – T7 28/11 | Quản đốc (lập K1 tuần 48 T7 21/11 14:30); thợ ca 1; thủ kho nhập | Tuần 48 làm sẵn 6N 130 (**+20 dồn**; 4N −7, 3N −6, 6V −4, 1T −3 so với tuần mẫu), nhập kho hằng ngày; không còn tăng ca | SX1, SX9 |
| T3 24/11 | KD Q → thủ kho → giám đốc | Q báo giao dồn 02/12; thủ kho đề nghị thuê 2 chuyến xe ngoài; giám đốc duyệt chi 6.000.000 (2 × 3.000.000 — K6) trong nhóm Zalo; thủ kho đặt hãng xe | **BH13** |
| T2 30/11 16:30 | Quản đốc + thủ kho | **Xác nhận hàng đủ** cho Đơn 3: 80 tủ 6N (18 tủ tăng ca nhập kho 21/11 + 40 tủ dồn làm sẵn nhập tuần 47–48 + 22 từ tồn kho theo kế hoạch hiện hành) | SX9, KHO3, KHO4 |
| 30/11 17:00 | KD Q | **Yêu cầu xuất** vào nhóm "Kho – Giao hàng" theo `HĐ-26/130/BVD` (01/12 48 tủ 2 chuyến xe công ty; 02/12 32 tủ 2 xe thuê; người nhận phòng vật tư Bệnh viện D) và **báo khách lịch giao** | **BH14** |
| 30/11 17:20 | Kế toán | **Xác nhận điều kiện thanh toán**: cọc 59.342.976 đã nhận 18/11 đúng hợp đồng → đủ; không giao trước cọc nên không cần giám đốc duyệt | KT3, BH14 |
| 30/11 17:40 | Thủ kho → lái xe | Lập lịch 01/12 (2 chuyến xe công ty) và 02/12 (2 xe thuê); báo lái xe và hãng xe | **BH12** |
| T3 01/12 | Thủ kho + lái xe (2 chuyến xe công ty) | Soạn 48 tủ, lập 02-VT, giao; khách ký | BH5, BH6, BH12 |
| T4 02/12 | Thủ kho + 2 xe thuê ngoài (24 + 8) | Soạn 32 tủ, lập 02-VT, giao 32 tủ; Bệnh viện D ký biên bản; kế toán nhận hóa đơn hãng xe | BH5, BH6, BH13 |

**Ai yêu cầu · ai duyệt · ai làm · ai nhận / được báo (ngày ⑦)**

| Việc | Yêu cầu | Duyệt / xác nhận | Làm | Nhận / được báo |
|---|---|---|---|---|
| Báo giá phụ phí gấp | KD Q | Giám đốc nêu mức ~12% (K7) | KD Q lập báo giá | Khách; quản đốc (nếu cần tăng ca) |
| Chỉnh kế hoạch tuần (dồn làm sẵn) | Quản đốc (sau câu hỏi BH4 của KD Q) | Giám đốc xem ảnh bảng trắng, không cần duyệt (bớt làm sẵn bốn mẫu còn tồn ~78 ≈ 3,3 ngày bán — nhẹ, đổi lại được) | Quản đốc sửa K1; tổ trưởng báo thợ | KD Q (câu trả lời BH4), thủ kho, giám đốc (nhóm Zalo xưởng) |
| Tăng ca | Quản đốc lập NS5 | Người lao động ký đồng ý; giám đốc duyệt số giờ, số người (10 người × 4 giờ); hành chính kiểm trần 40 giờ/tháng, 200 giờ/năm | Nhóm hàn – mài (tối 19/11), nhóm lắp (tối 20/11); máy chấm công ghi giờ | Tổ trưởng, hành chính (NS6), kế toán (tính lương ở ⑧) |
| Mua thép bổ sung | Quản đốc báo nhu cầu 58 tủ | Giám đốc "ok" | Thủ kho + kế toán tính, đặt | Nhóm Zalo "Mua hàng – Kho" |
| Thuê xe ngoài | KD Q báo giao dồn; thủ kho đề nghị | Giám đốc duyệt chi | Thủ kho đặt; lái xe công ty chạy phần còn lại | Kế toán (hóa đơn hãng xe), quản đốc |
| Xuất Đơn 3 | KD Q (BH14) | Kế toán xác nhận cọc; quản đốc xác nhận hàng đủ | Thủ kho soạn; lái xe, xe thuê giao | Bệnh viện D (Q báo lịch), lái xe |

Kiểm tra: quản đốc tính thiếu trên K1 và bảng tồn, chỉnh kế hoạch tuần trước rồi mới tính giờ tăng ca cho phần còn thiếu; giám đốc duyệt phiếu tăng ca theo số giờ và số người; trần từng người (40 giờ/tháng, 200 giờ/năm) phải gộp từ nhiều file tháng của máy chấm công (giờ thực tế do máy ghi, hành chính chỉ tổng hợp), vượt thì phải quay lại sửa phiếu (V4); lãi đơn gấp giám đốc tính thủ công trên Excel ngoài bảng giá thành – lãi (V1).

### Tính: tủ thiếu so với kế hoạch

| Mục | Số tủ 6N | Căn cứ |
|---|---|---|
| Tồn Excel cuối 16/11 | 21 | KHO4; mô hình tồn (K1, K2) |
| − Khách lẻ đang chờ hàng (nằm trong Zalo, **không có trong Excel**) | 11 | Đơn 1 lấy 100 tủ làm tồn về 0 ngày 12/11, khách lẻ chờ 1–2 ngày |
| = Khả dụng đầu 17/11 | **10** | V3 |
| + Làm sẵn 6N 17–21/11 (21+21+21+21+20) | +104 | K1 tuần 47 |
| − Bán thường 17–21/11 (18+18+18+19+19) | −92 | K2 |
| + Tuần 48 (110 làm − 110 bán) | 0 | K1 tuần 48 |
| + 30/11 và 01/12 (18+18 làm − 18+18 bán) | 0 | |
| = **Khả dụng đến 01/12 theo kế hoạch hiện hành** | **22** | |
| Đơn 3 cần | 80 | |
| **Thiếu so với kế hoạch hiện hành** | **58** | = 80 − 22 |
| − Bước 1: quản đốc dồn vào làm sẵn 6N tuần 47–48 | −40 | Giả định K19 (bảng dưới) |
| **Còn thiếu → bước 2: tăng ca** | **18** | = 58 − 40 |

### Bước 1: dồn làm sẵn trước khi tăng ca

| Mục | Số | Căn cứ |
|---|---|---|
| Dồn thêm vào làm sẵn 6N | **40** = tuần 47 +20 (17–21/11, +4 tủ/ngày) · tuần 48 +20 | Giả định K19 |
| Bớt làm sẵn mẫu khác | 4N −15 · 3N −12 · 6V −8 · 1T −5 = **−40** (tuần 47: −8 / −6 / −4 / −2; tuần 48: −7 / −6 / −4 / −3); 2K không đổi (phần dự án) | K19 |
| Tồn bốn mẫu (4N 50 + 3N 33 + 6V 22 + 1T 13) | 118 → **~78** | K1 − 40 |
| Số ngày bán còn lại | 78 ÷ 23,7 = **3,3 ngày** (> 3 ngày) | Bán bốn mẫu = (60 + 40 + 27 + 15) ÷ 6 = 23,7 tủ/ngày — Giả định G28 + phép tính |
| Tải hàn MIG tăng | 40 tủ × (21 − 18) = 120 phút; 120 ÷ (1.143 phút/ngày × 12 ngày = 13.716) = 0,9% ≈ **1%** → 92% lên ~93%, trong dự phòng 8% | Giả định G6 (MIG 6N 21 phút; bốn mẫu kia bình quân ~18, chưa bấm giờ) + phép tính |
| Phục hồi tồn | Tuần 49: 6N 125 (như cũ); 40 tủ bốn mẫu kia bù dần tuần 49–50 | Giả định K19 |

### Bước 2: tăng ca cho 18 tủ còn thiếu

| Mục | Số | Căn cứ |
|---|---|---|
| Năng suất tăng ca | 7,29 tủ/giờ | K4 |
| Giờ tăng ca cần (mỗi khâu) | 18 ÷ 7,29 = 2,47 giờ → **làm tròn ca tăng ca 4 giờ** (1 tối, 16:30–20:30; giờ thường 8 + làm thêm 4 = 12 giờ/ngày ≤ 12 — Nguồn [50]) | Năng lực 4 giờ × 7,29 = 29 tủ, **dư 11 tủ**; trả đủ 4 giờ cho mỗi người (Giả định) |
| Người | 10 | K5 |
| Giờ-người | **40** | = nhóm hàn – mài 6 người × 4 giờ (tối T5 19/11) + nhóm lắp 4 người × 4 giờ (tối T6 20/11) |
| Chi phí tăng ca | **3.040.000 đ** | = 40 × 76.000 (K8; hệ số 150% — Nguồn [51]) |
| Số tủ ra | 18 | Thiếu còn lại sau bước 1; xong lắp tối 20/11, nhập kho 21/11 |
| Luồng | Tủ hàn tối 19 qua phosphat, sơn trong ca 1 ngày 20/11 rồi lắp tối 20/11 → **nhóm lắp tăng ca lệch một ngày** so với nhóm hàn | Giả định G6 (thứ tự công đoạn) |
| Trần tháng | mỗi người 4 giờ ≤ 40 | Nguồn [50] |

### Xe: giao dồn

| Mục | Số | Căn cứ |
|---|---|---|
| Xe công ty 30/11–04/12 (5 ngày) | 5 × 2,5 = 12,5 chuyến | K6 |
| Nhu cầu bình quân 5 ngày | 5 × 2,2 = 11 chuyến, trong đó dự án 40% = 4,4 | K6; Giả định G3 |
| Giao dồn thêm: Đơn 3 (80 tủ = 4 chuyến) + Đơn 2 đợt 2 (80 tủ = 4 chuyến) | 8 chuyến (thay cho 4,4 bình quân) | |
| Nhu cầu thực | 6,6 + 8 = 14,6 chuyến | = (11 − 4,4) + 8 |
| **Vượt** | 14,6 − 12,5 = 2,1 → **thuê 2 chuyến** | |
| Chi phí | **6.000.000 đ** (2 × 3.000.000) | K6; ≥ 5 triệu đồng phải chuyển khoản (Nguồn [93]) |

### Lãi Đơn 3: có và không có phụ phí

| Đồng | Không phụ phí (giá dự án 2.007.000) | Phụ phí 12% (2.247.840) — giám đốc quyết định (K7) | Phụ phí 15% (2.308.050) — so sánh, cho hạn < 10 ngày |
|---|---|---|---|
| Doanh thu chưa VAT | 160.560.000 | 179.827.200 | 184.644.000 |
| − Vật tư (80 × 1.055.544) | 84.443.520 | 84.443.520 | 84.443.520 |
| − Chi phí chuyển đổi (80 × 885.910) | 70.872.800 | 70.872.800 | 70.872.800 |
| **= Lãi nếu giao bình thường** | **+5.243.680 (3,3%)** | +24.510.880 (13,6%) | +29.327.680 (15,9%) |
| − Tăng ca (40 giờ-người × 76.000) | 3.040.000 | 3.040.000 | 3.040.000 |
| − Thuê xe ngoài (2 chuyến) | 6.000.000 | 6.000.000 | 6.000.000 |
| **= Lãi thực** | **−3.796.320 (−2,4%)** | **+15.470.880 (8,6%)** | **+20.287.680 (11,0%)** |

Căn cứ: Giả định G1, G7, G9, K6–K8, K19 + phép tính. Phụ phí hòa vốn = 3.796.320 ÷ 160.560.000 = **2,4%**. Chưa tính: khách lẻ 6N chờ hàng 1–2 ngày (xem trên), áp lực cộng dồn giờ của 10 người (mỗi người 4 giờ trong tháng) và chi phí chuyển 40 tủ bốn mẫu kia sang làm bù tuần 49–50 (không phát sinh giờ tăng ca).

### Không được làm vỡ lịch Đơn 2: kiểm

| Mốc Đơn 2 | Trước khi chen Đơn 3 | Sau | Vỡ? |
|---|---|---|---|
| Phần dự án 2K tuần 47, 48 (63 + 63) | K1 | **Không đổi**: tăng ca chỉ làm 6N ngoài ca 1; 2K chạy trong ca 1 | Không |
| Phôi 2K, thép | Đã nhập 10/11 | Thép bổ sung 21/11 chỉ cho 6N | Không |
| Giao đợt 1 (120 tủ) | 27–28/11 | Không đổi; trước ngày Đơn 3 giao | Không |
| Giao đợt 2 (80 tủ) | 03–04/12 | Cùng tuần Đơn 3 giao 01–02/12 → xe công ty không đủ: **thuê 2 chuyến** | Chỉ phát sinh chi phí 6 tr |
| Nút thắt hàn MIG 92% | Ca 1 dư ~8% | Dồn 40 tủ 6N thay mẫu khác làm tải tăng ~1% (≈ 93%, K19), vẫn trong dư; không lấy giờ ca 1 của 2K | Không |

Điều kiện giữ lịch: Đơn 3 **chỉ giữ được** nhờ hai bước: dồn 40 tủ 6N vào làm sẵn (bớt bốn mẫu kia) rồi tăng ca 4 giờ × 10 người cho 18 tủ còn lại; nếu không dồn thì phải tăng ca cả 58 tủ (gấp hơn ba lần số giờ), còn nếu không tăng ca thì phải lấy chỗ phần dự án của 2K tuần 47 (vỡ giao 28/11) hoặc dừng làm sẵn 2 ngày. Kinh doanh có bản K1 gửi nhóm nhưng không biết dồn được bao nhiêu, phải hỏi quản đốc (V2).

### Mẫu điền số (ngày ⑦)

**BH1 — khác ở**: 17/11 08:40, Bệnh viện D (KH-D012, mới), "80 tủ locker 6 ngăn cho khu khám mới, khai trương 03/12, giao trước 02/12, có VAT", người nhận Q.

**BH4 — khác ở**: hỏi 17/11 09:10; trả lời 11:30 (≈ 2 giờ 20 phút); quản đốc tính trên K1 (hiện chỉ có tuần 47–48 chắc) và bảng tồn.

**BH2 Báo giá dự án có phụ phí gấp** (`BG-26/1117-06`, KD Q, 17/11 14:00)

| Dòng | Tên hàng | SL | Niêm yết | Giảm | Đơn giá | Thành tiền |
|---|---|---|---|---|---|---|
| 1 | `LOCKER-6N`, ghi sáng | 80 | 2.230.000 | 10% | 2.007.000 | 160.560.000 |
| 2 | Phụ phí giao gấp (hạn 2 tuần) 12% trên giá dự án | 80 | | | 240.840 | 19.267.200 |
| | Cộng tiền hàng | | | | | 179.827.200 |
| | VAT 10% | | | | | 17.982.720 |
| | **Tổng** | | | | | **197.809.920** |

Cọc 30% = **59.342.976**; 70% = **138.466.944** sau nghiệm thu 15–30 ngày; giao 01–02/12. Phụ phí 12%: K7 (số giám đốc chọn theo kinh nghiệm).

**BH3 — khác ở**: `HĐ-26/130/BVD` ký 18/11 08:30; 80 cái 6N đơn giá 2.247.840 (gồm phụ phí gấp); 179.827.200 + 17.982.720 = 197.809.920; giao 01–02/12; nghiệm thu trong 2 ngày; phạt trễ 0,1%/ngày, tối đa 5% (K14) — khai trương 03/12 nên hạn giao 02/12 là mốc cứng. **KT3**: cọc 18/11 15:20, 59.342.976, "BV D coc hop dong 130".

**SX1 K1 sửa ngày 17/11 (tuần 47–48)**

| Mục | Trước (lập 14/11) | Sau (sửa 17/11) |
|---|---|---|
| Làm sẵn ca thường tuần 47 (252) | 6N 125 · 4N 55 · 3N 35 · 6V 25 · 1T 12 | **6N 145 (+20)** · 4N 47 (−8) · 3N 29 (−6) · 6V 21 (−4) · 1T 10 (−2); tổng vẫn 252 |
| **Tăng ca 6N (ngoài ca 1)** | 0 | **+18** (lắp tối 20/11, nhập kho 21/11) |
| Dự án | 2K 63 | không đổi |
| Tuần 48 (lập 21/11) | 6N 110 · 4N 60 · 3N 40 · 6V 27 · 1T 15 (tuần mẫu) | **6N 130 (+20)** · 4N 53 (−7) · 3N 34 (−6) · 6V 23 (−4) · 1T 12 (−3); không tăng ca |
| Tuần 49 (lập 28/11) | 6N 110 | **6N 125** để hồi tồn sau khi Đơn 3 lấy hết 80 tủ (tồn 6N về 0 ngày 02/12); 40 tủ 4N, 3N, 6V, 1T bù dần tuần 49–50 |

**SX2 — khác ở**: không lập lệnh riêng; ghi thêm dòng vào `LSX-T47/2026` ngày 17/11: "`LOCKER-6N` +20 dồn làm sẵn (4N −8, 3N −6, 6V −4, 1T −2), +18 tăng ca, nguồn: Đơn 3 `HĐ-26/130/BVD`"; `LSX-T48/2026` (lập 21/11) ghi tương tự (6N +20; 4N −7, 3N −6, 6V −4, 1T −3).

**MUA1 — khác ở**: thủ kho + kế toán 17/11 15:30 (quản đốc chỉ báo nhu cầu 58 tủ): phôi 6N cho 58 tủ + 2% hao: hông 119 · lưng 60 · khay 415 · cánh 355 = 949 cái ≈ 1.316 kg; "lấy từ tồn thép trước, đặt bù" (đơn bổ sung ngoài lượng xuất thường); cần về T7 21/11.

**MUA2 — khác ở** (`DH-26/1117-01`): 1.316 kg × 22.900 = 30.136.400 + VAT 3.013.640 = **33.150.040**; giao 21/11 (4 ngày — trong khoảng 3–5 ngày, Giả định G30); hạn trả 11 ngày.
**MUA3 — khác ở**: phiếu NCC 21/11 08:30: 1.318 kg; 119 / 60 / 415 / 355; thủ kho cân 1.318 kg, khớp.
**KHO1 — khác ở** (`PN-26/1121-01`, 21/11 17:00): thực nhập 1.318 kg, 949 cái; thành tiền 1.318 × 22.900 = **30.182.200**; hóa đơn `HD-A-0471`: + VAT 3.018.220 = **33.200.420**, hạn 02/12.

**NS5 Phiếu đề nghị tăng ca (giấy; quản đốc lập, người lao động ký, giám đốc duyệt)**

| Trường | Giá trị |
|---|---|
| Số, ngày lập | `TC-26/1118-01`, 18/11/2026 10:00 |
| Người đề nghị | Quản đốc |
| Lý do | Đơn 3 `HĐ-26/130/BVD`: sau khi dồn 40 tủ 6N vào làm sẵn tuần 47–48, còn thiếu 18 tủ 6N |
| Ngày, giờ tăng ca | Nhóm hàn – mài: T5 19/11 · nhóm lắp: T6 20/11; 16:30–20:30 (4 giờ; 8 giờ thường + 4 làm thêm = 12 ≤ 12 — Nguồn [50]). Cần 18 ÷ 7,29 = 2,5 giờ, làm tròn ca 4 giờ (dư năng lực, trả đủ 4 giờ — Giả định) |
| Duyệt | Giám đốc 18/11 11:30; nộp hành chính 12:00 |

| Mã NV | Công việc (ngày) | Giờ/ngày | Tổng giờ | Ký đồng ý |
|---|---|---|---|---|
| NV-022 (Thợ B) | Hàn MIG (19/11) | 4 | 4 | ✓ |
| NV-023 | Hàn MIG (19/11) | 4 | 4 | ✓ |
| NV-024 | Hàn MIG (19/11) | 4 | 4 | ✓ |
| NV-025 | Hàn điểm (19/11) | 4 | 4 | ✓ |
| NV-026 | Hàn điểm (19/11) | 4 | 4 | ✓ |
| NV-027 | Mài (19/11) | 4 | 4 | ✓ |
| NV-031 (thợ lắp E) | Lắp ráp (20/11) | 4 | 4 | ✓ |
| NV-032 | Lắp ráp (20/11) | 4 | 4 | ✓ |
| NV-033 | Lắp ráp (20/11) | 4 | 4 | ✓ |
| NV-034 | Lắp ráp (20/11) | 4 | 4 | ✓ |
| **Cộng** | | | **40 giờ-người** | |

Điều 107 yêu cầu người lao động đồng ý bằng văn bản (hoặc ký tên) — Nguồn [50].

**NS6 Sổ cộng dồn giờ làm thêm (Excel hành chính; in theo mẫu 01b-LĐTL — Nguồn [88])**

| Mã NV | Cộng dồn năm trước 18/11 | Tháng 11 | Cộng dồn năm sau | Còn trong năm (≤ 200) | Còn trong tháng (≤ 40) |
|---|---|---|---|---|---|
| NV-022 | 31 | 4 | 35 | 165 | 36 |
| NV-023 | 24 | 4 | 28 | 172 | 36 |
| NV-024 | 18 | 4 | 22 | 178 | 36 |
| NV-025 | 40 | 4 | 44 | 156 | 36 |
| NV-026 | 12 | 4 | 16 | 184 | 36 |
| NV-027 | 22 | 4 | 26 | 174 | 36 |
| NV-031 | 15 | 4 | 19 | 181 | 36 |
| NV-032 | 9 | 4 | 13 | 187 | 36 |
| NV-033 | 36 | 4 | 40 | 160 | 36 |
| NV-034 | 20 | 4 | 24 | 176 | 36 |

Cột "cộng dồn năm trước" là ví dụ (Giả định G30). Giờ tăng ca thực tế do máy chấm công ghi (quét vào/ra các tối 19, 20/11); hành chính tổng hợp từ file xuất của máy. Chỗ vướng chỉ còn là trần 40 giờ/tháng, 200 giờ/năm từng người phải gộp từ nhiều file tháng (cột "cộng dồn năm trước" lấy từ các file tháng trước) (V4).

**BH13 Thuê xe ngoài (đính kèm: tin báo giá + hóa đơn hãng xe; DN lấy ra)**

| Trường lấy ra | Giá trị |
|---|---|
| Đặt lúc | T3 24/11 (Zalo hãng xe) |
| Chuyến | 02/12 sáng: chuyến 1 (24 tủ 6N), chuyến 2 (8 tủ) — Bệnh viện D |
| Đơn giá | 3.000.000 đ/chuyến (K6) |
| Thành tiền | **6.000.000** |
| Hóa đơn | `HD-X-0231`, 02/12 (đính kèm) |
| Thanh toán | UNC trong ngày 02/12 (≥ 5 triệu → chuyển khoản) |

**BH5, BH6, BH12 Đơn 3 — khác ở**: `PX-26/1201-01` (01/12, 48 tủ, vật tư 48 × 1.055.544 = 50.666.112), `PX-26/1202-01` (02/12, 32 tủ, 33.777.408); cộng 84.443.520. Biên bản `BB-26/1203-01` nghiệm thu 03/12 80/80. BH12: 01/12 chuyến 1, 2 (24+24) xe công ty; 02/12 chuyến 3, 4 (24+8) xe thuê ngoài. **BH7**: `00001768`, 03/12, 179.827.200 + 17.982.720 = **197.809.920**.

---

## ⑧ Cuối tháng, đầu tháng sau — T2 30/11 → T3 15/12/2026

Kiểm kê kho (lệch Excel – thực tế – MISA), đối chiếu công nợ đại lý, chốt bảng công (có giờ tăng ca), khai báo tăng/giảm bảo hiểm (1 người vào, 1 người nghỉ), bảng khấu hao, tính lương → **trả lương ngày 15 tháng sau** (K20), trả NCC theo hạn, báo cáo tháng cho giám đốc (có phần dòng tiền) → **họp tổng kết tháng T7 đầu tiên của tháng sau (05/12)** — các ngày đầu tháng xưởng vẫn làm việc bình thường. Dữ liệu Excel vào MISA bằng **chuẩn hóa theo mẫu rồi nhập khẩu** (K21).

### Dòng thời gian

| Ngày giờ | Ai | Làm gì | Giấy |
|---|---|---|---|
| T2 30/11 14:00–17:00 | Thủ kho đếm, kế toán chứng kiến, quản đốc xác nhận phần dở dang | Kiểm kê cuối tháng: thép phôi, bột sơn, thành phẩm | **KHO5** |
| 30/11 17:00 | Thủ kho | In bảng tổng hợp sheet `Xuat` tháng 11, ký, chuyển kế toán (kế toán chuẩn hóa theo mẫu, nhập khẩu MISA sau, nối mã vật tư ND4) | **KHO7** |
| 30/11 | Kế toán + KD R | Đối chiếu công nợ Đại lý E; lệch tạm thời 1 đơn mới giao chưa có hóa đơn | **BH9** |
| T3 01/12 → T5 03/12 | Hành chính | Xuất file máy chấm công; tổng hợp bảng công 47 người; hỏi quản đốc những ngày quên quét | NS2 → **NS3** |
| T4 02/12 | Hành chính | Khai báo 1 người vào (16/11), 1 người nghỉ (14/11) | **NS7** |
| 02/12 | Giám đốc | UNC thép bổ sung `HD-A-0471` (33.200.420) và xe thuê (6.000.000) | MUA6 |
| T4 02/12–T5 03/12 | Kế toán | Lập bảng khấu hao tháng 11 trên MISA | **KT5** |
| T5 03/12 | Kế toán | Nhận 70% Đơn 1 (154.539.000) | KT3 |
| T5 03/12 → T7 05/12 | Kế toán | Chuẩn hóa bảng công 47 người theo mẫu Excel của MISA (sửa lỗi định dạng ngày công 04/12), **nhập khẩu** vào MISA; in bảng lương; để chờ ký | **NS8** |
| T6 04/12 | Kế toán tổng hợp | Excel báo cáo tháng gửi giám đốc (sau kiểm kê 30/11, đối chiếu công nợ 30/11, bảng công chốt 03/12), **có phần dòng tiền** (tiền đang ở đâu, thu – chi tháng) | **QL2** |
| T7 05/12 15:30–16:30 | Giám đốc, kế toán tổng hợp, quản đốc | Họp tổng kết tháng 11 (sau khi quản đốc lập kế hoạch tuần 50); kết luận gửi nhóm Zalo quản lý | QL2 |
| T2 07/12 | Hành chính | Nộp BHXH + công đoàn tháng 11 | **NS11** |
| T5 10/12 | Giám đốc | UNC phụ kiện `HD-B-0112` (28.215.000) | MUA6 |
| T3 15/12 | Giám đốc | Ký bảng lương, chuyển khoản; hành chính gửi phiếu lương Zalo/giấy (lương công 15 tháng sau, K20) | NS8, **NS9** |

Kiểm tra: **kiểm kê** do thủ kho đếm, kế toán chứng kiến, giám đốc ghi ý kiến xử lý lệch; **bảng công** do hành chính lập, quản đốc kiểm quên quét, **kế toán không kiểm lại** giờ ra/vào; **bảng lương** kế toán nhập khẩu từ bảng công đã chuẩn hóa → giám đốc ký ngày 15 trước khi chuyển (kiểm tổng, không kiểm từng người).

### Mẫu điền số (ngày ⑧)

**KHO5 Biên bản kiểm kê vật tư, thành phẩm 05-VT (30/11)** — Nguồn [92]

| Hạng mục | Excel kho (tồn) | Xuất T11 (sheet `Xuat`) | MISA (trước khi nhập xuất T11) | Thực tế (đếm) | Lệch Excel − thực |
|---|---|---|---|---|---|
| Phôi thép (kg) | 9.412 | 30.420 | 39.832 | 9.325 | **−87** |
| Bột sơn (thùng) | 14 | 66 | 80 | 13,5 | **−0,5** |
| Thành phẩm (tủ): 6N 80 · 4N 35 · 3N 21 · 6V 14 · 1T 8 · 2K 46 | 204 | — | chưa ghi (MISA chỉ ghi thành phẩm khi tính giá thành, cuối quý — Giả định G30) | 202 (6V −1: một tủ trưng bày; 1T −1: bán lẻ chưa ghi xuất) | **−2** |

Nguyên nhân: thép −87 kg: thợ cắt lấy thêm phôi bù phôi hỏng không báo, phế liệu không cân (Giả định G30); MISA luôn "dư" giữa tháng vì xuất kho nhập khẩu MISA 1 lần/tháng (cột MISA = Excel + xuất tháng). Ý kiến giám đốc: ghi nhận thiếu chờ xử lý. Số trong bảng là ví dụ (Giả định G24, G30).

**KHO7 Bảng tổng hợp xuất vật tư tháng 11 (in từ sheet `Xuat`)**

| Vật tư | ĐVT | Xuất tháng | Ghi chú |
|---|---|---|---|
| Phôi thép các mẫu | kg | 30.420 | ≈ 1.370 tủ quy đổi × 22,2 kg (Giả định G7; ví dụ, chưa tính lại sau khi Đơn 3 dồn 40 tủ 6N thay mẫu khác); không gắn đơn (V7) |
| Bột sơn | thùng | 66 | ≈ 1.370 tủ × 1,2 kg ÷ 25 |
| Dây hàn | cuộn | 3 | |
| Khóa locker | bộ | theo hộp lĩnh | |
| Ký | thủ kho; chuyển kế toán chuẩn hóa theo mẫu, nhập khẩu MISA 1 lần | | |

**BH9 Biên bản đối chiếu công nợ đại lý (Đại lý E, 30/11)**

| Hóa đơn | Ngày | Hạn | Theo MISA | Theo Excel KD (R) | Lệch |
|---|---|---|---|---|---|
| `00001540` (24 tủ 4N: 24 × 1.617.840 = 38.828.160 + VAT 3.882.816 = 42.710.976) | 19/10 | 18/11 | đã thu 18/11 (0) | đã thu 18/11 (0) | 0 |
| `00001631` (24 tủ 6N) | 06/11 | 06/12 | 49.452.480 | 49.452.480 | 0 |
| `00001702` (24 tủ 3N: 24 × 1.561.560 = 37.477.440 + VAT 3.747.744) | 20/11 | 20/12 | 41.225.184 | 41.225.184 | 0 |
| Đơn giao 28/11, 2 tủ 3N (2 × 1.561.560 = 3.123.120 + VAT 312.312), **chưa có HĐĐT** | 28/11 | — | chưa ghi | 3.435.432 | 3.435.432 |
| **Cộng nợ** | | | **90.677.664** | **94.113.096** | **3.435.432** |

Nguyên nhân: lệch **tạm thời do thời điểm ghi** — KD R ghi sổ khi giao 28/11 (báo trong nhóm Zalo "Kho – Giao hàng"), kế toán xuất HĐĐT cuối ngày 01/12 nên MISA chưa có ở 30/11; sau hóa đơn hai sổ khớp. Đại lý E chuyển 18/11 nội dung "E thanh toan": kế toán hỏi R trong nhóm Zalo và ghi vào hóa đơn 19/10 cùng ngày. Đối chiếu tháng này mất vài giờ (Giả định G30, ví dụ). Đại lý E ký xác nhận số MISA 90.677.664. (V6)

**NS3 Bảng chấm công tháng 11 — mẫu 01a-LĐTL** (Nguồn [88]; trích 6 người; 25 ngày làm việc)

| Mã NV | Vai trò | Ca | Ngày công | Phép | Quên quét (sửa tay) | Giờ tăng ca |
|---|---|---|---|---|---|---|
| NV-014 | Thợ CNC (Thợ A) | 1 | 25 | 0 | 0 | 0 |
| NV-022 | Thợ hàn MIG (Thợ B) | 1 | 25 | 0 | 1 ngày (hỏi quản đốc) | 4 |
| NV-038 | Thợ CNC, phụ trách ca 2 (Thợ C) | 2 | 25 | 0 | 0 | 0 |
| NV-031 | Thợ lắp E | 1 | 23 | 2 (23–24/11) | 1 ngày (03/11) | 4 |
| NV-041 | LĐPT (nghỉ việc 14/11) | 1 | 12 | 0 | 0 | 0 |
| NV-048 | LĐPT (vào 16/11) | 1 | 13 | 0 | 0 | 0 |

Toàn công ty: 47 người, tăng ca **40 giờ-người**; người lập: hành chính; người chấm công: quản đốc/tổ trưởng; người duyệt: giám đốc.

**NS7 Khai báo tăng/giảm lao động BHXH — mẫu D02-LT** (Nguồn [89]; có thể đã thay bằng mẫu mới theo QĐ 366/2026 — chưa xác minh)

| Loại | Mã NV | Ngày | Tiền lương đóng | Ghi chú |
|---|---|---|---|---|
| Báo **tăng** | NV-048 (LĐPT) | HĐLĐ có hiệu lực 16/11 | 7.500.000 | Hồ sơ nộp 02/12 |
| Báo **giảm** | NV-041 (LĐPT) | Nghỉ việc 14/11 | 7.500.000 | |

Chưa kiểm chứng: hạn nộp báo tăng/giảm và cách tính tháng đóng khi vào/ra giữa tháng (xem "Chỗ còn nghi" trong BoChungTu).

**NS8 Bảng thanh toán tiền lương tháng 11 — mẫu 02-LĐTL** (Nguồn [88]; trích 5 người, đồng)

| Mã NV | Lương theo công | Tăng ca | Phụ cấp | Ăn ca | NLĐ đóng 10,5% | Thuế TNCN | Thực lĩnh | Phép tính |
|---|---|---|---|---|---|---|---|---|
| NV-014 (A) | 11.057.692 | 0 | 0 | 625.000 | 1.207.500 | 0 | **10.475.192** | 11.500.000 ÷ 26 × 25; BH 10,5% × 11.500.000 |
| NV-022 (B) | 10.500.000 | 315.000 | 0 | 625.000 | 1.146.600 | 0 | **10.293.400** | 420.000 × 25; 52.500 × 1,5 × 4; BH 10,5% × (420.000 × 26) |
| NV-038 (C) | 7.602.164 | 0 | 1.500.000 | 625.000 | 987.656 | 0 | **8.739.508** | 7.906.250 ÷ 26 × 25; BH 10,5% × (7.906.250 + 1.500.000) |
| NV-031 (E) | 9.134.615 | 274.038 | 0 | 575.000 | 997.500 | 0 | **8.986.153** | 9.500.000 ÷ 26 × 25 (23 công + 2 phép); tăng ca 9.500.000 ÷ 208 × 1,5 × 4; ăn ca 23 ngày |
| NV-041 / NV-048 | 3.461.538 / 3.750.000 | 0 | 0 | 300.000 / 325.000 | (chưa kiểm chứng) | | | 7.500.000 ÷ 26 × 12 / × 13; NV-041 đã thanh toán thôi việc 30/11 (NS13, ⑩), không trả lại ngày 15/12 |

Tổng chi cho người cả công ty ≈ **687 tr/tháng** (Giả định G13–G16). Thuế TNCN ghi 0: giả định thu nhập tính thuế ≤ 0 sau giảm trừ (mức giảm trừ chưa kiểm chứng).

**NS9 Phiếu lương (Thợ B, gửi Zalo 15/12)**: lương công 10.500.000 + tăng ca 315.000 + ăn ca 625.000 − bảo hiểm 1.146.600 = **10.293.400**, chuyển 15/12 (T3, lương tháng 11 trả ngày 15 tháng sau — K20).

**NS11 Nộp bảo hiểm + kinh phí công đoàn tháng 11 (hành chính lập, giám đốc duyệt)**

| Khoản | Cách tính | Thợ B (mẫu) | Cả công ty ≈ |
|---|---|---|---|
| BH doanh nghiệp 21,5% | × lương đóng 10.920.000 | 2.347.800 | **102,8 tr** |
| BH người lao động 10,5% | | 1.146.600 | 50,2 tr |
| Kinh phí công đoàn 2% | × 10.920.000 | 218.400 | 9,6 tr |

Nguồn [56], [57] (tỷ lệ); cả công ty: Giả định G13–G16 + phép tính ngược từ tổng 686,7 tr (quỹ lương ≈ 502 tr, lương đóng bảo hiểm ≈ 478 tr). Hạn nộp: Giả định G30 (chưa kiểm chứng).

**KT5 Bảng khấu hao tài sản cố định tháng 11 (MISA; mẫu 06-TSCĐ — Nguồn [91])** — trích

| Tài sản | Nguyên giá (tr) | Năm | Khấu hao/tháng (tr) |
|---|---|---|---|
| Đột CNC × 2 | 3.600 | 10 | 30,000 |
| Chấn 110 t | 925 | 10 | 7,708 |
| Chấn 30 t × 2 (gồm `MC-CH30-02`) | 900 | 10 | 7,500 |
| Cắt | 350 | 10 | 2,917 |
| Phosphat | 150 | 8 | 1,563 |
| Buồng sơn × 2 | 300 | 10 | 2,500 |
| Lò | 150 | 10 | 1,250 |
| Hàn điểm × 2 | 67 | 8 | 0,698 |
| Hàn MIG × 3 (gồm đồ gá) | 101,4 | 3 | 2,817 |
| Bàn lắp × 4 | 60 | 3 | 1,667 |
| Cầu trục 3 t | 185 | 10 | 1,542 |
| Xe tải 2,5 t | 600 | 10 | 5,000 |
| Máy tính | 150 | 3 | 4,167 |
| Cải tạo xưởng + xử lý nước thải | 1.133,2 | 5 | 18,887 |
| Máy nén khí | 51,5 | 10 | 0,429 |
| **Cộng các dòng trên** | | | **88,6** |

Khấu hao ≈ 89 tr/tháng (BucTranh mục 5): phần còn ~0,4 tr là công cụ nhỏ. Giả định G10, G12 + phép tính (giá ÷ (năm × 12)); khung năm tham chiếu Nguồn [46]; xe tải, cầu trục, máy nén khí lấy 10 năm vì G12 không liệt kê riêng (chỗ nghi).

**MUA6 — khác ở**: 17/11 `HD-A-0441` 143.633.380; 20/11 `HD-A-0457` 99.651.640; 02/12 `HD-A-0471` 33.200.420 và xe thuê 6.000.000; 10/12 `HD-B-0112` 28.215.000.

**QL2 Báo cáo tháng cho giám đốc (Excel kế toán, 04/12; họp T7 05/12; không có mẫu cố định)**

| Mục | Số tiền | Nguồn trong tháng |
|---|---|---|
| Cọc thu (Đơn 1, 2, 3) | 66.231.000 + 102.168.000 + 59.342.976 = **227.741.976** | KT3 |
| Thu công nợ đại lý (18/11) | 42.710.976 | KT3 |
| Trả NCC thép, UNC tháng 11 | 143.633.380 + 99.651.640 = **243.285.020** | MUA6 |
| Phải thu cuối tháng (các dòng trong kịch bản) | Đại lý E 90.677.664 · Trường THPT B 154.539.000 · Nhà máy C 238.392.000 · Bệnh viện D 138.466.944 | BH8, BH9 |
| Tồn thành phẩm cuối tháng | 204 tủ (Excel) | KHO5 |
| Tăng ca tháng 11 | 40 giờ-người; 3.040.000 đ | NS5, NS6 |
| **Lãi/lỗ tháng thực tế** | **không có** — MISA khóa sổ theo quý; giám đốc ước theo bảng giá thành – lãi của mình | V11 |

**Phần dòng tiền (QL2 mở rộng — tiền đang ở đâu)**: số bình quân tại một ngày bình thường của mô hình, đơn vị triệu đồng; nhãn **Giả định** (G22, G24 + phép tính của `giam_doc_nhin_dn.py`, bản in `kq_giam_doc_nhin_dn.md` mục B). Ví dụ minh họa — ba dòng đầu của bảng trên là số kịch bản tháng 11, hai nguồn khác nhau.

| Tiền đang ở đâu | tr | Cách tính / ghi chú |
|---|---|---|
| Tiền mặt + tiền gửi ngân hàng | 500,0 | Giả định ~1 tháng chi (két giám đốc + app ngân hàng) |
| Khách đang nợ — đại lý | 904,8 | 30% doanh thu × 30 ngày; quá hạn: ví dụ 0 (K13) |
| Khách đang nợ — dự án (phần 70%) | 633,3 | 40% × 70% × 22,5 ngày; quá hạn: ví dụ 0 |
| Hàng tồn — vật tư (thép 188,8 + khác 460,1) | 648,9 | 7,1 và 18 ngày dùng |
| Hàng tồn — dở dang trên xưởng | 97,7 | 2 ngày × 60% giá vốn (Giả định) |
| Hàng tồn — thành phẩm (210 tủ 6N + 10 tủ 2K) | 342,1 | theo giá vốn/tủ |
| **Nợ nhà cung cấp** (thép 293,2 + vật tư khác 766,8) | **1.060,0** | 11 và 30 ngày |
| **Lương, bảo hiểm chưa trả** | **686,8** | 30 ngày lương, trả T3 15/12 (K20) |

| Thu – chi trong tháng (chưa VAT) | tr |
|---|---|
| Thu tiền bán hàng | 2.613,8 |
| Chi: nhà cung cấp vật tư 1.357,7 · lương, bảo hiểm 686,8 · thuê 183,7 · điện, gas, bảo trì, xe, quản lý 202,9 · lãi vay 5,9 · thuế TNDN 15,0 · trả gốc vay 64,5 | 2.518,8 |
| **Tiền dư thật trong tháng** | **97,4** |

Đọc: giám đốc thấy khách nợ 1.538,1 tr là phần tiền lớn nhất đang nằm ngoài, nợ NCC 1.060,0 tr và lương chưa trả 686,8 tr là tiền sắp phải ra. **Không có lãi/lỗ** trong báo cáo này (lãi thật khi khóa sổ quý — V11). Kế toán cộng các số này từ MISA, BH8, MUA7, KHO5 vào Excel bằng tay (việc cộng nhiều nguồn, không tính thành chỗ vướng riêng).

Phần còn lại của tháng (hàng trăm đơn khác) cộng từ MISA bằng tay. Số trong dòng "phải thu" lấy từ sổ KD và MISA, có thể lệch tạm thời do thời điểm ghi (V6).

---

## ⑨ Cuối quý — quý IV/2026: T2 28/12 → cuối 01/2027

⑨ là **một loại ngày riêng**, chỉ trùng thời điểm với cuối tháng cuối quý. Lịch họp: **họp tổng kết tháng vào T7 đầu tiên của tháng sau** (khi đã có kiểm kê, bảng công — như ⑧), **họp tổng kết quý vào CN ngay sau đó**. Quý IV/2026: 01/01 nghỉ Tết Dương lịch, T7 02/01 chưa có số nên họp tháng 12 là **T7 09/01/2027**, họp quý **CN 10/01/2027** (buổi sáng); quý IV trùng cuối năm nên buổi chiều cùng ngày họp tổng kết năm (⑨b) — lúc đó đã có số đủ 12 tháng và kiểm kê 31/12. Họp quý, năm chỉ **giám đốc, kế toán tổng hợp, quản đốc**; Chủ nhật là ngày nghỉ hằng tuần nên kế toán và quản đốc được trả **làm thêm ngày nghỉ 200%** (BLLĐ 2019 Điều 98 — Nguồn [51]) và cộng vào trần giờ làm thêm (NS6).

### Dòng thời gian

| Ngày giờ | Ai | Làm gì | Giấy |
|---|---|---|---|
| T2 28/12 10:00 | Kế toán tổng hợp | Gửi mẫu báo cáo tổng kết quý vào nhóm Zalo quản lý; mỗi bộ phận gửi phần mình **trước T3 05/01** (số đủ tháng 12) | QL3 (mẫu) |
| T5 31/12 | Thủ kho, kế toán, quản đốc | Kiểm kê cuối năm toàn bộ (⑨b; dùng chung cho ⑧ tháng 12) | KHO5 |
| T2 04/01 → T3 05/01 | Hành chính | Phần nhân sự: vào/ra (NS1, NS7), giờ tăng ca lũy kế quý và năm từng người so trần 200 giờ (NS6), nghỉ phép (NS4), ngày công (NS3 tháng 10, 11, 12) | → QL3 |
| 04/01 → 05/01 | Bảo trì 1 | Phần bảo trì: số sự cố, giờ dừng máy, chi phí sửa (SX7, SX8); lịch định kỳ đã làm (13 thứ Bảy) | → QL3 |
| 04/01 → 05/01 | Quản đốc | Phần sản xuất: sản lượng theo mẫu so kế hoạch tuần (SX1, SX9), tải trạm nút thắt (hàn MIG), hàng lỗi/làm lại (SX6), tăng ca theo đơn (NS5) | → QL3 |
| 04/01 → 05/01 | KD phụ trách tổng hợp | Phần đơn hàng: số đơn, doanh thu theo kênh × mẫu (BH11 13 tuần, BH3), giao đúng hạn, phạt trễ (K14), phụ phí gấp; bảo hành (BH10) | → QL3 |
| 04/01 → 05/01 | Kế toán kiêm mua hàng | Phần mua hàng: giá thép từng lô (MUA2, MUA4), NCC giao trễ/lệch cân (MUA3), nợ NCC (MUA7) | → QL3 |
| T4 06/01 → T6 08/01 | Kế toán tổng hợp | Báo cáo tháng 12 (như ⑧); gộp 5 phần + **phần tài chính** (báo cáo tháng 10, 11, 12; dòng tiền quý; nợ quá hạn theo báo cáo công nợ tuần; tồn chậm luân chuyển theo mẫu từ KHO8) thành báo cáo quý; gửi nhóm Zalo quản lý T6 08/01 | QL2, **QL3** |
| T7 09/01 15:30–16:30 | Giám đốc, kế toán tổng hợp, quản đốc | Họp tổng kết tháng 12 (như ⑧) | QL2 |
| **CN 10/01 08:00–12:00** | Giám đốc, kế toán tổng hợp, quản đốc | **Họp tổng kết quý IV**: đọc báo cáo quý từng phần; giám đốc ghi kết luận (sheet "Kết luận"), gửi nhóm Zalo quản lý | **QL3** |
| 10/01 17:30 | Giám đốc (yêu cầu), kế toán tổng hợp + quản đốc ký đồng ý | Phiếu làm thêm ngày nghỉ (4 giờ sáng quý + 4 giờ chiều năm) → hành chính cộng dồn | NS5, NS6 |
| 31/12 → cuối 01/2027 | Kế toán tổng hợp | Khóa sổ quý (đối chiếu tồn Excel – MISA như kiểm kê ⑧), tính giá thành quý, báo cáo lãi lỗ quý gửi giám đốc | **KT9**, **KT6**, **KT8** |
| trước 31/01/2027 | Kế toán lập, giám đốc duyệt | Tờ khai GTGT quý IV, tạm nộp TNDN quý (hạn: Giả định G30 — theo hiểu biết Luật Quản lý thuế 2019, chưa mở văn bản) | **KT7** |

**Ai yêu cầu · ai duyệt · ai làm · ai nhận / được báo (ngày ⑨)**

| Việc | Yêu cầu | Duyệt | Làm | Nhận / được báo |
|---|---|---|---|---|
| Báo cáo tổng kết quý | Giám đốc (định kỳ) | Giám đốc đọc ở họp CN | Kế toán tổng hợp gộp; hành chính, bảo trì, quản đốc, KD tổng hợp, kế toán kiêm mua hàng gửi phần mình | Giám đốc, quản đốc; kết luận gửi nhóm Zalo quản lý → tổ trưởng, KD |
| Họp CN 10/01 + làm thêm ngày nghỉ | Giám đốc | Giám đốc ký phiếu; kế toán, quản đốc ký đồng ý | Hành chính cộng dồn NS6 | Kế toán (lương tháng 1, trả 15/02) |
| Khóa sổ, giá thành, thuế quý | Luật thuế, giám đốc | Giám đốc duyệt tờ khai | Kế toán tổng hợp (MISA) | Cơ quan thuế; giám đốc (báo cáo lãi lỗ) |

Kiểm tra: mỗi phần do **người lập tự kiểm**, kế toán tổng hợp chỉ gộp; lúc họp chưa có lãi/lỗ thật — giám đốc ước theo bảng, số thật đến cuối 01/2027 (V11). Gộp 5 phần từ nhiều file × 3 tháng là cùng gốc với khối lượng giấy tờ lớn rải nhiều file (V5).

### Mẫu điền số (ngày ⑨)

**QL3 Báo cáo tổng kết quý IV/2026 (Excel kế toán, 08/01/2027; họp CN 10/01)**

Số tháng 11 lấy từ kịch bản; tháng 10, 12 lấy **bằng tháng mẫu của mô hình** (Giả định G1, G5, G22, G30); đơn vị triệu đồng nếu không ghi khác.

| Phần | Chỉ tiêu | Số quý IV | Nguồn trong kịch bản / nhãn |
|---|---|---|---|
| Đơn hàng | Doanh thu (chưa VAT) theo kênh: lẻ · đại lý · dự án | 2.352,4 · 2.352,4 · 3.136,6 = **7.841,4** | 3 × 2.613,8; tỷ trọng 30/30/40% (Giả định G1, G22) |
| | Sản lượng giao theo mẫu (làm sẵn): 6N · 4N · 3N · 6V · 1T; dự án | 1.430 · 780 · 520 · 351 · 195; dự án 819 = **4.095 tủ** | 13 tuần × tuần mẫu SX1 (Giả định G5, G28) |
| | Đơn dự án tháng 11 · giao đúng hạn · phạt trễ | 3 đơn (Đơn 1, 2, 3) · đúng hạn cả 3 · **0 đ** | ④ ⑥ ⑦; K14 |
| | Phụ phí gấp thu được | **19,27** (Đơn 3: 179.827.200 − 160.560.000) | ⑦, K7 |
| Sản xuất | Sản lượng so kế hoạch tuần | 4.095 / 4.095 (Đơn 3: dồn 40 tủ làm sẵn + 18 tủ tăng ca) | ⑦, K19 |
| | Tải hàn MIG (nút thắt) | ≈ 92% bình quân, dự phòng 8%; tuần 47–48 +~1% | K19 |
| | Hàng lỗi, làm lại | 14 tủ 4N rỗ sơn (≈ 0,34% sản lượng), **1,49** | ⑩ SX6 |
| Nhân sự | Đầu quý · vào · ra · cuối quý | 47 · 1 (NV-048) · 1 (NV-041) · 47 | ⑩ NS1, ⑧ NS7 |
| | Giờ tăng ca tháng 11; người cao nhất năm | 40 giờ-người (3,04); NV-025 **44/200 giờ**, NV-033 40/200 | ⑦ NS5, NS6 |
| | Nghỉ phép tháng 11 | NV-031: 2 ngày (23–24/11) | ⑩ NS4 |
| Bảo trì | Sự cố · giờ dừng · chi phí sửa | 1 (chấn 30 t số 2, 12/11) · ≈ 21 giờ · **3,2** | ⑩ SX7, SX8 |
| | Bảo trì định kỳ | 13/13 thứ Bảy | ③ SX8 |
| Mua hàng | Giá thép · NCC giao trễ · lệch cân | 22.900 đ/kg cả quý (ví dụ không biến động) · 0 lần · 1 lô +6 kg (3.956 vs 3.950) | G8; ⑤ MUA3 |
| Bảo hành | Số yêu cầu · lỗi lặp | 1 (Công ty V: 2 khóa kẹt, 1 bản lề; 90.000 đ) · chưa đếm được (không serial — V13) | ⑩ BH10 |
| Tài chính | Thu – chi quý → dư | 7.841,4 − 7.556,4 = **285,0** | 3 × QL2 (Giả định G22) |
| | Khách nợ quá hạn | 0 (ví dụ) | K13 |
| | Tồn chậm luân chuyển | Không mẫu nào tồn quá 1 tuần bán (30/11: 6V 14, 1T 8; 2K 46 là đợt 2 Đơn 2) | ⑧ KHO5 |
| | VAT đầu ra quý | ≈ **784,1** (10% × 7.841,4); trừ đầu vào vật tư ≈ 407,3 (10% × 3 × 1.357,7) và đầu vào khác → MISA tính số phải nộp | K8, QL2 |
| | Lãi/lỗ quý | **chưa có lúc họp** — giám đốc ước theo bảng ≈ 3 × 71 = 213; số thật ở báo cáo lãi lỗ cuối 01/2027 | BucTranh mục 6; V11 |
| Kết luận (ví dụ) | Giám đốc ghi | (1) Đơn hạn 2 tuần: phụ phí 12% giữ, tính hòa vốn trước khi báo giá; (2) quản đốc ghi nhiệt lò mỗi ca sau lỗi sơn 24/11; (3) giao bảo trì lập kế hoạch bảo trì lớn dịp Tết (⑨b) | Giả định G30 |

**NS5 — khác ở** (`TC-27/0110-01`): người đề nghị **giám đốc**; lý do họp tổng kết quý, năm; CN 10/01/2027 08:00–12:00 (quý) + 13:30–17:30 (năm, ⑨b); làm thêm **ngày nghỉ hằng tuần 200%** (Nguồn [51]); kế toán tổng hợp và quản đốc ký đồng ý (Nguồn [50]).

| Người | Lương tháng | Giờ | Tiền làm thêm | Phép tính |
|---|---|---|---|---|
| Kế toán tổng hợp | 12.000.000 | 4 + 4 | 461.538 + 461.538 = **923.077** | 12.000.000 ÷ 208 × 200% × 4 |
| Quản đốc | 18.000.000 | 4 + 4 | 692.308 + 692.308 = **1.384.615** | 18.000.000 ÷ 208 × 200% × 4 |
| **Cộng** | | 16 giờ-người | **2.307.692** (quý 1.153.846 + năm 1.153.846) | lương: NguonLuc_ChiTiet (Giả định G13); 208 giờ (G13) |

NS6 cộng thêm 8 giờ mỗi người vào cộng dồn năm 2027. Giám đốc là chủ, không tính làm thêm.

---

## ⑨b Cuối năm — chỉ mô tả (năm 2026; 31/12/2026 → 31/03/2027)

Quý IV trùng cuối năm nên ⑨b nối sau ⑨: **T5 31/12** kiểm kê toàn bộ; chiều **CN 10/01/2027** họp tổng kết năm (cùng ba người, số đủ 12 tháng). Không có bản điền số.

| Việc | Ai | Giấy | Thời điểm / hạn |
|---|---|---|---|
| Kiểm kê toàn bộ: vật tư, dở dang, thành phẩm, công cụ, tài sản cố định | Thủ kho đếm; kế toán chứng kiến; quản đốc xác nhận dở dang; giám đốc ký | KHO5 (05-VT); kiểm kê tài sản cố định đối chiếu KT5 | T5 31/12 |
| Họp tổng kết năm, lập kế hoạch năm sau (sản lượng mẫu × kênh, tuyển người, lương, bảo trì lớn, mua máy, dòng tiền, trả gốc vay) | Giám đốc chủ trì; kế toán tổng hợp, quản đốc | **QL4** (bản đầu); chỉnh sau khi có BCTC năm | CN 10/01/2027 chiều; chỉnh ≈ 03/2027 |
| Đánh giá nhân viên, điều chỉnh lương | Quản đốc/tổ trưởng đánh giá thợ, giám đốc đánh giá gián tiếp; hành chính tổng hợp từ NS3, NS4, NS6, SX6; giám đốc duyệt mức mới; kế toán cập nhật ND6 | **NS12** | 12/2026 → 01/2027 |
| Lương tháng 13 / thưởng Tết | Giám đốc quyết mức; kế toán lập bảng; hành chính gửi phiếu | NS8 (bảng thưởng), NS9 | Trước Tết Âm lịch; ví dụ 1 tháng lương ≈ 502 tr quỹ lương — khoản chi lớn phải có trong QL4 (Giả định G13–G16) |
| Khóa sổ năm, báo cáo tài chính năm | Kế toán tổng hợp (MISA) | KT9, **KT8** | Hạn 31/03/2027 (Giả định G30 — chưa mở văn bản) |
| Quyết toán thuế TNDN năm; quyết toán TNCN (công ty quyết toán thay người lao động ủy quyền) | Kế toán tổng hợp + hành chính (thu ủy quyền); giám đốc duyệt | **KT7** | Hạn 31/03/2027 (Giả định G30) |
| Bảo trì lớn (đại tu đột CNC, chấn, lò sơn) | Bảo trì lập kế hoạch; quản đốc xếp lịch dừng máy; giám đốc duyệt chi | SX8 (kế hoạch), MUA2 (phụ tùng) | Dịp nghỉ Tết (xưởng dừng) |

Kiểm tra: kiểm kê và BCTC như ⑧, ⑨; đánh giá nhân viên do người đánh giá tự ghi, hành chính chỉ gộp; giám đốc duyệt lương mới và mức thưởng.

---

## ⑩ Khi phát sinh — rải trong tháng

Bảy sự kiện ví dụ (K11). ⑩ thuộc nhóm mở rộng: ghi đủ giấy tờ để lập, chuyển giao, kiểm tra; số là ví dụ (Giả định G30) trừ chỗ ghi nguồn.

| Ngày | Sự kiện | Giấy |
|---|---|---|
| T4 14/10 → T7 14/11 | Lao động phổ thông NV-041 xin nghỉ việc, nghỉ từ 15/11 | NS13 |
| T5 12/11 14:10 | Máy chấn 30 t số 2 rò dầu thủy lực; dừng đến T6 13/11 11:00; mua phớt bằng tiền tạm ứng | SX7, SX8, SX10, KT2, MUA4, KT1 |
| T2 16/11 | Thợ lắp E nộp đơn nghỉ phép 23–24/11; quản đốc duyệt | NS4 |
| T2 02/11 → T2 16/11 | Tuyển 1 lao động phổ thông thay NV-041; ký hợp đồng; huấn luyện an toàn, cấp đồ bảo hộ trước khi vào máy | NS10, NS1, NS14, KHO2 |
| T2 23/11 08:30 | Bàn lắp phát hiện 5 khóa kẹt lõi trong lô khóa nhập 10/11 → biên bản kiểm nghiệm, NCC đổi 26/11 | KHO6 |
| T3 24/11 10:20 | LĐPT NV-045 bị cạnh phôi cứa tay khi chuyển phôi (tai nạn lao động nhẹ) | NS15, KT2 |
| T4 25/11 11:00 | 14 tủ 4N rỗ sơn phát hiện lúc kiểm cuối → làm lại | SX6, SX3, SX8, SX9 |
| T5 26/11 14:20 | Công ty V báo 2 khóa kẹt, 1 bản lề lệch (tủ mua 08/2026) | BH10, KHO2 |

### Dòng thời gian

| Ngày giờ | Ai | Làm gì | Giấy |
|---|---|---|---|
| T4 14/10 | NV-041 | Nộp đơn xin nghỉ việc (hợp đồng 12 tháng → báo trước 30 ngày; BLLĐ 2019 Điều 35 — theo hiểu biết, chưa mở văn bản); tổ trưởng ghi ý kiến, quản đốc đồng ý, giám đốc ký nhận | **NS13** (đơn) |
| T2 02/11 | Hành chính | Đăng tin tuyển vào nhóm Zalo việc làm địa phương | **NS10** |
| T2 09/11 | Quản đốc + hành chính | Phỏng vấn, chọn 1 người | NS10 |
| T5 12/11 14:10 | Thợ chấn ca 1 | Báo máy rò dầu: gọi bảo trì, nhắn nhóm Zalo xưởng (quản đốc cùng thấy) | **SX7** |
| 12/11 14:30 | Quản đốc | Chuyển việc chấn còn lại của máy số 2 sang chấn 110 t và chấn 30 t số 1, ghi lên bảng trắng; ca 2 chấn bù 20 bộ | **SX10** |
| 12/11 14:40 | Bảo trì 1 | Tháo xi lanh: hỏng phớt, cần bộ phớt + dầu; đề nghị tạm ứng 3.500.000 trong nhóm Zalo quản lý | KT2 (đề nghị) |
| 12/11 15:00 | Giám đốc duyệt; kế toán lập phiếu chi, giám đốc chi từ két | Tạm ứng cho bảo trì 2 | **KT2** `PC-26/1112-01` |
| 12/11 17:00 | Bảo trì 2 | Mua bộ phớt + dầu ở cửa hàng thủy lực, lấy hóa đơn điện tử | **MUA4** (đính kèm) |
| T6 13/11 08:00 | Bảo trì 2 → kế toán | Hoàn ứng: nộp hóa đơn 3.200.000, trả lại 300.000 | **KT1** `PT-26/1113-01` |
| 13/11 11:00 | Bảo trì 1, 2 | Thay phớt, châm dầu, chạy thử, giao máy | **SX8** |
| T7 14/11 16:30 | Tổ trưởng nhận; hành chính lập | NV-041 bàn giao đồ bảo hộ, thẻ tủ đồ; hành chính xóa vân tay; giám đốc ký quyết định chấm dứt hợp đồng | **NS13** |
| T2 16/11 07:30 | Hành chính; giám đốc ký | Nhận hồ sơ, ký hợp đồng NV-048; đăng ký vân tay | **NS1** |
| 16/11 08:00–12:00 | Quản đốc huấn luyện; thủ kho cấp đồ | Huấn luyện an toàn lần đầu (máy đột, chấn, cầu trục, bốc phôi); cấp đồ bảo hộ, người mới ký sổ; thủ kho ghi xuất "bảo hộ – NV-048" | **NS14**, KHO2 |
| 16/11 | Thợ lắp E | Nộp đơn nghỉ phép 23–24/11; quản đốc duyệt 10:00 | **NS4** |
| T2 23/11 08:30 | Thợ lắp → tổ trưởng → thủ kho | 5 khóa kẹt lõi khi lắp 2K (lô `PN-26/1110-02`); thợ lấy tạm 5 khóa từ tồn tháng, 5 khóa lỗi để khu "chờ trả" | — |
| 23/11 10:00 | Thủ kho, quản đốc, kế toán kiêm mua hàng | Thử lại 40 khóa cùng thùng (không thêm khóa lỗi); lập biên bản kiểm nghiệm; kế toán báo NCC Phụ kiện B qua Zalo kèm ảnh | **KHO6** |
| T3 24/11 10:20 | Tổ trưởng | NV-045 bị cạnh phôi cứa tay; sơ cứu ở tủ thuốc, đưa trạm y tế phường khâu 3 mũi; nghỉ chiều 24/11 | — |
| 24/11 14:00 | Tổ trưởng, quản đốc, NV-045 | Lập biên bản tai nạn lao động nhẹ; hành chính ghi sổ theo dõi tai nạn; kế toán chi tiền y tế | **NS15**, KT2 |
| T4 25/11 11:00 | Quản đốc | Phát hiện 14 tủ 4N rỗ sơn (lô sơn ca 2 ngày 24/11) lúc kiểm cuối; lập phiếu làm lại | **SX6** |
| 25/11 13:00 | Bảo trì 1 | Kiểm lò sơn: cảm biến nhiệt lệch ~15 °C, chỉnh lại | SX8 |
| 25/11 15:00 | Thợ sơn ca 2 lĩnh; thủ kho xuất | Lĩnh bổ sung 16,8 kg bột sơn, ghi "làm lại `LL-26/1125-01`" | **SX3** (bổ sung) |
| 25/11 tối (ca 2) | Thợ sơn ca 2 | Mài, sơn lại 14 tủ | — |
| T5 26/11 08:00 | Thợ lắp → thủ kho | Lắp xong, nhập kho thành phẩm 14 tủ 4N (dòng ghi "làm lại"); tồn 4N vẫn đủ bán nên **không khách nào phải chờ**; KD được báo trong nhóm | **SX9** |
| 26/11 14:20 | KD S | Công ty V gọi báo 2 khóa kẹt, 1 bản lề lệch; tra hạn theo hóa đơn `00001203` (08/2026) → còn hạn | **BH10** |
| 26/11 15:00 | Quản đốc | Xác nhận trong hạn bảo hành, giao thợ lắp | BH10 |
| 26/11 16:00 | NCC Phụ kiện B → thủ kho | Giao 5 khóa đổi, nhận lại 5 khóa lỗi; thủ kho ghi "đổi hàng" (tồn không đổi) | KHO6 (phần xử lý) |
| T2 30/11 08:00 | Thợ lắp; thủ kho xuất | Lĩnh 2 khóa, ghi xuất "bảo hành – Công ty V"; thay khóa, chỉnh bản lề tại chỗ; khách ký phần xử lý trên phiếu bảo hành | BH10, **KHO2** |
| T2 30/11 | Kế toán; giám đốc ký UNC | Thanh toán thôi việc NV-041 (trong 14 ngày làm việc — BLLĐ 2019 Điều 48, theo hiểu biết, chưa mở văn bản) | NS13, MUA6 (UNC) |

**Ai yêu cầu · ai duyệt · ai làm · ai nhận / được báo (ngày ⑩)**

| Sự kiện | Yêu cầu / phát hiện | Duyệt | Làm | Nhận / được báo |
|---|---|---|---|---|
| Nghỉ việc NV-041 | NV-041 nộp đơn | Quản đốc đồng ý; giám đốc ký quyết định | Hành chính lập hồ sơ, xóa vân tay; tổ trưởng nhận bàn giao; kế toán thanh toán | Hành chính (báo giảm bảo hiểm 02/12), quản đốc (tuyển thay) |
| Máy hỏng 12/11 | Thợ chấn báo bảo trì | Quản đốc dồn việc; giám đốc duyệt tạm ứng | Bảo trì 1, 2 sửa, mua phớt; kế toán chi, nhận hoàn ứng | Quản đốc, tổ trưởng, thủ kho (bù 20 bộ ca 2), giám đốc |
| Nghỉ phép 16/11 | Thợ lắp E nộp đơn | Quản đốc duyệt | Hành chính ghi sổ phép; tổ trưởng bố trí thợ dự phòng | Thợ dự phòng, hành chính |
| Tuyển người 16/11 | Quản đốc đề nghị bổ sung LĐPT | Giám đốc ký hợp đồng | Hành chính đăng tin, phỏng vấn cùng quản đốc, lập hồ sơ; quản đốc huấn luyện; thủ kho cấp bảo hộ | Quản đốc (người mới vào ca), kế toán (lương, bảo hiểm) |
| Khóa lỗi 23/11 | Thợ lắp phát hiện | Quản đốc kết luận không đạt | Thủ kho, quản đốc, kế toán kiêm mua hàng lập biên bản; kế toán báo NCC | NCC Phụ kiện B (đổi), giám đốc (biết) |
| Tai nạn 24/11 | Tổ trưởng | Quản đốc ký biên bản; giám đốc duyệt chi y tế | Tổ trưởng sơ cứu; hành chính ghi sổ; kế toán chi | Giám đốc; hành chính (báo cáo 6 tháng) |
| Lỗi sơn 25/11 | Quản đốc phát hiện lúc kiểm cuối | Quản đốc quyết làm lại; báo giám đốc chi phí 1,49 tr | Bảo trì chỉnh lò; thợ sơn ca 2 lĩnh bột, mài, sơn lại; thủ kho nhập kho lại | KD (biết, không khách chờ) |
| Bảo hành 26/11 | Công ty V gọi KD S | Quản đốc xác nhận trong hạn | Thợ lắp thay khóa, chỉnh bản lề; thủ kho ghi xuất bảo hành | Khách (S báo lịch, khách ký) |

Kiểm tra: quản đốc duyệt phép, làm lại, kết luận kiểm nghiệm; giám đốc ký hợp đồng, quyết định nghỉ việc, duyệt tạm ứng và chi y tế; kế toán đối chiếu hóa đơn khi hoàn ứng. Lỗi lò sơn không truy được từ bao giờ (không có nhật ký nhiệt lò), bảo hành tra hạn bằng số hóa đơn (V13). Khóa kẹt ở cả lô nhập (23/11) và tủ bảo hành (26/11) nhưng không có số lô khóa để nối hai việc (V13).

### Mẫu điền số (ngày ⑩)

**SX7 Báo máy hỏng (tin nhóm Zalo xưởng + gọi điện; thợ chấn → bảo trì, quản đốc)**

| Trường | Giá trị |
|---|---|
| Thời điểm, máy | 12/11 14:10, `MC-CH30-02` (chấn 30 t số 2) |
| Người báo | Thợ chấn ca 1 |
| Hiện tượng | Rò dầu thủy lực ở xi lanh; kêu khi gập nếp dài (đã ghi sổ giao ca 03/11) |
| Mức ảnh hưởng | Dừng máy; chấn dồn sang chấn 110 t và chấn 30 t số 1 (ghi bảng trắng 14:30) |
| Người nhận | Bảo trì 1 |

**SX8 — khác ở** (nhật ký bảo trì):

| Ngày | Máy | Việc | Người | Ghi chú |
|---|---|---|---|---|
| 12/11 | `MC-CH30-02` | Tháo xi lanh, xác định hỏng phớt | Bảo trì 1, 2 | Dừng 14:10 |
| 13/11 | `MC-CH30-02` | Thay phớt dầu, châm dầu, chạy thử, nhận máy | Bảo trì 1 | 11:00; ca 2 12/11 bù 20 bộ chấn dồn |
| 25/11 | Lò sơn | Cảm biến nhiệt lệch ~15 °C, chỉnh lại | Bảo trì 1 | Sau lỗi rỗ sơn 25/11 |

Bảo trì 3%/năm nguyên giá (450 tr × 3% = 13,5 tr/năm — Giả định G12). Bảo trì định kỳ mỗi thứ Bảy vẫn chạy (07/11); dấu hiệu 03/11 đến sự cố 12/11 bảo trì ghi trong sổ tay bảo trì; muốn xem lại hay tổng hợp giờ dừng phải lật sổ (V9).

**KT2 Phiếu chi tiền mặt — tạm ứng sửa máy** (`PC-26/1112-01`, 12/11 15:00): người nhận bảo trì 2; lý do mua phớt xi lanh + dầu thủy lực máy `MC-CH30-02`; **3.500.000**; đề nghị tạm ứng là tin Zalo của bảo trì 1 (14:40), giám đốc duyệt "ok" trong nhóm; kế toán lập, giám đốc chi từ két, người nhận ký.
**MUA4 — khác ở** (hóa đơn cửa hàng thủy lực `HD-TL-0088`, 12/11): bộ phớt + dầu 2.909.091 + VAT 290.909 = **3.200.000** (Giả định K11, không có báo giá; dưới 5 triệu nên trả tiền mặt vẫn được khấu trừ — Nguồn [93]).
**KT1 Phiếu thu tiền mặt — hoàn ứng** (`PT-26/1113-01`, 13/11 08:00): bảo trì 2 nộp lại **300.000** = 3.500.000 − 3.200.000; kế toán ghi kèm hóa đơn, giám đốc nhận tiền vào két.

**SX6 Phiếu báo hỏng, làm lại (quản đốc, 25/11)**

| Trường | Giá trị |
|---|---|
| Số, ngày | `LL-26/1125-01`, 25/11 11:00 |
| Hàng | 14 tủ `LOCKER-4N` làm sẵn, lô sơn ca 2 ngày 24/11 |
| Lỗi | Rỗ bột sơn do lò sai nhiệt (bảo trì thấy cảm biến lệch ~15 °C, chỉnh 13:00) |
| Phát hiện bởi | Quản đốc kiểm cuối (bằng mắt) |
| Xử lý | Mài, sơn lại tối 25/11 (ca 2); nhập kho lại 26/11 08:00, trễ 1 ngày; tồn 4N đủ bán, không khách chờ |
| Chi phí làm lại | Bột sơn 14 × 1,2 kg × 70.000 = **1.176.000** (Nguồn [25] + Giả định G7); công 2 thợ sơn ca 2 × 3 giờ × 52.888 = **317.328** (lương giờ ca 2: 7.563.000 ÷ 143 giờ — Giả định G14); cộng **1.493.328** |
| Truy nguyên nhân | Biết cảm biến lệch nhưng **không biết lệch từ bao giờ**, các lô trước có ảnh hưởng không (không số lô, không nhật ký nhiệt lò) |

**SX3 — khác ở** (phiếu lĩnh bổ sung 25/11 15:00): bột sơn 16,8 kg (14 × 1,2); lý do "làm lại `LL-26/1125-01`"; thợ sơn ca 2 ký nhận; thủ kho ghi dòng xuất cùng ghi chú.
**SX9 — khác ở** (26/11 08:00): nhập kho 14 tủ `LOCKER-4N`, ghi chú "làm lại `LL-26/1125-01`" (14 tủ thuộc làm sẵn tuần 48, nhập trễ 1 ngày).

**KHO6 Biên bản kiểm nghiệm vật tư 03-VT (23/11)** — mẫu theo Nguồn [92]

| Trường | Giá trị |
|---|---|
| Số, ngày | `KN-26/1123-01`, 23/11/2026 10:00 |
| Vật tư, lô | Khóa locker, lô nhập `PN-26/1110-02` (10/11; hóa đơn `HD-B-0112`, NCC Phụ kiện B) |
| Ban kiểm nghiệm | Thủ kho, quản đốc, kế toán kiêm mua hàng |
| Phương thức | Thử chìa từng khóa: 5 khóa lỗi phát hiện ở bàn lắp + 40 khóa còn lại cùng thùng |
| Kết quả | Đạt 40/40 khóa thử thêm; **không đạt 5** (kẹt lõi, không xoay chìa) |
| Ý kiến | Đổi 5 khóa; không trừ tiền hóa đơn |
| Xử lý | NCC giao 5 khóa đổi 26/11 16:00, nhận lại 5 khóa lỗi; thủ kho ghi "đổi hàng", tồn không đổi |

Phiếu nhập 10/11 đếm "thùng nguyên đai" nên lỗi lõi chỉ lộ khi lắp — hợp lý với khóa giá 45.000 đ (Nguồn [23]); không có số lô khóa nên không biết các tủ đã bán có khóa cùng đợt không (V13).

**NS15 Biên bản tai nạn lao động nhẹ + sổ theo dõi (24/11)**

| Trường | Giá trị |
|---|---|
| Số, thời điểm, nơi | `TNLĐ-26/1124-01`, 24/11 10:20, khu phôi cạnh máy đột |
| Người bị nạn | NV-045, lao động phổ thông ca 1 |
| Diễn biến | Bốc phôi hông 6N không đeo găng chống cắt (găng để trên bàn); cạnh phôi cứa lòng bàn tay trái |
| Mức độ, xử lý | Vết cắt nông, khâu 3 mũi tại trạm y tế phường; nghỉ chiều 24/11, đi làm lại 25/11 |
| Chi phí | Y tế 350.000 (KT2 `PC-26/1124-01`, công ty chi); ngày nghỉ điều trị trả đủ lương (Luật ATVSLĐ 2015 Điều 38 — theo hiểu biết, chưa mở văn bản) |
| Nguyên nhân, biện pháp | Không đeo găng; tổ trưởng nhắc lại ở họp đầu ngày 25/11, ghi lên bảng trắng |
| Ký | NV-045, tổ trưởng, quản đốc; hành chính ghi sổ theo dõi tai nạn (gộp vào báo cáo tai nạn 6 tháng/năm — chưa kiểm chứng mẫu và hạn) |

**BH10 Yêu cầu bảo hành + phiếu bảo hành (kinh doanh S ghi, 26/11)**

| Trường | Phiếu (in sẵn trong thùng) | Yêu cầu |
|---|---|---|
| Sản phẩm | `LOCKER-4N`, **không số serial** (Giả định G30) | 3 tủ 4N mua 08/2026, Công ty V |
| Hiệu lực | 12 tháng kể từ giao (Nguồn [1]) | Báo 26/11 14:20: 2 khóa kẹt, 1 bản lề lệch → trong hạn |
| Tra hạn | — | Dựa HĐĐT số `00001203` (Giả định) vì không có serial |
| Xử lý | — | Thợ lắp đến T2 30/11 sáng: thay 2 khóa (2 × 45.000 = 90.000 đ), chỉnh bản lề; thủ kho ghi xuất "bảo hành – Công ty V"; **khách ký** phần xử lý trên phiếu |

**NS4 Đơn xin nghỉ phép (giấy, thợ lắp E)**

| Trường | Giá trị |
|---|---|
| Ngày nộp | T2 16/11 |
| Người xin | NV-031, thợ lắp |
| Loại, thời gian | Phép năm, 23–24/11 (2 ngày; phép 12 ngày/năm — Nguồn [54]) |
| Người duyệt | Quản đốc 16/11 10:00 |
| Ghi nhận | Hành chính ghi sổ phép; thợ dự phòng thay (SX4 ghi tên người thay) |

**NS13 Hồ sơ nghỉ việc (NV-041)**

| Trường | Giá trị |
|---|---|
| Đơn xin nghỉ việc | Nộp T4 14/10/2026, xin nghỉ từ 15/11; lý do về quê; tổ trưởng ghi ý kiến, quản đốc đồng ý, giám đốc ký nhận |
| Báo trước | Hợp đồng 12 tháng → 30 ngày (14/10 → 14/11 đủ 31 ngày; BLLĐ 2019 Điều 35 — chưa mở văn bản) |
| Quyết định chấm dứt hợp đồng | `QĐ-26/1114-01`, giám đốc ký 14/11, hiệu lực 15/11 |
| Biên bản bàn giao | 14/11 16:30: 2 bộ quần áo bảo hộ, găng, kính, thẻ tủ đồ; tổ trưởng nhận; hành chính xóa vân tay mã 041 |
| Thanh toán thôi việc | Lương 12 công 3.461.538 + ăn ca 300.000 + 3 ngày phép chưa nghỉ 865.385 (7.500.000 ÷ 26 × 3) = **4.626.923** trước khấu trừ bảo hiểm (chưa kiểm chứng); UNC T2 30/11 (trong 14 ngày làm việc — Điều 48, chưa mở văn bản) |
| Bảo hiểm | Hành chính báo giảm 02/12 (NS7), chốt và trả sổ BHXH sau khi cơ quan BHXH xác nhận |

**NS10 Hồ sơ tuyển dụng (hành chính + quản đốc)**

| Trường | Giá trị |
|---|---|
| Vị trí | LĐPT ca 1, thay NV-041 nghỉ từ 15/11 |
| Đăng tin | 02/11, nhóm Zalo việc làm địa phương |
| Phỏng vấn | T2 09/11, quản đốc + hành chính |
| Kết quả | Nhận; lương 7.500.000 (Giả định G13); không thử việc (Giả định) |

**NS1 Hồ sơ nhân viên + hợp đồng lao động**: mã `NV-048`; ký HĐLĐ T2 16/11, giám đốc ký; hồ sơ: CCCD, sơ yếu lý lịch, giấy khám sức khỏe (bản giấy tại hành chính, bản sao Excel danh sách); vân tay đăng ký máy chấm công mã 048; lương 7.500.000; ca 1.

**NS14 Sổ theo dõi huấn luyện an toàn, cấp đồ bảo hộ (16/11)**

| Trường | Giá trị |
|---|---|
| Người, vị trí | NV-048, LĐPT ca 1 (bốc phôi, chuyển hàng giữa khâu) |
| Huấn luyện | Lần đầu khi tuyển dụng, 16/11 08:00–12:00; quản đốc huấn luyện: lối đi, cầu trục, khu đột/chấn (không đứng trước khuôn), bốc phôi đeo găng chống cắt, tủ thuốc, lối thoát hiểm; người học ký (NĐ 44/2016 về huấn luyện an toàn — theo hiểu biết, chưa mở văn bản; thời lượng là ví dụ) |
| Cấp đồ bảo hộ | 2 bộ quần áo, 1 đôi giày mũi thép, 2 đôi găng chống cắt, kính, nút tai; người nhận ký; thủ kho ghi xuất "bảo hộ – NV-048" |
| Lần sau | Huấn luyện định kỳ hằng năm (Giả định, chưa kiểm chứng chu kỳ) |
