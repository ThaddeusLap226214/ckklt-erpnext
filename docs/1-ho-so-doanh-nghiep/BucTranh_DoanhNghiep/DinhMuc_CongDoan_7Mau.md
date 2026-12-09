# Định mức vật tư và phút công đoạn cho 7 mẫu tủ CKKLT (bản bổ sung) — 09/12/2026

File **mới**, bổ sung cho [SanPham_ChiTiet.md](SanPham_ChiTiet.md) và [NguonLuc_ChiTiet.md](NguonLuc_ChiTiet.md) mục 1; không sửa file nào khác, không đổi số đã nạp ERPNext. Mã vật tư dùng đúng `scripts/1_ERPNext/du_lieu_xuong.py`. Nhãn theo quy tắc [NguonThamKhao.md](NguonThamKhao.md): `Nguồn [n]` hoặc `Giả định Gn` (G33 trở đi định nghĩa ở mục 4).

## Mở đầu

### Mục → căn cứ

| Mục | Căn cứ |
|---|---|
| Khối lượng riêng thép, độ dày | 7,85 g/cm³ × 0,6 mm = 4,71 kg/m² (kiến thức chung; 0,6 mm: Nguồn [1]–[6]). Đối chiếu 6N: 492,6×1815 mm × 4,71e-6 = 4,211 kg, đúng số hông trong K10 của `KichBan_Thang11.md` |
| Kích thước bao 7 mẫu | Nguồn [1]–[6] (đã mở lại [2] TU984 và [4] UNTP01 ngày 09/12/2026: 378×450×1830 / 300×600×1200, thép 0,6 mm; [4] có 1 đợt + 1 thanh treo) |
| Cỡ phôi, số khay, cỡ cánh | Quy tắc suy từ cỡ phôi 6N và 2K trong ND3 của `KichBan_Thang11.md` (Giả định G33–G35) |
| Giá vật tư phụ kiện | Đúng đơn giá trong `du_lieu_xuong.py` (Nguồn [23]–[28] hoặc Giả định G7/G8 như đã nạp); suốt treo 12.000 đ: chỉ có ở `KichBan_Thang11.md` dòng 752, chưa có nguồn thật (Giả định G38) |
| Phút công đoạn | Hồi quy hai điểm từ 6N và 2K (NguonLuc mục 1: 6N cắt 2 · đột 16 · chấn 24 · hàn điểm 13 · MIG 21 · mài 8 · phosphat 5 · sơn 17 · lò 7,5 · lắp 28; **2K đã có đủ phút**: 1,3 · 11 · 16 · 11 · 16 · 6 · 5 · 16 · 7,5 · 22). Công thức khớp 6N chính xác và 2K sai ≤ 0,3 phút (Giả định G41–G48) |
| 6V đột lỗ thoi | Tốc độ đột 400 lần/phút ở bước 25,4 mm, Nguồn [31] (đọc lại 09/12/2026); phần còn lại Giả định G49 |

### Chỗ còn nghi

1. **Hồi quy chỉ có hai điểm (6N, 2K)**: công thức phút khớp 2K vì được dựng từ 2K; 4N, 3N, 6V, 1T, 1K là ngoại suy, chưa bấm giờ. 1T (sâu 600, cánh cao 1180) xa hai điểm mẫu nhất.
2. **Định mức thép 2K cũ (20,58 kg) tính từ thép tinh 20,18 × 1,02, không phải từ phôi** — mâu thuẫn cách tính với 6N (xem mục 1). Phôi 2K × 1,02 = 20,77 kg (+0,9%, +4.400 đ). Mục 2 dùng cách tính phôi cho mọi mẫu; số 751.000 đ của 2K giữ nguyên trong ERPNext, chưa nạp lại.
3. **6V**: nếu mua phôi cắt đúng khổ thì phần đột bỏ không làm giảm tiền thép, nên vật tư 6V = 6N (1.055.531 đ), cao hơn số cũ 955.839 đ tới 10,4%. Với giá 6V = giá 6N × 88%, lãi 6V giảm mạnh (mục 5). Cần quyết: có thu phế liệu thép từ lỗ đột (không có nguồn giá) hay nâng giá 6V.
4. **Đột 6V tăng 16 → 28,7 phút** (Giả định G49, cỡ lỗ thoi và 300 lần/phút chưa có nguồn); trạm đột chưa phải nút thắt (66%) nhưng 6V chỉ ~27 tủ/tuần nên ảnh hưởng nhỏ.
5. Bản vẽ: chỉ có danh sách chi tiết dưới dạng bảng, chưa có `BV-xx.pdf`. Cánh 1K phôi 1.847,6 mm dài hơn cữ cắt 2.500 mm nhưng còn trong khổ; chấn trên 110 t, chưa kiểm khoảng hở trụ (nghi cũ của 2K).
6. Tìm web: trang Xuân Hòa không có thông số tủ locker 6 ngăn (chỉ ra tủ văn phòng CA-5A-LG 134×45×183 cm, không dùng được), nên kích thước các mẫu lấy từ Hòa Phát [1]–[6] như đã có.
7. Hệ số quy đổi đề xuất ở mục 5 chỉ để đối chiếu, **chưa thay G9**.


---

## 1. Chốt thép tinh 6N

**Kết luận: giữ thép mua 6N = 22,57 kg (22,5727 kg trong ERPNext). Con số 22,13 kg là khối lượng phôi (đúng cơ sở của số mua); 21,84 kg là khối lượng sau khi trừ lỗ, góc nên không phải gốc của 22,57. Phép "21,84 × 1,02 ≈ 22,57" trong tài liệu là ghi sai, còn số 22,57 thì đúng.**

| Bằng chứng | Phép tính / vị trí | Kết quả |
|---|---|---|
| Phôi 6N theo ND3 `KichBan_Thang11.md` dòng 101 | (492,6×1815)×2 + 414,4×1815 + (409,6×495,4)×7 + (377,6×325,6)×6 mm² = 4,698 m² × 4,71 kg/m² | **22,131 kg** (hông 8,422 + lưng 3,543 + khay 6,692 + cánh 3,474; khớp K10: 4,211 · 3,543 · 0,956 · 0,579) |
| Hao hụt 2% | 22,131 × 1,02 | **22,574 kg** ≈ 22,5727 kg = 516.913 đ ÷ 22.900 (`du_lieu_xuong.py` dòng 196; K10 dòng 27) |
| Thép tinh 21,84 | `docs/tham-khao/NguonDuLieu_MasterData.md` dòng 43: "21,84 kg (đã trừ lỗ, góc)" | Phôi − tinh = 22,131 − 21,84 = 0,29 kg (lỗ khóa 22×82, khe 60×5, góc cắt) |
| Phép tính trong tài liệu | 21,84 × 1,02 | **22,277 kg**, không phải 22,57 (lệch 0,29 kg = 1,3% = 6.700 đ/tủ) |
| Vì sao tính theo phôi | G8: giá 22.900 đ/kg là giá **phôi cắt đúng khổ** (cuộn + xả băng + cắt + chở); nhà cung cấp tính tiền cả phần sẽ đột bỏ | Mua = phôi × 1,02 |

