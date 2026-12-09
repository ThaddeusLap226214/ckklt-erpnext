# Bức tranh doanh nghiệp CKKLT — file chính (bắt đầu 26/10/2026)

**Một nguồn chuẩn duy nhất** cho hiện trạng doanh nghiệp. Duyệt từng phần với Lập; phần nào duyệt xong mới ghi ở đây và đánh dấu ✅.
File chi tiết của từng phần nằm **cùng thư mục** này. Đủ 7 phần ✅ (26/10); các file cũ `11_QuyMo_TongHop.md`, `12_SanPham_Lai_KeHoachTuan.md`, `14_GiamDoc_NhinDoanhNghiep.md` đã chuyển vào `../../_cu/1_HienTrang_truoc-26-10/bo_26-10/`.

| # | Phần | Trạng thái | File chi tiết |
|---|---|---|---|
| 1 | Sản phẩm | ✅ 26/10 | [SanPham_ChiTiet.md](SanPham_ChiTiet.md) (+ hình trong `hinh/`) |
| 2 | Buôn bán: khách, kênh, giá, hạn giao, số đơn | ✅ 26/10 | — (gốc: `../../_cu/1_HienTrang_truoc-26-10/ChiTiet/07_ThuChi_Luong.md` mục 5, 7.1) |
| 3 | Quy mô và năng lực | ✅ 26/10 | — (số: `Project/scripts/2_MoHinh_DoanhNghiep/mo_hinh_quy_mo.py`, bản in `ketqua/kq_80-20_6N-2K.md`) |
| 4 | Cách hoạt động: ca, kế hoạch tuần, tổ chức, công cụ, giấy tờ | ✅ 26/10 | bộ chứng từ: `../BoChungTu/BoChungTu.md` |
| 5 | Nguồn lực: người, máy, mặt bằng | ✅ 26/10 (file chi tiết đang làm) | [NguonLuc_ChiTiet.md](NguonLuc_ChiTiet.md) |
| 6 | Tiền: thu chi, vốn, nợ | ✅ 26/10 | — (số: script `giam_doc_nhin_dn.py`, bản in `kq_giam_doc_nhin_dn.md`) |
| 7 | Lỗ hổng và định hướng (góc giám đốc) | ✅ 26/10 | bằng chứng: `../BoChungTu/BoChungTu.md` |

**Nhãn số liệu (người dùng đặt):** mỗi con số mang đúng một nhãn — `Nguồn [n]` (nguồn thật, danh mục ở [NguonThamKhao.md](NguonThamKhao.md) mục A) hoặc `Giả định Gn` (căn cứ ở [NguonThamKhao.md](NguonThamKhao.md) mục B). Số tính từ ít nhất một giả định là Giả định. Mâu thuẫn và chỗ chưa kiểm chứng: [NguonThamKhao.md](NguonThamKhao.md) mục C. Đường dẫn file cũ trong bảng chỉ là nơi xem chi tiết, không phải nguồn của số.

Góc nhìn: nhóm là **kỹ sư được thuê** làm hệ thống thông tin; doanh nghiệp **đã có sẵn** và **tự cung cấp** các con số kinh doanh (mọi số đó là Giả định, ghi G ở từng chỗ).
Riêng phần 7 nhìn từ **giám đốc** tự kiểm kê doanh nghiệp mình — đầu vào cho kỹ sư.

---

## 1. Sản phẩm (✅ Lập duyệt 26/10 — chi tiết từng mẫu, hình: [SanPham_ChiTiet.md](SanPham_ChiTiet.md))

