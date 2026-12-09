# K7 — Sản phẩm, giá thành & lãi đơn: từ nghiệp vụ đến DocType (bản 1, 09/11/2026 · chuyển khung chung 09/12/2026)

Khối đầu tiên làm theo trình tự thầy gợi ý: ① → ② → ③ → ④ → ⑤ (khung lý thuyết: `../0_KienThucNen/QuyTrinhNghiepVu_TinHocHoa_Module.md`).
Đầu vào: `../../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 4 (dòng K7) và 5.1 · `../../1-ho-so-doanh-nghiep/NhuCau.md` (yêu cầu 2.1, 2.3) ·
`../../1-ho-so-doanh-nghiep/BoChungTu/` (ND3, BH2, KT6, chỗ vướng V1, V7) · `../../1-ho-so-doanh-nghiep/BucTranh_DoanhNghiep/SanPham_ChiTiet.md`.
Tên DocType và trường ở bước ⑤ **đã đối chiếu mã nguồn** `repo/erpnext` tag v16.35.0, `repo/frappe` nhánh develop (09/11/2026).
Số liệu ví dụ đều là **Giả định** của mô hình doanh nghiệp (nhãn Gn ở `NguonThamKhao.md`), không phải số đo thật.

**Cách duyệt (Lập chốt 22/11):** Lập duyệt bước ① (✅ 09/11). Bước ②–⑤ Claude tự hoàn thành; chỉ trình Lập chỗ mâu thuẫn hoặc quyết định ảnh hưởng lớn về sau (mục 6).
Rà 22/11: thêm kế toán vào thông báo định mức mới (C1) · quyết vai trò kế toán · H2, H5 Claude quyết · H3 chuyển sang K6 · **H1, H4 chờ Lập**.

Vì sao K7 trước: K7 nằm ở tầng sản phẩm — ngay trên danh mục gốc (vật tư, trạm), dưới mọi chứng từ. Định mức (`BOM`) trỏ tới vật tư (`Item`)
và trạm (`Workstation`); lệnh sản xuất, báo giá, đơn bán đều trỏ ngược về mẫu tủ và định mức (đã kiểm các trường Link 09/11).

## Tóm tắt kết quả

| Bước | Có gì | Bằng chứng (kiểm cái gì) |
|---|---|---|
| ① Luồng khối | 5 chức năng con, sơ đồ nối, bảng nhận / giao với khối khác | Mục 1 — mỗi chức năng con qua phép thử "một việc · một vai trò · một kết quả" |
| ② Nghiệp vụ | Bảng bước cho 5 chức năng con | Mục 2 — ví dụ số chạy được: 6N lãi +67.116 đ/tủ; Đơn 3 −3,80 tr, hòa vốn 2,4% |
| ③ Tin học hóa + fit-gap | **Một bảng** 8 cột (việc con · bước · DocType · trường · duyệt · vai trò · mức) gộp ③ và ⑤ | Mục 3 — bản chi tiết cũ 09–23/11 ở mục 7 |
| ④ Luồng chứng từ | Sơ đồ chứng từ sinh chứng từ, 9 điểm nối | Mục 4 |
| Tiêu chí chấp nhận | 2 kịch bản số tính tay: (A) lãi dự kiến + phụ phí Đơn 3, (B) lãi thực Đơn 3 theo giá vốn xuất kho | Mục 5 |
| Chỗ hở | 6 chỗ bước sau làm lộ bước trước + quyết định 09/12 áp vào K7 | Mục 6 |


**Cập nhật 09/12/2026 (khung chung):** thêm mục 0 · dòng "Neo" ở ② · gộp ③ và ⑤ thành một bảng (mục 3, bản cũ ở mục 7) · mục 5 = tiêu chí chấp nhận · áp 6 quyết định mới (mục 6 cuối).
Thay đổi lớn nhất: **lãi thực (C5) tính theo giá vốn xuất kho thật** thay vì cộng vật tư lĩnh gắn dự án — chỗ phải đổi so với MVP 04/12 ở mục 6 và mục 4.

---

## 0. Vai trò trong hệ thống

K7 đứng ở tầng sản phẩm: giữ **định mức** của 7 mẫu tủ, tính **giá thành** (chuẩn và đầy đủ), đặt **giá bán theo kênh**, tính **lãi dự kiến** của đơn lớn/gấp trước khi nhận và **lãi thực** của đơn sau khi giao.
K7 không lập chứng từ mua, kho, bán — chỉ nhận số từ các khối đó để tính; không quyết thay giám đốc (chỉ đề xuất phụ phí hòa vốn, giám đốc chọn).

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | K1 Bán hàng | Doanh thu, chi phí bảo hành của đơn (lãi thực); yêu cầu đơn lớn/gấp, đơn đã ký |
| Nhận | K2 Sản xuất | Làm lại theo đơn (giờ thực theo đơn: hướng phát triển) |
| Nhận | K3 Kho | Giá vốn xuất kho của phiếu giao; làm lại / bảo hành gắn đơn; chuyến xe thuê (lãi thực) |
| Nhận | K4 Mua hàng | Giá mua gần nhất (đã gồm tiền chở thép — G8) |
| Nhận | K5 Máy | Chi phí giờ trạm (giá thành chuẩn) |
| Nhận | K6 Nhân sự | Lương theo trạm; tăng ca thực theo đơn |
| Nhận | K9 Đồng bộ MISA | Chi phí chung (khấu hao, điện, thuê, quản lý) |
| Giao | K1 Bán hàng | Bảng giá theo kênh; lãi dự kiến, phụ phí cho báo giá |
| Giao | K2 Sản xuất, K3 Kho | Định mức vật tư, công đoạn (ra lệnh, lĩnh vật tư) |
| Giao | K8 Báo cáo | Lãi từng đơn, giá thành từng mẫu |
| Giao | K10 Tài liệu | Bản vẽ, thông số mẫu tủ |

Khác mục 1.3 (bản ① 09/11): bỏ "doanh thu hóa đơn, tiền về" khỏi dòng Nhận K9 — doanh thu do K1 giao (hóa đơn nằm trong ERPNext, quyết H4), K9 chỉ giao chi phí chung; khớp K1 mục 0 và K9 mục 0.


## 1. ① Luồng tổng quát của khối

### 1.1. Chia chức năng con

Chia theo nguyên tắc file lý thuyết mục 3: dừng khi mỗi chức năng là **một việc, một vai trò làm, ra một kết quả rõ**.

Bảng đổi sang khung chung 09/12 (thêm cột giấy tờ, yêu cầu con; "Ai làm" chỉ giữ vai trò làm — người duyệt ghi ở ②). Nội dung 5 việc con giữ nguyên như Lập duyệt 09/11.

| Mã | Việc con | Ai làm | Giấy tờ | Yêu cầu con | Kết quả rõ | Khi nào |
|---|---|---|---|---|---|---|
| C1 | **Giữ định mức 7 mẫu có sẵn** (nạp một lần, sửa nhỏ; quản đốc chốt) | Kỹ thuật | ND3 | 5.1, 3.1 | Mẫu tủ có định mức vật tư + công đoạn đã chốt, có phiên bản | Nạp ban đầu · đổi phụ kiện, đổi hao hụt, sửa sai |
| C2 | **Tính giá thành chuẩn** (giám đốc xem) | Kế toán | KT6 | 2.1 | Giá thành chuẩn/tủ từng mẫu | Định mức đổi · giá thép đổi · chi phí chung đổi (đầu quý) |
| C3 | **Đặt giá bán theo kênh** | Giám đốc | — | 2.1 | Bảng giá niêm yết + mức giảm từng kênh | Đầu năm, khi giá thành đổi nhiều, khi đối thủ đổi giá |
| C4 | **Tính lãi dự kiến, phụ phí đơn lớn/gấp** (giám đốc duyệt ở K1.C4) | Kinh doanh | BH2 | 2.1 | Lãi dự kiến + phụ phí hòa vốn + phụ phí chọn, gắn vào báo giá | Mỗi yêu cầu đơn lớn/gấp (1–2/tuần) |
| C5 | **Tính lãi thực từng đơn** (giám đốc đọc) | Kế toán | — | 2.3 | Lãi thực so lãi dự kiến | Sau nghiệm thu đơn lớn/gấp; họp tháng |

**Phạm vi (Lập 09/11):** chỉ 7 mẫu đã có số liệu trong giả định doanh nghiệp. Thiết kế mẫu mới, sản phẩm khác (thông số, mẫu thử, kiểm thử, tính phôi)
thuộc **hướng phát triển** (`../../1-ho-so-doanh-nghiep/NhuCau.md` H2; slide 27/10 "tính phôi cho sản phẩm mới — để sau").

Kiểm phép thử: C2 và C3 tách vì **khác người, khác kết quả** (chi phí ≠ giá bán; kế toán ≠ giám đốc). C4 và C5 tách vì khác thời điểm (trước nhận / sau giao) và khác người.
Đơn thường (đơn lẻ, đại lý, đơn dự án hạn ≥ 3 tuần) **không qua C4** — báo giá theo bảng C3 là đủ (hiện trạng "Ổn", BoChungTu mục 4).

### 1.2. Sơ đồ nối các chức năng con

```
                 giá vật tư (K3 tồn, K4 mua) · chi phí chuyển đổi (lương K6, khấu hao/điện/thuê từ MISA qua K9)
                                     │
C1 Định mức ──định mức vật tư, phút/công đoạn──▶ C2 Giá thành chuẩn ──giá thành──▶ C3 Giá bán theo kênh
  │ (kỹ thuật)                                     (kế toán)                         (giám đốc)
  │                                                     │                                │ bảng giá
  ├──▶ K2 lệnh SX, K3 lĩnh vật tư, K10 bản vẽ           │                                ▼
  │                                                     └───────────────▶ C4 Lãi dự kiến ◀── K1 yêu cầu đơn lớn/gấp
  │                                                                       (KD lập, GĐ duyệt)
  │                                                     tăng ca dự kiến (K2/K6) · xe thuê (K3) · cước lô thép (K4)
  │                                                                              │ phụ phí → K1 báo giá → đơn
  ▼                                                                              ▼
                                                       C5 Lãi thực ◀── vật tư lĩnh theo đơn (K3) · tăng ca thực (K6)
                                                       (kế toán)        · xe thuê thực (K3/K4) · làm lại (K2) · bảo hành (K1)
                                                           │            · doanh thu, chi phí chung (K1 / MISA qua K9)
                                                           ▼
                                                     giám đốc: so lãi thực / dự kiến → chỉnh phụ phí lần sau (quay về C4)