Việc cần làm (chưa làm, ngoài phạm vi file này): sửa chữ ở `SanPham_ChiTiet.md` dòng 59, `NguonThamKhao.md` G7 và `K7-san-pham-gia-thanh-lai/thiet-ke.md` dòng 93 thành "phôi 22,13 kg × 1,02 hao hụt ≈ 22,57 kg (thép tinh 21,84 kg là sau khi trừ lỗ)". Không đổi số trong ERPNext.


---

## 2. Định mức vật tư từng mẫu (BOM ba cấp: thân / cánh / tủ)

**Quy ước.** Mã bán thành phẩm mới theo mẫu `THAN-nn` / `CANH-nn` như `THAN-01` / `CANH-01` (6N): nn = thứ tự mẫu trong `MAU_TU` (02 = 4N, 03 = 3N, 04 = 6V, 05 = 1T, 06 = 2K, 07 = 1K); **các mã `THAN-02…07`, `CANH-02…07` đều là MỚI**. Vật tư mới: **`NVL-SUOTTREO`** (Suốt treo áo, nhóm Phụ kiện, ĐVT Cái, 12.000 đ, Giả định G38). Mọi `NVL-…` khác đã có.

Thép mua từng cụm = diện tích phôi × 4,71 kg/m² × 1,02 (hao hụt 2% như 6N, G7), làm tròn 3 số lẻ như ERPNext. Khối lượng 6N dùng cách tính này cho tổng bằng số đã nạp (22,572 so với 22,573: chênh 0,001 kg, tức 33 đ vật tư (1.055.577 so 1.055.544), do cách chia thân/cánh; ERPNext chia theo thép tinh, ở đây chia theo phôi).

Quy tắc phụ kiện: khóa, tai khóa, nhãn = 1/cánh; bản lề 2/cánh (cánh ≤ 600 mm) hoặc 3/cánh (cánh ≥ 900 mm) (G36); đinh rút 6/cánh (cánh thấp) hoặc 8/cánh (cánh cao) (G37); chân M6 = 4/tủ; bột sơn = 1,2 kg × diện tích phôi ÷ 4,698 m² (G39); dây hàn = 0,03 kg × phút MIG ÷ 21 (G40); thùng, góc xốp, tem, tiêu hao = 1 bộ/tủ như 6N.


### 2.1. `LOCKER-6N` — Tủ locker 6 ngăn

Kích thước bao: **378×450×1830 mm** (thân cao 1815 + chân 15; Nguồn [1]). Cánh thành phẩm 350×298 mm × 6. Chân cao su 4.

Danh sách chi tiết thép (phôi = chi tiết + gấp, bù chấn; Giả định G33–G35):

| Chi tiết | Phôi (mm) | SL | kg/cái (phôi) | Phép tính |
|---|---|---|---|---|
| Hông | 492,6 × 1815,0 | 2 | 4,211 | 492,6 × 1815,0 × 4,71e-6 |
| Lưng | 414,4 × 1815,0 | 1 | 3,543 | 414,4 × 1815,0 × 4,71e-6 |
| Khay (nóc, đáy, vách/đợt) | 409,6 × 495,4 | 7 | 0,956 | 409,6 × 495,4 × 4,71e-6 |
| Cánh | 377,6 × 325,6 | 6 | 0,579 | 377,6 × 325,6 × 4,71e-6 |
| **Cộng phôi** | | 16 chi tiết | **22,129 kg** | diện tích 4,698 m² × 4,71 |

Số nếp chấn: 65 (khay 5 nếp × 7 + hông/lưng 6 + cánh 4 × 6; G43). Chấn trên máy 110 t (hông, lưng dài 1815 > 1250).

| Mã vật tư | Tên | Số lượng | ĐVT | Phép tính | Nhãn |
|---|---|---|---|---|---|
| **THAN-01** (đã nạp) | Cụm thân tủ locker 6 ngăn (hàn liền) | 1 | Cái | cấp 2 | |
| NVL-THEP-06 | Thép SPCC 0,6 mm | 19,028 | Kg | (2×4,211 + 3,543 + 7×0,956) × 1,02 | G7, G8, G33 |
| NVL-DAYHAN | Dây hàn MIG 0,8 | 0,030 | Kg | 0,03 × 21,00 ÷ 21 | G40 (6N: G7) |
| **CANH-01** (đã nạp) | Cánh 350×298 | 6 | Cái | cấp 2 (số lượng cho 1 tủ) | |
| NVL-THEP-06 | Thép (1 cánh) | 0,591 | Kg | 377,6×325,6×4,71e-6×1,02 | G7, G8, G33 |
| NVL-KHOA | Khóa locker | 1 | Bộ | 1/cánh | Nguồn [23], [1]–[6] |
| NVL-BANLE | Bản lề âm | 2 | Cái | 2/cánh | G36 |
| NVL-TAIKHOA | Tai khóa móc | 1 | Cặp | 1/cánh | Nguồn [1]–[6] |
| NVL-DINHRUT | Đinh tán rút | 6 | Cái | 6/cánh | G37 |
| NVL-NHAN | Nhãn tên cánh | 1 | Cái | 1/cánh | G7 |
| **LOCKER-6N** | Tủ locker 6 ngăn (cấp 1) | 1 | Cái | | |
| THAN-01 | Cụm thân | 1 | Cái | | |
| CANH-01 | Cánh | 6 | Cái | | 6 cánh |
| NVL-CHANDE | Chân cao su M6 | 4 | Bộ | như 6N | Nguồn [27], G27 |
| NVL-BOTSON | Bột sơn ghi sáng | 1,20 | Kg | 1,2 × 4,698 ÷ 4,698 | G39; Nguồn [25] (giá) |
| NVL-THUNG, NVL-XOP, NVL-TEM, NVL-TIEUHAO | Bao bì, tiêu hao | 1 mỗi loại | Thùng/Bộ | như 6N | Nguồn [26], G7 |

