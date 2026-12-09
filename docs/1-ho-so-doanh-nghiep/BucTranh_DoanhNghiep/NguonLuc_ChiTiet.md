# Nguồn lực chi tiết CKKLT: người, máy, thiết bị (26/10/2026)

File chi tiết của phần 5 "Nguồn lực" trong [BucTranh_DoanhNghiep.md](BucTranh_DoanhNghiep.md). Cấu hình chốt: **52,5 tủ/ngày (≈ 50 tủ quy đổi 6N), cơ cấu 80% 6N / 20% 2K, ca 2 chạy đột, chấn, sơn, lò**.
Mục đích: biết **từng vai trò làm gì, khâu nào ai đứng, máy nào giá bao nhiêu và ai vận hành** để sau này tính lương và thiết kế hệ thống.

**Nhãn số liệu (người dùng đặt):** mỗi con số chỉ mang một trong hai nhãn. `Nguồn [n]` = nguồn thật, danh mục ở [NguonThamKhao.md](NguonThamKhao.md) mục A (số tính từ nguồn thật ghi `Nguồn [n] + phép tính`). `Giả định Gn` = nhóm tự đặt, căn cứ ở [NguonThamKhao.md](NguonThamKhao.md) mục B; số do script `mo_hinh_quy_mo.py` tính từ các giả định cũng là Giả định (ghi G của các đầu vào). Bản in kết quả: `scripts/2_MoHinh_DoanhNghiep/ketqua/kq_80-20_6N-2K.md` (chỉ là nơi xem, không phải nguồn). Mâu thuẫn và chỗ chưa kiểm chứng: [NguonThamKhao.md](NguonThamKhao.md) mục C.
Nhóm giả định hay gặp trong file này: G5 năng lực · G6 phút thao tác · G10–G12 giá máy, khấu hao · G13–G16 lương và số người · G29 giờ nhập liệu · G30 cách làm việc.
Thuật ngữ: CNC (điều khiển số bằng máy tính) · MIG (hàn dây có khí bảo vệ) · LĐPT (lao động phổ thông) · CCDC (công cụ dụng cụ, khấu hao 3 năm) · KH (khấu hao) · BH (bảo hiểm) · MISA (phần mềm kế toán đóng gói) · HC (hành chính, giờ 07:30–16:30).

## Bảng tổng

| Chỉ tiêu | Giá trị | Căn cứ |
|---|---|---|
| Người | **47** = trực tiếp 29 (ca 1: 22, ca 2: 7) + gián tiếp 18 (văn phòng 8 · hỗ trợ sản xuất 6 · phục vụ 4) | Giả định G6, G16 |
| Ca 1 trực tiếp 22 | CNC 4 · hàn 5 · bề mặt + sơn 3 · lắp 2 · LĐPT 6 · thợ dự phòng 2 | Giả định G6, G16 |
| Ca 2 trực tiếp 7 | CNC 4 (1 người kiêm phụ trách ca, +1,5 tr) · sơn 2 · LĐPT 1; thêm 1 bảo vệ (thuộc gián tiếp) | Giả định G6, G16 |
| Quỹ lương gộp | trực tiếp 272,5 tr + gián tiếp 228,0 tr = **500,5 tr/tháng** | Giả định G13–G16 |
| **Tổng chi cho người/tháng** | **686,7 tr** = trực tiếp 380,1 + gián tiếp 306,6 (lương + BH 21,5% + công đoàn 2% + ăn ca + tháng 13) | Giả định G13–G16 (nc_tt, nc_gt); khớp ~687 tr đã chốt |
| Máy sản xuất | **19** (cắt 1 · đột 2 · chấn 3 · hàn điểm 2 · MIG 3 · phosphat 1 · buồng sơn 2 · lò 1 · bàn lắp 4) | Giả định G6, G10 |
| Nguyên giá 19 máy | **6.603,4 tr** | Giả định G10, G11 + phép tính (cộng bảng 2.1) |
| **Tổng nguyên giá máy, thiết bị, tài sản khác** | **8.771,3 tr** = 19 máy 6.603,4 + phụ trợ và xe đẩy 284,7 + xe tải 600 + máy tính, in, chấm công 150 + cải tạo xưởng, điện 3 pha 833,2 + xử lý nước thải 300 | Giả định G10, G12; khớp 8,77 tỷ |
| **Khấu hao/tháng** | **88,8 tr** (19 máy 58,6 + phụ trợ 3,4 + xe tải 6,3 + IT 4,2 + cải tạo 13,9 + nước thải 2,5) | Giả định G10, G12 + phép tính; khớp ~88,8 tr |

**Chỗ còn nghi (đọc trước):**
1. Phút thao tác từng khâu chưa bấm giờ (Giả định G6), nên bảng phân việc từng người là **chia đều theo tải**, chưa phải ai làm gì thật trong xưởng.
2. File cũ `_cu/1_HienTrang_truoc-26-10/ChiTiet/07_ThuChi_Luong.md` còn bản **49 người, quỹ lương 527,4 tr, nhân công 721,5 tr**. **File này dùng 47 người, 500,5 tr, 686,7 tr** (Giả định G16). File 07 cần cập nhật.
3. Thiết bị phụ trợ: mô hình không ghi tên người dùng (chỉ ghi việc). Mục 2 suy ra từ việc → người, các chỗ suy ra là **Giả định G6**.
4. Số giờ nhập liệu tay của hành chính, kế toán, thủ kho (mục 3.2) là **Giả định G29** dựng từ số giấy tờ/tháng, chưa ai đo.
5. Giá đột 1,8 tỷ, chấn lớn 925 tr, cải tạo xưởng, nước thải 300 tr, xe tải 600 tr, máy tính 150 tr là Giả định G10 (căn cứ ước ở NguonThamKhao.md mục B).

---

## 1. Theo khâu

Luồng: kho vật tư → cắt → đột → chấn → hàn điểm, hàn MIG → mài → phosphat → sơn → lò sấy → lắp ráp, đóng gói → kho thành phẩm → xe giao. Số `#` là số thứ tự người trong bảng mục 4.
Phút/tủ và tải % đều là Giả định G6 (script `mo_hinh_quy_mo.py`: bảng TRAM và hằng phút việc phụ). Phút/tủ là phút **máy** (phút cố định mỗi ca nằm riêng); tải = (phút/tủ × số tủ + phút cố định) ÷ phút khả dụng (391 phút/máy/ca 1, ca 2 ngắn hơn).

