# K7 — Sản phẩm, giá thành & lãi đơn: từ nghiệp vụ đến DocType (bản 1, 09/11/2026)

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
| ③ Tin học hóa | Bảng bước trên hệ thống + xếp mỗi bước vào 1 trong 4 trường hợp | Mục 3 |
| ④ Luồng chứng từ | Sơ đồ chứng từ sinh chứng từ, 9 điểm nối | Mục 4 |
| ⑤ Ánh xạ | DocType · trường · vai trò · trạng thái cho từng chức năng con | Mục 5 — mỗi tên đã mở thấy trong repo; chỗ không có ghi "tự thêm" |
| Chỗ hở | 6 chỗ bước sau làm lộ bước trước | **Mục 6 — cần Lập quyết** |

---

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

| # | Ai | Làm gì | Vào | Ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Kỹ thuật | Lần đầu: ghi định mức 3 cấp (tủ → cụm → chi tiết → phôi) của 7 mẫu từ bản vẽ, bảng bóc chi tiết có sẵn | Bản vẽ, Excel định mức hiện có | Định mức 7 mẫu | 6N: 16 chi tiết, phôi 22,13 kg × 1,02 hao hụt ≈ 22,57 kg (sửa 09/12); 12 bản lề, 6 khóa (G7) |
| 2 | Kỹ thuật | Ghi công đoạn từng mẫu (cắt, đột, chấn, hàn, sơn, lắp) | Bản vẽ, máy | Bảng công đoạn | **Chưa bấm giờ thật** — phút 6N là giả định (đột 16 · chấn 24 · MIG 21…, G6); mẫu khác theo hệ số quy đổi |
| 3 | Kỹ thuật | Khi cần sửa nhỏ (đổi loại khóa, nhà cung cấp phụ kiện, tỷ lệ hao hụt, sửa sai): ghi bản sửa | Lý do sửa | Bản định mức mới (nháp) | **Không sửa bản cũ** — bản cũ giữ cho đơn đang làm dở |
| 4 | Quản đốc | Kiểm bản sửa với tủ thực tế, chốt | Bản nháp | Chốt / trả lại | Sai thì về bước 3 |
| 5 | Kỹ thuật | Báo quản đốc, thủ kho, KD, **kế toán** có bản mới | Bản đã chốt | Bản mới có hiệu lực từ lệnh sản xuất sau | Kế toán cần biết để tính lại giá thành (C2 làm lại "khi định mức đổi") — thêm 22/11 |

### C2 — Tính giá thành chuẩn

| # | Ai | Làm gì | Vào | Ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Kế toán | Tính vật tư/tủ = Σ (lượng từng món trong định mức × đơn giá món đó) | Định mức C1, giá thép, giá từng phụ kiện | Vật tư/tủ | 6N: thép 22,57 kg × 22.900 ≈ 517 nghìn · khóa 6 × 45.000 = 270 nghìn · bản lề 12 × 3.500–5.000 · bột sơn ~70 nghìn · chân, dây hàn, carton → **1.055.544 đ** (G7, G8) |
| 2 | Kế toán | Tính chi phí chuyển đổi/tủ = (tổng chi phí tháng ngoài vật tư ÷ số tủ quy đổi 6N xưởng làm được/tháng) × hệ số mẫu | Chi phí tháng: lương trực tiếp 372,7 · gián tiếp 306,6 · thuê 183,6 · khấu hao 88,7 · điện 68,5 · gas 37,4 · bảo trì 18,0 · bán hàng 61,7 · khác 11,7 = **1.148,9 tr** | Chuyển đổi/tủ | ÷ **1.300 tủ/tháng** (năng lực 50 tủ quy đổi/ngày × 26 ngày) = **883.740 đ** × hệ số (6N = 1,00; 2K 0,76 — theo thời gian chiếm trạm hàn MIG, trạm chậm nhất) (G9; chạy lại `scripts/2_MoHinh_DoanhNghiep/lai_tung_mau.py` 09/11). Chia theo **năng lực**, không theo số bán — tháng làm ít thì chi phí thật/tủ cao hơn |
| 3 | Kế toán | Cộng → giá thành chuẩn; gửi giám đốc | 1 + 2 | Bảng giá thành chuẩn 7 mẫu | 6N: 1.055.544 + 883.740 = **1.939.284 đ** |
| 4 | Giám đốc | Xem; giá thành đổi nhiều thì sang C3 | Bảng giá thành | — | Ngoại lệ: giá thép biến động mạnh giữa quý → tính lại ngay |