Vật tư/tủ = thép 22,574 kg × 22.900 = 516.945 đ + phụ kiện, sơn, bao bì 538.632 đ = **1.055.577 đ** (Giả định G7, G8, G33–G40). Số cũ: 1.055.544 đ.


### 2.2. `LOCKER-4N` — Tủ locker 4 ngăn

Kích thước bao: **378×450×1830 mm** (thân cao 1815 + chân 15; Nguồn [2]). Cánh thành phẩm 350×449 mm × 4. Chân cao su 4.

Danh sách chi tiết thép (phôi = chi tiết + gấp, bù chấn; Giả định G33–G35):

| Chi tiết | Phôi (mm) | SL | kg/cái (phôi) | Phép tính |
|---|---|---|---|---|
| Hông | 492,6 × 1815,0 | 2 | 4,211 | 492,6 × 1815,0 × 4,71e-6 |
| Lưng | 414,4 × 1815,0 | 1 | 3,543 | 414,4 × 1815,0 × 4,71e-6 |
| Khay (nóc, đáy, vách/đợt) | 409,6 × 495,4 | 5 | 0,956 | 409,6 × 495,4 × 4,71e-6 |
| Cánh | 377,6 × 476,6 | 4 | 0,848 | 377,6 × 476,6 × 4,71e-6 |
| **Cộng phôi** | | 12 chi tiết | **20,134 kg** | diện tích 4,275 m² × 4,71 |

Số nếp chấn: 47 (khay 5 nếp × 5 + hông/lưng 6 + cánh 4 × 4; G43). Chấn trên máy 110 t (hông, lưng dài 1815 > 1250).

| Mã vật tư | Tên | Số lượng | ĐVT | Phép tính | Nhãn |
|---|---|---|---|---|---|
| **THAN-02** (MỚI) | Cụm thân tủ locker 4 ngăn (hàn liền) | 1 | Cái | cấp 2 | |
| NVL-THEP-06 | Thép SPCC 0,6 mm | 17,078 | Kg | (2×4,211 + 3,543 + 5×0,956) × 1,02 | G7, G8, G33 |
| NVL-DAYHAN | Dây hàn MIG 0,8 | 0,023 | Kg | 0,03 × 15,89 ÷ 21 | G40 (6N: G7) |
| **CANH-02** (MỚI) | Cánh 350×449 | 4 | Cái | cấp 2 (số lượng cho 1 tủ) | |
| NVL-THEP-06 | Thép (1 cánh) | 0,865 | Kg | 377,6×476,6×4,71e-6×1,02 | G7, G8, G33 |
| NVL-KHOA | Khóa locker | 1 | Bộ | 1/cánh | Nguồn [23], [1]–[6] |
| NVL-BANLE | Bản lề âm | 2 | Cái | 2/cánh | G36 |
| NVL-TAIKHOA | Tai khóa móc | 1 | Cặp | 1/cánh | Nguồn [1]–[6] |
| NVL-DINHRUT | Đinh tán rút | 6 | Cái | 6/cánh | G37 |
| NVL-NHAN | Nhãn tên cánh | 1 | Cái | 1/cánh | G7 |
| **LOCKER-4N** | Tủ locker 4 ngăn (cấp 1) | 1 | Cái | | |
| THAN-02 | Cụm thân | 1 | Cái | | |
| CANH-02 | Cánh | 4 | Cái | | 4 cánh |
| NVL-CHANDE | Chân cao su M6 | 4 | Bộ | như 6N | Nguồn [27], G27 |
| NVL-BOTSON | Bột sơn ghi sáng | 1,09 | Kg | 1,2 × 4,275 ÷ 4,698 | G39; Nguồn [25] (giá) |
| NVL-THUNG, NVL-XOP, NVL-TEM, NVL-TIEUHAO | Bao bì, tiêu hao | 1 mỗi loại | Thùng/Bộ | như 6N | Nguồn [26], G7 |

Vật tư/tủ = thép 20,538 kg × 22.900 = 470.320 đ + phụ kiện, sơn, bao bì 417.586 đ = **887.906 đ** (Giả định G7, G8, G33–G40). Số cũ: 862.000 đ.


### 2.3. `LOCKER-3N` — Tủ locker 3 ngăn

Kích thước bao: **378×450×1830 mm** (thân cao 1815 + chân 15; Nguồn [3]). Cánh thành phẩm 350×600 mm × 3. Chân cao su 4.

Danh sách chi tiết thép (phôi = chi tiết + gấp, bù chấn; Giả định G33–G35):

| Chi tiết | Phôi (mm) | SL | kg/cái (phôi) | Phép tính |
|---|---|---|---|---|
| Hông | 492,6 × 1815,0 | 2 | 4,211 | 492,6 × 1815,0 × 4,71e-6 |
| Lưng | 414,4 × 1815,0 | 1 | 3,543 | 414,4 × 1815,0 × 4,71e-6 |
| Khay (nóc, đáy, vách/đợt) | 409,6 × 495,4 | 4 | 0,956 | 409,6 × 495,4 × 4,71e-6 |
| Cánh | 377,6 × 627,6 | 3 | 1,116 | 377,6 × 627,6 × 4,71e-6 |
| **Cộng phôi** | | 10 chi tiết | **19,136 kg** | diện tích 4,063 m² × 4,71 |

Số nếp chấn: 38 (khay 5 nếp × 4 + hông/lưng 6 + cánh 4 × 3; G43). Chấn trên máy 110 t (hông, lưng dài 1815 > 1250).