- Chỉ làm **tủ locker kim loại tấm 1 cột**, thép SPCC 0,6 mm đặt cắt đúng khổ từ cuộn, **hàn liền** (như các xưởng Việt Nam: Nguồn [11], [12] ghi "hàn chết nguyên khối"; hãng Lyon của Mỹ lắp ghép, Nguồn [8]). Thép SPCC 0,6 mm: Nguồn [1].
- **7 mẫu:** làm sẵn 6N, 4N, 3N, 6V, 1T · làm theo đơn (dự án khu công nghiệp) 2K, 1K. Dãy nhiều ngăn = ghép nhiều tủ 1 cột.
- **Không làm tủ nhiều cột liền khối:** mọi người bán đều bán rẻ hơn tính theo cột (0,67–0,82 lần tủ 1 cột — Nguồn [9], [10], [14], [15] + phép chia giá 3 cột ÷ 3 ÷ giá 1 cột); làm vách chung giữa các cột chỉ bù được ~10% phần chênh → vẫn lỗ (Giả định G6, G7, G9).
- **Giá bán từng mẫu:** 85% giá niêm yết Hòa Phát; mẫu nào gần hòa vốn thì nâng riêng — **6N và 6V: 88%** (Giả định G1). "6N bán nhiều nhất" (Giả định G4, G28). Giá niêm yết Hòa Phát từng mẫu: Nguồn [1]–[6]; 6V không có giá hãng (Giả định G1: lấy như 6N).
- Mẫu đào sâu: **6N** (đại diện làm sẵn) + **2K — tủ quần áo 2 khoang** (đại diện làm theo đơn).
- Quy ước mã: **N = ngăn** (cánh nhỏ, đồ cá nhân) · **K = khoang** (cánh cao, có đợt/suốt treo áo) · **V = cánh thoáng** · **T = thấp**. Tủ 3 ngăn đổi tên **3K → 3N** (26/10); file cũ trong `../../_cu/1_HienTrang_truoc-26-10/` còn ghi 3K.
- Lãi/tủ (nghìn đ, giá 85%/88%): 6N +67 · 4N +94 · 3N +194 · 6V +149 · 1T +489 · 2K +126 · 1K +310 — Giả định G1, G7, G8, G9 + phép tính (giá bán − vật tư − hệ số × 883.740 đ); 1T, 1K là ước thô, không dùng để quyết định.
- Định hướng: sau này nhận thêm sản phẩm kim loại tấm khác (máy CNC làm được) — định hướng của giám đốc, không phải số liệu (Giả định).

---

## 2. Buôn bán (✅ Lập duyệt 26/10)

| Mặt | Nội dung |
|---|---|
| Khách theo phân khúc (Giả định G28) | Trường học (6N, 4N — mua theo năm học, dồn tháng 6–8) · văn phòng (4N, 3N, 1T) · siêu thị, bệnh viện (6N) · phòng gym, bể bơi (6V) · **nhà máy khu công nghiệp (2K, 1K — dự án lô 50–300 tủ, theo đợt)** |
| Kênh (theo số tủ) | **Lẻ 30%**: ~3 tủ/đơn, trả đủ khi nhận, thực trả bình quân ~96% niêm yết (khách mua nhiều được bớt, miễn phí chở) · **Đại lý 30%**: giảm **16% mọi mẫu** (giám đốc điều chỉnh từ 20%), công nợ 30 ngày, ~24 tủ/đơn (1 chuyến xe) · **Dự án 40%**: giảm 10%, cọc 30% / 70% trong 15–30 ngày sau nghiệm thu; một nửa trường học, cơ quan (lấy từ kho), một nửa khu công nghiệp (làm theo đơn). Tất cả là Giả định G3, G4, G21, G22 (có kênh đại lý "chiết khấu cao" không ghi %: Nguồn [18]) |
| Số đơn | ~160 đơn/tháng ≈ **6 đơn/ngày làm việc**: ~5 khách lẻ/ngày · ~4 đơn đại lý/tuần · 1–2 đơn dự án/tuần (Giả định G5, G21 + phép tính: 1.365 tủ × tỷ trọng ÷ cỡ đơn; 159 ÷ 26 ngày) |
| Giá | Niêm yết CKKLT ≈ 94% Hòa Phát (6N 2.230.000 · 2K 1.720.000) — Giả định G2 (**hai file ghi 6N khác nhau, xem [NguonThamKhao.md](NguonThamKhao.md) mục C dòng 1**); giá bán bình quân sau chiết khấu kênh = **85% niêm yết Hòa Phát, riêng 6N, 6V = 88%** — Giả định G1; khớp ba kênh: 30% × 0,96 + 40% × 0,90 + 30% × 0,84 = **0,90 niêm yết CKKLT** (6N 2.230.000 × 0,90 = 2.007.000 ≈ 88% × 2.280.000 — Giả định G1, G3 + phép tính). Đối chiếu: đại lý Hòa Phát 1.940.000 ÷ 2.280.000 = 85% (Nguồn [10], [1] + phép chia); xưởng nhỏ 1,0–1,85 tr = 44–81% (Nguồn [11]–[15]) |
| Hạn giao | Hàng làm sẵn: giao từ kho 1–2 ngày · **Đơn dự án: ~1 tháng, tối thiểu 3 tuần** (Giả định G23); phụ phí khi khách đòi hạn ngắn do **giám đốc chọn theo kinh nghiệm**, chưa có công thức (Đơn 3 hạn 2 tuần: 12%; định hướng: ~8–10% cho hạn 3 tuần, cao hơn cho 2 tuần — mục 7); hạn 3 tuần thì phần năng lực dự án chỉ nhận ~120 tủ không phải tăng ca (Giả định G5, G6, G23: năng lực dự án 20% × 52,5 = 10,5 tủ/ngày; con số ~120 tủ lấy từ bài toán kế hoạch ở `../BoChungTu/BoChungTu.md` mục 6.4, chưa tính lại ở đây) |
| Cách bán | Khách tự tìm đến: Zalo, Facebook, điện thoại · **nhân viên kinh doanh chủ động tìm nguồn**: công trình đang xây (trường mới, ký túc xá, bệnh viện), nhà máy mới vào khu công nghiệp, đại lý nội thất · báo giá Excel · hợp đồng Word, giám đốc ký (cách làm: Giả định G30) |
| Bảo hành | 12 tháng (Nguồn [1], bảo hành của Hòa Phát; CKKLT lấy theo); tủ không đánh số serial (Giả định G30) |