| Khâu | Máy (số lượng) | Ca chạy | Ai đứng máy | Ai phụ | Phút/tủ 6N · 2K | Tải ca 1 · ca 2 |
|---|---|---|---|---|---|---|
| Nhận thép, kho vật tư | Cầu trục 3 t, xe nâng tay ×2, cân bàn (không máy sản xuất) | 1 | Thủ kho (nhập kho, cân, ghi Excel) | LĐPT #19, #20 dỡ kiện (20 phút/ngày, Giả định G6) | — | — |
| Cắt | Cắt thủy lực ×1 | 1 | Thợ CNC #1 (108 phút) | LĐPT #15 phụ cắt (98 phút) | 2 · 1,3 (thép đã cắt sẵn gần đúng khổ, chỉ cắt lại phôi lỗi, chi tiết nhỏ) | 28% · — |
| Đột | Đột CNC ×2 | 1 và 2 | Ca 1: thợ CNC #1 (258), #2 (258); ca 2: #21 (232), #22 (120) | Không ghi trong mô hình (Giả định G6) | 16 · 11 | 66% · 67% |
| Chấn | Chấn CNC ×3 (1 lớn 110 t + 2 nhỏ 30 t) | 1 và 2 | Ca 1: #2 (108), #3 (365), #4 (365); ca 2: #22 (113), #23 (232), #24 (232) | LĐPT #15 đỡ phôi dài (144); ca 2: LĐPT #27 (92) | 24 · 16 | 71% · 73% |
| Hàn điểm | Hàn điểm khí nén ×2 | 1 | Thợ hàn #5 (352), #6 (329) | — | 13 · 11 | 87% · — |
| Hàn MIG | Hàn MIG ×3 | 1 | Thợ hàn #7, #8, #9 (352 mỗi người); #6 hàn thêm 23 | — | 21 · 16 | 92% · — |
| Mài mối hàn | Máy mài cầm tay ×3 (không phải trạm máy) | 1 | LĐPT #15 (102), #16 (297) | — | 8 · 6 | không tính tải trạm |
| Tẩy dầu–phosphat | Dây chuyền nhúng ×1 | 1 | Thợ bề mặt #10 (317), #11 (10): vận hành, pha hóa chất | LĐPT #16 (48), #17 (249): móc giỏ, nhúng bể | 5 · 5 (mẻ 2 tủ, nhịp 10 phút, mẻ đầu 27 phút) | 76% · — |
| Sơn | Buồng phun ×2 | 1 và 2 | Ca 1: thợ sơn #11 (308), #12 (233); ca 2: #25 (208), #26 (148) | Treo/gỡ: LĐPT #17 (65); ca 2: #27 (40) | 17 · 16 | 85% · 86% |
| Lò sấy | Lò gas ×1 | 1 và 2 | Thợ sơn #12 (84, đẩy xe, canh lò); ca 2: #26 (60) | — | 7,5 · 7,5 (mẻ 4 tủ, nhịp 30 phút) | 69% · 57% |
| Lắp ráp, đóng gói | Bàn lắp ×4 | 1 | Thợ lắp #13, #14 (357 mỗi người) | LĐPT #17 (30), #18 (344), #19 (234): vặn chân, dán nhãn, đóng gói | 28 · 22 | 90% · — |
| Chuyển hàng giữa khâu, bốc xếp | Xe đẩy phôi ×11, xe nâng tay ×2 | 1 và 2 | — (không máy) | LĐPT #19 (110), #20 (344); ca 2: #27 (90) | 10 · 10 (7 khâu × 1 phút + nhập kho 0,5 + lên xe 2,5, Giả định) | — |
| Kho thành phẩm | Kệ, nền 150 m² (tồn ~220 tủ ≈ 37,5 m², dùng 25% nền) | 1 | Thủ kho (ghi A2, A10, A11) | LĐPT #20 (bốc xếp) | 0,5 phút nhập kho | — |
| Xe giao | Xe tải 2,5 t ×1 (+ thuê ngoài 4/26 chuyến) | 1 | Lái xe (HC) | LĐPT #20 bốc lên xe (2,5 phút/tủ); thủ kho ký phiếu | 24 tủ/chuyến, ~2,2 chuyến/ngày, 2,5 chuyến/xe/ngày | ~74% (Giả định G5, G21 + phép tính: 2,19 × 22/26 ÷ 2,5) |

Ghi chú:
- Phút/tủ 6N của lắp ráp là 28 (Giả định G6, bảng TRAM) nhưng chi tiết 14 (tán, chỉnh, khóa, thử) + 12 (chân, nhãn, đóng gói) = 26. Phần chênh ~84 phút/ngày ở bàn lắp không có trong phân việc 29 người: suy luận là 2 phút/tủ quản đốc kiểm (script ghi "quản đốc kiểm 2 phút tính cho gián tiếp"). Giả định G6.
- Phút/tủ trung bình cơ cấu 80/20 (Giả định G4, G6 + phép tính): cắt 1,86 · đột 15,0 · chấn 22,4 · hàn điểm 12,6 · MIG 20,0 · sơn 16,8 · lắp 26,8.
- Qua đêm ~40,8 tủ (≈ 20,4 m²) nằm chờ: 20,4 tủ sau chấn chờ hàn điểm, 20,0 tủ sau lò chờ lắp (Giả định G6).
- Hàn MIG 92%, lắp ráp 90%, hàn điểm 87% là ba nút thắt (Giả định G6; BucTranh mục 3).

---

## 2. Theo máy và thiết bị

### 2.1. Mười chín máy sản xuất

Giá và năm KH là Giả định G10, G11, G12 (căn cứ ở NguonThamKhao.md); KH/tháng = giá ÷ (năm × 12) (phép tính). Hàn MIG và bàn lắp tính **cả bàn gá/đồ gá** (MIG 18,8 + 15 tr = 33,8 tr; bàn lắp 15 tr), nên là CCDC khấu hao 3 năm.

| Mã | Máy | SL | Giá/máy (tr) | Tổng (tr) | Năm KH | KH/tháng/máy (tr) | KH/tháng cả nhóm (tr) | kW đặt/máy |
|---|---|---|---|---|---|---|---|---|
| M01 | Cắt thủy lực QC12Y-4×2500, bộ điều khiển E21S | 1 | 350 | 350 | 10 | 2,917 | 2,917 | 7,5 |
| M02–03 | Đột CNC tháp dao Yawei HPE-3044 (Siemens 840D) | 2 | 1.800 | 3.600 | 10 | 15,000 | 30,000 | 6,1 |
| M04 | Chấn lớn Yawei PBA-110/3100 (110 t) | 1 | 925 | 925 | 10 | 7,708 | 7,708 | 8,7 |
| M05–06 | Chấn nhỏ Yawei PBE-30/1250 (30 t, chấn điện) | 2 | 450 | 900 | 10 | 3,750 | 7,500 | 8,0 |
| M07–08 | Hàn điểm khí nén 25 kVA | 2 | 33,5 | 67 | 8 | 0,349 | 0,698 | 25 kVA |
| M09–11 | Hàn MIG Jasic MIG-250F + đồ gá | 3 | 33,8 | 101,4 | 3 | 0,939 | 2,817 | 8,4 kVA |
| M12 | Dây chuyền tẩy dầu–phosphat 7 bể | 1 | 150 | 150 | 8 | 1,563 | 1,563 | 27 |
| M13–14 | Buồng phun sơn tĩnh điện (cyclone + lõi lọc) | 2 | 150 | 300 | 10 | 1,250 | 2,500 | 5,7 |
| M15 | Lò sấy gas (đầu đốt 60 kW nhiệt) | 1 | 150 | 150 | 10 | 1,250 | 1,250 | 2,2 (quạt) |
| M16–19 | Bàn lắp ráp, đóng gói + dụng cụ cầm tay | 4 | 15 | 60 | 3 | 0,417 | 1,667 | 1,0 |
| | **Cộng 19 máy** | **19** | | **6.603,4** | | | **58,6** | |