```

### 1.3. Nhận gì, giao gì với khối khác

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | K3 Kho, K4 Mua | Giá vật tư (giá tồn hoặc giá mua gần nhất) |
| Nhận | K5 Máy | Trạm, năng lực, chi phí giờ máy |
| Nhận | K6 Nhân sự – lương | Lương theo trạm (vào chi phí chuyển đổi); tăng ca thực của đơn |
| Nhận | K9 Đồng bộ MISA | Chi phí chung (thuê, điện, khấu hao, quản lý) · doanh thu hóa đơn, tiền về |
| Nhận | K1 Bán hàng | Yêu cầu đơn lớn/gấp (mẫu, số lượng, hạn) · đơn đã ký · chi phí bảo hành |
| Giao | K1 Bán hàng | Bảng giá theo kênh · lãi dự kiến, phụ phí cho báo giá |
| Giao | K2 Sản xuất, K3 Kho | Định mức vật tư, công đoạn (để ra lệnh, lĩnh vật tư) |
| Giao | K8 Báo cáo | Lãi từng đơn, giá thành từng mẫu |
| Giao | K10 Tài liệu | Bản vẽ, thông số mẫu tủ (thợ tra) |

---

## 2. ② Quy trình nghiệp vụ từng chức năng con (làm cái gì — không phụ thuộc máy tính)

### C1 — Giữ định mức 7 mẫu có sẵn

**Neo:** dữ liệu nền mục 0 của `KichBan_Thang11.md` (ND3 — bản vẽ, định mức 7 mẫu có sẵn từ trước tháng 11) · **Trình bày**

| # | Ai | Làm gì | Vào | Ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Kỹ thuật | Lần đầu: ghi định mức 3 cấp (tủ → cụm → chi tiết → phôi) của 7 mẫu từ bản vẽ, bảng bóc chi tiết có sẵn | Bản vẽ, Excel định mức hiện có | Định mức 7 mẫu | 6N: 16 chi tiết, phôi 22,13 kg × 1,02 hao hụt ≈ 22,57 kg (sửa 09/12); 12 bản lề, 6 khóa (G7) |
| 2 | Kỹ thuật | Ghi công đoạn từng mẫu (cắt, đột, chấn, hàn, sơn, lắp) | Bản vẽ, máy | Bảng công đoạn | **Chưa bấm giờ thật** — phút 6N là giả định (đột 16 · chấn 24 · MIG 21…, G6); mẫu khác theo hệ số quy đổi |
| 3 | Kỹ thuật | Khi cần sửa nhỏ (đổi loại khóa, nhà cung cấp phụ kiện, tỷ lệ hao hụt, sửa sai): ghi bản sửa | Lý do sửa | Bản định mức mới (nháp) | **Không sửa bản cũ** — bản cũ giữ cho đơn đang làm dở |
| 4 | Quản đốc | Kiểm bản sửa với tủ thực tế, chốt | Bản nháp | Chốt / trả lại | Sai thì về bước 3 |
| 5 | Kỹ thuật | Báo quản đốc, thủ kho, KD, **kế toán** có bản mới | Bản đã chốt | Bản mới có hiệu lực từ lệnh sản xuất sau | Kế toán cần biết để tính lại giá thành (C2 làm lại "khi định mức đổi") — thêm 22/11 |

**Cập nhật 09/12 (C1 dùng `../../1-ho-so-doanh-nghiep/BucTranh_DoanhNghiep/DinhMuc_CongDoan_7Mau.md`, mục mở đầu, 1, 5.1, 5.3):**
- Bước 1: 6N thép mua **22,57 kg** = phôi 22,131 × 1,02 (mục 1 file đó; 21,84 là thép tinh sau trừ lỗ, không phải gốc).
- Vật tư/tủ mới (5.1): 6N 1.055.577 · 4N 887.906 · 3N 804.382 · 6V 1.055.577 (số cũ 955.839, +10,4%: mua phôi cắt đúng khổ nên đột lỗ không giảm tiền thép, G50) · 1T 563.074 · 2K 812.742 · 1K 712.685. Mọi số là **Giả định** (G33–G50), chưa nạp lại ERPNext.
- Phút công đoạn 7 mẫu (mục 3 file đó): hồi quy hai điểm 6N/2K (G41–G48) — **chưa bấm giờ**; 6V đột 28,7 phút (G49). Thay chữ "mẫu khác theo hệ số quy đổi" ở bước 2.
- **Lãi/tủ mới** (5.3, vật tư mới, hệ số G51; minh họa, chưa nạp): 6V 149.146 → **67.074** · 2K 124.408 → **30.802** · 1K 308.890 → 167.185 · 1T 488.830 → 337.403 · 4N 94.308 → 110.890 · 3N 193.820 → 208.338. **Giá bán giữ nguyên** (Claude quyết 09/12); 6V và 2K lãi mỏng nhất — kiểm khi nạp lại.
- Hệ số G51 (2K 0,80) khác G9 (2K 0,76); file đó ghi "chưa thay G9". Với H1 phương án C hệ số không nhập nữa (tự ra từ phút × giờ trạm), nên số cuối lấy từ máy sau nạp lại phút 7 mẫu.

### C2 — Tính giá thành chuẩn

**Neo:** đầu quý (KT6, tính lại giá thành khi định mức hoặc giá thép đổi; kịch bản ⑨ cuối quý 28/12) · **Trình bày**

| # | Ai | Làm gì | Vào | Ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Kế toán | Tính vật tư/tủ = Σ (lượng từng món trong định mức × đơn giá món đó) | Định mức C1, giá thép, giá từng phụ kiện | Vật tư/tủ | 6N: thép 22,57 kg × 22.900 ≈ 517 nghìn · khóa 6 × 45.000 = 270 nghìn · bản lề 12 × 3.500–5.000 · bột sơn ~70 nghìn · chân, dây hàn, carton → **1.055.544 đ** (G7, G8) |
| 2 | Kế toán | Tính chi phí chuyển đổi/tủ = (tổng chi phí tháng ngoài vật tư ÷ số tủ quy đổi 6N xưởng làm được/tháng) × hệ số mẫu | Chi phí tháng: lương trực tiếp 372,7 · gián tiếp 306,6 · thuê 183,6 · khấu hao 88,7 · điện 68,5 · gas 37,4 · bảo trì 18,0 · bán hàng 61,7 · khác 11,7 = **1.148,9 tr** | Chuyển đổi/tủ | ÷ **1.300 tủ/tháng** (năng lực 50 tủ quy đổi/ngày × 26 ngày) = **883.740 đ** × hệ số (6N = 1,00; 2K 0,76 — theo thời gian chiếm trạm hàn MIG, trạm chậm nhất) (G9; chạy lại `scripts/2_MoHinh_DoanhNghiep/lai_tung_mau.py` 09/11). Chia theo **năng lực**, không theo số bán — tháng làm ít thì chi phí thật/tủ cao hơn |
| 3 | Kế toán | Cộng → giá thành chuẩn; gửi giám đốc | 1 + 2 | Bảng giá thành chuẩn 7 mẫu | 6N: 1.055.544 + 883.740 = **1.939.284 đ** |
| 4 | Giám đốc | Xem; giá thành đổi nhiều thì sang C3 | Bảng giá thành | — | Ngoại lệ: giá thép biến động mạnh giữa quý → tính lại ngay |

**Cập nhật 09/12:** trong máy, 6N = vật tư 1.055.554 + chuyển đổi tại xưởng 431.991 = **giá thành sản xuất 1.487.544**; + ngoài sản xuất 248.357 + công suất chưa dùng 203.629 = **giá thành đầy đủ 1.939.530** (đo thật 04/12, `../../4-trien-khai/BAO-CAO-LuongMVP.md`). Thiết kế ở trên ra 1.939.284 (lệch 246 do làm tròn khi nạp). **K1 dùng 1.939.530** cho kịch bản chấp nhận.

### C3 — Đặt giá bán theo kênh

**Neo:** bảng giá kênh ở mục 0 kịch bản (G1–G3); giám đốc mở bảng ngày ⑦ 17/11 13:00 · **Trình bày** hoặc **Demo** (bảng giá – lãi mẫu × kênh)

| # | Ai | Làm gì | Vào | Ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Giám đốc | Đặt giá niêm yết từng mẫu | Giá thành chuẩn, giá đối thủ (Hòa Phát) | Niêm yết | ≈ 94% niêm yết Hòa Phát (G2) |
| 2 | Giám đốc | Đặt mức giảm từng kênh | Niêm yết | Bảng giảm | Lẻ ~4% · đại lý 16% · dự án 10% (G3) |
| 3 | Giám đốc | Kiểm lãi/tủ bình quân không âm | Giá thành, giá bán bình quân | Bảng giá – lãi theo mẫu × kênh | 6N bình quân 2.006.400 − 1.939.284 = **+67.116 đ (3,3%)** — vì vậy 6N nâng lên 88% |
| 4 | Giám đốc | Gửi bảng giá cho KD | Bảng giá | KD báo giá đơn thường không phải hỏi | Ngoại lệ có chủ đích: đại lý 6N giá 1.873.200 − giá thành 1.939.284 = **−66 nghìn/tủ** sau khi gánh chi phí cố định chia đều; nhưng làm thêm tủ đó chỉ tốn thêm thật ~vật tư 1.055.544 → mỗi tủ **góp ~817 nghìn** trả tiền thuê, lương (khoản phải trả dù bán hay không) → vẫn bán, **khi xưởng còn chỗ trống** |

### C4 — Tính lãi dự kiến, phụ phí đơn lớn/gấp

**Neo:** ngày ⑦ 17/11 13:00 (Đơn 3: giám đốc cộng phụ phí ~12%) · **Demo**

| # | Ai | Làm gì | Vào | Ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | KD | Nhận yêu cầu, xác định là đơn gấp | Yêu cầu khách (mẫu, SL, hạn) · phần năng lực còn trống tới hạn (kế hoạch tuần K2) | Có / không qua C4 | **Quy tắc (Lập chốt 09/11, theo nguyên tắc, không theo con số cố định):** đơn gấp = hạn < 3 tuần **và** số lượng vượt phần năng lực còn trống tới ngày giao — tức muốn kịp hạn phải tăng ca / thuê xe / chen kế hoạch. Đơn nhỏ vừa phần trống (ví dụ 10 tủ) không gấp |
| 2 | KD | Lấy lãi theo bảng: (giá kênh − giá thành chuẩn) × SL | Bảng C2, C3 | Lãi theo bảng | Đơn 3 (80 tủ 6N, dự án, hạn 2 tuần): +3,3% |
| 3 | KD (hỏi quản đốc, thủ kho) | Cộng **mọi chi phí phát sinh lường trước được**, theo một danh mục cố định: tăng ca · xe thuê · cước lô thép nhỏ · (khoản khác giám đốc thêm vào danh mục) | Kế hoạch tuần (K2), lịch xe (K3), báo giá thép (K4) | Lãi dự kiến không phụ phí | Đơn 3: tăng ca 3.040.000 + xe thuê 6.000.000 → **−3,80 tr**. Danh mục cố định là để chặn lỗi hiện trạng: Đơn 2 tính tay sót cước lô thép, xe thuê (V1) |
| 4 | Máy tính được (công thức cố định) | Phụ phí hòa vốn = lỗ ÷ doanh thu | Bước 3 | % hòa vốn | Đơn 3: 3,80 ÷ 160,56 tr = **2,4%** |
| 5 | Giám đốc | Chọn phụ phí ≥ hòa vốn, duyệt | Bước 3–4, quan hệ khách | Phụ phí chọn, lãi dự kiến cuối | Đơn 3: 12% → **+15,47 tr (8,6%)**. Hiện chọn theo kinh nghiệm — nay có số hòa vốn làm sàn |
| 6 | KD | Ghi phụ phí vào báo giá gửi khách | Bước 5 | Báo giá (K1) | Khách không nhận → hạ phụ phí (không dưới hòa vốn) hoặc đổi hạn |

**Cập nhật 09/12:** các số Đơn 3 ở bảng trên lấy từ kịch bản gốc (chi phí chuyển đổi 885.910 → −3,80 tr; 2,4%; +15,47 tr). Theo giá thành đầy đủ trong máy 1.939.530 số hiện hành là **−3.642.400 · 2,27% · +15.624.800** (mục 5, kịch bản A; khớp K1).

### C5 — Tính lãi thực từng đơn

**Neo:** sau giao Đơn 3 01–02/12, kế toán đọc lãi thực trong họp tháng ⑧ (30/11 → 15/12) · **Demo**

Vì sao vẫn cần sau khi C4 đã tính đủ những gì lường trước được (Lập 09/11): C4 dùng số **dự kiến** để **quyết định** nhận đơn và phụ phí;
C5 dùng số **thật** để bắt phần **không lường trước được** (máy hỏng phải làm lại, tăng ca thực nhiều hơn, giá lô thép thật khác, xe phát sinh, bảo hành)
và để kiểm C4 ước có đúng không — chênh lệch quay về chỉnh danh mục, mức phụ phí của C4 lần sau.

| # | Ai | Làm gì | Vào | Ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Kế toán | Gom doanh thu đơn (đã hóa đơn) | Đơn, hóa đơn | Doanh thu | Hóa đơn ở MISA (meInvoice) |
| 2 | Kế toán | Gom chi phí trực tiếp: vật tư lĩnh **theo đơn**, tăng ca, xe thuê, cước, làm lại, bảo hành | Phiếu lĩnh (K3), tăng ca (K6), chuyến xe (K3), báo hỏng (K2) | Chi phí trực tiếp | Hiện phiếu lĩnh ghi theo lệnh tuần, **không theo đơn** (V7) → yêu cầu 2.2 phải xong trước |
| 3 | Kế toán | Cộng chi phí chuyển đổi chuẩn (theo hệ số × số tủ) | C2 | Chi phí chuyển đổi đơn | Không đợi khóa sổ quý |
| 4 | Kế toán | Lãi thực = 1 − 2 − 3; so với lãi dự kiến C4 | 1–3, C4 | Lãi thực, chênh lệch | Đơn 2 nghiệm thu 05/12 → có lãi thực trong tuần (yêu cầu 2.3) |
| 5 | Giám đốc | Xem chênh lệch, chỉnh mức phụ phí cho lần sau | Bước 4 | Kinh nghiệm thành số | — |

**Thay bởi (Lập/Claude 09/12) — cách tính lãi thực:** bước 2–4 ở trên viết theo kiểu "cộng vật tư lĩnh theo đơn"; nay lãi thực tính theo **giá vốn xuất kho thật**, vì đơn lấy từ kho không có lệnh gắn đơn (K2 mục 6, M2):

| # | Ai | Làm gì | Vào | Ra | Quy tắc |
|---|---|---|---|---|---|
| 1 | Kế toán | Lấy doanh thu và giá vốn của đơn từ báo cáo có sẵn `Gross Profit`, nhóm theo dự án | Hóa đơn bán, phiếu giao | Doanh thu, giá vốn xuất kho | Giá vốn tủ = giá tồn lúc xuất ở phiếu giao (vật tư + chuyển đổi tại xưởng); không cộng vật tư lĩnh lần nữa |
| 2 | Kế toán | Trừ chi phí phát sinh **riêng của đơn** ghi vào hồ sơ lãi đơn | Hóa đơn xe thuê, cước (gắn dự án) · tăng ca (K6) · làm lại (K2) · bảo hành (K1) | Chi phí riêng của đơn | **Mỗi chi phí đúng một đường**: vật tư sản xuất → giá vốn; dịch vụ → hóa đơn mua gắn dự án; thép mua **không** gắn dự án ở chứng từ mua (K4 mục 6) |
| 3 | Kế toán | Trừ chi phí ngoài sản xuất và công suất chưa dùng | Giá thành đầy đủ (C2) | Lãi thực | 248.357 + 203.629 đ/tủ × SL (chuẩn, không phải chi phí thật của tháng) |
| 4 | Giám đốc | So lãi thực với lãi dự kiến C4, chỉnh phụ phí lần sau | Bước 3, C4 | Chênh lệch | Chênh = phần không lường trước (xe thêm, tăng ca thêm, làm lại, bảo hành) |

---

## 3. ③ Quy trình tin học hóa + ánh xạ DocType (gộp ③ và ⑤)

Gộp bảng bước tin học hóa (cũ mục 3) với ánh xạ DocType (cũ mục 5) thành **một bảng**; bản chi tiết 09–23/11 giữ ở mục 7. `Mức` = mức cao nhất bước đó cần (Có sẵn → Thêm trường → Cấu hình → Code).
`[đã dựng 04/12]` = MVP đã có (`../../4-trien-khai/03-anh-xa-doctype.md`) · `[mới]` = chưa dựng · `[đổi]` = MVP phải sửa theo quyết định 09/12 (mục 6 cuối). Tên DocType và trường đã đối chiếu mã nguồn v16.35.0 (tên bắt đầu `ckklt_` là Custom Field của app riêng).

| Việc con | # | Bước trên hệ thống | DocType | Trường / kiểm tra | Trạng thái / duyệt | Vai trò | Mức |
|---|---|---|---|---|---|---|---|
| C1 | 1 | Kỹ thuật tạo mẫu tủ (mã, tên, nhóm, ĐVT, ảnh) | `Item` | `item_code`, `item_name`, `item_group`, `stock_uom`, `is_stock_item`, `default_bom` | Lưu thường | Kỹ thuật | Có sẵn |
| C1 | 2 | Thêm kích thước, độ dày, làm sẵn/theo đơn trên mẫu tủ | `Custom Field` | Trên `Item`: 3 ô `ckklt_kich_thuoc` (Data), `ckklt_do_day_thep` (Float), `ckklt_hinh_thuc_sx` (Select: Làm sẵn / Theo đơn) [đã dựng 09/12] | — | Kỹ thuật | Thêm trường |
| C1 | 3 | Ghi định mức 3 cấp: dòng vật tư, dòng cụm con trỏ định mức cấp dưới; máy tự nổ ra tổng vật tư/tủ. 7 mẫu theo `DinhMuc_CongDoan_7Mau.md` | `BOM`, `BOM Item`, `BOM Explosion Item` | `item`, `quantity`, `bom_no`; bắt buộc mã, SL [đã dựng 04/12: 6N] | Nháp | Kỹ thuật | Có sẵn |
| C1 | 4 | Ghi công đoạn từng mẫu (trạm, phút); máy tính chi phí công đoạn = phút × giờ trạm | `BOM Operation` | `with_operations`, `operation`, `workstation`, `time_in_mins`, `hour_rate`. Phút 7 mẫu = Giả định (G41–G49); phiếu công đoạn chỉ ghi SL nên phút **không** tự chỉnh theo giờ thật (hướng phát triển). **(Sửa 09/12 khi dựng, K2 L3:** BOM có chia lô thì `time_in_mins` là phút của **một lô**, phút mỗi tủ = `time_in_mins` ÷ `batch_size`; đủ 7 mẫu, 1K lô 12 là Giả định K7.) | Nháp | Kỹ thuật | Có sẵn |
| C1 | 5 | Sửa nhỏ: tạo bản mới từ bản đang dùng, ghi lý do; bản cũ giữ cho đơn đang làm dở | `BOM` | `amended_from`, `is_default`, `is_active`; bản cũ không sửa được | Nháp → Đã gửi (Submit) → Hủy | Kỹ thuật | Có sẵn |
| C1 | 6 | Chỉ quản đốc chốt: bỏ quyền Gửi của `Manufacturing User`, giữ cho quản đốc | `Custom DocPerm` | Quyền Gửi (submit) của `BOM` theo vai trò [đã dựng 09/12: chép quyền chuẩn của 2 vai trò sang Custom DocPerm, tắt Gửi và Hủy của `Manufacturing User`; `giamdoc@` có `Manufacturing User` nên cũng chỉ viết nháp] | Nháp → **Đã chốt** | Quản đốc | Cấu hình |
| C1 | 7 | Báo quản đốc, thủ kho, KD, kế toán có định mức mới | `Notification` | Sự kiện Gửi trên `BOM` [đã dựng 09/12: "CKKLT Định mức mới có hiệu lực" → quản đốc, thủ kho, KD, kế toán giá thành] | — | Máy | Cấu hình |
| C2 | 1 | Giá vật tư trên định mức lấy theo giá tồn / giá mua gần nhất | `BOM` | `rm_cost_as_per`, `raw_material_cost` | — | Máy | Có sẵn |
| C2 | 2 | Chi phí chuyển đổi tại xưởng = Σ (phút × giờ trạm); giờ trạm dựng từ các khoản chi phí của trạm (H1-C) | `Workstation`, `Workstation Cost` | `hour_rate`, `operating_component`, `operating_cost` [đã dựng 04/12] | — | Máy | Có sẵn |
| C2 | 3 | Giá thành sản xuất = vật tư + chuyển đổi (giá trị tủ trong kho): 6N **1.487.544** | `BOM` | `total_cost` = `raw_material_cost` + `operating_cost` | — | Máy | Có sẵn |
| C2 | 4 | **Giá thành đầy đủ** = sản xuất + ngoài sản xuất 248.357 + công suất chưa dùng 203.629 = **1.939.530** (không vào giá tồn kho) | `Item` | `ckklt_phu_phi_ngoai_sx`, `ckklt_phu_phi_cong_suat` (nhập) · `ckklt_gia_thanh_san_xuat`, `ckklt_gia_thanh_day_du` (chỉ đọc) [đã dựng 04/12; **09/12 khi dựng:** phụ phí cho đủ 7 mẫu = hệ số phút × phụ phí 6N, hệ số = tổng phút công đoạn tủ ÷ tổng phút 6N (141,5), phụ phí công suất trừ chi phí chuyển đổi trong BOM — `k7_du_lieu.py`; 1K phải dựng thêm BOM] | — | Kế toán | Code |
| C2 | 5 | Kế toán bấm cập nhật giá thành hàng loạt khi giá thép / chi phí chung đổi | `BOM Update Tool` | Vai trò "CKKLT Kế toán giá thành". **(Sửa 09/12 khi dựng, đã kiểm:** công cụ **không** cần quyền ghi `BOM`; cần Custom DocPerm cho `BOM Update Tool` (đọc, ghi, tạo) và `BOM Update Log` (thêm Gửi), kèm đọc `BOM`. Mặc định chỉ `Manufacturing Manager` có quyền công cụ. ERPNext chạy mỗi tầng định mức chờ lịch 15 phút nên 2 tầng (thân, cánh rồi tủ) mất ~30 phút; `Item` cập nhật giá thành khi scheduler hằng ngày chạy `cap_nhat_tat_ca`. **(Sửa 09/12 khi dựng) Giá thành chuẩn không theo giá tồn:** `rm_cost_as_per` = `Price List` (`Standard Buying`) cho mọi BOM, mặc định cho BOM mới (Property Setter CKKLT). Lý do: `Valuation Rate` lấy trung bình `Bin` mọi kho nên `Repost Item Valuation` đang chờ / kho thử làm giá thành tụt 31–40% khi bấm — xem `trien-khai.md` L13. Giá mua đổi thì sửa `Item Price` trước rồi bấm công cụ.) | Chỉ vai trò đó được chạy | Kế toán | Cấu hình |
| C2 | 6 | Báo cáo giá thành 7 mẫu cho giám đốc xem | `Report` | Query Report "CKKLT Giá thành 7 mẫu" trên `Item` + `BOM Explosion Item` (không dùng `BOM Stock Analysis` — không gọn) [đã dựng 09/12] | Chỉ đọc | Giám đốc | Code |
| C3 | 1 | Giám đốc đặt giá niêm yết, ngày hiệu lực | `Price List`, `Item Price` | `price_list_rate`, `valid_from`; bảng bán "Niêm yết" [đã dựng 04/12] | Chỉ giám đốc sửa | Giám đốc | Có sẵn |
| C3 | 2 | Đặt mức giảm theo kênh: đại lý 16%, dự án 10%; **lẻ −4% chỉ khi ≥ 5 tủ** (G52), dưới 5 tủ giá niêm yết | `Customer Group`, `Pricing Rule` | `apply_on`, `customer_group`, `rate_or_discount`, `discount_percentage`; lẻ thêm `min_qty` = 5 [đổi: MVP giảm 4% mọi đơn lẻ] | Chỉ giám đốc sửa | Giám đốc | Cấu hình |
| C3 | 3 | Báo cáo giá – lãi mẫu × kênh | `Report` | Query Report "CKKLT Giá và lãi theo kênh" `Item Price` × `Pricing Rule` × `Item.ckklt_gia_thanh_day_du` [đã dựng 09/12; 4 cột giá và 4 cột lãi/tủ: lẻ dưới 5, lẻ từ 5, đại lý, dự án] | Chỉ đọc | Giám đốc | Code |
| C3 | 4 | Báo giá chọn khách → tự áp bảng giá và mức giảm của nhóm khách | `Quotation` | `default_price_list` của `Customer Group` [đã dựng 04/12] | KD không sửa mức giảm | Máy | Có sẵn |
| C4 | 1 | Đánh dấu đơn lớn/gấp (hạn < 3 tuần **và** vượt phần năng lực trống) | `Quotation` | `ckklt_don_gap`, `ckklt_ngay_giao_hua` [đã dựng 04/12]; tick tay, tự xét chờ báo cáo phần trống của K2 | Nháp | Kinh doanh | Thêm trường |
| C4 | 2 | Lãi theo bảng = (giá sau giảm − giá thành đầy đủ) × SL; **không** dùng `gross_profit` có sẵn (giá tồn, H2) | `Quotation` | `ckklt_gia_von_day_du`, `ckklt_lai_theo_bang` (chỉ đọc) [đã dựng 04/12] | — | Máy | Code |
| C4 | 3 | KD nhập chi phí phát sinh lường trước (tăng ca, xe thuê, cước lô thép; nhập 0 nếu không có) | `Quotation` | `ckklt_cp_tang_ca`, `ckklt_cp_xe_thue`, `ckklt_cp_cuoc_thep` [đã dựng 04/12] | Bắt buộc khi đơn gấp | Kinh doanh | Thêm trường |
| C4 | 4 | Máy tính lãi không phụ phí và phụ phí hòa vốn % | `Quotation` | `ckklt_lai_khong_phu_phi`, `ckklt_hoa_von_pct` (chỉ đọc) [đã dựng 04/12] | — | Máy | Code |
| C4 | 5 | Giám đốc nhập phụ phí chọn; chặn Duyệt nếu phụ phí < hòa vốn mà không có lý do; phụ phí hiện thành **một dòng** `PHU-PHI-DON-GAP` | `Quotation`, `Workflow` | `ckklt_phu_phi_pct`, `ckklt_ly_do_duoi_hoa_von`, `ckklt_lai_du_kien` [đã dựng 04/12]; điều kiện `condition` chỉ bắt duyệt khi đơn gấp | Nháp → Chờ giám đốc duyệt → Đã duyệt | Giám đốc | Code |
| C4 | 6 | KD gửi báo giá đã duyệt cho khách | `Quotation` | Chỉ gửi khi Đã duyệt | Đã duyệt → Đã gửi | Kinh doanh | Cấu hình |
| C5 | 1 | Chốt đơn dự án / đơn gấp → **tự tạo hồ sơ lãi đơn** (hook; MVP 04/12 tạo bằng script; K1 Đ7) | `Project`, `Sales Order` | `sales_order`, `project`, `estimated_costing` | — | Máy | Code |
| C5 | 2 | Xe thuê (cước chở thép đã nằm trong giá thép — sửa 09/12): hóa đơn mua dịch vụ gắn dự án của đơn. Thép mua **không** gắn dự án ở chứng từ mua | `Purchase Invoice Item` | `project` → `Project.total_purchase_cost` [đổi: MVP gắn dự án ở đơn mua / phiếu nhập thép — K4 mục 6] | — | Kế toán | Có sẵn |
| C5 | 3 | Tăng ca thực của đơn (nguồn K6, H3) | `Timesheet`, `Activity Type` | `project` trên dòng chấm giờ → `Project.total_costing_amount` (MVP: 100.000 đ/giờ tạm; kịch bản 76.000) | — | Kế toán | Có sẵn |
| C5 | 4 | Làm lại, bảo hành: vật tư lĩnh thêm ngoài lệnh ghi phiếu kho xuất gắn dự án của đơn gốc | `Stock Entry` | `project` (loại xuất kho, không thuộc lệnh sản xuất) → `Project.total_consumed_material_cost`. **(Sửa 09/12 khi dựng:** ô `project` có sẵn trên phiếu `Material Issue`, không cần cấu hình thêm; báo cáo Lãi đơn cộng thẳng `Stock Entry.total_outgoing_value` của phiếu `Material Issue` gắn dự án, không đọc `Project.total_consumed_material_cost`.) | — | Thủ kho | Có sẵn |
| C5 | 5 | Doanh thu của đơn: hóa đơn bán tạo từ phiếu giao, dòng hàng mang dự án | `Sales Invoice` | `project`, `update_stock`, `ckklt_so_hoa_don_misa` [đã dựng 04/12] | Submit | Kế toán | Có sẵn |
| C5 | 6 | **Giá vốn xuất kho thật** của đơn: báo cáo có sẵn `Gross Profit` nhóm theo dự án, giá vốn từ phiếu giao (`gross_profit.py` 849–876) | `Delivery Note`, `Report` | `dn_detail`; vật tư lĩnh **không** đi qua `Project` nữa [đổi] | Chỉ đọc | Kế toán | Có sẵn |
| C5 | 7 | Báo cáo **Lãi đơn**: lãi thực = doanh thu − giá vốn xuất kho − chi phí riêng của đơn − (ngoài SX + công suất chưa dùng) × SL; so lãi dự kiến của báo giá nguồn | `Report` | Cột: doanh thu, giá vốn, chi phí đơn, làm lại, phụ phí chuẩn, `ckklt_lai_du_kien`, chênh [đổi: MVP lấy vật tư + chuyển đổi từ `Project`]. **(Sửa 09/12 khi dựng:** Script Report trong app (`apps/ckklt/ckklt/ckklt/report/lãi_đơn`), gọi chính báo cáo `Gross Profit` nhóm theo Project để lấy doanh thu và giá vốn rồi cộng xe thuê (`Purchase Invoice Item.project`), tăng ca (`Timesheet Detail.project`), làm lại (`Stock Entry`), 2 phụ phí chuẩn; 14 cột, gom một lần mở; bỏ Query Report cũ.) | Giám đốc, kế toán xem | Kế toán | Code |


---

## 4. ④ Luồng chứng từ của khối

```
[Mẫu tủ] ──1:n──▶ [Định mức vN] ──nổ 3 cấp──▶ [Định mức cụm, phôi] ──trỏ──▶ [Vật tư] (K3)
   │                 │   └── công đoạn ──trỏ──▶ [Trạm] (K5) ── chi phí giờ ◀── lương (K6), chi phí chung (K9)
   │                 └── giá thành chuẩn (tự tính trên định mức)
   └──▶ [Giá niêm yết] + [Quy tắc giảm theo nhóm khách] (K1: nhóm khách)
                 │