### C3 — Đặt giá bán theo kênh

| # | Ai | Làm gì | Vào | Ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Giám đốc | Đặt giá niêm yết từng mẫu | Giá thành chuẩn, giá đối thủ (Hòa Phát) | Niêm yết | ≈ 94% niêm yết Hòa Phát (G2) |
| 2 | Giám đốc | Đặt mức giảm từng kênh | Niêm yết | Bảng giảm | Lẻ ~4% · đại lý 16% · dự án 10% (G3) |
| 3 | Giám đốc | Kiểm lãi/tủ bình quân không âm | Giá thành, giá bán bình quân | Bảng giá – lãi theo mẫu × kênh | 6N bình quân 2.006.400 − 1.939.284 = **+67.116 đ (3,3%)** — vì vậy 6N nâng lên 88% |
| 4 | Giám đốc | Gửi bảng giá cho KD | Bảng giá | KD báo giá đơn thường không phải hỏi | Ngoại lệ có chủ đích: đại lý 6N giá 1.873.200 − giá thành 1.939.284 = **−66 nghìn/tủ** sau khi gánh chi phí cố định chia đều; nhưng làm thêm tủ đó chỉ tốn thêm thật ~vật tư 1.055.544 → mỗi tủ **góp ~817 nghìn** trả tiền thuê, lương (khoản phải trả dù bán hay không) → vẫn bán, **khi xưởng còn chỗ trống** |

### C4 — Tính lãi dự kiến, phụ phí đơn lớn/gấp

| # | Ai | Làm gì | Vào | Ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | KD | Nhận yêu cầu, xác định là đơn gấp | Yêu cầu khách (mẫu, SL, hạn) · phần năng lực còn trống tới hạn (kế hoạch tuần K2) | Có / không qua C4 | **Quy tắc (Lập chốt 09/11, theo nguyên tắc, không theo con số cố định):** đơn gấp = hạn < 3 tuần **và** số lượng vượt phần năng lực còn trống tới ngày giao — tức muốn kịp hạn phải tăng ca / thuê xe / chen kế hoạch. Đơn nhỏ vừa phần trống (ví dụ 10 tủ) không gấp |
| 2 | KD | Lấy lãi theo bảng: (giá kênh − giá thành chuẩn) × SL | Bảng C2, C3 | Lãi theo bảng | Đơn 3 (80 tủ 6N, dự án, hạn 2 tuần): +3,3% |
| 3 | KD (hỏi quản đốc, thủ kho) | Cộng **mọi chi phí phát sinh lường trước được**, theo một danh mục cố định: tăng ca · xe thuê · cước lô thép nhỏ · (khoản khác giám đốc thêm vào danh mục) | Kế hoạch tuần (K2), lịch xe (K3), báo giá thép (K4) | Lãi dự kiến không phụ phí | Đơn 3: tăng ca 3.040.000 + xe thuê 6.000.000 → **−3,80 tr**. Danh mục cố định là để chặn lỗi hiện trạng: Đơn 2 tính tay sót cước lô thép, xe thuê (V1) |
| 4 | Máy tính được (công thức cố định) | Phụ phí hòa vốn = lỗ ÷ doanh thu | Bước 3 | % hòa vốn | Đơn 3: 3,80 ÷ 160,56 tr = **2,4%** |
| 5 | Giám đốc | Chọn phụ phí ≥ hòa vốn, duyệt | Bước 3–4, quan hệ khách | Phụ phí chọn, lãi dự kiến cuối | Đơn 3: 12% → **+15,47 tr (8,6%)**. Hiện chọn theo kinh nghiệm — nay có số hòa vốn làm sàn |
| 6 | KD | Ghi phụ phí vào báo giá gửi khách | Bước 5 | Báo giá (K1) | Khách không nhận → hạ phụ phí (không dưới hòa vốn) hoặc đổi hạn |