Căn cứ giá: **Giả định G10, G11**. Kiểu máy và kW lấy từ trang hãng: Nguồn [29] (chấn 110 t, 8,7 kW), [30] (chấn 30 t, 8 kW), [31] (đột Yawei HPE, 6,1 kW; hãng không công bố giá), [32] (cắt 7,5 kW); giá hàn điểm Nguồn [38], MIG Nguồn [37]. Máy thứ 2, thứ 3 của cùng loại: Giả định G10 (cùng giá, cùng loại). Máy đột thứ 2 cũng 1,8 tỷ. Chấn: máy lớn đầu tiên 925 tr, các máy sau là 30 t, 450 tr (Giả định G10).

**Ai vận hành, ai bảo trì (từng máy; Giả định G6, G30):**

| Máy | Ai vận hành (Giả định G6) | Ai bảo trì | Điện |
|---|---|---|---|
| M01 Cắt | Thợ CNC #1 + LĐPT #15 phụ | Bảo trì cơ–điện (2 người, HC, ca 1). Thợ tự xem mức dầu thủy lực đầu ca. Chương trình cữ gõ tay trên E21S, không sao lưu (Giả định G30) | 468 kWh/tháng ở mức 20 tủ/ngày (Giả định G20) |
| M02–03 Đột | Ca 1: #1, #2; ca 2: #21, #22. Chương trình do **kỹ thuật** lập trên CAM (phần mềm lập trình gia công), chép USB vào máy | Bảo trì cơ–điện; lỗi bộ điều khiển Siemens gọi kỹ thuật đại lý, chờ 1–3 ngày | 508 kWh/tháng (20 tủ) |
| M04–06 Chấn | Ca 1: #2, #3, #4; ca 2: #22, #23, #24 (chương trình trong thư viện DA53T) | Như trên; thợ xả dầu, kiểm cữ đầu ca | 876 kWh/tháng cho cả trạm (20 tủ) |
| M07–08 Hàn điểm | #5, #6 | Bảo trì; thợ tự giũa điện cực | 260 kWh/tháng (20 tủ) |
| M09–11 MIG | #7, #8, #9 (và #6 một phần) | Bảo trì; thợ tự thay dây, bình CO₂ | 524 kWh/tháng (20 tủ) |
| M12 Phosphat | Thợ bề mặt #10, #11; LĐPT #16, #17 | Bảo trì cơ–điện (bơm, điện trở); #10 đo nồng độ, châm hóa chất | 2.683 kWh/tháng (20 tủ), trạm tốn điện nhất |
| M13–14 Sơn | Ca 1 #11, #12; ca 2 #25, #26 | Thợ sơn vệ sinh lọc, rũ lọc cuối ca; bảo trì sửa quạt | 741 kWh/tháng (20 tủ) |
| M15 Lò | #12 (ca 1), #26 (ca 2) | Bảo trì | 286 kWh/tháng + gas |
| M16–19 Bàn lắp | #13, #14 lắp; LĐPT #17–#19 đóng gói | Thợ tự chăm dụng cụ; thay mới khi hỏng | 42 kWh/tháng (20 tủ) |

Điện cả xưởng (cấu hình chốt): **ca 1 21.213 kWh × 2.400 đ + ca 2 6.557 kWh × 2.889 đ ≈ 69,9 tr/tháng** (Giả định G20 + phép tính: đơn giá bình quân theo khung giờ Nguồn [47], kWh từ công suất máy × thời gian chạy G6); gas lò 39,2 tr/tháng (Giả định G20: 2.352.000 ÷ 48 kg = 49.000 đ/kg, Nguồn [48] + phép tính; kg gas/tủ do nhóm ước); bảo trì 3%/năm nguyên giá ≈ 18,0 tr/tháng (Giả định G12, tham chiếu Nguồn [87]). Điện từng máy ở cấu hình 52,5 tủ không tách riêng; số kWh ở cột trên là mức 20 tủ/ngày hiện trạng, **chỉ để so sánh tương đối**.
**Ca 2 không có bảo trì cơ–điện**: máy hỏng sau 16:30 chờ sáng hôm sau (mục 5).

### 2.2. Thiết bị phụ trợ và tài sản khác

Giá và năm KH là Giả định G10, G11, G12 (giá có nguồn: Nguồn [41] nén khí 31,5 tr chưa gồm bình, [42] cầu trục 150–220 tr, [43] xe nâng 4,93 tr, [44] mài 1,36 tr, [45] cân 1,23 tr); người dùng **suy từ việc trong mô hình** (không ghi tên thiết bị, chỉ ghi việc), chỗ suy ra là **Giả định G6**.

| Thiết bị | SL | Giá (tr) | Năm KH | KH/tháng (tr) | Ai vận hành | Ai bảo trì | kW, điện |
|---|---|---|---|---|---|---|---|
| Máy nén khí trục vít 10 HP + bình 500 L + máy sấy | 1 | 51,5 | 8 | 0,536 | Không ai đứng máy; thợ đột, sơn xả nước bình đầu ca (Giả định G30) | Bảo trì cơ–điện | 7,5 + 0,75 kW; 858 kWh/tháng (20 tủ). Hỏng thì đột, hàn điểm, sơn dừng cùng lúc |
| Cầu trục dầm đơn 3 t | 1 | 185 | 10 | 1,542 | LĐPT nhận thép #19, #20 (dỡ kiện, đưa lên bàn máy cắt) **Giả định**; thủ kho chỉ huy khi nhập | Bảo trì; kiểm định chưa có giấy (Giả định G30) | ~5,5 kW; 57 kWh/tháng |
| Xe nâng tay thấp 3 t | 2 | 4,93 mỗi xe (9,86) | 3 | 0,274 | LĐPT chuyển hàng #19, #20; ca 2 #27 | Không bảo trì định kỳ | 0 |
| Máy mài góc cầm tay Bosch 900 W | 3 | 1,36 mỗi máy (4,08) | 3 | 0,113 | LĐPT mài #15, #16 (mài mối hàn, bavia); máy thứ 3 dự phòng hoặc thợ hàn mài mối nhỏ **Giả định** | Thay mới khi hỏng | 2,7 kW cả 3; 56 kWh/tháng |
| Cân bàn 300 kg | 1 | 1,23 | 3 | 0,034 | Thủ kho (cân bột sơn, phụ kiện, dây hàn khi nhập) **Giả định** | — | ~0 |
| Xe đẩy phôi (tự chế thép hộp) | 11 | 3 mỗi xe (33) | 3 | 0,917 | LĐPT chuyển hàng #19, #20, #27; thợ từng trạm tự đẩy sản phẩm ra | Tự hàn sửa | 0 |
| Xe tải 2,5 t | 1 | 600 | 8 | 6,250 | Lái xe; LĐPT #20 bốc xếp | Gara ngoài (Giả định); lái xe đưa đi bảo dưỡng | Xăng 0,2 tr/chuyến (60 km × 12 L/100 km × 29.120 đ/lít, Nguồn [49] + phép tính), cầu đường 2 tr/tháng (Giả định G20) |
| Máy tính, máy in, máy chấm công | gộp | 150 | 3 | 4,167 | Kinh doanh, kế toán, hành chính, thủ kho, quản đốc, kỹ thuật (máy CAM); máy chấm công **hành chính xuất file**; toàn bộ 47 người quét vân tay/khuôn mặt | Không có IT thuê ngoài: gọi bên bán bảo hành, nhà mạng (Lập 27/10) | Không tách giá từng thiết bị (Giả định lump 150 tr) |
| Cải tạo xưởng + điện 3 pha | | 833,2 | 5 | 13,887 | — (không phải thiết bị) | — | Theo hợp đồng thuê 5 năm (Giả định G12) |
| Xử lý nước thải phosphat | 1 | 300 | 10 | 2,500 | Thợ bề mặt #10 vận hành, bảo trì kiểm **Giả định**; chưa có báo giá | Bảo trì | Chưa có số |
| **Cộng phụ trợ + xe đẩy + xe tải + IT + cải tạo + nước thải** | | **2.167,9** | | **30,3** | | | |