**Giả định của doanh nghiệp (không bàn sâu):** cơ cấu kênh 30/30/40 và việc chia đôi kênh dự án (G3, G4); cỡ đơn lẻ ~3 tủ (G21); mùa vụ trường học (G28).
Đây là việc của bộ phận kinh doanh; hệ thống chỉ cần xử lý được ~6 đơn/ngày, 3 kênh, 3 kiểu thanh toán (trả ngay · công nợ 30 ngày · cọc 30/70).

---

## 3. Quy mô và năng lực (✅ Lập duyệt 26/10)

| Mặt | Nội dung |
|---|---|
| Năng lực | **50 tủ quy đổi/ngày** (mọi mẫu quy về số tủ 6N theo thời gian chiếm trạm chậm nhất; 1 tủ 2K = 0,76) — Giả định G5 (doanh nghiệp cung cấp), G9 (hệ số 0,76) |
| Sản lượng thực | **52,5 tủ/ngày ≈ 1.365 tủ/tháng** (26 ngày) — Giả định G5 + phép tính: 50 ÷ (0,8 × 1 + 0,2 × 0,76) = 52,5; 52,5 × 26 |
| Một tuần | **315 tủ** = ~252 làm sẵn (80%) + ~63 phần dự án (20%), theo **kế hoạch tuần lập trước** (mục 4) — Giả định G4, G5 + phép tính: 52,5 × 6 ngày = 315; × 80% = 252; × 20% = 63 |
| Nút thắt | Hàn MIG 92% · lắp ráp 90% · hàn điểm 87% — Giả định G6 (tải = phút/tủ × số tủ ÷ phút khả dụng; phút chưa bấm giờ) |
| Thời gian giao | Hàng làm sẵn: từ kho 1–2 ngày · **Đơn dự án: xếp vào phần dự án của các tuần sau, hạn ~1 tháng, tối thiểu 3 tuần** (hạn 1 tháng nhận ~200 tủ; hạn 3 tuần ~120 tủ không phải tăng ca). Thời gian một tủ đi qua chuyền ~2,5 ngày chỉ dùng để tính ngày xong của lô cuối. Tất cả Giả định G5, G6, G23 |
| Kho thành phẩm | ~150 m² (Giả định G18); tồn bình quân ~220 tủ ≈ 37 m² nền (Giả định G24 + phép tính: 220 × 0,17 m²/tủ; 0,17 = 0,378 × 0,45 m theo kích thước Nguồn [1], xếp 1 tầng). Kịch bản tháng 11 cuối tháng còn **204 tủ** vì Đơn 3 vừa lấy 80 tủ 6N — hai thời điểm khác nhau, không mâu thuẫn |

**Cảnh báo để sau** (chạy được là được): dự phòng ngày thường ở hàn MIG chỉ ~8% (phút thao tác chưa bấm giờ — G6; tăng ca hợp luật +31% tháng cao điểm — G31, trần giờ làm thêm theo Nguồn [50]) ·
mô hình lấy 6N đại diện cả nhóm làm sẵn (ước thận trọng, G4) · mùa trường học tích kho gấp 3–4 lần thì kho thành phẩm gần đầy · đổi giá không đổi quy mô.

---

## 4. Cách hoạt động (✅ Lập duyệt 26/10)