| Mã vật tư | Tên | Số lượng | ĐVT | Phép tính | Nhãn |
|---|---|---|---|---|---|
| **THAN-03** (MỚI) | Cụm thân tủ locker 3 ngăn (hàn liền) | 1 | Cái | cấp 2 | |
| NVL-THEP-06 | Thép SPCC 0,6 mm | 16,103 | Kg | (2×4,211 + 3,543 + 4×0,956) × 1,02 | G7, G8, G33 |
| NVL-DAYHAN | Dây hàn MIG 0,8 | 0,019 | Kg | 0,03 × 13,34 ÷ 21 | G40 (6N: G7) |
| **CANH-03** (MỚI) | Cánh 350×600 | 3 | Cái | cấp 2 (số lượng cho 1 tủ) | |
| NVL-THEP-06 | Thép (1 cánh) | 1,139 | Kg | 377,6×627,6×4,71e-6×1,02 | G7, G8, G33 |
| NVL-KHOA | Khóa locker | 1 | Bộ | 1/cánh | Nguồn [23], [1]–[6] |
| NVL-BANLE | Bản lề âm | 2 | Cái | 2/cánh | G36 |
| NVL-TAIKHOA | Tai khóa móc | 1 | Cặp | 1/cánh | Nguồn [1]–[6] |
| NVL-DINHRUT | Đinh tán rút | 6 | Cái | 6/cánh | G37 |
| NVL-NHAN | Nhãn tên cánh | 1 | Cái | 1/cánh | G7 |
| **LOCKER-3N** | Tủ locker 3 ngăn (cấp 1) | 1 | Cái | | |
| THAN-03 | Cụm thân | 1 | Cái | | |
| CANH-03 | Cánh | 3 | Cái | | 3 cánh |
| NVL-CHANDE | Chân cao su M6 | 4 | Bộ | như 6N | Nguồn [27], G27 |
| NVL-BOTSON | Bột sơn ghi sáng | 1,04 | Kg | 1,2 × 4,063 ÷ 4,698 | G39; Nguồn [25] (giá) |
| NVL-THUNG, NVL-XOP, NVL-TEM, NVL-TIEUHAO | Bao bì, tiêu hao | 1 mỗi loại | Thùng/Bộ | như 6N | Nguồn [26], G7 |

Vật tư/tủ = thép 19,520 kg × 22.900 = 447.008 đ + phụ kiện, sơn, bao bì 357.374 đ = **804.382 đ** (Giả định G7, G8, G33–G40). Số cũ: 764.000 đ.


### 2.4. `LOCKER-6V` — Tủ 6 ngăn cánh thoáng

Kích thước bao: **378×450×1830 mm** (thân cao 1815 + chân 15; Nguồn [1 + G27; Lyon [7]]). Cánh thành phẩm 350×298 mm × 6. Chân cao su 4.

Danh sách chi tiết thép (phôi = chi tiết + gấp, bù chấn; Giả định G33–G35):

| Chi tiết | Phôi (mm) | SL | kg/cái (phôi) | Phép tính |
|---|---|---|---|---|
| Hông | 492,6 × 1815,0 | 2 | 4,211 | 492,6 × 1815,0 × 4,71e-6 |
| Lưng | 414,4 × 1815,0 | 1 | 3,543 | 414,4 × 1815,0 × 4,71e-6 |
| Khay (nóc, đáy, vách/đợt) | 409,6 × 495,4 | 7 | 0,956 | 409,6 × 495,4 × 4,71e-6 |
| Cánh | 377,6 × 325,6 | 6 | 0,579 | 377,6 × 325,6 × 4,71e-6 |
| **Cộng phôi** | | 16 chi tiết | **22,129 kg** | diện tích 4,698 m² × 4,71 |

Số nếp chấn: 65 (khay 5 nếp × 7 + hông/lưng 6 + cánh 4 × 6; G43). Chấn trên máy 110 t (hông, lưng dài 1815 > 1250).

| Mã vật tư | Tên | Số lượng | ĐVT | Phép tính | Nhãn |
|---|---|---|---|---|---|
| **THAN-04** (MỚI) | Cụm thân tủ 6 ngăn cánh thoáng (hàn liền) | 1 | Cái | cấp 2 | |
| NVL-THEP-06 | Thép SPCC 0,6 mm | 19,028 | Kg | (2×4,211 + 3,543 + 7×0,956) × 1,02 | G7, G8, G33 |
| NVL-DAYHAN | Dây hàn MIG 0,8 | 0,030 | Kg | 0,03 × 21,00 ÷ 21 | G40 (6N: G7) |
| **CANH-04** (MỚI) | Cánh 350×298 | 6 | Cái | cấp 2 (số lượng cho 1 tủ) | |
| NVL-THEP-06 | Thép (1 cánh) | 0,591 | Kg | 377,6×325,6×4,71e-6×1,02 | G7, G8, G33 |
| NVL-KHOA | Khóa locker | 1 | Bộ | 1/cánh | Nguồn [23], [1]–[6] |
| NVL-BANLE | Bản lề âm | 2 | Cái | 2/cánh | G36 |
| NVL-TAIKHOA | Tai khóa móc | 1 | Cặp | 1/cánh | Nguồn [1]–[6] |
| NVL-DINHRUT | Đinh tán rút | 6 | Cái | 6/cánh | G37 |
| NVL-NHAN | Nhãn tên cánh | 1 | Cái | 1/cánh | G7 |
| **LOCKER-6V** | Tủ 6 ngăn cánh thoáng (cấp 1) | 1 | Cái | | |
| THAN-04 | Cụm thân | 1 | Cái | | |
| CANH-04 | Cánh | 6 | Cái | | 6 cánh |
| NVL-CHANDE | Chân cao su M6 | 4 | Bộ | như 6N | Nguồn [27], G27 |
| NVL-BOTSON | Bột sơn ghi sáng | 1,20 | Kg | 1,2 × 4,698 ÷ 4,698 | G39; Nguồn [25] (giá) |
| NVL-THUNG, NVL-XOP, NVL-TEM, NVL-TIEUHAO | Bao bì, tiêu hao | 1 mỗi loại | Thùng/Bộ | như 6N | Nguồn [26], G7 |

Vật tư/tủ = thép 22,574 kg × 22.900 = 516.945 đ + phụ kiện, sơn, bao bì 538.632 đ = **1.055.577 đ** (Giả định G7, G8, G33–G40). Số cũ: 955.839 đ.


### 2.5. `LOCKER-1T` — Tủ thấp 1 khoang

Kích thước bao: **300×600×1200 mm** (thân cao 1185 + chân 15; Nguồn [4]). Cánh thành phẩm 270×1180 mm × 1. Chân cao su 4.

Danh sách chi tiết thép (phôi = chi tiết + gấp, bù chấn; Giả định G33–G35):

| Chi tiết | Phôi (mm) | SL | kg/cái (phôi) | Phép tính |
|---|---|---|---|---|
| Hông | 642,6 × 1185,0 | 2 | 3,587 | 642,6 × 1185,0 × 4,71e-6 |
| Lưng | 336,4 × 1185,0 | 1 | 1,878 | 336,4 × 1185,0 × 4,71e-6 |
| Khay (nóc, đáy, vách/đợt) | 331,6 × 645,4 | 3 | 1,008 | 331,6 × 645,4 × 4,71e-6 |
| Cánh | 307,6 × 1217,6 | 1 | 1,764 | 307,6 × 1217,6 × 4,71e-6 |
| **Cộng phôi** | | 7 chi tiết | **13,839 kg** | diện tích 2,938 m² × 4,71 |