Phụ trợ nhỏ (nén khí, cầu trục, xe nâng, mài, cân, xe đẩy) = **284,7 tr**, KH 3,4 tr/tháng. Tổng 19 máy 6.603,4 + 2.167,9 = **8.771,3 tr**; KH 58,6 + 30,3 = **88,9 tr** (script ra 88,8; lệch 0,1 do làm tròn).

### 2.3. Thiết bị công nghệ thông tin — tách dòng "máy tính, máy in, máy chấm công" (thêm 27/10)

Lập chốt nhanh 27/10 (Giả định G30, không khảo sát lại); kiểm bằng **kịch bản dùng trong ngày** lấy từ `../BoChungTu/KichBan_Thang11.md` ① ngày thường, ② thứ Hai, ③ thứ Bảy, ⑤ nhận vật liệu, ⑧ cuối tháng — thiết bị nào không có giấy tờ nào dùng là dư, giấy tờ nào không có thiết bị là thiếu. Giá vẫn gộp 150 tr ở bảng 2.2.

| Thiết bị | SL | Ai dùng — việc gì, lúc nào (giấy tờ) |
|---|---|---|
| PC văn phòng | 8 | **Giám đốc**: Excel giá thành – lãi theo mẫu × kênh, xem công nợ tuần (T2 14:00) · **4 kinh doanh**: báo giá Excel, hợp đồng Word, file đơn bán, gộp số bán tuần (T7 10:00), Zalo với khách · **2 kế toán**: MISA (hóa đơn điện tử 16:30, giấy báo Có, nhập khẩu Excel), đơn mua qua Zalo (T2 11:00), công nợ tuần · **hành chính**: phần mềm máy chấm công (xuất file), bảng công, hợp đồng lao động |
| PC kho | 1 | Thủ kho: Excel nhập–xuất–tồn (07:45 mở, 10:30 ghi xuất, 16:45 ghi phiếu lĩnh ngày, nhập thành phẩm), chụp màn hình bảng tồn gửi Zalo 17:15, chốt tồn tuần T7 13:00, đề nghị mua T2 09:30 |
| PC quản đốc | 1 | Quản đốc: lập kế hoạch tuần T7 14:30, gửi file vào nhóm Zalo quản lý; in lệnh sản xuất tuần T2 07:45 |
| PC kỹ thuật | 1 | Kỹ thuật: bản vẽ, máy CAM lập chương trình CNC → chép USB sang máy đột/chấn; Excel định mức |
| Máy in | 2 | Văn phòng: hợp đồng, phiếu thu, phiếu lương · Kho (để gần xưởng, quản đốc in chung qua mạng): phiếu xuất 10:30, lệnh sản xuất tuần |
| Máy chấm công | 1 | Đặt ở cổng xưởng; 47 người quét 07:30, 16:25, 22:00; nối PC hành chính để xuất file bảng công (cuối tháng) |
| Mạng | — | Một mạng chung toàn doanh nghiệp; Internet cáp quang + 4G dự phòng (chốt 12/10); wifi văn phòng; **xưởng chưa phủ wifi**; **không có máy chủ, không có ổ dùng chung** — file nằm trên từng PC (gốc của V16) |
| Điện thoại cá nhân | ~47 | Zalo nội bộ: giám đốc "ok" đơn mua (T2 11:30), tổ trưởng chụp bảng trắng (T2 07:57), lái xe nhận chuyến, báo đã thu tiền, thợ ca 2 gọi quản đốc khi sự cố; app ngân hàng của giám đốc (thấy tiền cọc về) |
| Không kết nối | — | Cân bàn 300 kg ở kho (bột sơn, phụ kiện) · bộ điều khiển máy CNC (nạp chương trình bằng USB) · bộ điều khiển nhiệt lò sấy (chỉ hiển thị, không lưu — V13) · số đọc được ghi tay rồi nhập Excel |

**Kết quả kiểm:** đủ — mỗi giấy tờ trong các ngày ①②③⑤⑧ có thiết bị để lập. **Dư:** nối máy chấm công với PC quản đốc (không giấy nào dùng; trần tăng ca do hành chính kiểm) → bỏ. **Thiếu đã bù:** PC kỹ thuật (Lập chưa nêu, có sẵn trong dòng 150 tr) · máy in cho quản đốc (dùng chung máy in kho). Tổng: **11 PC, 2 máy in, 1 máy chấm công**.

---

## 3. Theo vai trò

### 3.1. Bảng vai trò: số người, lương, chi phí thật

Chi phí thật/người/tháng (Giả định G13–G15 + phép tính, đúng công thức hàm `cp_nguoi` của script): **lương + (lương − hoa hồng không đóng BH) × 23,5% (BH 21,5% + công đoàn 2%) + ăn ca 25.000 đ × 26 ngày (0,65 tr) + lương ÷ 12 (trích tháng 13)**.
Hoa hồng kinh doanh 6 tr/người không tính BH (Giả định G13). Cột "Căn cứ lương" dưới đây: số trích nguyên từ nguồn ghi `Nguồn [n]`; số chọn trong hoặc quanh khoảng nguồn ghi `Giả định G13`. BH 21,5% là Nguồn [56], công đoàn 2% là Nguồn [57].