| Mặt | Nội dung |
|---|---|
| Ca | **Ca 1** 07:30–16:30 cả chuyền, **ra sản phẩm hoàn chỉnh** · **Ca 2** 16:30–22:00 chỉ đột, chấn, sơn, lò — **làm bán thành phẩm cho ca 1 sáng hôm sau** · dồn đơn: thợ ca 1 tăng ca hàn, lắp tới 20:30 (giờ thường + làm thêm ≤ 12 giờ/ngày, ≤ 40 giờ/tháng — Nguồn [50], Bộ luật Lao động 2019 Điều 107). Giờ ca là Giả định G30; ca 2 dừng 22:00 vì giờ đêm tính từ 22:00 (Nguồn [53]) |
| Kế hoạch tuần | Quản đốc lập chiều thứ Bảy, đủ các tuần tới hạn các đơn đã ký: **phần làm sẵn** theo bảng số bán tuần (Excel gộp từ file đơn bán của 4 kinh doanh) + tồn kho (Excel thủ kho), các tuần gần như nhau; **phần dự án** chia theo hợp đồng đã ký. Excel quản đốc (gửi file vào nhóm Zalo quản lý) + bảng trắng xưởng; họp đầu tuần, đầu ngày giao việc theo trạm. Cách làm: Giả định G30 |
| Luồng hàng | Kho vật tư → cắt → đột → chấn → hàn điểm, MIG → mài → phosphat → sơn → lò → lắp ráp → kho thành phẩm → xe; qua đêm ~40 tủ nằm chờ (sau chấn, sau lò) — Giả định G6 + phép tính từ phút từng trạm (20,4 tủ sau chấn + 20,0 tủ sau lò) |
| Tổ chức | Giám đốc giữ tiền, ký hợp đồng, trả nhà cung cấp khi **3 giấy khớp** (đơn mua – phiếu nhập kho – hóa đơn) · kế toán kiêm mua hàng · thủ kho nhận hàng (người đặt ≠ người nhận ≠ người trả; Giả định G30) · quản đốc kiêm kế hoạch + kiểm tra chất lượng (không có tổ kiểm tra riêng) · ca 2 do 1 thợ CNC kiêm phụ trách |
| Công cụ | MISA (kế toán, lương, hóa đơn điện tử) · Excel (kho, kế hoạch quản đốc, báo giá, công nợ kinh doanh) · bảng trắng, phiếu đi kèm, sổ giao ca · Zalo (nội bộ, khách, nhà cung cấp) · máy chấm công. Hóa đơn điện tử theo Nguồn [83]; giá gói MISA Nguồn [82] |
| Giấy tờ | **73 loại** (Giả định G30: nhóm dựng theo mẫu chứng từ Nguồn [86]), 8 nhóm — dữ liệu nền · bán hàng · sản xuất · kho · mua hàng · nhân sự · kế toán · quản lý; kịch bản tháng 11/2026 theo 11 loại ngày: `../BoChungTu/BoChungTu.md` |
| Chạy ổn | 18 khâu, ví dụ: chấm công · thu cọc chuyển khoản · khớp 3 giấy rồi giám đốc trả · hóa đơn điện tử · giao đơn thường · báo giá theo bảng giá thành – lãi của giám đốc · bảo trì định kỳ thứ Bảy · báo cáo tháng có dòng tiền · họp tổng kết tháng, quý (`../BoChungTu/BoChungTu.md` mục 4 "Ổn") |

Chỗ vướng thấy ở đây (chuyển sang mục 7; đủ 13 chỗ ở bộ chứng từ mục 4): kế hoạch tuần có gửi nhóm nhưng các tuần sau còn đổi, tải trạm chỉ quản đốc tính · tồn khả dụng gộp từ ba chỗ · xuất vật tư theo phiếu lĩnh ngày, không gắn đơn · giấy tờ số lượng lớn phải chuẩn hóa, gộp, nhập khẩu vào MISA.

---

## 5. Nguồn lực (✅ Lập duyệt 26/10 — chi tiết từng khâu, máy, vai trò, người: [NguonLuc_ChiTiet.md](NguonLuc_ChiTiet.md))