### C5 — Tính lãi thực từng đơn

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

---

## 3. ③ Quy trình tin học hóa (làm bằng cách nào trên hệ thống)

Cột "Trường hợp": **G** giữ nguyên (đổi giấy sang máy) · **M** máy làm thay · **B** bỏ · **T** thêm bước mới vì có hệ thống.

### C1

| # | Người / máy | Màn hình · trường chính | Kiểm tra, tự tính | Trạng thái · quyền | Đầu ra | TH |
|---|---|---|---|---|---|---|
| 1 | Kỹ thuật (lần đầu, có thể nạp bằng script) | Mẫu tủ: mã, tên, nhóm, ĐVT, kích thước, làm sẵn/theo đơn, ảnh · Định mức: dòng vật tư (mã, SL, ĐVT), dòng cụm con trỏ định mức cấp dưới | Bắt buộc mã, SL; **máy tự nổ định mức 3 cấp** ra tổng vật tư/tủ | Nháp · kỹ thuật được tạo/sửa | Định mức nháp | G + M |
| 2 | Kỹ thuật | Bảng công đoạn: công đoạn, trạm, phút | Máy tự tính chi phí công đoạn = phút × chi phí giờ trạm | Nháp | — | G + M |
| 3 | Kỹ thuật | Sửa nhỏ: tạo bản mới từ bản đang dùng, ghi lý do | Bản cũ không sửa được | Nháp | — | G + M |
| 4 | Quản đốc | Mở định mức nháp, kiểm, chốt | Chỉ quản đốc được chốt | Nháp → **Đã chốt** (không sửa được nữa) | Định mức có hiệu lực | G (duyệt trên máy thay ký giấy) |
| 5 | Máy | Đánh dấu định mức mặc định của mẫu; sửa = tạo phiên bản mới từ bản cũ | Bản cũ vẫn gắn với đơn đang chạy | Bản cũ: hết mặc định | Phiên bản mới | M + T |
| — | — | Báo quản đốc, thủ kho, KD, kế toán có định mức mới | Thông báo tự động | — | — | T (thay báo Zalo) |

### C2

| # | Người / máy | Màn hình · trường chính | Kiểm tra, tự tính | Trạng thái · quyền | Đầu ra | TH |
|---|---|---|---|---|---|---|
| 1 | Máy | Giá vật tư trên định mức lấy theo giá tồn / giá mua gần nhất | Tự lấy | — | Vật tư/tủ | M (bỏ tính tay Excel) |
| 2 | Máy | Chi phí chuyển đổi = Σ (phút × chi phí giờ trạm) — **hoặc** hệ số × 883.740 (xem chỗ hở H1) | Tự tính | — | Chuyển đổi/tủ | M |
| 3 | Máy | Giá thành chuẩn = 1 + 2, hiện trên định mức | Tự cộng | — | Giá thành từng mẫu | M |
| 4 | Kế toán | Bấm cập nhật giá thành hàng loạt khi giá thép / chi phí chung đổi | — | Kế toán được chạy | Mọi định mức có giá mới | T |
| 5 | Giám đốc | Xem báo cáo giá thành 7 mẫu | Chỉ đọc | — | — | G |

### C3