| Khối | Vai trò | Ca | Người | Lương/người (tr) | Chi phí thật/người/tháng (tr) | Cộng/tháng (tr) | Căn cứ lương |
|---|---|---|---|---|---|---|---|
| Văn phòng | Giám đốc | HC | 1 | 30,0 | 40,20 | 40,20 | Giả định G13 (chủ tự đặt) |
| | Kinh doanh | HC | 4 | 14,0 (≈ 8 cứng + 6 hoa hồng) | 17,70 | 70,80 | Giả định G13: chọn 14 sát Nguồn [64] (Đà Nẵng TB 14,2 tr); tách 8 cứng + 6 hoa hồng là ước |
| | Kế toán tổng hợp | HC | 1 | 12,0 | 16,47 | 16,47 | Giả định G13: Nguồn [63] 10,6 tr + 1,4 phụ trách |
| | Kế toán kiêm mua hàng | HC | 1 | 11,6 | 15,94 | 15,94 | Giả định G13: Nguồn [63] 10,6 tr + 1,0 kiêm nhiệm |
| | Hành chính – nhân sự | HC | 1 | 9,5 | 13,17 | 13,17 | Nguồn [65] (Đà Nẵng TB 9,5 tr) |
| Hỗ trợ sản xuất | Quản đốc (kiêm kế hoạch + kiểm tra chất lượng) | HC | 1 | 18,0 | 24,38 | 24,38 | Giả định G13: chọn 18, đầu trên khoảng Nguồn [72] (quản lý kỹ thuật 12–18 tr) |
| | Tổ trưởng ca 1 | 1 | 1 | 13,0 | 17,79 | 17,79 | Giả định G13: thợ CNC 11,5 + 1,5 |
| | Kỹ thuật (bản vẽ, CAM) | HC | 1 | 17,0 | 23,06 | 23,06 | Giả định G13: chọn 17, đầu thấp khoảng Nguồn [68] (17–30 tr) |
| | Bảo trì cơ–điện | HC | 2 | 10,2 | 14,10 | 28,20 | Nguồn [69] (Đà Nẵng TB 10,2 tr) |
| | Thủ kho | HC | 1 | 9,5 | 13,17 | 13,17 | Giả định G13: Nguồn [66] 9,0 tr + 0,5 trách nhiệm |
| Phục vụ | Giao nhận, lái xe | HC | 1 | 10,0 | 13,83 | 13,83 | Giả định G13: chọn 10, trong khoảng Nguồn [67] (7–10 tr) |
| | Bảo vệ | 1 người ngày, 1 người chiều tối | 2 | 7,5 | 10,54 | 21,08 | Giả định G13: chọn 7,5, giữa khoảng Nguồn [70] (6,5–9 tr) |
| | Tạp vụ | HC | 1 | 6,0 | 8,56 | 8,56 | Giả định G13: chọn 6, trong khoảng Nguồn [71] (5–9 tr) |
| | **Cộng gián tiếp** | | **18** | | | **306,65** | khớp kết quả script 306,6 |
| Trực tiếp ca 1 | Thợ CNC | 1 | 4 | 11,5 | 15,81 | 63,24 | Giả định G13: chọn 11,5, trong khoảng Nguồn [60] (10–15 tr) |
| | Thợ hàn (lương ngày 420.000 đ × 26) | 1 | 5 | 10,92 | 15,05 | 75,25 | Giả định G13: chọn 420 nghìn/ngày, trong khoảng Nguồn [61] (300–500 nghìn) |
| | Thợ bề mặt + sơn | 1 | 3 | 11,0 | 15,15 | 45,45 | Giả định G13: chọn 11,0; tham chiếu TP.HCM 400–600 nghìn/ngày Nguồn [73] |
| | Thợ lắp ráp | 1 | 2 | 9,5 | 13,17 | 26,34 | Giả định G13: chọn 9,5; khoảng lắp ráp 9–15 tr từ tin muaban bản 19/10 (Nguồn [62], bản 26/10 ghi 6–10 tr) |
| | LĐPT | 1 | 6 | 7,5 | 10,54 | 63,24 | Giả định G13: chọn 7,5, trong khoảng Nguồn [62] (nay 6–10 tr) |
| | Thợ đa năng dự phòng | 1 | 2 | 11,5 | 15,81 | 31,62 | Giả định G13, G17: 2 người = bù vắng 6,95%; lương như thợ CNC |
| Trực tiếp ca 2 | Thợ CNC (đột, chấn) | 2 | 4 | 7,906 (= 11,5 × 5,5/8) | 11,07 | 44,28 | Giả định G14 (xem mục 5) |
| | Thợ sơn | 2 | 2 | 7,563 (= 11,0 × 5,5/8) | 10,62 | 21,24 | Giả định G14 (như trên) |
| | LĐPT | 2 | 1 | 5,156 (= 7,5 × 5,5/8) | 7,45 | 7,45 | Như trên |
| | Phụ cấp phụ trách ca 2 (1 trong 4 thợ CNC) | 2 | 1 | +1,5 | +2,01 (= 1,5 × 1,235 × 13/12) | 2,01 | Giả định G14 |
| | **Cộng trực tiếp** | | **29** | | | **380,1** (cộng tay 380,2, lệch làm tròn) | khớp kết quả script 380,1 |
| | **Tổng** | | **47** | | | **686,7** | |

Hoa hồng kinh doanh (6 tr) vẫn nằm trong lương 14 tr nhưng không đóng BH, công đoàn.
Tăng ca (Bộ luật Lao động 2019, Điều 107: ≤ 40 giờ/tháng, ≤ 200 giờ/năm — Nguồn [50]) **không nằm** trong 686,7 tr, chỉ phát sinh khi dồn đơn (Giả định G31).

### 3.2. Việc cụ thể và giấy tờ từng vai trò

Số giấy tờ và việc từng vai trò là Giả định G30 (mã K1, A1…C2 trong `../BoChungTu/BoChungTu.md` mục 0.1; mẫu 01-VT, 02-VT theo Nguồn [86]). Việc trực tiếp là Giả định G6.

| Vai trò | Việc hằng ngày | Việc hằng tháng, theo kỳ | Giấy tờ lập/ký |
|---|---|---|---|
| Giám đốc | Giữ tiền, ký hợp đồng, duyệt trả nhà cung cấp khi **3 giấy khớp** | Ký bảng lương, duyệt tăng ca, xem lãi lỗ theo quý | Ký A4 hợp đồng; B9 ủy nhiệm chi; duyệt B10, B11; ký C2 |
| Quản đốc | Lập kế hoạch tuần (thứ Bảy), ghi bảng trắng, lệnh sản xuất, phiếu lĩnh vật tư, kiểm tra chất lượng (không có tổ riêng), đọc sổ giao ca | Phiếu đề nghị tăng ca khi dồn đơn | K1, A6, A7, B10 |
| Tổ trưởng ca 1 | Giám sát 22 người ca 1, sổ giao ca, chia việc | — | A9 (sổ giao ca) |
| Thợ kiêm phụ trách ca 2 (1 trong 4 thợ CNC) | Đứng máy + ghi sổ giao ca cuối 22:00 | — | A9 |
| Kinh doanh (4) | ~5 đơn lẻ/ngày, 4 đơn đại lý/tuần, 1–2 đơn dự án/tuần: báo giá, hỏi tải quản đốc, soạn hợp đồng, ghi yêu cầu bảo hành; tìm khách chủ động | Đối chiếu công nợ Excel | A1, A3, A4 (soạn), A15 (ghi yêu cầu), B1 |
| Kế toán tổng hợp | Hóa đơn điện tử bán ra, ghi sổ giấy báo Có, nhập MISA | Lương trên MISA, thuế, giá thành, khóa sổ quý | A13, ghi A5, C2, B8 (một phần) |
| Kế toán kiêm mua hàng | Đặt thép, phụ kiện qua Zalo/Excel, nhập hóa đơn mua vào, kiểm 3 giấy, chi nhỏ | Công nợ phải trả, đối chiếu nhà cung cấp | B2, B3, B8, B11; nhận B7 |
| Hành chính – nhân sự | Theo dõi chấm công, giấy nghỉ phép, ốm | Xuất file máy chấm công, bảng công 47 người, cộng dồn tăng ca, phiếu lương, BH | C1 (01a-LĐTL); tổng hợp B10 |
| Thủ kho | Nhận hàng, ghi nhập xuất Excel, cân, ghi tồn thành phẩm theo mẫu, ký giao hàng | Kiểm kê cuối tháng | A2, A10, A11 (02-VT), B5, B6 (01-VT); ký A12 cùng lái xe; nhận B4 |
| Lái xe | ~2,2 chuyến/ngày, giao hàng, khách ký nghiệm thu | Bảo dưỡng xe | A12 (lập với thủ kho; khách ký) |
| Kỹ thuật | Bản vẽ, lập chương trình CAM đột, in phiếu bảo hành | Cập nhật chương trình cho máy | A15 (in sẵn phiếu bảo hành) |
| Bảo trì cơ–điện (2) | Sửa khi hỏng, xem máy đầu ca (chủ yếu sửa khi hỏng) | Kiểm tra định kỳ (chưa có lịch) | Sổ tay bảo trì (ngoài 28 loại giấy tờ) |
| Bảo vệ (2) | Cổng, xe ra vào; 1 người đến 22:00 | — | Không (Giả định) |
| Tạp vụ | Vệ sinh, căng tin | — | Không |
| Thợ từng khâu | Đứng máy theo mục 1 | — | A8 (phiếu đi kèm A5 kẹp trên xe) |
| Thợ dự phòng (2) | Thay người nghỉ phép/ốm (bình quân 6,95% công); rảnh làm 5S (sắp xếp, vệ sinh nơi làm việc), bảo dưỡng | — | A8 khi thay |