| Nguồn lực | Hiện có |
|---|---|
| **Người: 47** (Giả định G16) | Trực tiếp ca 1: 22 (CNC 4 · hàn 5 · sơn 3 · lắp 2 · phổ thông 6 · dự phòng 2) · ca 2: 7 (CNC 4, 1 người kiêm phụ trách +1,5 tr · sơn 2 · phổ thông 1) · văn phòng 8 (giám đốc · kinh doanh 4 · kế toán 2 · hành chính – nhân sự) · hỗ trợ sản xuất 6 (quản đốc · tổ trưởng ca 1 · kỹ thuật · bảo trì 2 · thủ kho) · phục vụ 4 (lái xe · bảo vệ 2 · tạp vụ) |
| Lương (Giả định G13, G14, G15; khoảng lương tham chiếu Nguồn [60]–[73]) | CNC 11,5 · hàn 10,9 · sơn 11,0 · lắp 9,5 · phổ thông 7,5 · giám đốc 30 · quản đốc 18 · kỹ thuật 17 · kinh doanh 14 (gồm ~6 hoa hồng) · kế toán 11,6–12 · tổ trưởng 13 · bảo trì 10,2 · thủ kho, hành chính 9,5 · lái xe 10 · bảo vệ 7,5 · tạp vụ 6 tr/tháng. **Ca 2 = lương ca 1 × 5,5/8** (ca 5,5 giờ so với 8 giờ, hợp đồng không trọn thời gian; ví dụ thợ CNC 11,5 → ~7,9 tr), không phụ cấp đêm (hết 22:00). Tổng chi cho người ~**687 tr/tháng** (lương + bảo hiểm 21,5% Nguồn [56] + công đoàn 2% Nguồn [57] + ăn ca + tháng 13) — Giả định G13–G16 + phép tính (script cộng từng vai trò: 380,1 trực tiếp + 306,6 gián tiếp) |
| Hành chính – nhân sự (Giả định G30) | Tổng hợp chấm công, bảng công; hợp đồng, hồ sơ, bảo hiểm xã hội; tuyển dụng, nghỉ phép, cộng giờ tăng ca; tạm ứng nhỏ, văn phòng phẩm, tiếp khách |
| Ca 2 có mặt | 7 thợ + 1 bảo vệ; không có quản đốc, thủ kho, bảo trì (Giả định G16) |
| **Máy: 19** (giá: Giả định G10, G11; từng máy ở NguonLuc_ChiTiet.md) | Cắt 1 (350 tr) · đột CNC 2 (1,8 tỷ/máy) · chấn CNC 3 (110 t 925 tr + 2 × 30 t 450 tr) · hàn điểm 2, MIG 3 (~34 tr/máy) · phosphat 1, buồng sơn 2, lò 1 (150 tr/máy) · bàn lắp 4 (15 tr). Phụ trợ: máy nén khí, cầu trục 3 t, xe nâng tay, máy mài, cân, xe đẩy, 1 xe tải 2,5 t (600 tr), máy tính. Cả gói gồm cải tạo xưởng, xử lý nước thải: **8,77 tỷ**, sau 4 năm còn ~4,87 tỷ; khấu hao ~89 tr/tháng — Giả định G10, G12 + phép tính (cộng giá × số lượng; khấu hao = giá ÷ (năm × 12), khung năm theo Nguồn [46]) |
| **Công nghệ thông tin** (thêm 27/10, Giả định G30; kiểm bằng kịch bản dùng trong ngày: [NguonLuc_ChiTiet.md](NguonLuc_ChiTiet.md) mục 2.3) | **11 PC** (văn phòng 8 · kho 1 · quản đốc 1 · kỹ thuật 1) · 2 máy in (văn phòng; kho dùng chung với quản đốc) · 1 máy chấm công nối PC hành chính · một mạng chung, Internet cáp quang + 4G, wifi văn phòng, **xưởng chưa phủ wifi**, **không máy chủ, không ổ chung** · điện thoại cá nhân dùng Zalo · cân, bộ điều khiển CNC, lò sấy không kết nối (ghi tay → Excel). Chi đang có: 2,24 tr/tháng (Internet + 4G 1,2 · MISA 0,76 · hóa đơn điện tử 0,18 · chữ ký số 0,1); **không có IT thuê ngoài** — sự cố gọi nhà mạng, bên bán bảo hành + máy 150 tr mua lúc đầu |
| **Mặt bằng (thuê xây sẵn)** | Nhà xưởng ~2.230 m² (kho vật tư ~150, kho thành phẩm ~150) · văn phòng 2 tầng ~330 m² sàn (tầng 1 trưng bày, kinh doanh, kế toán; tầng 2 giám đốc, hành chính) · sân bãi ~1.000 m² · khu đất ~3.400–3.600 m² · thuê ~**184 tr/tháng** (60.000 đ/m² xưởng, văn phòng; 30.000 đ/m² sân bãi — Giả định G19, giá tin rao Nguồn [75]), cọc 3 tháng ~551 tr (Giả định G19 + phép tính 183,7 × 3; tin cọc tham chiếu là khu công nghiệp ở Thái Nguyên — Nguồn [76] — chưa có tin Đà Nẵng). Diện tích: Giả định G18. Sơ đồ khối: dưới bảng |

Sơ đồ khối mặt bằng (Giả định G18 về bố trí):

```
                      CỔNG — bảo vệ
 ┌──────────────────────────────────────────────────────────────────┐
 │  SÂN BÃI: xe tải nhận thép ◄──┐                 ┌──► xe tải giao hàng │
 │  nhà xe · căng tin            │                 │                    │
 ├───────────────┬───────────────┴─────────────────┴──────────────────┤
 │ VĂN PHÒNG 2T  │ ① Kho vật tư ─→ ② Cắt ─→ ③ Đột CNC ×2 ─→ ④ Chấn ×3    │
 │ T1: trưng bày,│                                           │ [chờ]   │
 │ kinh doanh,   │                                           ▼         │
 │ kế toán       │ ⑨ Lắp ráp ×4 ◄─ [chờ] ◄─ ⑧ Lò ◄─ ⑦ Sơn ×2 ◄─ ⑥ Phosphat ◄─ ⑤ Hàn điểm ×2, MIG ×3, mài │
 │ T2: giám đốc, │      │                                                   │
 │ hành chính    │      ▼                                                   │
 │               │ ⑩ Kho thành phẩm ─→ ra sân bãi                            │
 └───────────────┴───────────────────────────────────────────────────────┘
 [chờ] = chỗ để hàng chờ qua đêm (sau chấn, sau lò) — xưởng hình chữ U để kho vật tư và kho thành phẩm cùng gần sân bãi
```
Sơ đồ khối thô (Giả định G18), đủ để đặt máy tính bảng và tính vùng phủ wifi ở bước triển khai; không xếp vị trí từng máy.