Số nếp chấn: 25 (khay 5 nếp × 3 + hông/lưng 6 + cánh 4 × 1; G43). Chấn trên máy 30 t (mọi chi tiết ≤ 1250 mm).

| Mã vật tư | Tên | Số lượng | ĐVT | Phép tính | Nhãn |
|---|---|---|---|---|---|
| **THAN-05** (MỚI) | Cụm thân tủ thấp 1 khoang (hàn liền) | 1 | Cái | cấp 2 | |
| NVL-THEP-06 | Thép SPCC 0,6 mm | 12,316 | Kg | (2×3,587 + 1,878 + 3×1,008) × 1,02 | G7, G8, G33 |
| NVL-DAYHAN | Dây hàn MIG 0,8 | 0,016 | Kg | 0,03 × 11,45 ÷ 21 | G40 (6N: G7) |
| **CANH-05** (MỚI) | Cánh 270×1180 | 1 | Cái | cấp 2 (số lượng cho 1 tủ) | |
| NVL-THEP-06 | Thép (1 cánh) | 1,799 | Kg | 307,6×1217,6×4,71e-6×1,02 | G7, G8, G33 |
| NVL-KHOA | Khóa locker | 1 | Bộ | 1/cánh | Nguồn [23], [1]–[6] |
| NVL-BANLE | Bản lề âm | 3 | Cái | 3/cánh | G36 |
| NVL-TAIKHOA | Tai khóa móc | 1 | Cặp | 1/cánh | Nguồn [1]–[6] |
| NVL-DINHRUT | Đinh tán rút | 8 | Cái | 8/cánh | G37 |
| NVL-NHAN | Nhãn tên cánh | 1 | Cái | 1/cánh | G7 |
| **LOCKER-1T** | Tủ thấp 1 khoang (cấp 1) | 1 | Cái | | |
| THAN-05 | Cụm thân | 1 | Cái | | |
| CANH-05 | Cánh | 1 | Cái | | 1 cánh |
| NVL-CHANDE | Chân cao su M6 | 4 | Bộ | như 6N | Nguồn [27], G27 |
| NVL-BOTSON | Bột sơn ghi sáng | 0,75 | Kg | 1,2 × 2,938 ÷ 4,698 | G39; Nguồn [25] (giá) |
| **NVL-SUOTTREO** (MỚI) | Suốt treo áo | 1 | Cái | 1 suốt/tủ | G38 |
| NVL-THUNG, NVL-XOP, NVL-TEM, NVL-TIEUHAO | Bao bì, tiêu hao | 1 mỗi loại | Thùng/Bộ | như 6N | Nguồn [26], G7 |

Vật tư/tủ = thép 14,115 kg × 22.900 = 323.234 đ + phụ kiện, sơn, bao bì 239.840 đ = **563.074 đ** (Giả định G7, G8, G33–G40). Số cũ: 550.000 đ.


### 2.6. `LOCKER-2K` — Tủ quần áo 2 khoang

Kích thước bao: **378×457×1830 mm** (thân cao 1815 + chân 15; Nguồn [5]). Cánh thành phẩm 350×903 mm × 2. Chân cao su 4.

Danh sách chi tiết thép (phôi = chi tiết + gấp, bù chấn; Giả định G33–G35):

| Chi tiết | Phôi (mm) | SL | kg/cái (phôi) | Phép tính |
|---|---|---|---|---|
| Hông | 499,6 × 1815,0 | 2 | 4,271 | 499,6 × 1815,0 × 4,71e-6 |
| Lưng | 414,4 × 1815,0 | 1 | 3,543 | 414,4 × 1815,0 × 4,71e-6 |
| Khay (nóc, đáy, vách/đợt) | 409,6 × 502,4 | 5 | 0,969 | 409,6 × 502,4 × 4,71e-6 |
| Cánh | 387,6 × 940,6 | 2 | 1,717 | 387,6 × 940,6 × 4,71e-6 |
| **Cộng phôi** | | 10 chi tiết | **20,365 kg** | diện tích 4,324 m² × 4,71 |

Số nếp chấn: 39 (khay 5 nếp × 5 + hông/lưng 6 + cánh 4 × 2; G43). Chấn trên máy 110 t (hông, lưng dài 1815 > 1250).

| Mã vật tư | Tên | Số lượng | ĐVT | Phép tính | Nhãn |
|---|---|---|---|---|---|
| **THAN-06** (MỚI) | Cụm thân tủ quần áo 2 khoang (hàn liền) | 1 | Cái | cấp 2 | |
| NVL-THEP-06 | Thép SPCC 0,6 mm | 17,269 | Kg | (2×4,271 + 3,543 + 5×0,969) × 1,02 | G7, G8, G33 |
| NVL-DAYHAN | Dây hàn MIG 0,8 | 0,023 | Kg | 0,03 × 16,00 ÷ 21 | G40 (6N: G7) |
| **CANH-06** (MỚI) | Cánh 350×903 | 2 | Cái | cấp 2 (số lượng cho 1 tủ) | |
| NVL-THEP-06 | Thép (1 cánh) | 1,751 | Kg | 387,6×940,6×4,71e-6×1,02 | G7, G8, G33 |
| NVL-KHOA | Khóa locker | 1 | Bộ | 1/cánh | Nguồn [23], [1]–[6] |
| NVL-BANLE | Bản lề âm | 3 | Cái | 3/cánh | G36 |
| NVL-TAIKHOA | Tai khóa móc | 1 | Cặp | 1/cánh | Nguồn [1]–[6] |
| NVL-DINHRUT | Đinh tán rút | 8 | Cái | 8/cánh | G37 |
| NVL-NHAN | Nhãn tên cánh | 1 | Cái | 1/cánh | G7 |
| **LOCKER-2K** | Tủ quần áo 2 khoang (cấp 1) | 1 | Cái | | |
| THAN-06 | Cụm thân | 1 | Cái | | |
| CANH-06 | Cánh | 2 | Cái | | 2 cánh |
| NVL-CHANDE | Chân cao su M6 | 4 | Bộ | như 6N | Nguồn [27], G27 |
| NVL-BOTSON | Bột sơn ghi sáng | 1,10 | Kg | 1,2 × 4,324 ÷ 4,698 | G39; Nguồn [25] (giá) |
| **NVL-SUOTTREO** (MỚI) | Suốt treo áo | 2 | Cái | 2 suốt/tủ | G38 |
| NVL-THUNG, NVL-XOP, NVL-TEM, NVL-TIEUHAO | Bao bì, tiêu hao | 1 mỗi loại | Thùng/Bộ | như 6N | Nguồn [26], G7 |