| # | Người / máy | Màn hình · trường chính | Kiểm tra, tự tính | Trạng thái · quyền | Đầu ra | TH |
|---|---|---|---|---|---|---|
| 1 | Giám đốc | Bảng giá niêm yết: mẫu, giá, ngày hiệu lực | Bắt buộc ngày hiệu lực | Chỉ giám đốc sửa | Giá niêm yết | G |
| 2 | Giám đốc | Quy tắc giảm theo nhóm khách: lẻ / đại lý / dự án, % giảm | — | Chỉ giám đốc sửa | Mức giảm | G |
| 3 | Máy | Báo cáo giá – lãi theo mẫu × kênh từ giá niêm yết, mức giảm, giá thành | Tự tính | — | Bảng giá – lãi | M (thay Excel riêng của giám đốc) |
| 4 | Máy | Báo giá chọn khách → **tự áp giá và mức giảm** của nhóm khách | Tự áp | KD không sửa được mức giảm (tùy quyết định) | — | M (KD không phải tra bảng) |

### C4

| # | Người / máy | Màn hình · trường chính | Kiểm tra, tự tính | Trạng thái · quyền | Đầu ra | TH |
|---|---|---|---|---|---|---|
| 1 | Máy | Báo giá có hạn giao < 3 tuần **và** SL > phần năng lực còn trống tới hạn → đánh dấu "đơn gấp" | Điều kiện tự xét — phần trống lấy từ K2 (Kế hoạch & sản xuất) khi hệ thống hoàn chỉnh. Khi dựng K7 trước K2 (để chạy thử): dùng số ước lượng = phần năng lực dự án ~10,5 tủ/ngày × số ngày làm việc tới hạn (Giả định G5, G6, G23; chưa trừ đơn đã nhận) | — | Bật phần tính lãi | M + T |
| 2 | Máy | Lãi theo bảng từng dòng = (giá bán − giá thành) × SL | Tự tính | — | Lãi theo bảng | M |
| 3 | KD | Nhập chi phí phát sinh dự kiến: tăng ca (giờ × đơn giá), xe thuê (chuyến × giá), cước lô thép | Bắt buộc khi là đơn lớn/gấp (nhập 0 nếu không có) | — | — | G (vẫn phải hỏi quản đốc, thủ kho — nay ghi vào máy) |
| 4 | Máy | Lãi không phụ phí, **phụ phí hòa vốn %** | Công thức cố định | — | % hòa vốn | M (thay "chưa có công thức") |
| 5 | Giám đốc | Nhập phụ phí chọn; duyệt | Không cho duyệt nếu phụ phí < hòa vốn (cảnh báo, giám đốc vẫn được vượt có ghi lý do) | Nháp → **Chờ giám đốc duyệt** → Đã duyệt | Lãi dự kiến cuối | T |
| 6 | KD | Gửi báo giá đã duyệt cho khách (in, email) | Chỉ gửi được khi đã duyệt | Đã duyệt → Đã gửi | Báo giá | G |

### C5

| # | Người / máy | Màn hình · trường chính | Kiểm tra, tự tính | Trạng thái · quyền | Đầu ra | TH |
|---|---|---|---|---|---|---|
| 1 | Máy | Khi đơn lớn/gấp được ký → mở "hồ sơ lãi đơn" gắn với đơn | Tự tạo | — | Hồ sơ lãi đơn | T |
| 2 | Người ở khâu phát sinh | Phiếu lĩnh, chuyến xe thuê, hóa đơn cước, phiếu làm lại **ghi mã đơn / hồ sơ** | Bắt buộc mã đơn khi lĩnh cho đơn làm mới | — | — | T (chỗ bắt buộc mới — nền của 2.2) |
| 3 | Máy | Tự cộng chi phí đã gắn đơn; trừ vào doanh thu | Tự tính | — | Lãi thực | M (thay chờ khóa sổ quý) |
| 4 | Máy | Báo cáo lãi thực / dự kiến từng đơn | Tự tính | Giám đốc, kế toán xem | Bảng so sánh | M |
| — | — | Khóa sổ quý, giá thành theo chế độ kế toán | — | — | — | G (vẫn ở MISA) |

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
(K1) [Đơn bán] ──mở──▶ [Hồ sơ lãi đơn] ◀── [Lệnh SX] (K2, ghi hồ sơ) ◀── [Phiếu lĩnh] (K3, theo lệnh → theo hồ sơ)
                              ▲  ▲  ▲
          [Hóa đơn mua xe thuê, cước] (K4)  [Tăng ca] (K6)  [Hóa đơn bán, tiền về] (K9 ⇄ MISA)
                              │
                              ▼
                       Lãi thực ── so ── lãi dự kiến ──▶ K8 Báo cáo