**Để dành cho bước nhu cầu (Lập nêu 26/10):** khi có hệ thống thông tin, việc nhập tay, nhập hai lần của **hành chính – nhân sự và 2 kế toán** giảm → có thể gộp bớt vai trò, phần lương tiết kiệm (~13–15 tr/người/tháng gồm bảo hiểm — Giả định G13, G15 + phép tính: chi phí thật hành chính 13,17 tr, kế toán 15,94–16,47 tr) chuyển thành lãi.
Lưu ý thực tế: kế toán vẫn cần cho thuế, MISA, hóa đơn điện tử; giảm người là quyết định của giám đốc — thường gộp việc (hành chính kiêm chấm công + một phần kế toán) hơn là cắt hẳn. Số giờ nhập liệu tay là Giả định G29, ở `NguonLuc_ChiTiet.md`.

---

## 6. Tiền (✅ Lập duyệt 26/10)

**Một câu (toàn bộ là Giả định G1–G25 + phép tính của script `giam_doc_nhin_dn.py`; từng dòng ở bảng dưới):** mỗi tháng **thu ~2,61 tỷ**; trả vật tư 1,36 tỷ, lương 0,69 tỷ, thuê xưởng và chi phí khác 0,39 tỷ, ngân hàng và thuế ~0,08 tỷ → **còn ~97 tr vào túi giám đốc**
(chưa kể 30 tr lương giám đốc tự trả, đã nằm trong khoản lương). Hết nợ năm sau thì ~167 tr/tháng.

| Mục | Số |
|---|---|
| Giá bán bình quân | 1,91 tr/tủ (6N, 6V 88%; mẫu khác 85% niêm yết Hòa Phát) — Giả định G1, G4 + phép tính (bình quân theo số tủ, 6N 80% và 2K 20%) |
| Doanh thu | 2.614 tr/tháng (1.365 tủ) — Giả định G1, G5 + phép tính: 1.365 × 1,915 tr |
| Chi: vật tư · người · thuê · điện, gas, bảo trì, xe, quản lý | 1.358 · 687 · 184 · 203 tr/tháng — vật tư Giả định G7, G8 (giá thép: Nguồn [19]–[22] + chở giả định); người G13–G16; thuê G18, G19; điện, gas… G20 (Nguồn [47], [48], [49], [82]) |
| Ngân hàng (năm cuối): lãi · gốc | 6 · 65 tr/tháng — Giả định G25 (lãi 9,22% Nguồn [77]; gốc = 3.871,5 tr ÷ 60 tháng = 64,5 tr) |
| Lãi kế toán sau thuế (đã trừ khấu hao 89 tr, lãi vay) | **~73 tr/tháng (2,8%)** (chạy lại 27/10: bỏ IT thuê ngoài) — Giả định G26 (thuế 17%, Nguồn [81]) + phép tính |
| **Tiền dư thật** | **~97 tr/tháng** — Giả định + phép tính: 2.613,8 − 1.357,7 − 686,8 − 183,7 − 202,9 − 5,9 − 15,0 − 64,5 = 97,4 (làm tròn) (chạy lại 27/10: bỏ IT thuê ngoài) |
| Vốn bỏ ra lúc đầu | 12,9 tỷ: máy, xe, cải tạo 8,77 · lỗ khởi động 2,16 · cọc, vật tư, lương ứng trước 1,96 — chủ 9,0 + vay 3,9 (Giả định G25: vay 30%, 5 năm; lỗ khởi động 2,16 tỷ là kết quả mô phỏng 4 tháng đầu 50 → 75% sản lượng) |
| Doanh nghiệp | Đã chạy **4 năm** (Giả định G25), đang năm thứ 5; phần của chủ ~6,1 tỷ (đã hao ~2,9 tỷ, chủ yếu lỗ khởi động); thu lại vốn chủ ~4,5 năm sau khi hết nợ (Giả định + phép tính: 9.023,6 ÷ (166,8 × 12)) |
| Ngân sách cải tiến | Lần đầu ≤ ~190 tr trọn gói, mỗi tháng ≤ ~9,5 tr — giám đốc ước theo tiền dư (bước 2: `../../1-ho-so-doanh-nghiep/NhuCau.md` mục 3; trần cũ 13 tr = Giả định 0,5% doanh thu do Claude đặt 20/10, đã bỏ) |
| Đối chiếu ngành | Lãi ròng 2,8–3,0% — sát đầu trên Xuân Hòa (−2%…+3%) ✓ · biên gộp 19% > Xuân Hòa 14,6% (cảnh báo). Mốc ngành: Nguồn [79] (Xuân Hòa, biên gộp quý 12,0–19,5%), Nguồn [80] (ngành 1,7–2,0%); số của CKKLT là Giả định G32 |

