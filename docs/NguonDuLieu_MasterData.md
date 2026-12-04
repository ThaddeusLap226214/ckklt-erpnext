# Nguồn dữ liệu nền (master data) — xưởng tủ locker

Mỗi số liệu dùng để nạp vào ERPNext đều ghi rõ **nguồn (URL)** hoặc **giả định + căn cứ**.
Trạng thái cột "Loại": **Nguồn** = lấy trực tiếp từ trang web · **Tính** = tính ra từ số có nguồn ·
**Giả định** = tự ước, cần tra thêm hoặc ghi rõ căn cứ trong báo cáo.

*Tra cứu ngày 2026-09-22. Chưa nạp vào hệ thống — Docker chưa cài xong.*

---

## 1. Sản phẩm tham chiếu

Chọn mẫu **Hòa Phát TU986** làm tham chiếu cho `LOCKER-6N`, vì nó khớp đúng cấu trúc BOM của
kế hoạch: **1 khoang, 6 ngăn xếp dọc** → cần 5 vách ngăn + nóc + đáy.

| Thông số | Giá trị | Loại | Nguồn |
|---|---|---|---|
| Kích thước (rộng × sâu × cao) | 378 × 450 × 1830 mm | Nguồn | [hoaphat.net — TU986](https://hoaphat.net/tu-locker-tu986.html) |
| Số ngăn / số cánh | 6 ngăn, 6 cánh | Nguồn | như trên |
| Độ dày thép | **0,6 mm** (chưa tính lớp sơn) | Nguồn | như trên |
| Hoàn thiện | Sơn tĩnh điện, màu ghi xám | Nguồn | như trên |
| Phụ kiện mỗi cánh | Khóa locker liền tay nắm + tai khóa móc; lỗ thông gió đột trên cánh | Nguồn | như trên |
| Chân đế | 4 chân cao su | Nguồn | [hoaphathcm.vn — mẫu 6 ngăn 2 khoang](https://hoaphathcm.vn/san-pham/tu-locker-6-ngan-2-khoang-645.html) |
| Giá bán tham chiếu | 2.280.000 đ/tủ (chưa VAT) | Nguồn | [hoaphat.net — TU986](https://hoaphat.net/tu-locker-tu986.html) |

**Điều chỉnh so với kế hoạch cũ:**
- Độ dày thép: kế hoạch ghi 0,7 và 0,8 mm → sửa thành **0,6 mm** cho cả thân và cánh, theo sản phẩm thật.
- **Bỏ vật tư "Lưới thông gió"**: sản phẩm thật dùng lỗ thông gió **đột trực tiếp trên cánh**, không có lưới rời.
- Thêm **tấm nóc + tấm đáy** vào cụm thân (kế hoạch cũ bỏ sót).

## 2. Thép tấm và định mức

> **Quyết định mới (20/10/2026) thay thế** — số đúng cho hiện trạng lấy theo `KienTrucHeThong/_cu/1_HienTrang_truoc-26-10/ChiTiet/02_SanPham_LOCKER-6N.md`
> mục 6, 9 (xếp phôi thật) và `HienTrang/06_MoHinh_QuyMo.md` mục ⑨b (giá sỉ). **ERPNext hiện chạy theo số cũ** ở bảng bên dưới
> (phôi cũ, định mức 24,4 kg/tủ, giá 22.500 đ/kg) — chưa nạp lại; số cũ giữ nguyên để đối chiếu với dữ liệu đã nạp.
>
> | Mục | Cũ (bên dưới, ERPNext đang dùng) | Mới (20/10) | Loại · căn cứ |
> |---|---|---|---|
> | Phôi tấm hông | 490 × 1830 | **492,6 × 1815** | Tính — 02 mục 9 (thân cao 1815 + chân 15; trừ bù chấn) |
> | Phôi tấm lưng | 418 × 1830 | **414,4 × 1815** | Tính — 02 mục 9 |
> | Phôi nóc / đáy / vách (chung một phôi "khay", ×7) | 418 × 490 | **409,6 × 495,4** | Tính — 02 mục 9 |
> | Phôi cánh (×6) | 380 × 310 (thành phẩm 350 × 280) | **377,6 × 325,6** (thành phẩm 350 × 298) | Tính — 02 mục 9 |
> | Thép nằm trong chi tiết / tủ | 18,80 kg thân + 6 × 0,555 kg cánh | **21,84 kg** (đã trừ lỗ, góc) | Tính — 02 mục 6.2 |
> | Hao hụt cắt | 10% (giả định) | **22,1% thép mua** (hệ số định mức 1,284) | Tính — xếp phôi thật trên tấm 1220 × 2440, 02 mục 6 |
> | **Định mức thép / tủ** | 24,4 kg ≈ 1,74 tấm | **2 tấm = 28,04 kg** (2 × 14,02) | Tính — 3 chi tiết dài 1815 mm rộng tổng 1399,6 mm > 1220 nên mỗi tủ chiếm 2 tấm (02 mục 6.1) |
> | Cách tách định mức | `THAN-01` 20,7 kg · `CANH-01` 0,61 kg | Tính cho **cả tủ** (cánh xếp chung tấm với lưng, khay — 02 mục 6.1) | 02 mục 6.1 |
> | Giá thép tấm SPCC 0,6 × 1220 × 2440 | 22.500 đ/kg (giá lẻ, chưa chở) | **22.300 đ/kg** — giá sỉ, **đã gồm cắt tấm + cước** | Tính — cuộn ~21.000 đ/kg [N11] + cắt tấm 300 đ/kg [N12] + chành xe TP.HCM → Đà Nẵng 1.000 đ/kg (khoảng 800–1.600 [N14], chọn 1.000: Giả định) — 06 mục ⑨b |
>
> `[Nn]` = nguồn mục 12 của `06_MoHinh_QuyMo.md`.

| Thông số | Giá trị | Loại | Căn cứ |
|---|---|---|---|
| Vật liệu | Thép tấm cán nguội SPCC (JIS G3141) | Nguồn | [dailysatthep.com](https://dailysatthep.com/gia-thep-tam-can-nguoi-spcc/) |
| Khổ tấm | 1220 × 2440 mm | Nguồn | khổ tiêu chuẩn, như trên |
| Khối lượng riêng thép | 7.850 kg/m³ | Nguồn | hằng số vật liệu |
| Khối lượng 1 tấm 0,6 mm | 1,22 × 2,44 × 0,0006 × 7.850 = **14,02 kg/tấm** | Tính | → hệ số quy đổi đơn vị (UOM conversion) Tấm → kg |
| Khối lượng theo diện tích | **4,71 kg/m²** | Tính | 0,0006 × 7.850 |
| Giá thép cán nguội | 18.500 – 27.000 đ/kg → chọn **22.500 đ/kg** | Nguồn (khoảng) + chọn giữa | [thepnd.com.vn](https://thepnd.com.vn/bang-bao-gia-thep-cuon-can-nguoi/), [theptam.net](https://theptam.net/thep-tam-08mm/) |

**Kích thước phôi phẳng (flat blank)** — *giả định mép gấp 20 mm mỗi cạnh cho thân, 15 mm cho cánh*:

```
THAN-01  Cụm thân                       phôi (mm)        m²/chi tiết   SL   m²       kg
├── Tấm hông                            490 × 1830       0,8967        2    1,7934   8,45
├── Tấm lưng                            418 × 1830       0,7649        1    0,7649   3,60
├── Tấm nóc + tấm đáy                   418 × 490        0,2048        2    0,4096   1,93
└── Vách ngăn                           418 × 490        0,2048        5    1,0240   4,82
                                                               Tổng thân:  3,9919   18,80 kg
CANH-01  Cánh cửa                       380 × 310        0,1178        1    0,1178   0,555 kg
```

| Định mức thép (có hao hụt cắt 10% — giả định) | Giá trị |
|---|---|
| `THAN-01` | 18,80 × 1,10 ≈ **20,7 kg** |
| `CANH-01` | 0,555 × 1,10 ≈ **0,61 kg** |
| Cả tủ | 20,7 + 6 × 0,61 ≈ **24,4 kg ≈ 1,74 tấm** |

## 3. Vật tư phụ

> **Quyết định mới (20/10/2026) thay thế** — định mức theo `KienTrucHeThong/_cu/1_HienTrang_truoc-26-10/ChiTiet/02_SanPham_LOCKER-6N.md` mục 7, 9; giá sỉ theo
> `HienTrang/06_MoHinh_QuyMo.md` mục ⑨b (mua ở mức 50 tủ/ngày ≈ 1.300 tủ/tháng). **ERPNext hiện chạy theo số cũ** ở bảng bên dưới — chưa nạp lại.
>
> | Vật tư | Cũ (bên dưới, ERPNext đang dùng) | Mới (20/10) | Loại · căn cứ |
> |---|---|---|---|
> | Dây hàn MIG 0,8 mm — định mức | 0,15 kg / thân | **0,03 kg / tủ** (giá giữ 78.000 đ/kg) | Tính — chỉ hàn đính 91 mối, phần lớn là hàn điểm (không tốn dây), 02 mục 7, 9 |
> | Khóa locker tay nắm — giá | 65.000 đ | **45.000 đ/bộ** (1/cánh) | Nguồn — [N27] khóa nội địa; nhập từ Trung Quốc về kho ≈ 54.400 đ nên không nhập (06 mục 9b.2) |
> | Bột sơn tĩnh điện — giá | 90.000 đ/kg | **70.000 đ/kg** (định mức giữ 1,2 kg/tủ; diện tích tính lại 9,27 m²) | Nguồn — [N23] "từ 70.000 đ/kg tùy số lượng"; diện tích: 02 mục 9 |
> | Bản lề cánh — loại, giá | 2/cánh, chưa có nguồn | **Bản lề âm**, 2/cánh, **3.500 đ/cái** | Giả định — đối chiếu bản lề lá 2.640–4.200 đ [N22] (hàng nội thất gỗ, chưa có giá đúng loại); loại bản lề: 02 mục 9 |
> | Chân đế cao su — giá | 4/tủ, chưa có nguồn | 4/tủ, chân cao su + vít M6, **5.000 đ/bộ** | Giả định — chân M6 Trung Quốc 0,10–0,20 USD [N21] |
> | Thùng carton 5 lớp (~40 × 47 × 188 cm) — giá | chưa có nguồn | **49.280 đ/thùng** (1/tủ) | Tính — 56.000 đ × 0,88 (bậc > 1.000 thùng rẻ hơn 11–14% [N25]) |
> | Tai khóa móc (cặp) — giá | (chưa có trong bảng) | **3.000 đ/cặp**, 1/cánh | Giả định, chưa có nguồn |
> | **Cộng vật tư / tủ** (thép tấm sỉ + mọi vật tư phụ) | — | **≈ 1.163.924 đ/tủ** | Tính — script `Project/scripts/2_MoHinh_DoanhNghiep/mo_hinh_quy_mo.py`, 06 mục 9b.1 |
>
> Danh sách đầy đủ vật tư của một tủ (đinh rút, nhãn tên, góc xốp, màng PE, tem…) ở 02 mục 7. `[Nn]` = nguồn mục 12 của 06.

| Vật tư | Định mức / tủ | Đơn giá | Loại | Nguồn / căn cứ |
|---|---|---|---|---|
| Khóa locker tay nắm | 1 / cánh | 60.000 – 70.000 đ → **65.000 đ** | Nguồn | [noithathoaphat.com](https://noithathoaphat.com/top-3-mau-o-khoa-tu-sat-van-phong-pho-bien-hien-nay) |
| Dây hàn MIG 0,8 mm | 0,15 kg / thân | 1.170.000 đ / cuộn 15 kg → **78.000 đ/kg** | Giá: Nguồn · định mức: **Giả định** | [ketnoitieudung.vn — Kim Tín GM-70S](https://www.ketnoitieudung.vn/cuon-day-han-mig-sat-08mm-kim-tin-gm-70s-15-kg_28788.html) |
| Bột sơn tĩnh điện | **1,2 kg** | 60.000 – 100.000 đ/kg → **90.000 đ/kg** | Tính + Nguồn | Diện tích sơn 2 mặt ≈ 9,4 m²; 8–12 m²/kg ([kccvietnam.com](https://kccvietnam.com/1kg-son-bot-tinh-dien-son-duoc-bao-nhieu-m2), [soncongnghieponline](https://www.soncongnghieponline.com.vn/blogs/son-bot-tinh-dien/bao-gia-son-tinh-dien)) → chọn 8 m²/kg |
| Bản lề cánh | 2 / cánh | **chưa có nguồn** | Giả định | Cần tra tiếp |
| Chân đế cao su | 4 / tủ | **chưa có nguồn** | Giả định | Cần tra tiếp |
| Thùng carton + xốp chèn | 1 / tủ | **chưa có nguồn** | Giả định | Cần tra tiếp |
| Khí CO₂ hàn | — | chưa có nguồn | — | Có thể bỏ, gộp vào chi phí giờ máy hàn |

## 4. Máy móc và chi phí giờ máy

| Thông số | Giá trị | Loại | Nguồn |
|---|---|---|---|
| Máy chấn CNC tham chiếu | Yawei PBA-110/3100: lực chấn 110 tấn, dài chấn 3100 mm, động cơ bơm chính **8,7 kW** | Nguồn | [yawei.vn](https://yawei.vn/product/may-chan-yawei-pba-110-3100/) |
| Giá điện sản xuất (cấp điện áp < 6 kV, giờ bình thường) | **1.987 đ/kWh** (giờ cao điểm 3.640 đ/kWh) | Nguồn | Quyết định 1279/QĐ-BCT — [luatvietnam.vn](https://luatvietnam.vn/linh-vuc-khac/muc-gia-dien-san-xuat-so-sanh-gia-dien-san-xuat-va-kinh-doanh-883-108399-article.html) |
| Lương tối thiểu vùng II (nội thành Đà Nẵng) 2026 | **4.730.000 đ/tháng ≈ 22.700 đ/giờ** | Nguồn | Nghị định 293/2025/NĐ-CP — [luatvietnam.vn](https://luatvietnam.vn/lao-dong-tien-luong/muc-luong-toi-thieu-vung-tai-thanh-pho-da-nang-nam-2026-562-105277-article.html) |
| Chi phí giờ máy (hour rate) từng trạm | **chưa tính** | — | = điện + khấu hao + lương thợ; cần giá máy và lương thực tế (lương tối thiểu chỉ là mức sàn) |
| Máy đột CNC, trạm hàn MIG, buồng sơn, lò sấy | **chưa tra** | — | Cần tra tiếp |
| Thời gian chuẩn từng công đoạn (phút/cái) | **chưa có nguồn** | Giả định | Số trong bài trình bày mục 5 là số minh họa |

## 5. Lịch làm việc 2026 (Holiday List)

Xưởng làm 1 ca 8 giờ, nghỉ Chủ nhật (giả định). Ngày nghỉ lễ năm 2026:

| Ngày | Dịp | Loại | Nguồn |
|---|---|---|---|
| 01/01/2026 (thứ Năm) | Tết Dương lịch | Nguồn | Bộ luật Lao động 2019, Điều 112 — [xaydungchinhsach.chinhphu.vn](https://xaydungchinhsach.chinhphu.vn/lich-nghi-tet-duong-lich-2026-119251225111725138.htm) |
| 16/02 – 20/02/2026 | Tết Nguyên đán (29 tháng Chạp → mùng 4 Tết) | Nguồn | Thông báo của Bộ Nội vụ — [hatinh.gov.vn](https://hatinh.gov.vn/vi/bai-viet/thong-bao-chi-tiet-lich-nghi-tet-nguyen-dan-nghi-quoc-khanh-nam-2026) |
| 27/04/2026 (thứ Hai) | Nghỉ bù Giỗ Tổ Hùng Vương (10/3 âm lịch = CN 26/4) | Nguồn | [thuvienphapluat.vn](https://thuvienphapluat.vn/phap-luat-doanh-nghiep/bai-viet/lich-nghi-10-3-nam-2026-lich-nghi-gio-to-hung-vuong-2026-theo-quy-dinh-19997.html) |
| 30/04 – 01/05/2026 | Giải phóng miền Nam, Quốc tế Lao động | Nguồn | [xaydungchinhsach.chinhphu.vn](https://xaydungchinhsach.chinhphu.vn/lich-nghi-le-gio-to-hung-vuong-30-4-1-5-quoc-khanh-2-9-nam-2026-119260222115822151.htm) |
| 01/09 – 02/09/2026 | Quốc khánh | Nguồn | [hatinh.gov.vn](https://hatinh.gov.vn/vi/bai-viet/thong-bao-chi-tiet-lich-nghi-tet-nguyen-dan-nghi-quoc-khanh-nam-2026) |

*Ghi chú: thông báo có nhắc đề xuất thêm "Ngày Văn hóa Việt Nam" — chưa rõ ngày, chưa đưa vào.*

## 6. Đối tác (tên chung chung, không dùng tên công ty thật)

| Loại | Tên dùng trong hệ thống |
|---|---|
| Nhà cung cấp (Supplier) | NCC Thép tấm A · NCC Phụ kiện B · NCC Sơn và vật tư hàn C · NCC Bao bì D |
| Khách hàng (Customer) | Khách hàng Trường THPT B (đơn 100 tủ cho kịch bản MRP) |

Lý do: dùng tên công ty thật làm đối tác là bịa ra quan hệ mua bán không có thật. **Giá** thì lấy từ nguồn thật như trên.

## 7. Còn phải tra trước khi nạp dữ liệu

Cập nhật 20/10/2026 — đánh dấu mục đã có số (ERPNext **chưa nạp lại** các số mới này):

1. Giá bản lề cánh tủ sắt, chân đế cao su, thùng carton 5 lớp cỡ ~40 × 47 × 188 cm.
   → **✔ Đã có giá (20/10):** bản lề âm 3.500 đ/cái (Giả định), chân 5.000 đ/bộ (Giả định), carton 49.280 đ/thùng (Tính) — mục 3 ở trên,
   `HienTrang/06_MoHinh_QuyMo.md` mục ⑨b. Bản lề và chân **vẫn chưa có báo giá đúng loại**.
2. Thông số máy đột CNC (turret punch — máy đột tháp xoay), máy hàn MIG, buồng sơn, lò sấy — công suất điện.
   → **✔ Đã có số** (theo bộ 11 trạm cũ): `HienTrang/04_MayMoc.md` mục 3, 6.
3. Giá máy để tính khấu hao, lương thợ cơ khí thực tế ở Đà Nẵng → chi phí giờ máy.
   → **✔ Đã có số:** giá máy, khấu hao, chi phí giờ máy (chưa gồm lương) `HienTrang/04_MayMoc.md` mục 6, 7; lương `HienTrang/07_ThuChi_Luong.md` mục 1.2
   (07 vẫn tính ở mức 510 tủ/tháng).
4. Thời gian chuẩn công đoạn (phút/cái) có căn cứ — hoặc ghi rõ là giả định và cách ước.
   → **Đã có số, vẫn là Giả định:** `HienTrang/03_CongDoan_LOCKER-6N.md` mục 3 (06 ghi phút thao tác là hoàn toàn giả định).
5. Thời gian chờ hàng (lead time) của thép và phụ kiện.
   → **Đã có số, phần lớn Giả định:** `HienTrang/05_VatTu_Kho.md` mục 1.4.

Đường dẫn `HienTrang/…` ở trên nay nằm trong `KienTrucHeThong/_cu/1_HienTrang_truoc-26-10/ChiTiet/` (bản cũ, chuyển 27/10). Bản hiện hành: `KienTrucHeThong/1_KhaoSat/BucTranh_DoanhNghiep/`.