**Giờ nhập liệu tay, nhập lại hai lần, đối chiếu mỗi tháng (toàn bảng là Giả định G29, chưa ai đo; để dành cho bước nhu cầu).** Số lượng nền (Giả định G21, G29 + phép tính): ~160 đơn bán/tháng (198 giao dịch kế toán = 159 đơn bán + 39 đơn mua), 47 người, 26 ngày, ~59 phiếu nhập kho (39 đơn mua × 1,5 phiếu), 20 phiếu chi nhỏ. Giờ chuẩn 26 ngày × 8 = 208 giờ/người/tháng.

| Vai trò | Việc nhập tay / nhập lại / đối chiếu | Phép tính | Giờ/tháng |
|---|---|---|---|
| **Hành chính – nhân sự** | Tổng hợp bảng công 47 người từ file máy chấm công, sửa chỗ quên quét (3% × 1.222 lượt × 5 phút = 3 giờ) | 2 ngày × 8 + 3 | 19 |
| | Gõ lại giờ tăng ca từ phiếu giấy, đối chiếu giờ ra | ~30 lượt × 4 phút | 2 |
| | Cộng dồn giờ tăng ca từng người để không vượt 40 giờ/tháng, 200 giờ/năm | ước | 3 |
| | Giấy nghỉ phép, ốm ghi tay | 47 × 1,5 giấy × 5 phút | 6 |
| | Gửi phiếu lương qua Zalo, giấy | 47 × 3 phút | 2 |
| | Báo tăng giảm BH | ước | 3 |
| | **Cộng** | | **≈ 35 giờ (17%)** |
| **Kế toán tổng hợp** | Gõ hóa đơn điện tử bán ra từ báo giá, phiếu xuất | 160 × 6 phút | 16 |
| | Ghi sổ giấy báo Có (lẻ, đại lý, cọc và 70% dự án) | 170 × 3 phút | 8,5 |
| | Chuẩn hóa phiếu xuất kho Excel theo mẫu, nhập khẩu MISA, sửa lỗi | 160 × 4 phút | 10,7 |
| | Chuẩn hóa bảng công 47 người theo mẫu, nhập khẩu MISA, sửa lỗi định dạng | 2 ngày; nguồn: cả hai bước mất 3–5 ngày | 16 |
| | Đối chiếu công nợ Excel kinh doanh với MISA | ước | 4 |
| | **Cộng** | | **≈ 55 giờ (27%)** |
| **Kế toán kiêm mua hàng** | Soạn đơn đặt hàng thép, phụ kiện, vật tư | 39 × 20 phút | 13 |
| | Chuẩn hóa phiếu nhập kho 01-VT theo mẫu, nhập khẩu MISA, nối mã vật tư | 39 × 10 phút | 6,5 |
| | Nhập hóa đơn mua vào | 39 × 10 phút | 6,5 |
| | Đối chiếu 3 giấy (đơn – phiếu nhập – hóa đơn) trước khi giám đốc trả | 39 × 25 phút | 16,3 |
| | Phiếu chi nhỏ tiền mặt | 20 × 10 phút | 3,3 |
| | Đối chiếu công nợ nhà cung cấp | ước | 2 |
| | **Cộng** | | **≈ 48 giờ (23%)** |
| **Thủ kho** | Ghi nhập kho vật tư (01-VT, in 2 liên) | 59 × 15 phút | 14,8 |
| | Ghi xuất kho giao khách (02-VT, in 3 liên) | 160 × 10 phút | 26,7 |
| | Cập nhật bảng tồn thành phẩm theo mẫu (A2) | 26 ngày × 20 phút | 8,7 |
| | Ghi dòng nhập kho thành phẩm (A10) | 26 × 15 phút | 6,5 |
| | Ghi dòng xuất vật tư theo phiếu lĩnh (sheet Xuat) | 26 × 20 phút | 8,7 |
| | Chụp, gửi ảnh Excel tồn qua Zalo cho kinh doanh | 26 × 10 phút | 4,3 |
| | Kiểm kê cuối tháng (đếm ~220 tủ thành phẩm + vật tư) | ước | 4 |
| | **Cộng** | | **≈ 74 giờ (35%)** |
| **Bốn vai trò cộng lại** | | | **≈ 212 giờ ≈ 1,0 người-tháng** (212 ÷ 208) |

Ghi chú 26/10/2026: ba dòng "chuẩn hóa … nhập khẩu MISA" thay cho "nhập lại": kế toán không gõ tay toàn bộ vì MISA nhập chứng từ từ Excel theo mẫu (Nguồn [95] cho AMIS Kế toán; MISA SME: Giả định, chưa kiểm chứng bản đang dùng); **giờ giữ nguyên** vì giả định chuẩn hóa + nối mã + sửa lỗi ≈ thời gian gõ (Giả định G29, chưa đo).

Đọc: bốn người dành **cộng gần đúng một người-tháng** cho việc gõ, chuẩn hóa, nhập khẩu, đối chiếu. Đây là khối lượng một hệ thống thông tin có thể giảm (nhập một lần, hai bên cùng đọc).
Kinh doanh: 258 giờ/tháng cho đơn hàng, chia 4 người ≈ 64,5 giờ/người (Giả định G21, G29: 1 giờ/đơn lẻ, 16 giờ/đơn dự án, 2 giờ/đơn đại lý; ngưỡng 80 giờ/người).

---