**Cảnh báo để sau:** giá giảm ~4% là tiền dư về gần 0 (1% giá ≈ 26 tr/tháng — Giả định G1 + phép tính: 1% × 2.614) · biên gộp cao hơn ngành · vay 30%, 4 năm, tiền mặt 0,5 tỷ là Giả định G25 dựng câu chuyện.
Lương trả **ngày 15 tháng sau** (giữ chân thợ, tránh nghỉ đột ngột sau khi nhận lương — Giả định G22 sửa 26/10): lương, bảo hiểm chưa trả tại một ngày = 30 ngày lương ≈ 687 tr (686,8).
Số dư tại một ngày (khách nợ ~1,5 tỷ, hàng tồn ~1,1 tỷ, nợ nhà cung cấp ~1,06 tỷ, lương chưa trả ~0,69 tỷ): Giả định G22, G24 + phép tính (bản in `kq_giam_doc_nhin_dn.md` mục B) — chỉ tham khảo.

---

## 7. Lỗ hổng và định hướng — góc nhìn giám đốc (✅ Lập duyệt 26/10)

| # | Lỗ hổng | Bằng chứng (bộ chứng từ, kịch bản tháng 11) |
|---|---|---|
| 1 | **Lãi đơn lớn, đơn gấp tính thủ công, khó đảm bảo đúng đủ** | Đơn thường đã có bảng giá thành – lãi theo mẫu × kênh của giám đốc; đơn lớn, gấp phải tính riêng trên Excel: Đơn 2 (200 tủ 2K) +24,7 tr theo bảng nếu hạn 1 tháng, chưa gồm cước lô thép nhỏ, xe thuê; ≈ −0,9 tr nếu nhận hạn 3 tuần; Đơn 3 bệnh viện 80 tủ 6N hạn 2 tuần **−3,80 tr** nếu không phụ phí (Giả định G1, G3, G23 + phép tính của bộ chứng từ, V1). Không phải lỗ hổng: đơn đại lý 6N giảm 16% lỗ −1,64 tr sau phân bổ nhưng lãi góp +0,82 tr/tủ — giám đốc biết, chấp nhận. Trước đây suýt làm tủ nhiều cột lỗ (Giả định G7, G9) |
| 2 | **Kế hoạch tuần có gửi nhóm nhưng các tuần sau còn đổi; tải trạm chỉ quản đốc tính** | Hỏi ngày giao qua Zalo, ~18 giờ sau mới có trả lời (quản đốc tính tải trạm, ngày thép về); bản kế hoạch 07/11 ghi tuần 49 trống ~41 tủ, đến 17/11 đã đổi vì Đơn 3; hạn 3 tuần chỉ nhận ~120 tủ — phải tính mới biết (Giả định G5, G23 + phép tính của bộ chứng từ, V2) |
| 3 | **Tồn khả dụng từng mẫu phải gộp từ ba chỗ** | Excel kho trên máy kho (người khác xem ảnh cuối ngày) + tin yêu cầu xuất trong nhóm "Kho – Giao hàng" và file đơn bán của từng kinh doanh + phần làm sẵn còn lại trong kế hoạch tuần; báo giá Đơn 1 dựa ảnh Excel cuối ngày hôm trước (V3) |
| 4 | **Tiền bị khách giữ; hai sổ công nợ lệch tạm thời** | Khách nợ ~1,5 tỷ (Giả định G22 + phép tính: 904,8 + 633,3 tr); sổ công nợ kinh doanh (Excel) và kế toán (MISA) ghi ở hai thời điểm, cuối tháng đối chiếu vài giờ (V6) |
| 5 | **Biết lãi lỗ chậm** | Báo cáo tháng có dòng tiền nhưng không có lãi/lỗ; lãi thật chỉ có khi khóa sổ quý (hết quý + 3–4 tuần), không tách theo đơn (V11) |
| 6 | **Giấy tờ số lượng lớn phải chuẩn hóa, gộp, nhập khẩu; xuất vật tư không gắn đơn** | Phiếu nhập, bảng công phải chuẩn hóa theo mẫu rồi nhập khẩu vào MISA (nối mã vật tư, sửa lỗi định dạng, làm theo đợt) 3–5 ngày; báo cáo quý gộp phần của 5 người × 3 tháng file; phôi lưng 2K trùng cỡ 6N lẫn trong kho; ~212 giờ/tháng nhập liệu của 4 người (Giả định G29, `NguonLuc_ChiTiet.md`; V5, V7) |
| 7 | **Phụ thuộc người; không biết ai làm bao nhiêu** | Quản đốc, kỹ thuật nghỉ là chậm; thợ trả theo ngày công |
| 8 | **Xưởng gần hết sức** | Hàn MIG 92%, dự phòng 8% (Giả định G6); đơn gấp phải dồn kế hoạch rồi tăng ca; ca 2 không có bảo trì. Giám đốc duyệt, ký tập trung chạy ổn (không thấy trễ trong kịch bản) |
| 9 | **Phụ phí đơn hạn ngắn chọn theo kinh nghiệm, chưa có công thức** | 200 tủ hạn 3 tuần tốn thêm ~25,6 tr (tăng ca 9,1 + thuê xe 16,5) ≈ 128.000 đ/tủ ≈ 8% giá dự án — Giả định G13, G20, G31 + phép tính: 25,6 tr ÷ 200 = 128.000 đ; 128.000 ÷ ~1,55 tr; Đơn 3 (80 tủ 6N, hạn 2 tuần): quản đốc dồn 40 tủ vào làm sẵn, tăng ca 18 tủ = 3,04 tr + thuê xe 6,0 tr → phụ phí hòa vốn **2,4%** (tính thủ công); giám đốc chọn 12% theo kinh nghiệm (`../BoChungTu/BoChungTu.md` V1) |