Vật tư/tủ = thép 20,771 kg × 22.900 = 475.656 đ + phụ kiện, sơn, bao bì 337.086 đ = **812.742 đ** (Giả định G7, G8, G33–G40). Số cũ: 751.000 đ.


### 2.7. `LOCKER-1K` — Tủ quần áo 1 khoang

Kích thước bao: **378×457×1830 mm** (thân cao 1815 + chân 15; Nguồn [6]). Cánh thành phẩm 350×1810 mm × 1. Chân cao su 4.

Danh sách chi tiết thép (phôi = chi tiết + gấp, bù chấn; Giả định G33–G35):

| Chi tiết | Phôi (mm) | SL | kg/cái (phôi) | Phép tính |
|---|---|---|---|---|
| Hông | 499,6 × 1815,0 | 2 | 4,271 | 499,6 × 1815,0 × 4,71e-6 |
| Lưng | 414,4 × 1815,0 | 1 | 3,543 | 414,4 × 1815,0 × 4,71e-6 |
| Khay (nóc, đáy, vách/đợt) | 409,6 × 502,4 | 4 | 0,969 | 409,6 × 502,4 × 4,71e-6 |
| Cánh | 387,6 × 1847,6 | 1 | 3,373 | 387,6 × 1847,6 × 4,71e-6 |
| **Cộng phôi** | | 8 chi tiết | **19,334 kg** | diện tích 4,105 m² × 4,71 |

Số nếp chấn: 30 (khay 5 nếp × 4 + hông/lưng 6 + cánh 4 × 1; G43). Chấn trên máy 110 t (hông, lưng dài 1815 > 1250); cánh 1847,6 mm cũng 110 t.

| Mã vật tư | Tên | Số lượng | ĐVT | Phép tính | Nhãn |
|---|---|---|---|---|---|
| **THAN-07** (MỚI) | Cụm thân tủ quần áo 1 khoang (hàn liền) | 1 | Cái | cấp 2 | |
| NVL-THEP-06 | Thép SPCC 0,6 mm | 16,281 | Kg | (2×4,271 + 3,543 + 4×0,969) × 1,02 | G7, G8, G33 |
| NVL-DAYHAN | Dây hàn MIG 0,8 | 0,019 | Kg | 0,03 × 13,42 ÷ 21 | G40 (6N: G7) |
| **CANH-07** (MỚI) | Cánh 350×1810 | 1 | Cái | cấp 2 (số lượng cho 1 tủ) | |
| NVL-THEP-06 | Thép (1 cánh) | 3,440 | Kg | 387,6×1847,6×4,71e-6×1,02 | G7, G8, G33 |
| NVL-KHOA | Khóa locker | 1 | Bộ | 1/cánh | Nguồn [23], [1]–[6] |
| NVL-BANLE | Bản lề âm | 3 | Cái | 3/cánh | G36 |
| NVL-TAIKHOA | Tai khóa móc | 1 | Cặp | 1/cánh | Nguồn [1]–[6] |
| NVL-DINHRUT | Đinh tán rút | 8 | Cái | 8/cánh | G37 |
| NVL-NHAN | Nhãn tên cánh | 1 | Cái | 1/cánh | G7 |
| **LOCKER-1K** | Tủ quần áo 1 khoang (cấp 1) | 1 | Cái | | |
| THAN-07 | Cụm thân | 1 | Cái | | |
| CANH-07 | Cánh | 1 | Cái | | 1 cánh |
| NVL-CHANDE | Chân cao su M6 | 4 | Bộ | như 6N | Nguồn [27], G27 |
| NVL-BOTSON | Bột sơn ghi sáng | 1,05 | Kg | 1,2 × 4,105 ÷ 4,698 | G39; Nguồn [25] (giá) |
| **NVL-SUOTTREO** (MỚI) | Suốt treo áo | 1 | Cái | 1 suốt/tủ | G38 |
| NVL-THUNG, NVL-XOP, NVL-TEM, NVL-TIEUHAO | Bao bì, tiêu hao | 1 mỗi loại | Thùng/Bộ | như 6N | Nguồn [26], G7 |

Vật tư/tủ = thép 19,721 kg × 22.900 = 451.611 đ + phụ kiện, sơn, bao bì 261.074 đ = **712.685 đ** (Giả định G7, G8, G33–G40). Số cũ: 608.000 đ.


---

## 3. Phút từng công đoạn (phút/tủ, phút máy như NguonLuc mục 1)

Bảy công đoạn chính như 6N: cắt · đột · chấn · hàn điểm · hàn MIG · sơn · lắp; ba công đoạn phụ (mài, phosphat, lò) ghi thêm vì `du_lieu_xuong.py` có. Số **in đậm** là số có sẵn trong NguonLuc mục 1 (6N, 2K), còn lại là kết quả công thức.

| Mẫu | Cắt (CAT) | Đột (DOT) | Chấn (CHAN) | Hàn điểm (HANDIEM) | Hàn MIG (MIG) | Sơn (SON) | Lắp (LAP) | **Tổng 7** | Mài (MAI) | Phosphat | Lò (LO) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 6N | **2,0** | **16,0** | **24,0** | **13,0** | **21,0** | **17,0** | **28,0** | 121,0 | **8,0** | **5,0** | **7,5** |
| 4N | 1,5 | 13,5 | 18,5 | 11,0 | 15,9 | 15,5 | 25,0 | 100,8 | 5,7 | 5,0 | 7,5 |
| 3N | 1,2 | 12,2 | 15,7 | 10,0 | 13,3 | 14,7 | 23,5 | 90,7 | 4,6 | 5,0 | 7,5 |
| 6V | 2,0 | 28,7 | 24,0 | 13,0 | 21,0 | 17,0 | 28,0 | 133,7 | 8,0 | 5,0 | 7,5 |
| 1T | 0,9 | 9,8 | 11,7 | 9,0 | 11,4 | 10,6 | 20,5 | 73,9 | 3,7 | 5,0 | 7,5 |
| 2K | **1,3** (1,2) | **11,0** | **16,0** | **11,0** | **16,0** | **16,0** (15,6) | **22,0** | 92,9 | **6,0** (5,8) | **5,0** | **7,5** |
| 1K | 1,0 | 9,8 | 13,2 | 10,0 | 13,4 | 14,9 | 20,5 | 82,8 | 4,6 | 5,0 | 7,5 |