## 4. Theo người

### 4.1. Hai mươi chín người trực tiếp (Giả định G6, G16)

% thời gian = phút làm thực ÷ phút ca (ca 1 = 480 phút; ca 2 = 330 phút, tức 5,5 giờ) (Giả định G6 + phép tính). Mức tối thiểu 300 phút/ca 8 giờ (ca 2: 206 phút); hai thợ dự phòng dưới 300 vì chỉ lấp chỗ nghỉ phép (cờ của script).

| # | Ca | Vai trò | Việc (phút/ca) | Phút/ca | % thời gian |
|---|---|---|---|---|---|
| 1 | 1 | Thợ CNC | Cắt tấm đứng máy 108; đột CNC 258 | 365 | 76% |
| 2 | 1 | Thợ CNC | Đột CNC 258; chấn CNC 108 | 365 | 76% |
| 3 | 1 | Thợ CNC | Chấn CNC 365 | 365 | 76% |
| 4 | 1 | Thợ CNC | Chấn CNC 365 | 365 | 76% |
| 5 | 1 | Thợ hàn | Hàn điểm 352 | 352 | 73% |
| 6 | 1 | Thợ hàn | Hàn điểm 329; hàn MIG 23 | 352 | 73% |
| 7 | 1 | Thợ hàn | Hàn MIG 352 | 352 | 73% |
| 8 | 1 | Thợ hàn | Hàn MIG 352 | 352 | 73% |
| 9 | 1 | Thợ hàn | Hàn MIG 352 | 352 | 73% |
| 10 | 1 | Thợ bề mặt + sơn | Vận hành dây phosphat, pha hóa chất 317 | 317 | 66% |
| 11 | 1 | Thợ bề mặt + sơn | Phosphat 10; phun sơn, vệ sinh buồng 308 | 317 | 66% |
| 12 | 1 | Thợ bề mặt + sơn | Phun sơn, vệ sinh buồng 233; đẩy xe, canh lò 84 | 317 | 66% |
| 13 | 1 | Thợ lắp ráp | Lắp ráp (tán, chỉnh cánh, khóa) 357 | 357 | 74% |
| 14 | 1 | Thợ lắp ráp | Lắp ráp 357 | 357 | 74% |
| 15 | 1 | LĐPT | Phụ cắt 98; đỡ phôi dài máy chấn 110 t 144; mài mối hàn, bavia 102 | 344 | 72% |
| 16 | 1 | LĐPT | Mài mối hàn, bavia 297; móc giỏ, nhúng bể phosphat 48 | 344 | 72% |
| 17 | 1 | LĐPT | Móc giỏ, nhúng phosphat 249; treo/gỡ ở buồng sơn 65; vặn chân, dán nhãn, đóng gói 30 | 344 | 72% |
| 18 | 1 | LĐPT | Vặn chân, dán nhãn, đóng gói 344 | 344 | 72% |
| 19 | 1 | LĐPT | Đóng gói 234; chuyển hàng giữa khâu, bốc xếp, nhận thép 110 | 344 | 72% |
| 20 | 1 | LĐPT | Chuyển hàng giữa khâu, bốc xếp, nhận thép 344 | 344 | 72% |
| 21 | 2 | Thợ CNC | Đột CNC 232 | 232 | 70% |
| 22 | 2 | Thợ CNC | Đột CNC 120; chấn CNC 113 | 232 | 70% |
| 23 | 2 | Thợ CNC | Chấn CNC 232 | 232 | 70% |
| 24 | 2 | Thợ CNC | Chấn CNC 232 | 232 | 70% |
| 25 | 2 | Thợ bề mặt + sơn | Phun sơn, vệ sinh buồng 208 | 208 | 63% |
| 26 | 2 | Thợ bề mặt + sơn | Phun sơn 148; đẩy xe, canh lò 60 | 208 | 63% |
| 27 | 2 | LĐPT | Đỡ phôi chấn 92; treo/gỡ buồng sơn 40; chuyển hàng, bốc xếp 90 | 222 | 67% |
| 28 | 1 | Thợ dự phòng | Thay người nghỉ phép/ốm (bình quân); rảnh làm 5S, bảo dưỡng | 296 | 62% (cờ < 300) |
| 29 | 1 | Thợ dự phòng | Như #28 | 296 | 62% (cờ < 300) |

Người phụ trách ca 2 (phụ cấp +1,5 tr) là **một trong #21–#24** (mô hình không chỉ rõ ai; Giả định G14: thợ có kinh nghiệm nhất).
Ghi chú: phân việc này do script chia đều theo tải, nên thực tế người và việc có thể đổi chỗ. File cũ 04_MayMoc.md mục 8 ghi thêm LĐPT cho đột, chấn lớn; **theo mô hình thì đột không có LĐPT** (Giả định G6).

### 4.2. Mười tám người gián tiếp (Giả định G16, chưa chia phút)

| # | Vai trò | Ca | Ghi chú |
|---|---|---|---|
| 30 | Giám đốc | HC | |
| 31 | Quản đốc | HC | Không ở lại ca 2 (về lúc 16:30) |
| 32 | Tổ trưởng ca 1 | 1 | |
| 33–36 | Kinh doanh ×4 | HC | |
| 37 | Kế toán tổng hợp | HC | |
| 38 | Kế toán kiêm mua hàng | HC | |
| 39 | Hành chính – nhân sự | HC | |
| 40 | Thủ kho | HC | Không có thủ kho ca 2 |
| 41 | Lái xe | HC | |
| 42 | Kỹ thuật | HC | |
| 43–44 | Bảo trì cơ–điện ×2 | HC | Không có bảo trì ca 2 |
| 45 | Bảo vệ ngày | 07:30–16:30 | Giả định G16 |
| 46 | Bảo vệ chiều tối | đến 22:00 | **Giả định** giờ vào; lương trả 7,5 tr, không nhân 5,5/8 (Giả định G13) |
| 47 | Tạp vụ | HC | |

---

## 5. Lương ca 2

Ca 2 (16:30–22:00 = 5,5 giờ) là **hợp đồng lao động không trọn thời gian** (Bộ luật Lao động 2019, Điều 32 — Nguồn [52]). Lương ca 2 = lương ca 1 cùng nghề × 5,5/8 (Giả định G14, theo tỷ lệ giờ).

| Nghề ca 2 | Lương ca 1 | × 5,5/8 | Lương ca 2 | Chi phí thật |
|---|---|---|---|---|
| Thợ CNC | 11,5 tr | 0,6875 | **7,906 tr (≈ 7,9 tr)** | 11,07 tr |
| Thợ sơn | 11,0 tr | 0,6875 | 7,563 tr | 10,62 tr |
| LĐPT | 7,5 tr | 0,6875 | 5,156 tr | 7,45 tr |

Ví dụ: thợ CNC 11,5 tr × 5,5/8 = 7,906 ≈ 7,9 tr. Lương giờ như nhau (11,5 ÷ 208 giờ = 7,906 ÷ 143 giờ = 55.300 đ/giờ). BH 21,5% (Nguồn [56]) và công đoàn 2% (Nguồn [57]) đóng đủ trên lương thực trả vì lương > mức tham chiếu thấp nhất (Giả định G15). Phụ cấp phụ trách ca 2 là 1,5 tr, cộng với BH, công đoàn, tháng 13 là 2,01 tr/tháng.