(K1) [Báo giá] ──đơn lớn/gấp──▶ phần tính lãi dự kiến (trên báo giá) ──duyệt──▶ [Báo giá đã duyệt]
                                                                                   │ khách đồng ý
                                                                                   ▼
(K1) [Đơn bán] ──hook tự mở (đơn dự án / gấp)──▶ [Hồ sơ lãi đơn] (chỉ gom chi phí RIÊNG của đơn)
        │                                              ▲  ▲  ▲
        │            [Hóa đơn mua xe thuê, cước] (K4)  │  │  └ [Làm lại, bảo hành] (K2, K1: phiếu kho gắn dự án)
        │            [Tăng ca] (K6) ────────────────────┘  │
        │                                                  │
        └─▶ [Phiếu giao] (K3) ──giá vốn xuất kho──▶ [Hóa đơn bán] (K1; số MISA từ K9) ──▶ báo cáo Gross Profit theo dự án
                                                           │
                    [Phụ phí ngoài SX + công suất chưa dùng] = SL × giá thành đầy đủ (C2) ──┤
                                                           ▼
                       Lãi thực ── so ── lãi dự kiến ──▶ K8 Báo cáo
```

**Chỗ máy tự chuyển tiếp:** nổ định mức 3 cấp · giá vật tư → giá thành · nhóm khách → giá và mức giảm trên báo giá · đơn → hồ sơ lãi đơn (hook) ·
phiếu giao → giá vốn xuất kho → lãi thực · chi phí riêng gắn hồ sơ → lãi thực.
**Sửa 09/12:** bỏ chiều "lệnh SX mang mã hồ sơ xuống phiếu lĩnh" — vật tư sản xuất đi **một đường** là giá vốn (giá tồn của tủ); hồ sơ lãi đơn không cộng vật tư lĩnh nữa, tránh tính hai lần và để đơn lấy từ kho (không có lệnh gắn đơn) vẫn ra lãi thực.

**9 điểm nối với khối khác:** vật tư (K3) · giá mua (K4) · trạm (K5) · lương (K6) · chi phí chung (K9) · nhóm khách, báo giá, đơn (K1) ·
lệnh, làm lại (K2) · phiếu giao (giá vốn), chuyến xe (K3) · hóa đơn bán (K1; số MISA từ K9).

---


## 5. Tiêu chí chấp nhận

Hai kịch bản từ Đơn 3 của `KichBan_Thang11.md` (ngày ⑦ 17/11 → giao 01–02/12). Mọi số đầu vào là **Giả định** (G1–G3 giá và mức giảm, K6 xe 3.000.000, K7 phụ phí 12%, K8 tăng ca 76.000/giờ-người); số **đo thật** chỉ ở dòng ghi rõ.
Giá thành 6N trong máy (**đo thật** 04/12, `../../4-trien-khai/BAO-CAO-LuongMVP.md`): sản xuất **1.487.544** + ngoài sản xuất 248.357 + công suất chưa dùng 203.629 = **1.939.530**.
**Đã rà với:** quyết định H1 phương án C, H4 · K1 mục 5 kịch bản A (cùng số) · quyết định 09/12 (mục 6 cuối). **Trước nghiệm thu** đọc lại ô "Giá thành đầy đủ" trên `Item LOCKER-6N` và tính lại bằng số đó.

### Kịch bản A — lãi dự kiến và phụ phí Đơn 3 (C2 → C4; khớp K1 mục 5 kịch bản A)

**Dữ liệu vào:** 80 × `LOCKER-6N` · niêm yết 2.230.000 · giảm dự án 10% · tăng ca 40 giờ-người × 76.000 · xe thuê 2 × 3.000.000 · phụ phí giám đốc chọn 12%.
**Các bước bấm:** KD nhập báo giá, tick đơn gấp, nhập tăng ca 3.040.000 và xe thuê 6.000.000 → Lưu (máy tính lãi) → giám đốc nhập phụ phí 0,5% → Duyệt bị chặn → đổi 12% → Duyệt.

| Mục | Phép tính | Số | Loại |
|---|---|---|---|
| Đơn giá sau giảm | 2.230.000 × (1 − 10%) | 2.007.000 | Giả định |
| Tiền hàng | 80 × 2.007.000 | 160.560.000 | Giả định |
| Giá thành đầy đủ × SL | 80 × 1.939.530 | 155.162.400 | Đo thật (giá thành) |
| Lãi theo bảng | 160.560.000 − 155.162.400 | 5.397.600 | Tính tay |
| Lãi không phụ phí | 5.397.600 − 3.040.000 − 6.000.000 | **−3.642.400** | Tính tay |
| Phụ phí hòa vốn | 3.642.400 ÷ 160.560.000 | **2,27%** | Tính tay |
| Phụ phí 0,5% (< 2,27%, không lý do) | — | **Duyệt bị chặn** | Hành vi hệ thống |
| Phụ phí 12% | 12% × 160.560.000 | 19.267.200 | Giả định K7 |
| Lãi dự kiến cuối | −3.642.400 + 19.267.200 | **+15.624.800** | Tính tay |

Khớp K1 mục 5 (−3.642.400 · 2,27% · +15.624.800). Đối chiếu kịch bản gốc (−3.796.320 · 2,4% · +15.470.880): chênh đúng 80 × (1.941.454 − 1.939.530) = 153.920.
Kiểm bằng cách khác: Σ chi phí đơn 9.040.000 − lãi theo bảng 5.397.600 = 3.642.400 ✓.

### Kịch bản B — lãi thực Đơn 3 sau giao, theo giá vốn xuất kho (C5)

**Dữ liệu vào:** đơn ở A đã giao 01–02/12 · hồ sơ lãi đơn (`Project`) tự mở khi chốt đơn · hóa đơn bán tạo từ phiếu giao, dòng hàng mang dự án · hóa đơn mua 2 chuyến xe gắn dự án · tăng ca thực đúng dự kiến · không làm lại, không bảo hành.
**Các bước bấm:** kế toán mở báo cáo "Lãi đơn" (đã gồm doanh thu và giá vốn lấy từ `Gross Profit` nhóm theo Dự án, trừ chi phí riêng và phụ phí chuẩn, so lãi dự kiến) *(sửa 09/12 khi dựng: không phải mở hai báo cáo; muốn xem riêng thì mở `Gross Profit` nhóm Project)*. **Dòng `Delivery Note` chỉ giao dòng tủ**: dòng phụ phí là dịch vụ, không giao.

| Mục | Phép tính | Số | Loại |
|---|---|---|---|
| Doanh thu chưa thuế (gồm dòng phụ phí) | 160.560.000 + 19.267.200 | 179.827.200 | Tính tay |
| Giá vốn xuất kho thật | 80 × 1.487.544 (giá tồn tủ lúc xuất = BOM) | 119.003.520 | Đo thật 1.487.544/tủ; × 80 tính tay |
| Gross Profit có sẵn | 179.827.200 − 119.003.520 | 60.823.680 | Tính tay |
| Trừ xe thuê | 2 × 3.000.000 | 6.000.000 | Giả định K6 |
| Trừ tăng ca | 40 × 76.000 | 3.040.000 | Giả định K8 |
| Trừ làm lại, bảo hành | — | 0 | Giả định kịch bản sạch |
| Trừ ngoài sản xuất | 80 × 248.357 | 19.868.560 | Tính tay |
| Trừ công suất chưa dùng | 80 × 203.629 | 16.290.320 | Tính tay |
| **Lãi thực** | 60.823.680 − 6.000.000 − 3.040.000 − 19.868.560 − 16.290.320 | **+15.624.800** (≈ 8,69% doanh thu) | Tính tay |
| Chênh so lãi dự kiến | 15.624.800 − 15.624.800 | 0 | — |

Khi mọi thứ đúng dự kiến, lãi thực = lãi dự kiến cuối (kiểm chéo A ↔ B, không phải trùng hợp: cùng giá thành 1.939.530 chia thành giá vốn + hai phụ phí).
**Minh họa bắt phần không lường trước** (Giả định, không phải đo): thêm 1 chuyến xe 3.000.000 và tăng ca thực 48 giờ (+8 × 76.000 = 608.000) → lãi thực 15.624.800 − 3.000.000 − 608.000 = **12.016.800**, chênh **−3.608.000** → giám đốc nâng phụ phí đơn gấp lần sau.
Chỗ phải đọc khi nghiệm thu: giá vốn thật bằng **giá tồn** của tủ lúc xuất (bình quân gia quyền), có thể khác 1.487.544 nếu giá thép hay phút Job Card đổi — khi đó chênh là thật, không phải lỗi.
Kiểm với MVP: đơn 100 tủ ở MVP có vật tư + chuyển đổi 148.754.391 = 100 × 1.487.544 (`BAO-CAO-LuongMVP.md`) → cùng số với giá vốn xuất kho; đổi nguồn không đổi lãi 20.231.009 của `PROJ-0001`, chỉ đổi cách lấy số.


---

## 6. Chỗ hở lộ ra (bước sau soi lại bước trước) — cần Lập quyết

| # | Chỗ hở | Lộ ra ở | Hệ quả | Phương án |
|---|---|---|---|---|
| **H1** | Giá thành của giám đốc = vật tư + **hệ số × 883.740** (gồm cả thuê, quản lý, bán hàng). ERPNext tính chi phí chuyển đổi = **phút × chi phí giờ trạm** — mà **phút/công đoạn chưa bấm giờ** | ②C2 → ⑤ | Không nạp thẳng được cách tính hiện tại | ~~(a) dồn toàn bộ vào `Workstation Cost` · (b) giữ hệ số, báo cáo riêng~~ → **thay bằng phương án A/B mục "Kiểm lại H1" dưới bảng (22–23/11)** |
| **H2** | Lãi gộp có sẵn trên báo giá dùng **giá tồn kho** (`valuation_rate`), không phải giá thành chuẩn | ⑤C4 | Tủ làm sẵn: giá tồn chỉ gồm vật tư + công đoạn đã ghi → lãi hiện cao hơn thật | Lãi dự kiến tính bằng `Server Script` lấy `BOM.total_cost` (**+ phần chi phí ngoài sản xuất / tủ nếu H1 chọn A**); không dùng `gross_profit` có sẵn — **Claude quyết 22/11** (một cách duy nhất hợp lý, hậu quả nhẹ) |
| **H3** | Tăng ca ở Frappe HR không tự vào `Project` | ⑤C5 | Lãi thực thiếu tăng ca (Đơn 3: 3,04 tr) | Ghi tăng ca vào `Timesheet` gắn dự án · hoặc cộng bằng báo cáo riêng — **chuyển sang K6** (quyết khi làm K6, 22/11) |
| **H4** | `gross_margin` lấy doanh thu từ **hóa đơn bán trong ERPNext** — câu hỏi "hóa đơn lập ở đâu" (bước 3, câu hỏi 1) **vẫn treo** | ⑤C5 | Nếu hóa đơn chỉ lập ở MISA → doanh thu = 0 → lãi thực âm sai | (a) Lập `Sales Invoice` trong ERPNext rồi đẩy sang MISA (K9) · (b) Lãi thực tính trên `total_sales_amount` (theo đơn) bằng báo cáo riêng |
| H5 | Làm lại, bảo hành, chi phí chuyển đổi chuẩn không tự vào hồ sơ đơn | ②C5 → ⑤ | Lãi thực thiếu khoản | Làm lại: phiếu kho thêm gắn dự án (đã tự vào) · bảo hành, chuyển đổi: cộng trong báo cáo — **Claude quyết 22/11** (phần "vật tư, chuyển đổi" **thay bởi giá vốn xuất kho — quyết định 09/12 bên dưới**) |
| ~~H6~~ | ~~Quy tắc đơn gấp~~ — **Lập chốt 09/11:** hạn < 3 tuần **và** vượt phần năng lực còn trống (theo nguyên tắc). Hệ quả mới: điều kiện tự xét cần K2 tính được phần trống | ②C4 | — | Đã quyết |

**✅ H1 — Lập chọn phương án C (23/11)** — thay A/B dưới đây. Lập: "không xem bất cứ thứ gì là tuyệt đối… miễn là hợp lý"; hiện trạng (cách giám đốc tính tay) giữ nguyên trong hồ sơ, C là cách hệ thống cải tiến.
1. **Hai con số, hai mục đích:** *giá thành sản xuất* = vật tư + chi phí tại xưởng (lương thợ, khấu hao máy, điện, gas, bảo trì, phần thuê xưởng, lương quản đốc / thủ kho) → `BOM` + `Workstation Cost` → giá trị tủ trong kho ·
   *giá thành đầy đủ* = giá thành sản xuất + phụ phí bán hàng, văn phòng → chỉ dùng báo giá, lãi dự kiến, lãi thực (`Server Script` của H2, C5). Phụ phí **không vào giá tồn kho**.
2. **Chi phí tại xưởng chia theo từng trạm:** chi phí giờ trạm = các khoản của trạm (`Workstation Cost`, mỗi khoản một `operating_component` + tài khoản riêng) ÷ giờ chạy bình thường/tháng.
   Giá thành mẫu = Σ (phút ở trạm × chi phí giờ trạm). Hệ số mẫu không nhập nữa — tự ra từ phút.
3. **Phụ phí bán hàng, văn phòng theo giờ:** tổng chi phí tháng phần này ÷ tổng giờ sản xuất bình thường → mức phụ phí/giờ; phụ phí tủ = giờ sản xuất tủ × mức. Kế toán cập nhật đầu quý.
4. **Tự chỉnh từ dữ liệu thật:** phút ban đầu là Giả định → sau 1–2 tháng, quản đốc so giờ thật trên `Job Card` với phút định mức, chỉnh → kế toán chạy `BOM Update Tool`. **(Thay bởi quyết định 09/12: phiếu công đoạn chỉ ghi số lượng; chỉnh phút theo giờ thật → Hướng phát triển.)**
5. Tháng làm dưới năng lực: phần chi phí cố định không chia hết vào tủ → chi phí của kỳ (VAS 02, theo hiểu biết, chưa mở văn bản).
- **Hệ quả:** K5 việc "giữ danh sách máy" thêm kế toán (giữ chi phí giờ trạm) · bảng giá giám đốc đổi chút ít theo mẫu, tổng chi phí tháng giữ 1.148,9 tr ·
  **để tuần dựng (30/11):** chia 1.148,9 tr theo trạm + tách phần bán hàng / văn phòng, phút 7 mẫu × từng trạm (~49 số Giả định), nạp lại ERPNext (22,57 kg, đủ 7 mẫu) — làm chung script nạp dữ liệu.

**Kiểm lại H1 (22/11, Lập lấn cấn — đã kiểm mã nguồn v16.35.0):**
- Chi phí ngoài vật tư trên `BOM` có **hai cách** (`bom.py` 1012–1035: `if with_operations` … `elif fg_based_operating_cost` — phía máy chủ cách công đoạn thắng; form chặn chọn cả hai — `bom.js` 118–121, ẩn ô kia 176, 184):
  theo công đoạn (`hour_rate` × `time_in_mins` ÷ 60, dòng 1056) **hoặc** `fg_based_operating_cost` = "Finished Goods based Operating Cost" (nhập thẳng `operating_cost_per_bom_quantity`/tủ, dòng 1030).
- Cách theo thành phẩm gần y cách giám đốc **nhưng** bỏ công đoạn → `Work Order` không có công đoạn (`work_order.py` 1507 kiểm `with_operations`) → không `Job Card`, không tính tải trạm → K2 mất lõi. ⇒ **giữ cách theo công đoạn**.
- **Đã xét thêm (santa 23/11), không thay được:** cờ `set_cost_based_on_bom_qty` trên dòng công đoạn (`bom.py` 1023–1025) — `cost_per_unit` là ô chỉ đọc (`bom_operation.json` 161–166), vẫn sinh từ `hour_rate` × phút ÷ cỡ mẻ (`bom.py` 1058), `time_in_mins` bắt buộc → **không nhập thẳng được**; có ích cho công đoạn theo mẻ (sơn, sấy — K2).
  `additional_operating_cost` trên `Work Order` (`bom.py` 1856–1867) — nhập tay theo từng lệnh, cũng vào giá tồn → không hợp cho phần ngoài sản xuất.
- Chi phí vận hành vào giá trị thành phẩm khi nhập kho qua `add_operations_cost` (`bom.py` 1827–1854): có công đoạn thì lấy theo từng công đoạn — `actual_operating_cost` của `Job Card` nếu đã làm, không thì `planned_operating_cost` (`stock_entry.py` 4507–4516); không có thì lấy từ `BOM` (4519–4522) → thành **giá tồn kho**.
  Hệ quả: giá tồn theo **giờ thực trên `Job Card`**, sẽ lệch "giá thành chuẩn" (phút định mức là Giả định).
- **`Workstation Cost` tách theo thành phần** (santa 23/11, Claude kiểm lại đúng): `hour_rate` trạm = tổng các dòng `operating_component` (`workstation.py` ~110); khi nhập kho mỗi thành phần thành một dòng `additional_costs` với **tài khoản chi phí riêng** (`bom.py` 1762–1813, `get_component_account` 1821) →
  phần **chi phí sản xuất** của phương án A tách được ngay trên trạm (điện, khấu hao, lương thợ, bảo trì…), không cần báo cáo riêng.
- Hệ số mẫu (2K = 0,76…) đi vào ERPNext qua **phút công đoạn từng mẫu** (Giả định, tỷ lệ theo hệ số) — ERPNext chia theo phút từng trạm, giám đốc chia theo trạm hàn MIG → mẫu khác 6N có thể lệch nhẹ; ghi Giả định, hiệu chỉnh cho 6N khớp.
- Làm tròn: 1.148,9 tr ÷ 1.300 = 883.769 đ; 883.740 là số script tính từ các khoản chưa làm tròn (tổng ≈ 1.148,86 tr) — lệch 29 đ do làm tròn.
- Lấn cấn gốc [suy luận]: 883.740 trộn **chi phí sản xuất** (lương thợ 372,7 · khấu hao 88,7 · điện 68,5 · gas 37,4 · bảo trì 18,0 · phần thuê xưởng · lương quản đốc, kho)
  với **chi phí ngoài sản xuất** (bán hàng 61,7 · lương văn phòng · thuê văn phòng · khác). VAS 02: giá gốc hàng tồn kho không gồm chi phí bán hàng, quản lý (theo hiểu biết, chưa mở văn bản).
  Đưa nguyên 883.740 vào ERPNext bằng cách nào cũng làm giá tồn kho bị đội. Giám đốc dùng số này để **đặt giá và tính lãi** — mục đích khác.
- Phương án mới (thay (a)/(b) cũ): **A** tách hai số — chi phí giờ trạm chỉ gồm chi phí sản xuất; phần ngoài sản xuất cộng khi tính lãi dự kiến / lãi thực (cùng `Server Script` H2);
  tổng vẫn = 1.939.284 đ/tủ 6N (bảng giám đốc không đổi); phải tách 1.148,9 tr (lương gián tiếp, thuê chưa chia sẵn → thêm Giả định) ·
  **B** đưa nguyên 883.740 vào chi phí giờ trạm — đơn giản, giá tồn ERPNext bị đội (sổ chính thức ở MISA nên không sai pháp lý, khó bảo vệ); đội ít nhất phần bán hàng 61,7 tr ÷ 1.300 ≈ 47.460 đ/tủ, cộng phần văn phòng chưa tách. **Claude đề xuất A. Chờ Lập.**
  Điểm cộng của A: phần ngoài sản xuất **không vào giá tồn kho**; chia chi phí chung theo năng lực 1.300 tủ khớp nguyên tắc phân bổ theo công suất bình thường của VAS 02 (theo hiểu biết, chưa mở văn bản).
- **Santa 23/11 (chạy thử lần 1, 3 người kiểm Sonnet, ~273 nghìn token):** 2 KHÔNG ĐẠT, 1 ĐẠT. Lỗi chung cả 3 nêu: bỏ sót `Workstation Cost` theo thành phần, `set_cost_based_on_bom_qty`, dẫn dòng chưa chuẩn.
  Claude kiểm lại: `Workstation Cost` đúng (đã thêm) · `set_cost_based_on_bom_qty` "nhập thẳng được" (người 3) **sai** — `cost_per_unit` chỉ đọc (người 2 đúng) · đã sửa dòng dẫn, làm tròn, hệ số mẫu, ước đội của B.

**✅ H4 — Lập chốt 23/11:** ERPNext **sinh hóa đơn bán như thường** (`Sales Invoice` tạo từ phiếu giao, tự điền); **phát hành hóa đơn điện tử thật vẫn do kế toán làm ở MISA**
(xuất Excel → nhập MISA; nếu MISA SME không nhập được Excel thì gõ tay như hiện nay) → chép số hóa đơn MISA vào một ô `Custom Field` trên `Sales Invoice`.
Hệ quả: lãi thực (C5) và công nợ khách (K1) tính từ hóa đơn trong ERPNext · K9 (Đồng bộ MISA) = xuất Excel + ô số hóa đơn, không kết nối tự động · bút toán ERPNext chỉ theo dõi nội bộ, sổ chính thức ở MISA.

**Kiểm lại H4 (22/11, Lập: MISA chưa chắc có API → bán tự động, Excel qua lại, kế toán vẫn nhập nhưng tối thiểu):**
- Khớp ghi chú 12/11 ("không có dây nối thì bán tự động — xuất Excel để kế toán nhập"). Câu hỏi thật không phải "tự động hay không" mà "hóa đơn bán có bản ghi trong ERPNext không".
- Luồng đề xuất (phương án (a) làm bằng Excel): kế toán bấm tạo `Sales Invoice` từ phiếu giao (tự điền) → xuất Excel → nhập vào MISA phát hành hóa đơn điện tử →
  ghi số hóa đơn MISA vào một ô ERPNext. Kế toán không gõ thêm so với hiện nay; lãi thực, công nợ khách đúng. ERPNext tự ghi bút toán nội bộ, sổ chính thức vẫn ở MISA.
- Kiểm: MISA có "nhập khẩu Excel để phát hành hóa đơn" (https://helpact.misa.vn/?p=73953) nhưng trang viết cho **AMIS Kế toán**; xưởng dùng **MISA SME cài tại máy** → vẫn **Giả định**.
- Chờ Lập xác nhận cách hiểu "không phải tự động tính toán" = không cần máy tự đối chiếu hai bên.

**Phụ thuộc ngược lộ ra:** C5 chỉ ra số đúng khi K3 ghi phiếu lĩnh theo lệnh có dự án (yêu cầu 2.2) và K2 tạo lệnh có `project` — đúng như thứ tự phụ thuộc ở `NhuCau.md`. **(Thay bởi quyết định 09/12: vật tư đi qua giá vốn xuất kho nên C5 không còn cần phiếu lĩnh / lệnh mang `project`; chỉ còn cần hóa đơn mua dịch vụ, tăng ca, làm lại, bảo hành gắn dự án.)**
**Dữ liệu ERPNext đang chạy là số cũ** (định mức 24,36 kg/tủ, giá 22.500 đ/kg — `NguonDuLieu_MasterData.md` mục 2) ≠ số bức tranh 26/10 (22,57 kg, 22.900 đ) → khi dựng thật (⑥) phải nạp lại.


### Quyết định 09/12 áp vào K7

Nguồn: phiên rà K1–K4 ngày 09/12 (K2 mục 6 M1–M2, K4 mục 6 Đ2, K1 mục 6 M3 và Đ7, `FIT-GAP.md` mục C dòng "K7 lãi thực", `DinhMuc_CongDoan_7Mau.md`).

| # | Quyết định | Áp vào K7 | Thay bởi / sửa ở |
|---|---|---|---|
| 1 | **Lãi thực theo giá vốn xuất kho thật** (Lập duyệt hướng; Claude làm cụ thể ở đây). Báo cáo có sẵn `Gross Profit`, nhóm theo hóa đơn / dự án, giá vốn từ `Delivery Note` (`gross_profit.py` 849–876); trừ chi phí riêng của đơn qua `Project` (xe thuê qua hóa đơn mua gắn dự án, làm lại, bảo hành) và chi phí ngoài sản xuất. Thép mua **không** gắn dự án ở chứng từ mua. **Mỗi chi phí đúng một đường** | ② C5 (khối "Thay bởi"), ③ C5 bước 1–7, ④, mục 5 kịch bản B | Thay bước "vật tư lĩnh theo đơn" của ② C5 bước 2 và dòng "Vật tư theo đơn" của ⑤ cũ (mục 7); H5 phần vật tư / chuyển đổi |
| 2 | Phiếu công đoạn chỉ ghi số lượng; "chỉnh phút theo giờ thật" → Hướng phát triển (đã ghi dòng cuối file, giữ) | ③ C1 bước 4 | H1-C điểm 4 |
| 3 | Định mức + phút đủ 7 mẫu theo `DinhMuc_CongDoan_7Mau.md`; **lãi/tủ mới 6V 149.146 → 67.074, 2K 124.408 → 30.802, giá bán giữ nguyên** (Claude quyết 09/12) | ② C1 (khối "Cập nhật 09/12") | Bước 2 của ② C1 ("mẫu khác theo hệ số") |
| 4 | Giá lẻ: niêm yết; `Pricing Rule` lẻ −4% **chỉ khi ≥ 5 tủ** (`min_qty`, G52) | ③ C3 bước 2 | ② C3 bước 2 ("Lẻ ~4%"): hiểu là bình quân thực trả ~96%, không phải giảm mọi đơn lẻ |
| 5 | K1 Đ7: hook tự tạo `Project` khi chốt đơn dự án / đơn gấp — **xác nhận** (ý kiến dưới) | ③ C5 bước 1 | ② C5 ghi "máy tự tạo" nay đúng; MVP tạo bằng script |
| 6 | Giá thành đầy đủ 6N trong máy **1.939.530** (BOM 1.487.544 + ngoài SX 248.357 + công suất chưa dùng 203.629); K1 dùng số này | ② C2 (cập nhật), mục 5 | Số 1.939.284 ở ② C2 giữ làm số thiết kế |

**Ý kiến về Đ7 (K1):** **đồng ý hook**, vì lãi thực tách theo dự án chỉ chạy khi hồ sơ có từ lúc chốt đơn: hóa đơn xe thuê và tăng ca phát sinh trước ngày giao, nếu kế toán quên tạo bằng tay thì không gắn được và lãi thực thiếu khoản (H5). Phương án "nút **Tạo → Project**" thêm một lần bấm dễ quên đúng chỗ này.
Điều kiện: hook chỉ chạy cho đơn dự án / đơn gấp (đơn lẻ, đại lý xem lãi qua `Gross Profit` nhóm theo khách, không cần dự án); và phải chép `project` xuống hóa đơn bán (dòng hàng), nếu không báo cáo nhóm theo dự án ra 0 — kiểm khi dựng.

**Chỗ phải đổi so với MVP 04/12** (`../../4-trien-khai/03-anh-xa-doctype.md`, `BAO-CAO-LuongMVP.md`):
- **Báo cáo "Lãi đơn"** (`cau_hinh_ckklt.py`, `SQL_LAI_DON`; `fixtures/report.json`): bỏ hai cột "Vật tư" và "Chuyển đổi tại xưởng" (đang lấy từ `Project.total_consumed_material_cost` trừ chi phí Manufacture) → thay bằng một cột **Giá vốn xuất kho** từ phiếu giao; thêm cột **Làm lại, bảo hành**; tách "Phụ phí ngoài SX" và "công suất chưa dùng" thành hai cột; bỏ cột "Lãi gộp ERPNext (Project)" (cột này cộng mọi phiếu kho gắn dự án nên không còn ý nghĩa).
- **Hai hook** `gan_du_an_cho_lenh` (`ckklt/san_xuat.py`) và `bo_du_an_dong_ban_thanh_pham` (`ckklt/kho.py`): không còn cần (vật tư không qua `Project`); để lại thì `Project.gross_margin` cộng đôi với giá vốn — báo cáo mới không được đọc `total_consumed_material_cost` cho vật tư sản xuất, chỉ cho làm lại / bảo hành.
- **K4:** MVP gắn dự án ở đơn mua / phiếu nhập thép → bỏ; nếu giữ thì `total_purchase_cost` cộng thép **hai lần** (một lần ở giá vốn). Chỉ hóa đơn dịch vụ (`DV-XE-THUE`, `DV-CUOC-THEP`) gắn dự án.
- **`Pricing Rule` lẻ:** thêm `min_qty` = 5 (hiện giảm 4% mọi đơn lẻ).
- **Hook tự tạo `Project`** (Đ7): thay script tạo tay.
- **Kiểm khi dựng:** dòng `PHU-PHI-DON-GAP` là hàng không tồn kho có `project` → `gross_profit.py` dòng 858 lấy "giá mua gần nhất" của hàng đó làm giá vốn; hàng chưa từng mua nên ra 0 — xác nhận, nếu không thì giá vốn sai.
- **Số MVP:** giá vốn tủ trong kho = BOM 1.487.544 (đo); lãi thực `PROJ-0001` 20.231.009 không đổi về số, chỉ đổi nguồn.

**Cần Lập quyết:** không có việc mới chặn đường. Hai chỗ chỉ để Lập biết: (1) lãi/tủ 6V, 2K giảm mạnh là **Giả định chưa bấm giờ** — nên nạp lại phút 7 mẫu rồi mới dùng làm căn cứ giá; (2) phụ phí ngoài sản xuất / công suất trong lãi thực là số **chuẩn** × SL, nên lãi thực phản ánh biến động xe, tăng ca, làm lại, bảo hành, không phản ánh chi phí cố định thật của tháng (như MVP đã ghi).



## 7. Phụ lục — ③ và ⑤ chi tiết (bản 09–23/11)

Giữ nguyên chữ bản 09–23/11 để tra lý do. Bảng đang dùng là **mục 3**. Chỗ đã thay ngày 09/12: ⑤ C5 dòng "Vật tư theo đơn" và "Lãi thực" (nay lấy giá vốn xuất kho — mục 6 cuối); ⑤ C3 "Mức giảm theo kênh" (lẻ chỉ khi ≥ 5 tủ); ③ C1 bước 2 (phút không tự chỉnh theo giờ thật).

#### 7.1. ③ Quy trình tin học hóa (bản 09/11)

Cột "Trường hợp": **G** giữ nguyên (đổi giấy sang máy) · **M** máy làm thay · **B** bỏ · **T** thêm bước mới vì có hệ thống.

#### C1

| # | Người / máy | Màn hình · trường chính | Kiểm tra, tự tính | Trạng thái · quyền | Đầu ra | TH |
|---|---|---|---|---|---|---|
| 1 | Kỹ thuật (lần đầu, có thể nạp bằng script) | Mẫu tủ: mã, tên, nhóm, ĐVT, kích thước, làm sẵn/theo đơn, ảnh · Định mức: dòng vật tư (mã, SL, ĐVT), dòng cụm con trỏ định mức cấp dưới | Bắt buộc mã, SL; **máy tự nổ định mức 3 cấp** ra tổng vật tư/tủ | Nháp · kỹ thuật được tạo/sửa | Định mức nháp | G + M |
| 2 | Kỹ thuật | Bảng công đoạn: công đoạn, trạm, phút | Máy tự tính chi phí công đoạn = phút × chi phí giờ trạm | Nháp | — | G + M |
| 3 | Kỹ thuật | Sửa nhỏ: tạo bản mới từ bản đang dùng, ghi lý do | Bản cũ không sửa được | Nháp | — | G + M |
| 4 | Quản đốc | Mở định mức nháp, kiểm, chốt | Chỉ quản đốc được chốt | Nháp → **Đã chốt** (không sửa được nữa) | Định mức có hiệu lực | G (duyệt trên máy thay ký giấy) |
| 5 | Máy | Đánh dấu định mức mặc định của mẫu; sửa = tạo phiên bản mới từ bản cũ | Bản cũ vẫn gắn với đơn đang chạy | Bản cũ: hết mặc định | Phiên bản mới | M + T |
| — | — | Báo quản đốc, thủ kho, KD, kế toán có định mức mới | Thông báo tự động | — | — | T (thay báo Zalo) |

#### C2

| # | Người / máy | Màn hình · trường chính | Kiểm tra, tự tính | Trạng thái · quyền | Đầu ra | TH |
|---|---|---|---|---|---|---|
| 1 | Máy | Giá vật tư trên định mức lấy theo giá tồn / giá mua gần nhất | Tự lấy | — | Vật tư/tủ | M (bỏ tính tay Excel) |
| 2 | Máy | Chi phí chuyển đổi = Σ (phút × chi phí giờ trạm) — **hoặc** hệ số × 883.740 (xem chỗ hở H1) | Tự tính | — | Chuyển đổi/tủ | M |
| 3 | Máy | Giá thành chuẩn = 1 + 2, hiện trên định mức | Tự cộng | — | Giá thành từng mẫu | M |
| 4 | Kế toán | Bấm cập nhật giá thành hàng loạt khi giá thép / chi phí chung đổi | — | Kế toán được chạy | Mọi định mức có giá mới | T |
| 5 | Giám đốc | Xem báo cáo giá thành 7 mẫu | Chỉ đọc | — | — | G |

#### C3

| # | Người / máy | Màn hình · trường chính | Kiểm tra, tự tính | Trạng thái · quyền | Đầu ra | TH |
|---|---|---|---|---|---|---|
| 1 | Giám đốc | Bảng giá niêm yết: mẫu, giá, ngày hiệu lực | Bắt buộc ngày hiệu lực | Chỉ giám đốc sửa | Giá niêm yết | G |
| 2 | Giám đốc | Quy tắc giảm theo nhóm khách: lẻ / đại lý / dự án, % giảm | — | Chỉ giám đốc sửa | Mức giảm | G |
| 3 | Máy | Báo cáo giá – lãi theo mẫu × kênh từ giá niêm yết, mức giảm, giá thành | Tự tính | — | Bảng giá – lãi | M (thay Excel riêng của giám đốc) |
| 4 | Máy | Báo giá chọn khách → **tự áp giá và mức giảm** của nhóm khách | Tự áp | KD không sửa được mức giảm (tùy quyết định) | — | M (KD không phải tra bảng) |

#### C4

| # | Người / máy | Màn hình · trường chính | Kiểm tra, tự tính | Trạng thái · quyền | Đầu ra | TH |
|---|---|---|---|---|---|---|
| 1 | Máy | Báo giá có hạn giao < 3 tuần **và** SL > phần năng lực còn trống tới hạn → đánh dấu "đơn gấp" | Điều kiện tự xét — phần trống lấy từ K2 (Kế hoạch & sản xuất) khi hệ thống hoàn chỉnh. Khi dựng K7 trước K2 (để chạy thử): dùng số ước lượng = phần năng lực dự án ~10,5 tủ/ngày × số ngày làm việc tới hạn (Giả định G5, G6, G23; chưa trừ đơn đã nhận) | — | Bật phần tính lãi | M + T |
| 2 | Máy | Lãi theo bảng từng dòng = (giá bán − giá thành) × SL | Tự tính | — | Lãi theo bảng | M |
| 3 | KD | Nhập chi phí phát sinh dự kiến: tăng ca (giờ × đơn giá), xe thuê (chuyến × giá), cước lô thép | Bắt buộc khi là đơn lớn/gấp (nhập 0 nếu không có) | — | — | G (vẫn phải hỏi quản đốc, thủ kho — nay ghi vào máy) |
| 4 | Máy | Lãi không phụ phí, **phụ phí hòa vốn %** | Công thức cố định | — | % hòa vốn | M (thay "chưa có công thức") |
| 5 | Giám đốc | Nhập phụ phí chọn; duyệt | Không cho duyệt nếu phụ phí < hòa vốn (cảnh báo, giám đốc vẫn được vượt có ghi lý do) | Nháp → **Chờ giám đốc duyệt** → Đã duyệt | Lãi dự kiến cuối | T |
| 6 | KD | Gửi báo giá đã duyệt cho khách (in, email) | Chỉ gửi được khi đã duyệt | Đã duyệt → Đã gửi | Báo giá | G |

#### C5

| # | Người / máy | Màn hình · trường chính | Kiểm tra, tự tính | Trạng thái · quyền | Đầu ra | TH |
|---|---|---|---|---|---|---|
| 1 | Máy | Khi đơn lớn/gấp được ký → mở "hồ sơ lãi đơn" gắn với đơn | Tự tạo | — | Hồ sơ lãi đơn | T |
| 2 | Người ở khâu phát sinh | Phiếu lĩnh, chuyến xe thuê, hóa đơn cước, phiếu làm lại **ghi mã đơn / hồ sơ** | Bắt buộc mã đơn khi lĩnh cho đơn làm mới | — | — | T (chỗ bắt buộc mới — nền của 2.2) |
| 3 | Máy | Tự cộng chi phí đã gắn đơn; trừ vào doanh thu | Tự tính | — | Lãi thực | M (thay chờ khóa sổ quý) |
| 4 | Máy | Báo cáo lãi thực / dự kiến từng đơn | Tự tính | Giám đốc, kế toán xem | Bảng so sánh | M |
| — | — | Khóa sổ quý, giá thành theo chế độ kế toán | — | — | — | G (vẫn ở MISA) |

---

#### 7.2. ⑤ Ánh xạ lên DocType (bản 09/11)

Thứ tự fit-gap: DocType có sẵn → sửa trường có sẵn (`Customize Form`) / thêm trường (`Custom Field`) → cấu hình (Workflow, Notification) → DocType mới → code trong app riêng.
Ký hiệu: ✔ có sẵn · ✚ tự thêm (cấu hình, không code) · ✎ cần code nhỏ (`Server Script` / app riêng).

#### C1 — Mẫu tủ, định mức

| Bước ③ | DocType · trường | |
|---|---|---|
| Mẫu tủ | `Item`: `item_code` (= tên bản ghi, ví dụ `LOCKER-6N`), `item_name`, `item_group`, `stock_uom`, `is_stock_item`, `image`, `default_bom` | ✔ |
| Kích thước W×D×H, độ dày, làm sẵn/theo đơn, hệ số quy đổi | Không có trường riêng → `Custom Field` trên `Item` | ✚ |
| Định mức 3 cấp | `BOM`: `item`, `quantity`, `is_active`, `is_default` · bảng con `BOM Item`: `item_code`, `qty`, `uom`, `rate`, `amount`, **`bom_no`** (dòng là cụm con trỏ định mức cấp dưới → 3 cấp) · tự nổ ra bảng `BOM Explosion Item` | ✔ (đã chạy giữa kỳ: `BOM-LOCKER-6N-001`) |
| Công đoạn, phút | `BOM`: `with_operations` · bảng con `BOM Operation`: `operation`, `workstation`, `time_in_mins`, `hour_rate`, `operating_cost` | ✔ |
| Nháp → chốt, phiên bản | `BOM` **có `is_submittable`** (Lưu nháp → Gửi → Hủy); sửa = tạo bản mới (`amended_from`), bản cũ giữ | ✔ |
| Chỉ quản đốc được chốt | Mặc định cả `Manufacturing User` và `Manufacturing Manager` đều được Gửi → sửa `Role Permission`: bỏ quyền Gửi của `Manufacturing User` (kỹ thuật), giữ cho quản đốc | ✚ |
| Ảnh mẫu thử, bản vẽ | Đính kèm tệp (`File`) — có trên mọi DocType | ✔ (chương trình CNC → K10) |
| Báo có định mức mới | `Notification`: sự kiện Gửi trên `BOM` → quản đốc, thủ kho, KD, kế toán | ✚ |

#### C2 — Giá thành chuẩn

| Bước ③ | DocType · trường | |
|---|---|---|
| Giá vật tư | `BOM.rm_cost_as_per`: chọn `Valuation Rate` (giá tồn) / `Last Purchase Rate` (giá mua gần nhất) / `Price List` | ✔ |
| Chi phí giờ trạm | `Workstation.hour_rate`, dựng từ bảng con `Workstation Cost` (`operating_component`, `operating_cost`: điện, khấu hao, lương…) | ✔ |
| Giá thành | `BOM`: `raw_material_cost` + `operating_cost` = `total_cost` | ✔ |
| Cập nhật hàng loạt | `BOM Update Tool` | ✔ |
| Báo cáo giá thành 7 mẫu | Có `BOM Explorer`, `BOM Stock Analysis` nhưng không phải bảng giá thành gọn → báo cáo tự tạo (`Report Builder` trên `BOM`) | ✚ |
| Chi phí chung ngoài xưởng (thuê văn phòng, bán hàng, quản lý) | Không có chỗ trong `BOM` → xem **H1** | ? |

#### C3 — Giá bán theo kênh

| Bước ③ | DocType · trường | |
|---|---|---|
| Giá niêm yết | `Price List` (một bảng bán "Niêm yết": `selling` = 1) · `Item Price`: `item_code`, `price_list`, `price_list_rate`, `valid_from` | ✔ |
| Mức giảm theo kênh | `Customer Group` (lẻ / đại lý / dự án) · `Pricing Rule`: `apply_on` = Item Group, `customer_group`, `rate_or_discount` = Discount Percentage, `discount_percentage` | ✔ |
| Quyền | `Item Price`: vai trò `Sales Master Manager` · `Pricing Rule`: `Sales Manager` → gán cho giám đốc | ✔ |
| Bảng giá – lãi mẫu × kênh | Báo cáo tự tạo: `Item Price` × `Pricing Rule` × `BOM.total_cost` | ✎ (Query Report nhỏ) |

#### C4 — Lãi dự kiến, phụ phí

| Bước ③ | DocType · trường | |
|---|---|---|
| Báo giá | `Quotation` (có `is_submittable`): `party_name`, `selling_price_list`, `valid_till` · bảng con `Quotation Item`: `price_list_rate`, `discount_percentage`, `rate` | ✔ |
| **Phụ phí % trên dòng** | `Quotation Item`: **`margin_type`** = Percentage, **`margin_rate_or_amount`** = 12 → cộng lên giá | ✔ |
| Lãi theo bảng từng dòng | `Quotation Item.gross_profit` = (giá bán − `valuation_rate`) × SL, máy tự tính (`selling_controller.set_gross_profit`) — **nhưng dùng giá tồn kho, không phải giá thành chuẩn** → xem **H2** | ✔ / ? |
| Hạn giao, đánh dấu đơn lớn/gấp | `Custom Field`: ngày giao hứa, ô "đơn lớn/gấp" | ✚ |
| Chi phí phát sinh (tăng ca, xe thuê, cước) | `Custom Field` trên `Quotation` | ✚ |
| Lãi không phụ phí, % hòa vốn | Tính tự động | ✎ `Server Script` / `Client Script` |
| Chờ giám đốc duyệt | `Workflow` trên `Quotation`: Nháp → Chờ GĐ duyệt → Đã duyệt; chuyển trạng thái có **`condition`** (chỉ bắt duyệt khi là đơn lớn/gấp) | ✚ |
| Không duyệt khi phụ phí < hòa vốn | Kiểm khi chuyển trạng thái | ✎ |

#### C5 — Lãi thực

| Bước ③ | DocType · trường | |
|---|---|---|
| Hồ sơ lãi đơn | **`Project`** gắn **`sales_order`**; `Sales Order.project` | ✔ |
| Vật tư theo đơn | `Work Order.project` → khi tạo phiếu kho, máy chép xuống `Stock Entry.project` (`work_order.py`: `stock_entry.project = work_order.project`) → `Project.total_consumed_material_cost` (cộng phiếu kho xuất có gắn dự án) | ✔ |
| Xe thuê, cước | `Purchase Invoice Item.project` → `Project.total_purchase_cost` | ✔ |
| Tăng ca | `Project.total_costing_amount` chỉ cộng từ **`Timesheet`** — tăng ca nằm ở Frappe HR (`Overtime Slip`) → xem **H3** | ? |
| Doanh thu | `Project.total_sales_amount` (từ `Sales Order`) ✔ · `total_billed_amount` (từ `Sales Invoice`) — xem **H4** | ✔ / ? |
| Lãi thực | `Project.gross_margin` = `total_billed_amount` − (`total_costing_amount` + `total_purchase_cost` + `total_consumed_material_cost`); `per_gross_margin` (%) | ✔ (công thức: `project.py` `calculate_gross_margin`) |
| So lãi dự kiến | `Project.estimated_costing` có sẵn (ghi tổng chi phí dự kiến từ C4); bảng so sánh → báo cáo tự tạo | ✔ + ✚ |
| Làm lại, bảo hành, chi phí chuyển đổi | Không tự vào `Project` | ? (H5) |

#### Vai trò rút ra từ K7 (cho bảng vai trò chung)

| Người thật | Vai trò hệ thống (có sẵn) | Làm gì trong K7 |
|---|---|---|
| Kỹ thuật | `Item Manager`, `Manufacturing User` (bỏ quyền Gửi `BOM`) | Tạo, sửa mẫu tủ, định mức nháp |
| Quản đốc | `Manufacturing Manager` | Chốt định mức |
| Kế toán | **Vai trò mới "Kế toán giá thành"** (tạo trên giao diện), cấp quyền tạo/đọc `BOM Update Tool` + đọc `BOM` (Claude quyết 22/11). Không dùng `Manufacturing Manager`: `bom_update_tool.json` chỉ cấp cho vai trò này, nhưng vai trò này cũng được Gửi (chốt) `BOM` → trái quy tắc "chỉ quản đốc chốt". Khi dựng: kiểm công cụ cập nhật có cần quyền ghi `BOM` không | Cập nhật giá thành |
| Giám đốc | `Sales Master Manager`, `Sales Manager` | Giá niêm yết, mức giảm, duyệt báo giá đơn lớn/gấp |
| Kinh doanh | `Sales User` | Lập báo giá, nhập chi phí phát sinh |

## 8. Việc tiếp theo

- Lập quyết H1, H4 (ảnh hưởng nhiều nhất), xác nhận H6.
- ⑥ Dựng thật K7 trên hệ thống đang chạy (sau khi quyết H1).
- Khối kế tiếp theo tầng phụ thuộc: K3 (Kho) hoặc K4 (Mua) — tầng chứng từ, dùng định mức của K7.

- **Quyết định mới (Lập 09/12) thay thế H1 phương án C điểm 4** ("phút tự chỉnh từ giờ thật trên phiếu công đoạn"): phiếu công đoạn chỉ ghi số lượng; chỉnh phút theo giờ thật → Hướng phát triển. Lý do: ERPNext chặn giờ chồng trên một trạm khi chạy xen nhiều mẫu; xưởng chưa phủ wifi (xem K2 mục 6).
- Dựng theo mục 3 các dòng `[đổi]` và `[mới]` (báo cáo Lãi đơn, `Pricing Rule` lẻ, hook tạo `Project`, bỏ hai hook gắn dự án cho cụm, quyền Gửi `BOM`, `Notification`); nạp lại phút và định mức 7 mẫu.
- **Sửa sau phản biện 09/12:**
  - Bỏ hai hook gắn dự án cho lệnh / phiếu lĩnh (K2 mục 6) — đúng ý mục 6 "không còn cần"; báo cáo Lãi đơn **không đọc** `Project.total_consumed_material_cost` cho vật tư sản xuất, chỉ đọc phần **làm lại / bảo hành gắn đơn**.
  - **Quy ước tăng ca (Claude quyết):** giá vốn theo giá thành chuẩn (gồm lương theo phút — phân bổ lương cố định), **cộng toàn bộ tiền tăng ca** vì đó là tiền thật trả **thêm** cho đơn (khoản lương cố định vẫn phải trả dù không tăng ca) — không phải tính hai lần. Ghi rõ quy ước này khi bảo vệ.
  - **Lập quyết 09/12 (thay tạm quyết "không trừ" sau phản biện):** **giữ** trừ 203.629 đ/tủ trong lãi thực. Lý do (nguồn `../../4-trien-khai/BAO-CAO-MoiTruong-DuLieuNen-04-12.md` dòng 50): chi phí giờ trạm chia cho giờ chạy bình thường của **cả nhóm máy**; khi trạm nút thắt (hàn MIG) chạy hết năng lực 1.300 tủ quy đổi/tháng thì các trạm khác vẫn còn giờ rảnh → phần chi phí của giờ rảnh đó xảy ra **mọi tháng, kể cả khi bán đủ năng lực** → là chi phí thường xuyên, báo giá phải cộng và lãi thực phải trừ. Ví dụ: 826 tr/tháng ÷ 1.300 = 635.620 (cách giám đốc) − 431.991 (theo phút, BOM) = 203.629. **Khác H1-C điểm 5** (tháng bán **dưới** 1.300 → phần cố định dôi ra mới là chi phí của kỳ). Phản biện hiểu nhầm hai chuyện này. **Tên khi trình bày:** "chi phí giờ máy rảnh ở các trạm không nút thắt" (trường `ckklt_phu_phi_cong_suat` giữ tên).

### Hệ quả khi dựng (sửa 09/12 khi dựng; chi tiết `trien-khai.md`)

- **Giá thành đầy đủ đủ 7 mẫu** (máy, đ/tủ): 6N 1.939.530 · 4N 1.631.950 · 3N 1.477.207 · 6V 2.018.896 · 1T 1.125.947 · 2K 1.511.180 · 1K 1.336.780. Phụ phí 5 mẫu mới = hệ số phút (tổng phút ÷ 141,5) × phụ phí 6N (H1-C điểm 3). 1K chưa có định mức ở K2 nên K7 dựng thêm.
- **Lãi/tủ ở giá bán bình quân** (máy): 6N +66.870 · 4N +102.050 · 3N +196.443 · **6V −12.496** · 1T +354.753 · 2K +37.520 · 1K +173.670. Số 6V +67.074 ở ② C1 (cập nhật 09/12) dùng hệ số G51 = 1,00 chỉ theo MIG, hàn điểm, lắp; hệ số theo tổng phút ra 1,09 vì đột 28,7 phút (G49). Cần chốt cách chia (trien-khai.md mục 5, L1).
- **Kiểm khi dựng đã có kết quả:** dòng `PHU-PHI-DON-GAP` không có giá vốn trong `Gross Profit` (hàng chưa từng mua → 0); giá vốn `PROJ-0002` = 80 × giá tồn tủ; lãi thực kịch bản B = lãi dự kiến cuối (lệch +40 đ do làm tròn).
- **Phiếu giao từ đơn** giữ cả dòng dịch vụ `PHU-PHI-DON-GAP`: phải bỏ dòng này (K3).