**Kết luận của giám đốc:** xưởng **không thiếu năng lực — thiếu thông tin kịp lúc**: lãi của đơn lớn, đơn gấp, phần năng lực còn trống và cái giá của việc nhận hạn ngắn đều tính được, nhưng phải tính thủ công trên Excel từ nhiều nơi — chậm và khó đảm bảo đúng, đủ.
97 tr/tháng vào túi không phải lãi cao: lãi thật ~73 tr (khoảng 24 tr còn lại là khấu hao phải để dành thay máy), ≈ 10%/năm trên 9 tỷ vốn chủ (Giả định G25 + phép tính: 73 × 12 ÷ 9.024) — chỉ hơn gửi tiết kiệm (5,9%, Nguồn [78]) ~4 điểm, và giá giảm ~4% là hết.

**Định hướng:**
- Giữ dòng tủ 1 cột; tăng đơn dự án khu công nghiệp nhưng **nhận hạn ~1 tháng**, xếp vào kế hoạch tuần.
- **Thu phụ phí đơn hạn ngắn:** ~8–10% cho hạn 3 tuần; hạn 2 tuần tùy cỡ đơn — ví dụ Đơn 3 (80 tủ 6N) hòa vốn ở 2,4%, giám đốc chọn 12% (lãi +15,5 tr; 15% cho hạn dưới 10 ngày: +20,3 tr).
- Không tăng giá thường; muốn lãi hơn thì **thu nợ nhanh, giảm tồn, hứa giao đúng, biết lãi từng đơn trước khi nhận** (mỗi 10 ngày công nợ đại lý rút ngắn ≈ 300 tr tiền mặt về — Giả định G3, G22 + phép tính: 904,8 tr đại lý đang nợ ÷ 30 × 10).
- Ghi lại cách làm (quy trình máy, an toàn) để bớt phụ thuộc người.
- Khi có hệ thống: gộp bớt việc văn phòng (hành chính, kế toán) — phần lương tiết kiệm thành lãi (mục 5).
- Sau này nhận thêm sản phẩm kim loại tấm khác — khi đó không giữ "tồn vật liệu tối đa đầu tuần" như hiện nay được (cách này chỉ hợp vì các mẫu hao hao, cùng thép 0,6 mm, cỡ phôi gần nhau) mà phải **tính cỡ phôi và lượng đặt theo kế hoạch** — bài toán mở rộng.
- Ngân sách cải tiến chịu được ngay từ năm nay: **lần đầu ≤ ~190 tr trọn gói** (công kỹ sư + thiết bị xưởng), **mỗi tháng sau ≤ ~9,5 tr** (phí đám mây, duy trì, sửa lỗi, chỉnh nhỏ) — chi tiết `../../1-ho-so-doanh-nghiep/NhuCau.md` mục 3.2 (sửa 09/11: trước ghi "≤ 13 tr/tháng", trần cũ đã bỏ 27/10).