**Ai có mặt ca 2:** 7 thợ (4 CNC, 2 sơn, 1 LĐPT) **+ 1 bảo vệ** = 8 người. Tổng chi ca 2 trực tiếp = 44,28 + 21,24 + 7,45 + 2,01 = **75,0 tr/tháng** (Giả định G14 + phép tính; gồm phụ cấp).
**Ai không có mặt ca 2:** quản đốc, tổ trưởng ca 1, thủ kho, bảo trì cơ–điện (2), kỹ thuật, văn phòng.

**Hệ quả:**
1. Ca 2 **không có người ký sổ** ngoài người phụ trách ca (thợ kiêm); quản đốc chép số ca 2 sáng hôm sau, chậm 1 ngày (Giả định G30).
2. **Máy hỏng sau 16:30 chờ tới sáng**: đột, chấn, sơn, lò dừng; lỗi Siemens/Delem gọi đại lý 1–3 ngày. Máy nén khí hỏng ca 2 thì đột và sơn dừng cùng lúc.
3. **Không có thủ kho**: ca 1 phải cấp đủ phôi, vật tư tới 16:30, nếu thiếu thì ca 2 thiếu việc. Ca 2 tự chuyển hàng bằng LĐPT #27.
4. Ca 2 đang giữ ~40,8 tủ qua đêm (20,4 m² chờ), chỗ chờ có 26,2 m² (Giả định G6, G18, G24).
5. Lương giờ không đổi nhưng người ca 2 nhận ít hơn vì làm ít giờ; tăng ca sau 22:00 phải trả ≥ 210% lương giờ (Điều 98, Nguồn [51]; cách tính 200% + 20% + 30% … là diễn giải của file 07, chưa kiểm chứng văn bản gốc). Cấu hình chốt không có giờ đêm.

---

## 6. Tổng và đối chiếu

| Khoản | Cộng từ file này | Số đã chốt | Lệch |
|---|---|---|---|
| Số người | 29 + 18 = **47** | 47 | 0 |
| Chi cho người/tháng | 380,1 + 306,6 = **686,7 tr** (cộng từng người 686,8; do làm tròn) | ~687 tr; kết quả script "quỹ lương 686,8" | ~0 |
| Quỹ lương gộp | 272,5 + 228,0 = **500,5 tr** | Giả định G13–G16 | 0 |
| Nguyên giá 19 máy | **6.603,4 tr** | — | — |
| Nguyên giá cả danh mục (19 máy + phụ trợ + xe tải + IT + cải tạo + nước thải) | **8.771,3 tr** | 8,77 tỷ | 0 |
| Khấu hao/tháng | **88,84 tr** | ~88,8 tr | 0 |

Cách đối chiếu: Python cộng lại từ bảng giá máy và phụ trợ của script, giá nhân số lượng ÷ (năm × 12). Chi phí người: công thức `cp_nguoi` cho từng vai trò, cộng theo số người. Toàn bộ là Giả định G10–G16 + phép tính.
Lệch so file cũ: `07_ThuChi_Luong.md` (49 người, quỹ lương 527,4 tr, nhân công 721,5 tr, 1.300 tủ/tháng) và `04_MayMoc.md` mục 6 (tổng máy 4,37 tỷ, KH 39,3 tr, bộ máy hiện trạng 20 tủ/ngày) là bản cũ hơn cấu hình chốt. **Theo mục 2, 4 của file này.**

---

## Nguồn

Danh mục nguồn thật và bảng giả định nằm ở [NguonThamKhao.md](NguonThamKhao.md). Nguồn thật dùng trong file này:

| Dùng cho | Nguồn |
|---|---|
| Thông số, kW, kiểu máy | [29] Yawei PBA-110 · [30] Yawei PBE-30 · [31] Yawei HPE · [32] máy cắt |
| Giá hàn điểm, MIG; phụ trợ | [37] Jasic · [38] hàn điểm · [41] nén khí · [42] cầu trục · [43] xe nâng · [44] mài · [45] cân |
| Khung khấu hao, bảo trì | [46] TT 45/2013/TT-BTC · [87] GoCAD |
| Điện, gas, xăng | [47] giá điện · [48] gas · [49] diesel |
| Lương (khoảng tham chiếu) | [60]–[73] · ăn ca sàn [74] |
| Luật lao động | [50] Điều 107 · [51] Điều 98 · [52] Điều 32 · [53] Điều 106 · [54] Điều 113 |
| Bảo hiểm, công đoàn | [56] · [57] |
| Giấy tờ kế toán | [86] TT 133/2016/TT-BTC |

Số còn lại (phút thao tác, số người, phân việc, giờ nhập liệu, giá máy khi hãng không công bố) là Giả định G5, G6, G10–G16, G29, G30.

## Chỗ còn nghi / chưa có nguồn

| # | Nội dung | Mức |
|---|---|---|
| 1 | Phút thao tác chưa bấm giờ (G6); phân việc 29 người do script chia đều | Cao |
| 2 | Số giờ nhập liệu của 4 vai trò (mục 3.2) là Giả định G29 tự ước, không đo | Cao |
| 3 | Thiết bị phụ trợ ai dùng: suy từ việc (mục 2.2), mô hình không ghi; chưa có giấy chứng nhận vận hành cầu trục | Vừa |
| 4 | File cũ 07 và 04 còn số cũ (49 người, 4,37 tỷ máy) | Vừa |
| 5 | Giá đột 1,8 tỷ (Giả định G10: 55.000 USD Nguồn [35] × 26.100 [36] + ~25% cước, lắp đặt), chấn lớn 925 tr (giữa khoảng Nguồn [33][34]), máy thứ 2, thứ 3 cùng giá máy thứ nhất | Vừa |
| 6 | Cải tạo xưởng 833,2 tr (250.000 đ/m² + 1,5 tr/kW), nước thải 300 tr, xe tải 600 tr, máy tính 150 tr: Giả định G10, chưa có báo giá | Vừa |
| 7 | Bảo vệ chiều tối: giờ làm, lương không nhân 5,5/8 (G13, G16) | Thấp |
| 8 | Lắp ráp 6N: 28 phút (G6, bảng script) vs 26 phút (chi tiết); phần 2 phút nghi là quản đốc kiểm | Thấp |
| 9 | Điện từng máy ở 52,5 tủ không có; chỉ có mức 20 tủ và tổng cả xưởng | Thấp |
| 10 | Ai là người phụ trách ca 2 (trong 4 thợ CNC) | Thấp |
| 11 | Gián tiếp 18 người chưa có "phút/ca" (script chỉ chia phút trực tiếp) | Thấp |
| 12 | Lương LĐPT: Nguồn [62] mở lại 26/10 ghi công nhân Đà Nẵng 6–10 tr (bản 19/10 ghi 6–15 tr); mức 7,5 và 9,5 vẫn nằm trong khoảng. Nhiều trang lương (JobsGO, CareerViet…) chưa mở lại: NguonThamKhao.md mục C | Thấp |