Trong ngoặc: giá trị công thức khi khác số có sẵn (chỉ 2K, sai số ≤ 0,3 phút do làm tròn của số cũ). Trạm = mã `TRAM` trong `du_lieu_xuong.py`.

**Công thức** (n = số cánh, k = số khay, L = k × (W + D) mm, S = diện tích phôi m²; hồi quy hai điểm 6N–2K):

| Công đoạn | Công thức | Đại lượng | Căn cứ hai điểm | Nhãn |
|---|---|---|---|---|
| Cắt | 0,125 × số chi tiết | 16 chi tiết (6N), 10 (2K) | 2 ÷ 16 = 0,125; 1,3 ÷ 10 = 0,13 | G41 |
| Đột | 8,5 + 1,25 × n | số cánh (khóa, bản lề, khe) | 6N: 16; 2K: 11 | G42 |
| Chấn | 4,0 + 0,3077 × nếp; nếp = 5k + 6 + 4n | 65 nếp (6N), 39 (2K) | 6N: 24; 2K: 16 | G43 |
| Hàn điểm | 6 + k | số khay | 6N: 13; 2K: 11 | G44 |
| Hàn MIG | 3,12 + 0,003085 × L | L = chiều dài mối quanh khay | 6N: 21 (L = 5.796); 2K: 16 (L = 4.175) | G45 |
| Mài | 8 × L ÷ 5.796 | cùng L | 2K: 5,8 (số cũ 6) | G45 |
| Sơn | 17 × S ÷ 4,698 | diện tích phôi | 2K: 15,6 (số cũ 16) | G46 |
| Lắp | 19 + 1,5 × n | số cánh | 6N: 28; 2K: 22 | G47 |
| Phosphat, lò | giữ 5 và 7,5 | mẻ cố định theo giỏ/xe | NguonLuc mục 1 | G48 |
| Đột 6V | 16 + hits ÷ 300 = 16 + 3.804 ÷ 300 = 28,7 | 3.804 nhát: cánh 6 × (14×11) + hông 2 × (18×80) | 400 lần/phút [31] × 75% | G49 |

Tải trạm không tính lại trong file này (cần chạy `mo_hinh_quy_mo.py`).


---

## 4. Giả định mới (G33 trở đi)

Mức nhạy: **Rất cao** / **Cao** / **Vừa** / **Thấp** (cùng thang NguonThamKhao mục B).

| # | Nội dung | Căn cứ | Mức nhạy |
|---|---|---|---|
| G33 | Quy tắc cỡ phôi: hông = (D + 42,6) × thân cao; lưng = (W + 36,4) × thân cao; khay = (W + 31,6) × (D + 45,4); cánh = cỡ thành phẩm + 27,6 (cánh ≤ 600) hoặc + 37,6 (cánh ≥ 900); thân cao = 1815 (1T: 1185) | 6N: 450+42,6 = 492,6; 378+36,4 = 414,4; 378+31,6 = 409,6; 450+45,4 = 495,4; 350+27,6 = 377,6. 2K: 457+42,6 = 499,6; 457+45,4 = 502,4; 350+37,6 = 387,6 (ND3). 1T thân 1185, hông 642,6 từ SanPham mục 5 | Vừa (thép ≈ 45–50% vật tư; 1% phôi ≈ 4.600 đ/tủ 6N) |
| G34 | Cỡ cánh: 4N 350×449; 3N 350×600; 1T 270×1180; 1K 350×1810 (= 1815 ÷ số ngăn − 4,5 cho nhiều ngăn) | SanPham_ChiTiet mục 2–7 (đã ghi "≈", cũng là G27); 2K 903 = 1815 ÷ 2 − 4,5 | Thấp |
| G35 | Số khay (nóc + đáy + vách/đợt): 6N, 6V 7; 4N 5; 3N 4; 2K 5; 1K 4 (2 đợt); 1T 3 (1 đợt) | SanPham: 4N "3 vách", 3N "vách 2 tấm", 2K "5 khay", 1K "2 đợt", 1T "1 đợt" [4] | Thấp |
| G36 | Bản lề: 2/cánh nếu cánh ≤ 600 mm; 3/cánh nếu ≥ 900 mm (1T 1180 → 3) | 6N 2/cánh, 2K 3/cánh (SanPham mục 6) | Thấp (3.500 đ/cái) |
| G37 | Đinh rút: 6/cánh (cánh thấp), 8/cánh (cánh cao) | `CANH-01` 6/cánh (36 ÷ 6); 2K 16 ÷ 2 = 8 (ND3) | Thấp |
| G38 | Suốt treo áo 12.000 đ/cái, mã mới `NVL-SUOTTREO`; 2K 2, 1K 1, 1T 1 thanh | `KichBan_Thang11.md` dòng 752 (380 × 12.000); số lượng theo [4]–[6]; chưa có báo giá thật | Thấp (24.000 đ/tủ 2K) |
| G39 | Bột sơn = 1,2 kg × S ÷ 4,698 m² | Kiểm bằng 2K: 1,2 × 4,324 ÷ 4,698 = 1,10 kg, khớp "~1,1 kg" ở ND3 | Thấp |
| G40 | Dây hàn = 0,03 kg × phút MIG ÷ 21 | `THAN-01` dùng 0,03 kg | Thấp (< 2.400 đ) |
| G41 | Phút cắt = 0,125 × số chi tiết | Bảng mục 3 | Thấp |
| G42 | Phút đột = 8,5 + 1,25 × số cánh | Hồi quy 6N, 2K | Vừa |
| G43 | Phút chấn = 4,0 + 0,3077 × nếp; nếp = 5 × khay + 6 + 4 × cánh | 6N 65 nếp (cánh 24 = 4 × 6 theo `du_lieu_xuong.py` dòng 201), 2K 39 nếp | Vừa |
| G44 | Phút hàn điểm = 6 + số khay | Hồi quy 6N, 2K | Cao (hàn điểm 87%) |
| G45 | Phút MIG = 3,12 + 0,003085 × L; mài = 8 × L ÷ 5.796 | Hồi quy 6N, 2K; L = khay × (W + D) là đại diện chiều dài mối hàn (chưa bóc từng mối) | **Rất cao** (MIG là nút thắt 92%) |
| G46 | Phút sơn = 17 × S ÷ 4,698 | Tỉ lệ diện tích; 2K ra 15,6 so 16 | Vừa (sơn 85%) |
| G47 | Phút lắp = 19 + 1,5 × số cánh | Hồi quy 6N, 2K | Cao (lắp 90%) |
| G48 | Phosphat 5 phút, lò 7,5 phút cho mọi mẫu | Mẻ cố định theo giỏ/xe (NguonLuc mục 1); 1T nhỏ hơn nên có thể thấp hơn | Thấp |
| G49 | 6V: lỗ thoi 10×20 mm, bước 20×20; vùng đột cánh 290×238, hông 370×1615; hiệu dụng 300 lần/phút (75% của 400) | Kiểu lỗ trên cánh và hông [7]; 400 lần/phút [31]; cỡ lỗ, bước, 75% do nhóm đặt | Vừa (đột 6V 16 → 28,7) |
| G50 | Mua thép theo phôi: 6V và mọi mẫu trả tiền cả phần đột bỏ, không thu phế liệu | G8 (giá phôi cắt đúng khổ) | Cao với 6V (≈ 100.000 đ/tủ) |
| G51 | Hệ số quy đổi đề xuất = trung bình tỉ lệ phút MIG, hàn điểm, lắp so 6N (ba nút thắt 87–92%) | G9 định nghĩa "tỉ lệ phút trạm chậm nhất"; chọn trung bình để không phụ thuộc một trạm | Cao |