```

**Chỗ máy tự chuyển tiếp:** nổ định mức 3 cấp · giá vật tư → giá thành · nhóm khách → giá và mức giảm trên báo giá · đơn → hồ sơ lãi đơn ·
lệnh SX mang mã hồ sơ xuống phiếu lĩnh · chi phí gắn hồ sơ → lãi thực.

**9 điểm nối với khối khác:** vật tư (K3) · giá mua (K4) · trạm (K5) · lương (K6) · chi phí chung (K9) · nhóm khách, báo giá, đơn (K1) ·
lệnh, làm lại (K2) · phiếu lĩnh, chuyến xe (K3) · hóa đơn bán (K9).

---

## 5. ⑤ Ánh xạ lên DocType

Thứ tự fit-gap: DocType có sẵn → sửa trường có sẵn (`Customize Form`) / thêm trường (`Custom Field`) → cấu hình (Workflow, Notification) → DocType mới → code trong app riêng.
Ký hiệu: ✔ có sẵn · ✚ tự thêm (cấu hình, không code) · ✎ cần code nhỏ (`Server Script` / app riêng).

### C1 — Mẫu tủ, định mức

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

### C2 — Giá thành chuẩn

| Bước ③ | DocType · trường | |
|---|---|---|
| Giá vật tư | `BOM.rm_cost_as_per`: chọn `Valuation Rate` (giá tồn) / `Last Purchase Rate` (giá mua gần nhất) / `Price List` | ✔ |
| Chi phí giờ trạm | `Workstation.hour_rate`, dựng từ bảng con `Workstation Cost` (`operating_component`, `operating_cost`: điện, khấu hao, lương…) | ✔ |
| Giá thành | `BOM`: `raw_material_cost` + `operating_cost` = `total_cost` | ✔ |
| Cập nhật hàng loạt | `BOM Update Tool` | ✔ |
| Báo cáo giá thành 7 mẫu | Có `BOM Explorer`, `BOM Stock Analysis` nhưng không phải bảng giá thành gọn → báo cáo tự tạo (`Report Builder` trên `BOM`) | ✚ |
| Chi phí chung ngoài xưởng (thuê văn phòng, bán hàng, quản lý) | Không có chỗ trong `BOM` → xem **H1** | ? |

### C3 — Giá bán theo kênh

| Bước ③ | DocType · trường | |
|---|---|---|
| Giá niêm yết | `Price List` (một bảng bán "Niêm yết": `selling` = 1) · `Item Price`: `item_code`, `price_list`, `price_list_rate`, `valid_from` | ✔ |
| Mức giảm theo kênh | `Customer Group` (lẻ / đại lý / dự án) · `Pricing Rule`: `apply_on` = Item Group, `customer_group`, `rate_or_discount` = Discount Percentage, `discount_percentage` | ✔ |
| Quyền | `Item Price`: vai trò `Sales Master Manager` · `Pricing Rule`: `Sales Manager` → gán cho giám đốc | ✔ |
| Bảng giá – lãi mẫu × kênh | Báo cáo tự tạo: `Item Price` × `Pricing Rule` × `BOM.total_cost` | ✎ (Query Report nhỏ) |

### C4 — Lãi dự kiến, phụ phí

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

### C5 — Lãi thực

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

### Vai trò rút ra từ K7 (cho bảng vai trò chung)

| Người thật | Vai trò hệ thống (có sẵn) | Làm gì trong K7 |
|---|---|---|
| Kỹ thuật | `Item Manager`, `Manufacturing User` (bỏ quyền Gửi `BOM`) | Tạo, sửa mẫu tủ, định mức nháp |
| Quản đốc | `Manufacturing Manager` | Chốt định mức |
| Kế toán | **Vai trò mới "Kế toán giá thành"** (tạo trên giao diện), cấp quyền tạo/đọc `BOM Update Tool` + đọc `BOM` (Claude quyết 22/11). Không dùng `Manufacturing Manager`: `bom_update_tool.json` chỉ cấp cho vai trò này, nhưng vai trò này cũng được Gửi (chốt) `BOM` → trái quy tắc "chỉ quản đốc chốt". Khi dựng: kiểm công cụ cập nhật có cần quyền ghi `BOM` không | Cập nhật giá thành |
| Giám đốc | `Sales Master Manager`, `Sales Manager` | Giá niêm yết, mức giảm, duyệt báo giá đơn lớn/gấp |
| Kinh doanh | `Sales User` | Lập báo giá, nhập chi phí phát sinh |

---

## 6. Chỗ hở lộ ra (bước sau soi lại bước trước) — cần Lập quyết

| # | Chỗ hở | Lộ ra ở | Hệ quả | Phương án |
|---|---|---|---|---|
| **H1** | Giá thành của giám đốc = vật tư + **hệ số × 883.740** (gồm cả thuê, quản lý, bán hàng). ERPNext tính chi phí chuyển đổi = **phút × chi phí giờ trạm** — mà **phút/công đoạn chưa bấm giờ** | ②C2 → ⑤ | Không nạp thẳng được cách tính hiện tại | ~~(a) dồn toàn bộ vào `Workstation Cost` · (b) giữ hệ số, báo cáo riêng~~ → **thay bằng phương án A/B mục "Kiểm lại H1" dưới bảng (22–23/11)** |
| **H2** | Lãi gộp có sẵn trên báo giá dùng **giá tồn kho** (`valuation_rate`), không phải giá thành chuẩn | ⑤C4 | Tủ làm sẵn: giá tồn chỉ gồm vật tư + công đoạn đã ghi → lãi hiện cao hơn thật | Lãi dự kiến tính bằng `Server Script` lấy `BOM.total_cost` (**+ phần chi phí ngoài sản xuất / tủ nếu H1 chọn A**); không dùng `gross_profit` có sẵn — **Claude quyết 22/11** (một cách duy nhất hợp lý, hậu quả nhẹ) |
| **H3** | Tăng ca ở Frappe HR không tự vào `Project` | ⑤C5 | Lãi thực thiếu tăng ca (Đơn 3: 3,04 tr) | Ghi tăng ca vào `Timesheet` gắn dự án · hoặc cộng bằng báo cáo riêng — **chuyển sang K6** (quyết khi làm K6, 22/11) |
| **H4** | `gross_margin` lấy doanh thu từ **hóa đơn bán trong ERPNext** — câu hỏi "hóa đơn lập ở đâu" (bước 3, câu hỏi 1) **vẫn treo** | ⑤C5 | Nếu hóa đơn chỉ lập ở MISA → doanh thu = 0 → lãi thực âm sai | (a) Lập `Sales Invoice` trong ERPNext rồi đẩy sang MISA (K9) · (b) Lãi thực tính trên `total_sales_amount` (theo đơn) bằng báo cáo riêng |
| H5 | Làm lại, bảo hành, chi phí chuyển đổi chuẩn không tự vào hồ sơ đơn | ②C5 → ⑤ | Lãi thực thiếu khoản | Làm lại: phiếu kho thêm gắn dự án (đã tự vào) · bảo hành, chuyển đổi: cộng trong báo cáo — **Claude quyết 22/11** |
| ~~H6~~ | ~~Quy tắc đơn gấp~~ — **Lập chốt 09/11:** hạn < 3 tuần **và** vượt phần năng lực còn trống (theo nguyên tắc). Hệ quả mới: điều kiện tự xét cần K2 tính được phần trống | ②C4 | — | Đã quyết |

**✅ H1 — Lập chọn phương án C (23/11)** — thay A/B dưới đây. Lập: "không xem bất cứ thứ gì là tuyệt đối… miễn là hợp lý"; hiện trạng (cách giám đốc tính tay) giữ nguyên trong hồ sơ, C là cách hệ thống cải tiến.
1. **Hai con số, hai mục đích:** *giá thành sản xuất* = vật tư + chi phí tại xưởng (lương thợ, khấu hao máy, điện, gas, bảo trì, phần thuê xưởng, lương quản đốc / thủ kho) → `BOM` + `Workstation Cost` → giá trị tủ trong kho ·
   *giá thành đầy đủ* = giá thành sản xuất + phụ phí bán hàng, văn phòng → chỉ dùng báo giá, lãi dự kiến, lãi thực (`Server Script` của H2, C5). Phụ phí **không vào giá tồn kho**.
2. **Chi phí tại xưởng chia theo từng trạm:** chi phí giờ trạm = các khoản của trạm (`Workstation Cost`, mỗi khoản một `operating_component` + tài khoản riêng) ÷ giờ chạy bình thường/tháng.
   Giá thành mẫu = Σ (phút ở trạm × chi phí giờ trạm). Hệ số mẫu không nhập nữa — tự ra từ phút.
3. **Phụ phí bán hàng, văn phòng theo giờ:** tổng chi phí tháng phần này ÷ tổng giờ sản xuất bình thường → mức phụ phí/giờ; phụ phí tủ = giờ sản xuất tủ × mức. Kế toán cập nhật đầu quý.
4. **Tự chỉnh từ dữ liệu thật:** phút ban đầu là Giả định → sau 1–2 tháng, quản đốc so giờ thật trên `Job Card` với phút định mức, chỉnh → kế toán chạy `BOM Update Tool`.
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

**Phụ thuộc ngược lộ ra:** C5 chỉ ra số đúng khi K3 ghi phiếu lĩnh theo lệnh có dự án (yêu cầu 2.2) và K2 tạo lệnh có `project` — đúng như thứ tự phụ thuộc ở `NhuCau.md`.
**Dữ liệu ERPNext đang chạy là số cũ** (định mức 24,36 kg/tủ, giá 22.500 đ/kg — `NguonDuLieu_MasterData.md` mục 2) ≠ số bức tranh 26/10 (22,57 kg, 22.900 đ) → khi dựng thật (⑥) phải nạp lại.

## 7. Việc tiếp theo

- Lập quyết H1, H4 (ảnh hưởng nhiều nhất), xác nhận H6.
- ⑥ Dựng thật K7 trên hệ thống đang chạy (sau khi quyết H1).
- Khối kế tiếp theo tầng phụ thuộc: K3 (Kho) hoặc K4 (Mua) — tầng chứng từ, dùng định mức của K7.

- **Quyết định mới (Lập 09/12) thay thế H1 phương án C điểm 4** ("phút tự chỉnh từ giờ thật trên phiếu công đoạn"): phiếu công đoạn chỉ ghi số lượng; chỉnh phút theo giờ thật → Hướng phát triển. Lý do: ERPNext chặn giờ chồng trên một trạm khi chạy xen nhiều mẫu; xưởng chưa phủ wifi (xem K2 mục 6).