---

## 5. Đối chiếu với số cũ

### 5.1. Vật tư

| Mẫu | Thép mua mới (kg) | Thép cũ (kg) | Vật tư mới (đ) | Vật tư cũ (đ, G7) | Lệch | Giải thích nếu > 10% |
|---|---|---|---|---|---|---|
| 6N | 22,57 | 22,57 | 1.055.577 | 1.055.544 | +0.0% |  |
| 4N | 20,54 | không có | 887.906 | 862.000 | +3.0% |  |
| 3N | 19,52 | không có | 804.382 | 764.000 | +5.3% |  |
| 6V | 22,57 | không có | 1.055.577 | 955.839 | +10.4% | Số cũ giả định phần đột giảm tiền thép; mua phôi cắt đúng khổ thì không giảm (G50). Còn lại 6V = 6N. |
| 1T | 14,12 | không có | 563.074 | 550.000 | +2.4% |  |
| 2K | 20,77 | 20,58 | 812.742 | 751.000 | +8.2% | <10%: số cũ dùng phôi 20,58 kg (từ thép tinh) và phụ kiện ước 279.636 đ; mới cộng suốt treo 24.000 đ và phụ kiện theo đơn giá nạp. |
| 1K | 19,72 | không có | 712.685 | 608.000 | +17.2% | Số cũ nội suy theo số cánh, bỏ sót 4 khay phôi + phôi cánh 1810 dài (3,44 kg/cánh, gần bằng 6 cánh 6N cộng lại: 3,55 kg) — thép 1K 19,7 kg gần 6N, chỉ ít hơn 2,9 kg. |

Ghi chú 1T: số cũ 550.000 đ là "thô"; số mới có phôi bóc (14,1 kg) nên lệch chỉ 2%. 4N, 3N lệch ≤ 5%: số cũ nội suy khá sát. 1K lệch lớn nhất (+17%): lý do ở bảng.

### 5.2. Hệ số quy đổi (tỉ lệ phút so 6N)

| Mẫu | MIG | Hàn điểm | Lắp | Trung bình (G51) | G9 cũ | Lệch (TB so cũ) | Giải thích nếu > 10% |
|---|---|---|---|---|---|---|---|
| 6N | 1,00 | 1,00 | 1,00 | **1,00** | 1,00 | +0% |  |
| 4N | 0,76 | 0,85 | 0,89 | **0,83** | 0,88 | -5% |  |
| 3N | 0,64 | 0,77 | 0,84 | **0,75** | 0,81 | -8% |  |
| 6V | 1,00 | 1,00 | 1,00 | **1,00** | 1,02 | -2% |  |
| 1T | 0,55 | 0,69 | 0,73 | **0,66** | 0,50 | +31% | Số cũ 0,50 là ước thô. Công thức cho 0,66 vì 1T vẫn có 3 khay, hông sâu 600 (mối hàn dài) và cánh cao 1180 phải chấn, lắp 20,5 phút. |
| 2K | 0,76 | 0,85 | 0,79 | **0,80** | 0,76 | +5% |  |
| 1K | 0,64 | 0,77 | 0,73 | **0,71** | 0,67 | +6% |  |

2K: trung bình 0,80 so 0,76 (+5%); số cũ 0,76 đúng bằng tỉ lệ MIG riêng. Nếu theo định nghĩa chỉ-MIG thì 4N 0,76 (cũ 0,88), 3N 0,64 (0,81), 1T 0,55 (0,50), 1K 0,64 (0,67).

### 5.3. Hệ quả lên lãi/tủ (chỉ để thấy nhạy, không thay số trong tài liệu)

Lãi = giá bán bình quân − vật tư − hệ số × 883.740 đ (SanPham mục 0).

| Mẫu | Giá bán | Lãi cũ | Lãi (vật tư mới, hệ số cũ) | Lãi (vật tư mới, hệ số G51) |
|---|---|---|---|---|
| 6N | 2.006.400 | 67.116 | 67.083 | 67.074 |
| 4N | 1.734.000 | 94.308 | 68.403 | 110.890 |
| 3N | 1.673.650 | 193.820 | 153.439 | 208.338 |
| 6V | 2.006.400 | 149.146 | 49.409 | 67.074 |
| 1T | 1.480.700 | 488.830 | 475.756 | 337.403 |
| 2K | 1.548.700 | 124.408 | 64.316 | 30.802 |
| 1K | 1.510.450 | 308.890 | 205.659 | 167.185 |

Đọc: với vật tư mới, 6V gần hòa vốn (lãi ≈ 49.000 đ) và 1K giảm từ +20,5% xuống 13,6% (hệ số cũ) hay 11,3% (hệ số G51); 1T vẫn cao nhưng chủ yếu do giá niêm yết, không do vật tư. Mọi kết luận lãi vẫn mỏng và nhạy với G1 (giá 85%/88%), nên chưa dùng để báo giá.
