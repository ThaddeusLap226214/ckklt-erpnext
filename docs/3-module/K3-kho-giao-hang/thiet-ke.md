# K3 — Kho & giao hàng

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Claude làm 09/12 — **chờ Lập duyệt** |
| ② · ③ + fit-gap tinh · ④ · tiêu chí chấp nhận | Agent soạn 09/12 — **chờ Claude rà** |
| ⑦ Dựng · ⑧ Nghiệm thu | Claude làm 09/12: 3 kịch bản, 50/50 mục khớp — `trien-khai.md` |

Nguồn: `../../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 3.3 (khâu Kho, Giao hàng), mục 4 (dòng K3) · `../../1-ho-so-doanh-nghiep/BoChungTu/BoChungTu.md` mục 2.1, 2.2, 2.4, 2.5 · `NhuCau.md` (1.1, 1.3, 2.2, 3.1, 3.4, 5.1).

## 0. Vai trò trong hệ thống

Mọi lần hàng vào / ra kho và mọi chuyến xe. Chủ quản danh mục **vật tư, kho, xe**, kế hoạch **lịch chuyến**; số tự tính **tồn, tồn khả dụng**.

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | K4 Mua | Đơn mua (để nhập) |
| Nhận | K2 Sản xuất | Đề nghị lĩnh theo lệnh; thành phẩm làm xong |
| Nhận | K1 Bán hàng | Yêu cầu xuất đã được cho phép |
| Nhận | K7 Giá thành | Định mức vật tư (lĩnh theo lệnh, bảng kê phôi) |
| Giao | K1 Bán hàng | Tồn khả dụng; chuyến trống; phiếu xuất (để lập hóa đơn) |
| Giao | K2 Sản xuất | Tồn vật tư, thành phẩm (lập kế hoạch) |
| Giao | K4 Mua | Phiếu nhập, kết quả kiểm nghiệm (khớp 3 giấy, trừ tiền) |
| Giao | K7 Giá thành | Giá vốn xuất kho của phiếu giao; phiếu làm lại / bảo hành gắn đơn; chuyến xe thuê (lãi thực) |
| Giao | K9 MISA | Phiếu nhập / xuất, tổng hợp xuất tháng |
| Giao | K8 Báo cáo | Tồn, nhập – xuất, kiểm kê, giao đúng hạn |

## 1. ① Phân rã

| Mã | Việc con | Ai làm | Giấy tờ | Yêu cầu con | Kết quả rõ |
|---|---|---|---|---|---|
| C1 | Giữ danh mục vật tư, kho | Thủ kho | ND4 | 3.1 | Mỗi vật tư một mã dùng chung (không còn mã Excel ≠ mã MISA) |
| C2 | Nhập kho vật tư mua | Thủ kho | KHO1, MUA3 | 3.1 | Phiếu nhập gắn đơn mua; phiếu cân NCC đính kèm |
| C3 | Kiểm nghiệm vật tư | Quản đốc | KHO6 | 3.4 | Kết luận đạt / không đạt (độ dày thép, thử khóa) gắn phiếu nhập |
| C4 | Xuất vật tư theo phiếu lĩnh (ghi lệnh, đơn) | Thủ kho | KHO2 | 2.2 | Vật tư xuất gắn lệnh → đơn |
| C5 | Nhập kho thành phẩm | Thủ kho | SX9 | 1.1, 5.1 | Thành phẩm nhập gắn lệnh, đơn |
| C6 | Theo dõi tồn, tồn khả dụng | Thủ kho | KHO3, KHO4, KHO8 | 1.1, 5.1 | Tồn tức thời; tồn khả dụng = tồn − đã giữ cho đơn |
| C7 | Kiểm kê | Thủ kho | KHO5 | 3.1 | Biên bản kiểm kê; chênh lệch được điều chỉnh |
| C8 | Lập lịch chuyến xe | Thủ kho | BH12 | 1.3 | Lịch ngày × xe × chuyến; chuyến còn trống |
| C9 | Xuất kho giao khách, biên bản giao nhận | Thủ kho | BH5, BH6 | 1.1, 3.1 | Phiếu xuất gắn đơn; biên bản ký đính kèm |
| C10 | Ghi chuyến thực, thuê xe ngoài, phí vận chuyển | Thủ kho | BH13 | 1.3, 2.3 | Chuyến thực + phí gắn đơn |

Luồng vật tư: C2 → C3 → C6 → C4. Luồng thành phẩm: C5 → C6 → C8 → C9 → C10. Kiểm kê C7 định kỳ.

## 2. ② Quy trình nghiệp vụ từng việc con (làm cái gì — không phụ thuộc máy tính)

Số liệu lấy từ `KichBan_Thang11.md`; mọi con số của mô hình doanh nghiệp là **Giả định** (nhãn Gn / Kn ở đầu kịch bản) trừ khi ghi **Nguồn thật** [số]; ngày giờ, số giấy là ví dụ (G30).
Thủ kho làm trên **một máy PC kho** (hiện là file Excel 4 sheet `Ton`, `Nhap`, `Xuat`, thành phẩm — KHO3). Ba đơn xuyên suốt như K1: **Đơn 1** Trường THPT B (100 tủ 6N, lấy từ kho, giao 11–12/11) · **Đơn 2** Nhà máy C (200 tủ 2K, 2 đợt) · **Đơn 3** Bệnh viện D (80 tủ 6N, đơn gấp, có xe thuê).
Khi bảo vệ, **Demo** chạy chuỗi giao hàng (C9 → C8 → C10 trên Đơn 1 và Đơn 3) và chuỗi nhập thép (C2); **Trình bày** chỉ nói.

### C1 — Giữ danh mục vật tư, kho

Neo: dữ liệu nền ND4 (mục 0 kịch bản) và ngày ⑤ T3 10/11 (phụ kiện về, kế toán nối mã MISA — V5) · **Trình bày**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Thủ kho | Có vật tư mới hoặc đổi quy cách: thêm dòng vào sheet `DanhMuc`: mã, tên, nhóm, ĐVT | báo giá / mẫu NCC | ND4 | Hiện **không ai kiểm** (ND4 "Ai kiểm: Không ai"); trùng mã không bị chặn |
| 2 | Kế toán | Gán mã MISA riêng cho vật tư, nối tay với mã Excel | ND4 | ND4 (mã MISA) | **Nguồn thật** V5: mã chưa khai báo hoặc khác nhau thì nhập khẩu MISA báo lỗi |
| 3 | Thủ kho | Chia kho: nguyên vật liệu · bán thành phẩm · dở dang · thành phẩm · phế phẩm | — | ND4 | 5 kho là Giả định mô hình (đã nạp MVP 04/12); kịch bản chỉ nhắc "Kho thành phẩm" (BH5) và "bãi bán thành phẩm" |
| 4 | Thủ kho | Ghi ĐVT mỗi vật tư: thép kg · bột sơn thùng (1 thùng = 25 kg, Giả định theo KHO7 "÷ 25") · khóa bộ | ND4 | ND4 | Đếm kiểm kê bột sơn theo thùng (13,5 thùng) nhưng giá theo kg (70.000 đ/kg) → cần quy đổi |

### C2 — Nhập kho vật tư mua

Neo: ngày ⑤ T6 06/11 08:30–17:00 (thép tuần, đơn `DH-26/1102-01`) và T3 10/11 (thép + phụ kiện) · **Demo** (chuỗi nhập thép, kèm C3)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | NCC → thủ kho | Hàng về kèm phiếu cân / phiếu giao; thủ kho cân sàn (thép) hoặc đếm theo thùng nguyên đai (phụ kiện) | MUA2 | MUA3 | 06/11 cân **5.702 kg**, đơn ước 5.695 (+7 kg = +0,12%); phụ kiện không bóc từng cái (10/11) |
| 2 | Quản đốc | Đo độ dày vài tấm bằng panme | MUA3 | — | **Không ghi số đo** (KHO1 "Ai kiểm"); đạt thì không lập biên bản (KHO6 chỉ khi hàng không đạt) |
| 3 | Thủ kho | 17:00 lập phiếu nhập kho 01-VT (`PN-26/1106-01`), thêm dòng sheet `Nhap`, số lượng = **kg cân thực**, không theo đơn | MUA2, MUA3 | KHO1 | 5.702 × 22.900 = 130.575.800 đ, khác đơn 130.415.500 (chênh 160.300 = 7 kg × 22.900); đơn giá 22.900 = giá đơn mua |
| 4 | Thủ kho | Kẹp phiếu cân với phiếu nhập; chuyển liên 2 + phiếu cân sang kế toán (T4 sau 3–5 ngày) | KHO1, MUA3 | KHO1 liên 2 | Kế toán khớp 3 giấy (đơn mua, phiếu nhập, hóa đơn) — thuộc K4; hóa đơn NCC về email sau (MUA4) |

### C3 — Kiểm nghiệm vật tư

Neo: ngày ⑩ T2 23/11 08:30–10:00 (5 khóa kẹt, lô `PN-26/1110-02`) và 26/11 16:00 (đổi hàng) · **Trình bày** (hiếm: 1 lần trong tháng)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Bàn lắp → quản đốc | Phát hiện 5 khóa kẹt lõi, báo quản đốc | — | — | Phiếu nhập 10/11 đếm "thùng nguyên đai" nên lỗi chỉ lộ khi lắp (KHO6) |
| 2 | Thủ kho, quản đốc, kế toán kiêm mua hàng | Thử lại 40 khóa cùng thùng (không thêm khóa lỗi), lập biên bản kiểm nghiệm 03-VT: lô, phương thức, kết quả **đạt 40/40 thử thêm, không đạt 5** | KHO1 | KHO6 | **Quản đốc kết luận** đạt / không đạt (đo độ dày thép, thử khóa); không có số lô khóa nên không biết tủ đã bán có khóa cùng đợt không (V13) |
| 3 | Kế toán kiêm mua hàng | Báo NCC Phụ kiện B qua Zalo kèm ảnh; ý kiến: **đổi 5 khóa, không trừ tiền** | KHO6 | — | Giá khóa 45.000 đ (Nguồn [23]) → 5 khóa = 225.000 đ |
| 4 | NCC → thủ kho | 26/11 16:00 giao 5 khóa đổi, nhận lại 5 khóa lỗi; thủ kho ghi "đổi hàng" | KHO6 | KHO6 (phần xử lý) | **Tồn không đổi** |

### C4 — Xuất vật tư theo phiếu lĩnh

Neo: T3 03/11 07:50 và 16:45 (loại ①; cùng ngày với K2.C6) · **Demo** (ghép K2.C6)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Quản đốc (K2.C6) | Đề nghị lĩnh phôi cho trạm đầu (cắt, đột) theo việc ngày; phụ kiện cho bàn lắp theo số tủ lắp trong ngày | SX10 | SX3 | Không lĩnh cả tuần; các khâu sau lấy từ bãi bán thành phẩm. 03/11: phôi **1.166 kg** = 52,5 tủ × 22,2 kg (Giả định G7) |
| 2 | Thủ kho | Đếm phôi cấp đủ cỡ, cấp phụ kiện; thợ nhận | SX3 | — | Không cấp quá tồn |
| 3 | Thủ kho | 16:45 ghi dòng xuất vật tư theo phiếu lĩnh trong ngày vào sheet `Xuat` | SX3 | KHO2 | **Mới (K2.C6):** dòng ghi mã lệnh và mã đơn (hiện chỉ ghi lệnh tuần, V7) — nền cho lãi thực K7.C5; không lập 02-VT từng lần |
| 4 | Thủ kho | Làm lại / hỏng bù: xuất bù vật tư gắn lệnh làm lại (K2.C7) | SX6 | KHO2 | Ví dụ 25/11: bột sơn bù 14 × 1,2 = 16,8 kg (KB-3 của K2) |

Tổng hợp xuất tháng (KHO7) **không phải việc của khối này** — Claude quyết 09/12: thuộc K9; trong hệ thống nó là báo cáo tự ra từ dòng xuất của C4.

### C5 — Nhập kho thành phẩm

Neo: T3 03/11 17:00 (loại ①, cùng K2.C4) và T4 25/11 17:00, T4 02/12 08:00 (xác nhận hàng đủ cho Đơn 2) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Tổ trưởng / quản đốc (K2) | Báo số tủ làm xong trong ngày | SX4 | — | K2 chỉ báo; không nhập kho (Claude quyết 09/12) |
| 2 | Thủ kho | Sau 17:00 đếm, ghi dòng nhập thành phẩm theo mẫu | SX4 | SX9, KHO3 | 03/11 nhập 18 + 10 + 7 + 4 + 3 = **42** tủ = 252 ÷ 6 |
| 3 | Quản đốc + thủ kho | Đơn lấy từ làm mới: xác nhận hàng làm theo đơn đã đủ rồi mới xếp lịch giao | SX9, KHO3, KHO4 | — | 25/11 xác nhận đủ 2K đợt 1 (tồn 10 + 110 tủ mới); 02/12 đủ đợt 2 (80 tủ 2K) |

### C6 — Theo dõi tồn, tồn khả dụng

Neo: ngày ① T3 03/11 07:45 và 17:15 (KHO3, KHO4) và ngày ③ T7 07/11 13:00 (KHO8) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Thủ kho | 07:45 mở Excel nhập–xuất–tồn: tồn đầu hôm nay = tồn cuối hôm qua (sheet `Ton`) | KHO3 | KHO3 | File nằm **một máy kho**; người khác không mở được (V16) |
| 2 | Thủ kho | 17:15 chụp ảnh bảng tồn gửi nhóm Zalo quản lý | KHO3 | KHO4 | KD, quản đốc, giám đốc chỉ thấy tồn **cuối ngày** (không ai kiểm) |
| 3 | Thủ kho | T7 13:00 đếm tồn thành phẩm + vật tư chính, chốt tồn tuần (thép đã gồm lô nhập 06/11) | KHO3 | KHO8 | Quản đốc lập K1 từ KHO8 (K2.C1); tuần 07/11: tồn thành phẩm 220 |
| 4 | KD | Muốn hứa đơn lấy từ kho: gộp **tồn thực − đã hứa chưa giao + sắp xong** từ ba chỗ | KHO4, BH14, SX1 | — | V3: 6N Excel 21, 11 khách chờ → khả dụng 10 (số trong V3) |

### C7 — Kiểm kê

Neo: ngày ⑧ T2 30/11 14:00–17:00 (KHO5, cuối tháng: thép phôi, bột sơn, thành phẩm) · **Trình bày** (hằng tháng; đếm lâu, không đem demo)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Thủ kho | Đếm thép phôi, bột sơn, thành phẩm; kế toán chứng kiến; quản đốc xác nhận phần dở dang | KHO3 | — | Hằng tháng đếm nhanh; cuối năm toàn bộ |
| 2 | Thủ kho | Lập biên bản 05-VT so sổ Excel, MISA, số đếm | KHO3 | KHO5 | 30/11: thép 9.412 → thực 9.325 (**−87 kg**); bột sơn 14 → 13,5 thùng (**−0,5**); thành phẩm 204 → 202 (**−2**: 6V −1 trưng bày, 1T −1 bán lẻ chưa ghi xuất) — số là ví dụ (G24, G30) |
| 3 | Giám đốc | Cho ý kiến xử lý lệch | KHO5 | KHO5 | 30/11: "ghi nhận thiếu chờ xử lý" — chưa điều chỉnh sổ |

### C8 — Lập lịch chuyến xe

Neo: ngày ⑥ T3 10/11 16:30 (lịch 11–12/11), 26/11 16:30 (27–28/11), 02/12 16:30 (03–04/12); ngày ⑦ 30/11 17:40 (01/12 xe công ty, 02/12 xe thuê) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Thủ kho (hoặc quản đốc) | Sau khi kế toán xác nhận điều kiện thanh toán: lập lịch ngày × xe × chuyến, gửi lái xe trong nhóm "Kho – Giao hàng"; lái xe nhận | BH3, BH14 | BH12 | 11/11: chuyến 1–3 × 24 tủ; 12/11: chuyến 4 (24), 5 (4) — Đơn 1 |
| 2 | Thủ kho | Tính tải: xe tải 2,5 t công ty **2,5 chuyến/ngày, 24 tủ/chuyến**; vượt thì thuê xe ngoài 3.000.000 đ/chuyến (Giả định G20, G21) | BH12 | — | Hiện tính tay Excel; **không ai tính tải trước** (BH12 "Ai kiểm") — V12 |
| 3 | KD | Khi hứa ngày giao: muốn biết xe ngày đó đã kín chưa | — | — | Hiện chưa thấy, phải hỏi (V12); K1.C3 cần "xe trống" |

Giao dồn 30/11–04/12 (⑦): nhu cầu thực (11 − 4,4) + 8 = **14,6 chuyến** so với xe công ty 5 × 2,5 = **12,5** → vượt 2,1 → **thuê 2 chuyến** = 6.000.000 đ (Giả định K6, G3).

### C9 — Xuất kho giao khách, biên bản giao nhận

Neo: T3 03/11 10:30 (3 tủ 6V Phòng gym Z, khách ký 10:42, loại ①) và T4 11/11 07:45 (72 tủ Đơn 1, loại ⑥) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | KD (K1.C6) | Báo yêu cầu xuất (tin BH14) | BH3 | BH14 | K1 đã thiết kế: phiếu giao nháp = tin BH14 |
| 2 | Kế toán (K1.C7) | Xác nhận điều kiện thanh toán (cọc, thu khi giao, dư nợ so hạn mức) | BH14 | — | Thủ kho **chỉ soạn khi kế toán đã xác nhận**; vượt hạn mức hoặc giao trước cọc thì giám đốc duyệt |
| 3 | Thủ kho | Soạn hàng, so số soạn với BH14 / BH3 bằng mắt | BH14 | — | Khách **tự lấy tại kho** (Siêu thị M 13:00): không có xe, vẫn lập phiếu xuất |
| 4 | Thủ kho | Lập phiếu xuất 02-VT (3 liên), ghi sheet thành phẩm | BH14, KHO4 | BH5, KHO3 | `PX-26/1111-01` 72 tủ 6N; liên 1 nơi lập, liên 2 kế toán, liên 3 lái xe / khách; **tiền mặt** (khách L5): giám đốc nhận tiền vào két rồi mới xuất (KT1) |
| 5 | Lái xe + thủ kho | Giao hàng; khách kiểm và **ký biên bản mỗi chuyến** | BH5, BH12 | BH6 | `BB-26/1103-01` (10:42). Đơn 1: 5 biên bản chuyến; nghiệm thu 13/11 100/100, hiệu trưởng ký, `BB-26/1113-01` |
| 6 | Lái xe | Mang bản gốc biên bản về kế toán | BH6 | BH6 gốc | Kế toán kiểm chữ ký trước khi xuất hóa đơn điện tử (K1.C8) |

### C10 — Ghi chuyến thực, thuê xe ngoài, phí vận chuyển

Neo: ngày ⑦ T4 02/12 (xe thuê 24 + 8 tủ cho Bệnh viện D, hóa đơn `HD-X-0231`) và ngày ⑥ 28/11 (biên lai bốc xếp Đơn 2) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Thủ kho | Đặt xe thuê: báo hãng xe lịch chuyến (24/11 qua Zalo hãng xe cho chuyến 02/12) | BH12 | BH13 (tin báo giá) | 2 chuyến × **3.000.000** = **6.000.000** đ (Giả định K6, chưa có báo giá xe) |
| 2 | Lái xe / hãng xe | Giao 32 tủ (24 + 8), khách ký biên bản | BH5, BH12 | BH6 | Bệnh viện D ký |
| 3 | Kế toán | Nhận hóa đơn hãng xe; giám đốc duyệt, chi UNC trong ngày | BH13 | BH13 (hóa đơn `HD-X-0231`) | ≥ 5 triệu đồng phải chuyển khoản (Nguồn [93]) |
| 4 | Lái xe | Nộp biên lai bốc xếp tại cổng (xe công ty) | — | biên lai | 28/11, Đơn 2; **kịch bản chưa ghi số tiền** |
| 5 | Kế toán | Cộng phí xe vào chi phí đơn (Excel lãi đơn) | BH13 | — | Hiện cộng tay (V1); K7.C5 lấy từ khối này |

## 3. ③ Tin học hóa + fit-gap tinh

Đi đúng luồng màn hình có sẵn của ERPNext (nút **Tạo →** sinh chứng từ sau), không thêm bước người thật không làm; thủ kho dùng **một máy PC kho** nên mỗi việc ≤ 1–2 màn hình. `Mức` ghi mức cao nhất mà bước đó cần (Có sẵn → Thêm trường → Cấu hình → Code).
Ghi `[đã dựng 04/12]` = MVP đã có (`../../4-trien-khai/03-anh-xa-doctype.md`, `BAO-CAO-LuongMVP.md` mục 4); `[mới]` = chưa dựng. Bằng chứng: `E/` = `ma-nguon-doc/erpnext/erpnext/` (tag v16.35.0); `S/` = `E/stock/doctype/`.
Nối với K1: Workflow "CKKLT Xuất hàng" trên `Delivery Note` do K1.C6–C7 dựng đến trạng thái **Đã xác nhận xuất** (docstatus 0); K3.C9 **thêm một trạng thái cuối** "Đã ghi xuất" (docstatus 1).

| Việc con | # | Bước trên hệ thống | DocType | Trường / kiểm tra | Trạng thái / duyệt | Vai trò | Mức |
|---|---|---|---|---|---|---|---|
| C1 | 1 | Thủ kho tạo vật tư: mã, tên, nhóm, ĐVT, có theo dõi tồn | `Item` | `item_code` (tên chứng từ = mã: `S/item/item.json:5` autoname theo trường mã → **trùng mã bị chặn**), `item_name`, `item_group`, `stock_uom`, `is_stock_item` (:15–22). Chỉ vai trò Item Manager có quyền tạo / sửa → thủ kho thêm vai trò này [đã dựng 04/12: nạp bằng `nap_du_lieu.py`] | Lưu thường | Item Manager | Có sẵn |
| C1 | 2 | Ghi mã MISA cạnh mã vật tư (nối mã Excel ↔ MISA một lần) | `Item`, `Custom Field` | `ckklt_ma_misa` (Data, duy nhất) [mới]. K9 đọc để xuất file mẫu nhập khẩu | Lưu thường | Item Manager (thủ kho nhập theo mã kế toán báo) | Thêm trường |
| C1 | 3 | Chia kho: 5 kho (nguyên vật liệu, bán thành phẩm, dở dang, thành phẩm, phế phẩm) | `Warehouse` | `warehouse_name`, `is_group`, `parent_warehouse` (`S/warehouse/warehouse.json:13,20,21`); tạo / sửa kho cũng chỉ Item Manager [đã dựng 04/12: hàm cay_kho trong nap_du_lieu.py] | Lưu thường | Item Manager | Có sẵn |
| C1 | 4 | Kho mặc định mỗi vật tư; quy đổi thùng ↔ kg (bột sơn) | `Item`, `Item Default`, `UOM Conversion Detail` | bảng `item_defaults` → `default_warehouse` (`S/item_default/item_default.json:9`); bảng `uoms` (`S/item/item.json:59`) với `conversion_factor` = 25 (1 thùng = 25 kg, Giả định) [mới: dữ liệu] | Lưu thường | Item Manager | Có sẵn |
| C2 | 1 | Hàng về: từ `Purchase Order` bấm **Tạo → Purchase Receipt**; nhập số cân thực, số phiếu giao NCC; đính kèm phiếu cân | `Purchase Receipt` | `purchase_order` (dòng hàng, `S/purchase_receipt_item/purchase_receipt_item.json:81`), `received_qty` (:26), `qty`, `warehouse` (:77), `supplier_delivery_note` (`S/purchase_receipt/purchase_receipt.json:17`). Phiếu cân MUA3 = đính kèm, **không DocType riêng** (BoChungTu.md mục 3 dòng MUA3) [đã dựng 04/12: 4 phiếu] | Draft | Stock User | Có sẵn |
| C2 | 2 | Cho phép nhận lệch cân nhỏ so với đơn (thép) | `Item` | `over_delivery_receipt_allowance` (`S/item/item.json:40`) đặt **0,5%** cho thép (Giả định; chênh quan sát 7 ÷ 5.695 = 0,12%). Vượt mức thì máy chặn (sửa 09/12 khi dựng, theo K4 Đ5: đặt **1%** một lần ở `Stock Settings.over_delivery_receipt_allowance` cho mọi vật tư, không đặt từng vật tư; đo: nhận 5.800 kg bị `OverAllowanceError` vượt 48,05 kg) | — | Item Manager | Cấu hình |
| C2 | 3 | Thủ kho Submit: máy cộng tồn kho NVL, ghi giá nhập = giá đơn mua | `Purchase Receipt` | Submit → sổ kho (Stock Ledger) và `Bin` (`actual_qty`) tự cập nhật; giá nhập `rate` lấy từ đơn mua | Draft → Submitted | Stock User | Có sẵn |
| C2 | 4 | In phiếu nhập kho 01-VT, ký 2 liên | `Print Format` | Mẫu in tùy chỉnh "01-VT" cho `Purchase Receipt` (mẫu theo Nguồn [86]); liên 2 chuyển kế toán [mới] | — | Stock User | Cấu hình |
| C3 | 1 | Cho tạo phiếu kiểm nghiệm **sau khi đã nhập** (khóa kẹt lộ 13 ngày sau); **không** bật bắt buộc kiểm mọi lô | `Stock Settings` | `allow_to_make_quality_inspection_after_purchase_or_delivery` (`S/stock_settings/stock_settings.json:73,499`) = bật → nút "Quality Inspection(s)" hiện cả khi phiếu nhập đã Submit (`E/public/js/controllers/transaction.js:431,437`). Vật tư để `inspection_required_before_purchase` (`S/item/item.json:137`) = tắt [mới] | — | Stock Manager | Cấu hình |
| C3 | 2 | Quản đốc mở phiếu nhập `PN-26/1110-02` → **Tạo → Quality Inspection(s)**, chọn khóa; ghi cách thử; kết luận đạt / không đạt | `Quality Inspection` | `reference_type` = Purchase Receipt, `reference_name`, `item_code`, `inspection_type` = Incoming, `sample_size` (= 45: 5 + 40, Giả định), `inspected_by`, `manual_inspection` = 1 (tự chọn kết quả, không cần bảng thông số), `status` (Accepted / Rejected), `remarks` (`S/quality_inspection/quality_inspection.json:13,16–20,23,33,241`) | Draft → Submitted | Quality Manager (quản đốc) | Có sẵn |
| C3 | 3 | Báo kế toán kiêm mua hàng khi kết quả **không đạt** | `Notification` | Thay giá trị `status` = Rejected trên `Quality Inspection` → thông báo cho Purchase User (K4 nhận kết quả kiểm nghiệm) [mới] (sửa 09/12 khi dựng: dùng sự kiện **Submit** với điều kiện `status` = Rejected, tức kết luận chốt khi quản đốc Submit phiếu) | — | Purchase User nhận | Cấu hình |
| C3 | 4 | **Đổi hàng**: trả 5 khóa lỗi (Tạo → Purchase Return từ phiếu nhập) rồi nhập 5 khóa đổi bằng phiếu nhập mới; **không** lập hóa đơn trừ tiền | `Purchase Receipt` | `is_return` = 1, `return_against` (`S/purchase_receipt/purchase_receipt.json:26–27`); hàm `make_purchase_return` (`S/purchase_receipt/purchase_receipt.py:1683`). Tồn: −5 rồi +5 = **không đổi** | Draft → Submitted | Stock User | Có sẵn |
| C4 | 1 | Phiếu lĩnh theo lệnh (K2.C6: quản đốc tạo nháp từ `Work Order`) mang sẵn mã lệnh + mã dự án (mã đơn) | `Stock Entry`, `Work Order` | `stock_entry_type` = Material Transfer for Manufacture, `work_order` (`S/stock_entry/stock_entry.json:13,24`), `from_warehouse` = Kho NVL, `to_warehouse` = Kho dở dang, `project` (:68; từ lệnh qua hook `ckklt/san_xuat.py`) [đã dựng 04/12: 6 phiếu] | Draft (quản đốc) | Manufacturing Manager | Có sẵn |
| C4 | 2 | Thủ kho đếm phôi, sửa số thực nếu khác, **Submit** | `Stock Entry` | Submit → trừ `Bin` kho NVL, cộng kho dở dang. Không cho xuất quá tồn: `allow_negative_stock` (`S/stock_settings/stock_settings.json:31`) giữ **tắt** | Draft → Submitted | Stock User | Có sẵn |
| C4 | 3 | Xuất bù khi làm lại, hỏng (K2.C7), gắn lệnh làm lại | `Stock Entry` | `stock_entry_type` = Material Issue, `project` = đơn gốc (lãi thực K7.C5). Ví dụ 16,8 kg bột sơn | Draft → Submitted | Stock User | Có sẵn |
| C5 | 1 | Thủ kho nhập thành phẩm theo ngày từ lệnh đã làm xong (K2.C4): **Hoàn thành → Stock Entry Manufacture** | `Stock Entry`, `Work Order` | `stock_entry_type` = Manufacture, `work_order`, `fg_completed_qty` ≤ số công đoạn cuối đã Submit (theo K2 C4.2: nhập 19 khi xong 18 → báo lỗi), `to_warehouse` = Kho thành phẩm (`S/stock_entry/stock_entry.json:33,44`) [đã dựng 04/12: lệnh Completed] | Draft → Submitted | Stock User | Có sẵn |
| C5 | 2 | Quản đốc + thủ kho **xác nhận hàng đủ cho đơn** trước khi xếp lịch giao | `Work Order`, `Bin` | Lệnh theo đơn trạng thái Completed (K1.C6 đọc) và `Bin.actual_qty` kho thành phẩm ≥ số cần giao | — | Manufacturing Manager, Stock User | Có sẵn |
| C6 | 1 | Tồn tức thời mọi vật tư, thành phẩm: ai cần tự mở báo cáo, **bỏ ảnh Excel gửi Zalo cuối ngày** (KHO4) | `Bin`, `Report` | Báo cáo Stock Balance và Stock Projected Qty có sẵn (`E/stock/report/stock_balance`, `E/stock/report/stock_projected_qty`); `Bin.actual_qty`, `reserved_qty`, `projected_qty` (`S/bin/bin.json:75,65,112`) | — | Stock User; Sales User, Manufacturing User đọc | Có sẵn |
| C6 | 2 | Tồn khả dụng = tồn − đã giữ cho đơn + sắp làm: hiện tự trên dòng báo giá (K1.C3.1); giữ hàng bằng `Stock Reservation Entry` (K1.C5.5) | `Bin`, `Stock Reservation Entry` | `projected_qty` (`bin.py:79–88`, theo K1); `reserved_qty`, `voucher_no` (`S/stock_reservation_entry/stock_reservation_entry.json:19,13`) | — | Sales User đọc | Có sẵn |
| C6 | 3 | Chốt tồn tuần T7: thủ kho **đếm nhanh** thành phẩm; lệch thì đưa sang C7. K2.C1 đọc `Bin` trực tiếp → bỏ giấy KHO8 | `Bin` | Bảng chốt tuần không còn là giấy riêng (Claude quyết 09/12, như BH11 bên K2) | — | Stock User | Có sẵn |
| C6 | 4 | Chặn xuất âm | `Stock Settings` | `allow_negative_stock` (`stock_settings.json:31`) = tắt (mặc định tắt) | — | Stock Manager | Cấu hình |
| C7 | 1 | Cuối tháng: thủ kho lập phiếu kiểm kê, nhập **số đếm thực** từng vật tư × kho | `Stock Reconciliation` | `purpose` = Stock Reconciliation, bảng `items`: `item_code`, `warehouse`, `qty` (số đếm), `current_qty` (sổ), `quantity_difference` (chênh), `valuation_rate` (`S/stock_reconciliation/stock_reconciliation.json:12,25`; `S/stock_reconciliation_item/stock_reconciliation_item.json:11,15,16,33,39`); `expense_account` (tài khoản chênh lệch, :27) (sửa 09/12 khi dựng: máy bỏ khỏi phiếu những dòng có số đếm bằng số sổ) | Draft | Stock User | Có sẵn |
| C7 | 2 | Cho thủ kho tạo, sửa phiếu kiểm kê (mặc định chỉ Stock Manager) | `Custom DocPerm` | `Stock Reconciliation`: thêm quyền read, create, write cho Stock User; **không** cấp submit [mới] | — | Stock User | Cấu hình |
| C7 | 3 | Kế toán chứng kiến, quản đốc xác nhận dở dang (ghi tên vào ghi chú); **giám đốc xem chênh lệch rồi duyệt** hoặc giữ nguyên chờ xử lý | `Stock Reconciliation`, `Workflow` | Workflow "CKKLT Kiểm kê": Nháp → Chờ giám đốc xử lý → **Đã điều chỉnh (Submit)**; chỉ Submit thì tồn trong máy mới đổi theo số đếm. Giám đốc thêm vai trò Stock Manager (người Submit) [mới] | Nháp → Chờ giám đốc xử lý → Đã điều chỉnh | Stock User gửi · Stock Manager (giám đốc) duyệt | Cấu hình |
| C7 | 4 | In biên bản kiểm kê 05-VT cho 3 người ký tay | `Print Format` | Mẫu "05-VT" cho `Stock Reconciliation` (Nguồn [92]) [mới] | — | Stock User | Cấu hình |
| C8 | 1 | Xe và lái xe là **dữ liệu nền**: 1 xe tải 2,5 t công ty + 1 lái xe; một "xe thuê" chung + một "tài xế hãng xe" chung | `Vehicle`, `Driver` | `license_plate`, `make` (`E/setup/doctype/vehicle/vehicle.json:11,12`); `full_name`, `employee`, `cell_number` (`E/setup/doctype/driver/driver.json:14,18,19`). Tạo Vehicle: Fleet Manager; Driver: System Manager (dữ liệu nền, làm một lần). Thủ kho cần đọc để chọn → thêm vai trò Delivery User [mới: dữ liệu] | Lưu thường | Fleet Manager / System Manager tạo; Stock User + Delivery User chọn | Có sẵn |
| C8 | 2 | Gắn công suất vào xe để báo cáo tính tải: số chuyến mỗi ngày, số tủ mỗi chuyến, là xe thuê hay không | `Vehicle`, `Custom Field` | `ckklt_chuyen_moi_ngay` (Float, xe công ty = 2,5), `ckklt_so_tu_moi_chuyen` (Int, = 24), `ckklt_xe_thue` (Check) [mới] | — | Fleet Manager | Thêm trường |
| C8 | 3 | Lập lịch chuyến (= BH12): mỗi chuyến một `Delivery Trip` **nháp**: xe, giờ đi, lái xe, điểm giao trỏ phiếu giao nháp, số tủ chuyến đó chở | `Delivery Trip`, `Delivery Stop`, `Custom Field` | `vehicle` (bắt buộc), `departure_time` (bắt buộc), `driver`, bảng `delivery_stops` (bắt buộc) (`S/delivery_trip/delivery_trip.json:15,103,110,122`); điểm giao: `customer`, `address` (**bắt buộc** — khách phải có địa chỉ), `delivery_note` (`S/delivery_stop/delivery_stop.json:8,9,15,49`) + `ckklt_so_luong` (Int) trên `Delivery Stop` [mới] (sửa 09/12 khi dựng: máy cập nhật lại phiếu giao mỗi lần lưu chuyến (`delivery_trip.py:117–152`), nên phiếu giao phải ở trạng thái thủ kho sửa được — "Đã xác nhận xuất" — chứ không phải "nháp" của kinh doanh; lịch chuyến lập **sau** khi kế toán xác nhận, đúng C8.1; thủ kho còn cần quyền đọc `Address` — thêm `Custom DocPerm`) | Draft (= lịch) | Stock User | Thêm trường |
| C8 | 4 | KD và thủ kho **thấy xe ngày đó đã kín chưa** (thay bảng trắng, Excel quản đốc): báo cáo theo ngày × xe | `Report`, `Delivery Trip` | Query Report "CKKLT Xe còn trống": số `Delivery Trip` (không tính Cancelled) và Σ `ckklt_so_luong` mỗi ngày × xe so với `ckklt_chuyen_moi_ngay`, `ckklt_so_tu_moi_chuyen`; cột còn trống; **vượt thì tô vàng, không chặn**. K1.C3.3 đọc [mới] (sửa 09/12 khi dựng: cột "Tình trạng" ghi chữ Vượt / Kín / Còn trống thay cho tô vàng; Sales User và Accounts User cần `Custom DocPerm` read, report trên `Delivery Trip` mới chạy được báo cáo) | — | Stock User; Sales User đọc | Cấu hình |
| C9 | 1 | Phiếu giao đã qua kế toán (K1.C7) → thủ kho mở danh sách phiếu trạng thái **Đã xác nhận xuất** | `Delivery Note`, `Workflow` | Trạng thái workflow "CKKLT Xuất hàng" của K1; `Notification` K1.C6.2 đã báo thủ kho | Đã xác nhận xuất | Stock User | Cấu hình |
| C9 | 2 | Soạn hàng, so với yêu cầu: sửa số thực xuất nếu lệch; số tồn lúc lập hiện sẵn | `Delivery Note` | `Delivery Note Item.qty`, `actual_qty` (`S/delivery_note_item/delivery_note_item.json:92`), `against_sales_order` (:622), `so_detail` (:642). Giao vượt số trên đơn máy chặn (có sẵn) | Đã xác nhận xuất | Stock User | Có sẵn |
| C9 | 3 | **Ghi xuất**: thủ kho bấm hành động cuối → máy **Submit** phiếu, trừ tồn | `Delivery Note`, `Workflow` | Thêm transition Đã xác nhận xuất → **Đã ghi xuất** (docstatus 1) cho Stock User vào workflow "CKKLT Xuất hàng" (K1.C7.3 đã dặn "thuộc K3.C9"). Submit: trừ `Bin` kho thành phẩm; `Sales Order.per_delivered` tăng (`E/selling/doctype/sales_order/sales_order.json:1255`); `per_billed` = 0 → hiện "To Bill" cho K1.C8. Stock User và Sales User **đều** có quyền Submit `Delivery Note` (`S/delivery_note/delivery_note.json` mục permissions) → workflow phải là cửa duy nhất, **kiểm khi dựng** [mới] (sửa 09/12 khi dựng: đã kiểm, **không** là cửa duy nhất — Workflow không chặn Submit qua REST; phải tắt `submit` của `Sales User` trên `Delivery Note` và bỏ `Stock User` khỏi user `kinhdoanh@`; `Stock User` vẫn Submit được ngoài Workflow vì chính Workflow cần quyền này, rủi ro còn lại ghi ở `trien-khai.md`) | Đã xác nhận xuất → Đã ghi xuất | Stock User | Cấu hình |
| C9 | 4 | In phiếu xuất kho 02-VT 3 liên | `Print Format` | Mẫu "02-VT" cho `Delivery Note` (TT133, Nguồn [86]; BoChungTu.md mục 3 dòng BH5: "Mẫu in 02-VT tùy chỉnh"); giá xuất lấy từ giá tồn kho lúc Submit [mới] | — | Stock User | Cấu hình |
| C9 | 5 | **Xe đi**: phiếu đã Submit → mở `Delivery Trip` nháp của chuyến, chọn lái xe, Submit; giao xong tick từng điểm đã giao | `Delivery Trip` | Máy chặn Submit chuyến khi còn phiếu nháp và khi chưa có `driver` (`S/delivery_trip/delivery_trip.py:62–65,91–103`). Submit → `status` = Scheduled; tick `visited` (`delivery_stop.json:13`) → In Transit → Completed (`delivery_trip.py:105–115`); máy ghi `delivery_trip`, `driver_name`, `vehicle_no` ngược lên phiếu giao (:117–152). Nút **Tạo → Delivery Trip** từ phiếu đã Submit cũng có (`S/delivery_note/delivery_note.py:972`) | Draft → Scheduled → In Transit → Completed | Stock User | Có sẵn |
| C9 | 6 | Biên bản giao nhận BH6: **chụp / scan biên bản khách ký, đính kèm vào phiếu giao** (tên tệp ghi chuyến); nghiệm thu dự án đính kèm phiếu giao cuối. Kế toán kiểm ở K1.C8.1 | `Delivery Note` | Tệp đính kèm có sẵn trên mọi chứng từ; chữ ký khách vẫn là giấy / scan (BoChungTu.md mục 3 dòng BH6: "Một phần") | Đã ghi xuất | Stock User | Có sẵn |
| C10 | 1 | Sau chuyến: thủ kho cập nhật chuyến thực: giờ đi thực, đã giao, **phí chuyến phát sinh** (bốc xếp, cầu đường) có biên lai đính kèm | `Delivery Trip`, `Custom Field` | `departure_time`, `visited`, `ckklt_phi_chuyen` (Currency) [mới]; biên lai đính kèm | Scheduled → Completed | Stock User | Thêm trường |
| C10 | 2 | Thuê xe: chọn xe có `ckklt_xe_thue` bật + tài xế hãng xe; đính kèm tin báo giá | `Delivery Trip` | `vehicle`, `driver` (dữ liệu nền C8.1); số tiền thuê **không** nhập ở chuyến mà ở hóa đơn mua (bước kế) để khỏi nhập hai nơi (FIT-GAP mục C) | Draft → Scheduled | Stock User | Có sẵn |
| C10 | 3 | Kế toán nhập hóa đơn hãng xe: mặt hàng dịch vụ `DV-XE-THUE`, **gắn dự án của đơn**; ghi số hóa đơn lên chuyến | `Purchase Invoice`, `Delivery Trip`, `Custom Field` | `Purchase Invoice Item.project` (`E/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json:515`) → `Project.total_purchase_cost` (K7.C5) [đã dựng 04/12: mặt hàng `DV-XE-THUE`]; `ckklt_hoa_don_xe` (Link `Purchase Invoice`) trên chuyến [mới]. Giám đốc duyệt chi UNC ở K4 | Draft → Submitted | Accounts User (kế toán) | Thêm trường |
| C10 | 4 | Xem **chuyến thực + phí theo từng đơn** (thay Excel cộng tay): cho K7.C5 | `Report`, `Delivery Trip` | Query Report "CKKLT Chuyến xe theo đơn": chuyến → điểm giao → `Delivery Note.project`; cột số chuyến, SL, `ckklt_phi_chuyen`, hóa đơn thuê [mới] (sửa 09/12 khi dựng: dự án lấy từ `Delivery Note.project`, nếu trống thì từ dòng hóa đơn xe thuê gắn trên chuyến; phiếu giao thử không gắn dự án để khỏi cộng giá vốn vào `Project` của K7) | — | Accounts User, Stock User đọc | Cấu hình |

### Vai trò hệ thống rút ra từ K3 (cho bảng vai trò chung)

Không cần tạo vai trò mới: dùng vai trò có sẵn của ERPNext, **thêm cho người thật**.

| Người thật | Vai trò hệ thống (có sẵn) | Làm gì trong K3 |
|---|---|---|
| Thủ kho (một máy PC kho) | `Stock User` (nhập, lĩnh, giao, chuyến xe) + `Item Manager` (tạo vật tư, kho) + `Delivery User` (đọc xe, lái xe để chọn) | C1, C2, C4–C6, C8–C10; ghi xuất phiếu giao đã được kế toán xác nhận |
| Quản đốc | `Manufacturing Manager` (lập phiếu lĩnh, xác nhận hàng đủ) + `Quality Manager` (chỉ vai trò này tạo / nộp `Quality Inspection`) | C3, C4, C5.2 |
| Giám đốc | thêm `Stock Manager` — người Submit phiếu kiểm kê; chỉnh Stock Settings | C7 duyệt chênh lệch |
| Kế toán kiêm mua hàng | `Purchase User` (nhận báo kiểm nghiệm không đạt) + `Accounts User` (hóa đơn xe) | C3 nhận tin, C10 hóa đơn xe |
| Người dựng hệ thống | `Fleet Manager`, `System Manager` | Tạo xe, lái xe (một lần) |

Số trường mới (Custom Field) K3 đề xuất: **7** — `Item.ckklt_ma_misa`; `Vehicle.ckklt_chuyen_moi_ngay`, `ckklt_so_tu_moi_chuyen`, `ckklt_xe_thue`; `Delivery Trip.ckklt_phi_chuyen`, `ckklt_hoa_don_xe`; `Delivery Stop.ckklt_so_luong`.
Cấu hình mới: 3 mẫu in (01-VT, 02-VT, 05-VT) · 2 Workflow (thêm trạng thái vào "CKKLT Xuất hàng"; "CKKLT Kiểm kê") · 1 Notification · 1 Custom DocPerm · 2 Report · chỉnh Stock Settings và `over_delivery_receipt_allowance` của vật tư.

## 4. ④ Luồng chứng từ của khối

```
[Item] + [Warehouse: NVL · BTP · dở dang · thành phẩm · phế phẩm] ── mã chung, mã MISA ──▶ K9   (C1)
        │ K4: [Purchase Order] ── Tạo → ──▶ [Purchase Receipt] hàng về, cân thực (C2)
        │                                          │ nghi ngờ / không đạt (C3)
        │                                          ├──▶ [Quality Inspection] quản đốc kết luận ──▶ thông báo K4 (Purchase User)
        │                                          └──▶ [Purchase Receipt is_return] trả hàng + phiếu nhập đổi (tồn không đổi)
        │                                          ▼ Submit
        │                              [Bin] kho NVL ◀──────────────────────────────────────────────────────────┐
        │                                          │ K2: [Work Order] → [Stock Entry: Material Transfer for     │
        │                                          │      Manufacture] (C4: quản đốc nháp, thủ kho Submit)       │
        │                                          ▼                                                             │
        │                              [Bin] kho dở dang ── K2 làm, [Job Card] ── [Stock Entry: Manufacture] (C5) ┘
        │                                          ▼
        │                              [Bin] kho thành phẩm ──▶ tồn khả dụng → K1 hứa ngày (C6)
        │                                          │          ──▶ tồn vật tư, thành phẩm → K2 lập kế hoạch
        │                                          │          ◀── [Stock Reconciliation] kiểm kê, giám đốc duyệt (C7)
 K1: [Delivery Note nháp = BH14] ─ Workflow: KD gửi → kế toán xác nhận → "Đã xác nhận xuất" (K1.C6–C7)
                                          │ thủ kho soạn, so, "Đã ghi xuất" = Submit (C9, 02-VT)
                                          ▼
 [Delivery Trip nháp = lịch BH12] (C8) ──▶ báo cáo "Xe còn trống" ──▶ K1.C3 hứa ngày
        │ phiếu đã Submit → Trip Submit, tick visited (C9)
        ▼
 [Delivery Trip] chuyến thực + ckklt_phi_chuyen (C10) ◀── xe thuê: [Purchase Invoice] DV-XE-THUE, gắn project ──▶ K7.C5 lãi thực
        │ biên bản ký (scan) đính kèm [Delivery Note] ──▶ K1.C8 kế toán: Tạo → Sales Invoice
        ▼
 K9: phiếu nhập (Purchase Receipt), phiếu xuất (Delivery Note, Stock Entry), tổng hợp xuất tháng (KHO7, báo cáo từ dòng xuất C4)
```

**Chỗ máy tự chuyển tiếp:** đơn mua → phiếu nhập (dòng hàng, đơn giá) · phiếu nhập Submit → tồn · phiếu lĩnh Submit → kho NVL giảm, kho dở dang tăng · phiếu Manufacture → kho thành phẩm tăng, giá nhập từ vật tư + chuyển đổi (K7) ·
đơn → phiếu giao (K1) · phiếu giao Submit → tồn giảm, `per_delivered` của đơn tăng · chuyến Submit / `visited` → trạng thái chuyến, ghi `delivery_trip` và lái xe lên phiếu giao · phiếu kiểm kê Submit → tồn bằng số đếm · `Purchase Invoice` gắn `project` → `Project.total_purchase_cost`.
**Chỗ người bấm:** Tạo → Purchase Receipt · Submit phiếu nhập, lĩnh, nhập thành phẩm, ghi xuất · Tạo → Quality Inspection · Tạo → Purchase Return · lập chuyến, Submit chuyến, tick đã giao · chốt kiểm kê (thủ kho gửi, giám đốc duyệt).

**Điểm nối với khối khác (khớp hai đầu với mục 0):**

| Khối | Chiều | Chứng từ / dữ liệu đi qua | Khớp mục 0 |
|---|---|---|---|
| K4 | Nhận | `Purchase Order` đã duyệt → thủ kho Tạo → `Purchase Receipt` (C2) | Nhận: đơn mua (để nhập) |
| K4 | Giao | `Purchase Receipt` (số cân thực, đã Submit) và kết quả `Quality Inspection` → kế toán khớp 3 giấy, trừ tiền khi không đạt (C2, C3) | Giao: phiếu nhập, kết quả kiểm nghiệm |
| K2 | Nhận | `Stock Entry` lĩnh (nháp của quản đốc, `work_order`, `project`) và Manufacture (thành phẩm làm xong) — đúng K2 mục 4 dòng 4 (C4, C5) | Nhận: đề nghị lĩnh theo lệnh; thành phẩm làm xong |
| K2 | Giao | `Bin` tồn vật tư, thành phẩm (lập kế hoạch, K2.C1) — đúng K2 mục 4 dòng 3 (C6) | Giao: tồn vật tư, thành phẩm |
| K1 | Nhận | `Delivery Note` ở trạng thái **Đã xác nhận xuất** (C9); yêu cầu giữ hàng (`Stock Reservation Entry`, K1.C5.5) | Nhận: yêu cầu xuất đã được cho phép |
| K1 | Giao | `Bin.projected_qty` hiện trên dòng báo giá; báo cáo "Xe còn trống"; `Delivery Note` đã Submit + biên bản đính kèm để lập hóa đơn (C6, C8, C9) | Giao: tồn khả dụng, chuyến trống, phiếu xuất |
| K7 | Giao | Phiếu lĩnh có `project` (vật tư theo đơn, C4); `Purchase Invoice` xe thuê gắn `project` và báo cáo "Chuyến xe theo đơn" (C10) | Giao: vật tư lĩnh theo đơn, phí vận chuyển |
| K9 | Giao | `Purchase Receipt`, `Delivery Note`, `Stock Entry`; `Item.ckklt_ma_misa`; tổng hợp xuất tháng (báo cáo từ C4) | Giao: phiếu nhập / xuất, tổng hợp xuất tháng |

## 5. Tiêu chí chấp nhận

Mỗi kịch bản: dữ liệu vào lấy từ `KichBan_Thang11.md`, kết quả mong đợi **tính tay** (nhãn: **Nguồn thật** = số trong kịch bản; **Giả định** = mã G/K; **minh họa** = ví dụ chọn thêm). Chạy bằng giao diện với user mẫu `kho@`, `quandoc@`, `ketoan@`, `giamdoc@`, `kinhdoanh@`.

### KB-1. Giao hàng lớn Đơn 1 (11–12/11, ngày ⑥) kèm xe, và xe thuê Đơn 3 (02/12, ngày ⑦) · Demo

**Dữ liệu vào:** `Sales Order` Đơn 1 (`HĐ-26/118/THPT-B`, 100 tủ 6N, lấy từ kho); tồn 6N đầu 11/11 = **98**, đầu 12/11 = **29** (**Nguồn thật**, kịch bản dòng 861, 863); lịch chuyến 11/11: 24 + 24 + 24; 12/11: 24 + 4 (BH12, Nguồn thật); xe công ty 2,5 chuyến/ngày, 24 tủ/chuyến (Giả định G20, G21). Đơn 3: 32 tủ giao 02/12 bằng 2 xe thuê 24 + 8, 3.000.000 đ/chuyến, hóa đơn `HD-X-0231` (BH13, Nguồn thật mô tả kịch bản; đơn giá Giả định K6).
**Các bước:** (1) 10/11 16:30 thủ kho lập 5 `Delivery Trip` nháp (3 chuyến 11/11, 2 chuyến 12/11), mỗi chuyến một điểm giao trỏ phiếu giao của ngày, `ckklt_so_luong` 24, 24, 24, 24, 4; (2) mở báo cáo "Xe còn trống" ngày 11/11 và 12/11; (3) 11/11 07:45 phiếu giao 72 tủ (K1 đã qua kế toán xác nhận) → thủ kho bấm **Đã ghi xuất**; (4) Submit 3 chuyến, tick đã giao, đính kèm 3 biên bản; (5) 12/11 phiếu giao 28 tủ → ghi xuất; Submit 2 chuyến; (6) Đơn 3 02/12: 2 `Delivery Trip` với xe thuê; kế toán nhập `Purchase Invoice` `DV-XE-THUE` 2 × 3.000.000 gắn `project` của đơn.
**Kết quả mong đợi (tính tay):**

| Kiểm | Số mong đợi | Cách tính |
|---|---|---|
| Phiếu giao Đơn 1 | 2 phiếu: 72 + 28 = **100** | 24 × 3 = 72; 24 + 4 = 28 |
| Chuyến Đơn 1 | **5** chuyến: 24 + 24 + 24 + 24 + 4 = 100 | khớp BH6 (5 dòng, cộng 100) |
| Xe công ty 11–12/11 | 5 chuyến so với 2 × 2,5 = **5,0** → trống 0; riêng 11/11 là 3 > 2,5 → báo cáo tô vàng, không chặn | BH12: "Xe công ty kín cả ngày" |
| Tồn 6N sau ghi xuất 11/11 | 98 − 72 = **26** | khác tồn đầu 12/11 = 29 ở kịch bản (+3): xem M2 mục 6 |
| Tồn 6N sau ghi xuất 12/11 | 29 − 28 = **1** | |
| `Sales Order` Đơn 1 | `per_delivered` = 100 ÷ 100 = **100%** | |
| Giao dồn 30/11–04/12 (⑦) | nhu cầu 14,6 − xe công ty 12,5 = 2,1 → thuê **2 chuyến** (0,1 chuyến ≈ vài tủ dồn vào chuyến xe công ty còn chỗ — kịch bản ghi thuê 2) | (11 − 4,4) + 8 = 14,6; 5 × 2,5 = 12,5 |
| Xe thuê Đơn 3 | 2 × 3.000.000 = **6.000.000** đ trên hóa đơn mua gắn dự án | khớp BH13. MVP 04/12 ghi `total_purchase_cost` 6.500.000 gộp xe thuê và cước thép (BAO-CAO-LuongMVP mục 4 dòng 5) — không so thẳng được |

### KB-2. Nhập thép tuần 06/11 có kiểm nghiệm, và đổi khóa lỗi (ngày ⑤, ⑩) · Demo (thép) + Trình bày (khóa)

**Dữ liệu vào:** đơn mua `DH-26/1102-01`: 5.695 kg × 22.900 = **130.415.500** đ; cân sàn 06/11: **5.702 kg**; mã `NVL-THEP-06` (MVP 04/12); `over_delivery_receipt_allowance` thép = 0,5% (Giả định). Khóa: lô `PN-26/1110-02`; thử 45 khóa (5 lỗi phát hiện + 40 cùng thùng), 5 không đạt; giá 45.000 đ (Nguồn [23]).
**Các bước:** (1) kế toán đã Submit đơn mua (K4); (2) thủ kho **Tạo → Purchase Receipt** từ đơn, nhập `received_qty` = 5.702, số phiếu giao NCC, đính kèm phiếu cân; (3) quản đốc đo độ dày vài tấm → Tạo → Quality Inspection (`manual_inspection` = 1, `status` = Accepted, ghi cách đo); (4) Submit phiếu nhập 17:00; (5) 23/11: Quality Inspection cho phiếu `PN-26/1110-02`, `status` = Rejected, 5 khóa; thông báo tới kế toán; (6) 26/11 Tạo → Purchase Return 5 khóa, rồi Purchase Receipt mới 5 khóa.
**Kết quả mong đợi (tính tay):**

| Kiểm | Số mong đợi | Cách tính |
|---|---|---|
| Giá trị nhập thép | 5.702 × 22.900 = **130.575.800** đ | = đơn 130.415.500 + 7 × 22.900 (160.300) |
| Máy không chặn nhận lệch | 5.702 ≤ 5.695 × 1,01 = 5.751,95 → **được nhận** | thử nhận 5.800 kg → máy chặn (5.800 > 5.751,95) |
| Tồn `NVL-THEP-06` | tăng đúng **+5.702 kg** | so `Bin.actual_qty` trước / sau |
| Quality Inspection thép | 1 phiếu, Accepted, gắn phiếu nhập | |
| Quality Inspection khóa | Rejected, `sample_size` 45; 40 đạt + 5 không đạt | **Nguồn thật** KHO6 |
| Tồn khóa sau đổi hàng | −5 rồi +5 = **0** thay đổi; giá trị 5 × 45.000 = 225.000 ra rồi vào lại, chênh **0** | KHO6 "tồn không đổi", "không trừ tiền" |

### KB-3. Kiểm kê cuối tháng 11 (ngày ⑧, 30/11) · Trình bày

**Dữ liệu vào (Nguồn thật KHO5, số là ví dụ G24, G30):** thép sổ **9.412** kg, đếm **9.325**; bột sơn sổ **14** thùng, đếm **13,5**; thành phẩm sổ **204** (6N 80 · 4N 35 · 3N 21 · 6V 14 · 1T 8 · 2K 46), đếm **202** (6V 13, 1T 7). Giá thép 22.900 đ/kg, bột sơn 70.000 đ/kg (1 thùng = 25 kg, Giả định) — minh họa giá trị.
**Các bước:** (1) thủ kho tạo `Stock Reconciliation` 3 nhóm dòng (thép, bột sơn, 6 mẫu thành phẩm), nhập số đếm; (2) máy tính `quantity_difference`; (3) gửi giám đốc; (4) giám đốc xem chênh rồi duyệt (Submit) hoặc giữ nguyên chờ xử lý.
**Kết quả mong đợi (tính tay):**

| Kiểm | Số mong đợi | Cách tính |
|---|---|---|
| Thép | **−87 kg** | 9.325 − 9.412 |
| Bột sơn | **−0,5 thùng** = −12,5 kg | 13,5 − 14; 0,5 × 25 |
| Thành phẩm | **−2 tủ** (6V −1, 1T −1) | 202 − 204; 80+35+21+13+7+46 = 202 |
| Giá trị vật tư lệch (minh họa) | −87 × 22.900 = −1.992.300; −12,5 × 70.000 = −875.000; cộng **−2.867.300** đ | |
| Trước duyệt | tồn trong máy **vẫn** 9.412 kg (phiếu ở "Chờ giám đốc") | khớp "ghi nhận thiếu chờ xử lý" |
| Sau duyệt (Submit) | tồn thép = **9.325** kg | |

## 6. Chỗ hở, Claude quyết

- Claude quyết (09/12): kiểm nghiệm (C3) do quản đốc kết luận (BoChungTu: "Quản đốc kết luận đạt/không đạt") → tách khỏi nhập kho.
- Claude quyết (09/12): tổng hợp xuất tháng (KHO7) thuộc K9 (đẩy MISA) — trong hệ thống nó là báo cáo tự ra từ C4.
- Lịch chuyến và phí xe: MVP 04/12 chưa dựng (ngoài MVP) — làm ở đợt này.
- **Agent đề xuất (09/12) — chờ Claude rà:**
  - A1. Lịch chuyến = `Delivery Trip` **nháp**, mỗi chuyến một bản; phiếu giao **mỗi ngày × đơn một phiếu** (khớp BH5 `PX-26/1111-01` 72 tủ), nhiều chuyến cùng trỏ một phiếu; thêm `Delivery Stop.ckklt_so_luong` để biết mỗi chuyến chở bao nhiêu (BH6 ký **mỗi chuyến**). Máy chỉ cho Submit chuyến khi mọi phiếu trong chuyến đã Submit (`delivery_trip.py:91–103`), nên thứ tự là phiếu ghi xuất trước, chuyến Submit sau. **Chưa kiểm:** khi nhiều chuyến cùng trỏ một phiếu, máy ghi `delivery_trip` lên phiếu theo chuyến Submit sau cùng (`delivery_trip.py:117–152`).
  - A2. Xe thuê = một `Vehicle` chung có `ckklt_xe_thue` + một `Driver` "tài xế hãng xe", vì `Delivery Trip` bắt buộc có xe (`delivery_trip.json:103`) và cần lái xe khi Submit.
  - A3. Công suất xe ghi trên `Vehicle` (2,5 chuyến, 24 tủ) để báo cáo "Xe còn trống" đọc, không hard-code trong báo cáo.
  - A4. Kiểm nghiệm: chỉ lập khi nghi ngờ / không đạt; bật `allow_to_make_quality_inspection_after_purchase_or_delivery`, **không** bật `inspection_required_before_purchase` (bật là ép phiếu kiểm mỗi lô, thêm việc mỗi tuần, trái "chỉ khi không đạt" của KHO6); dùng `manual_inspection` để quản đốc tự kết luận, không dựng bảng thông số.
  - A5. Đổi hàng khóa = `Purchase Receipt` trả (`is_return`) −5 và phiếu nhập mới +5, không đụng hóa đơn (kịch bản "không trừ tiền").
  - A6. Kiểm kê qua Workflow giám đốc (chỉ Submit mới đổi tồn), thủ kho có Custom DocPerm tạo / sửa nhưng không Submit.
  - A7. `over_delivery_receipt_allowance` thép 1% (K4 Đ5 chốt — sửa 09/12) để nhận 5.702 kg so với đơn 5.695 kg; **K4 cần chốt** (đơn mua).
  - A8. `Item.ckklt_ma_misa` nối mã MISA (V5); K9 đọc khi xuất file nhập khẩu.
  - A9. Vai trò thêm cho người thật (không tạo vai trò mới): thủ kho + `Item Manager`, `Delivery User`; giám đốc + `Stock Manager`; quản đốc + `Quality Manager`.
  - A10. Ba mẫu in tùy chỉnh 01-VT, 02-VT, 05-VT (03-VT thay bằng phiếu `Quality Inspection` in ra).
  - A11. Bỏ giấy KHO4 (ảnh tồn Zalo) và KHO8 (bảng chốt tuần): thay bằng báo cáo tồn sống; vẫn **đếm nhanh** thành phẩm hằng tuần để bắt lệch (C6.3).
- **Mâu thuẫn / cần Lập quyết:**
  - M1. Công suất xe công ty **2,5 chuyến/ngày** (Giả định G20) nhưng kịch bản 11/11 xếp **3** chuyến, 12/11 xếp 2 (kịch bản dòng 954–962). Báo cáo "Xe còn trống" đang cảnh báo vàng không chặn; Lập chốt đơn vị đếm: ngày hay tuần (5 chuyến / 2 ngày = 2,5 vừa khít).
  - M2. Tồn 6N đầu 11/11 là 98, giao 72 còn 26, nhưng kịch bản ghi tồn đầu 12/11 là **29** (+3, ngầm hiểu có thành phẩm nhập trong ngày, kịch bản không ghi). Khi demo phải nhập thêm 3 tủ 6N chiều 11/11 hoặc sửa kịch bản — **chưa kiểm** lệnh sản xuất nào cho 3 tủ đó.
  - M3. K1.C8.1 kế toán kiểm biên bản đính kèm trên **một** `Delivery Note`; Đơn 1 có 2 phiếu và 5 biên bản chuyến + 1 biên bản nghiệm thu 13/11. Đề xuất: đính kèm biên bản từng chuyến vào phiếu của ngày, nghiệm thu vào phiếu cuối. K1 cần ghi cho khớp.
  - M4. `Delivery Stop.address` bắt buộc (`delivery_stop.json:49`) nên **mỗi khách phải có địa chỉ** (DocType Address của Frappe); K1.C1 chưa có bước tạo địa chỉ. Đề xuất K1.C1 thêm.
  - M5. Phí xe công ty: kịch bản chỉ nêu "báo phí bốc xếp tại cổng" (26/11) và "biên lai bốc xếp" (28/11) cho Đơn 2, **không có số tiền, không nói ai chịu** → `ckklt_phi_chuyen` chưa có số liệu tính tay. Lập quyết có đưa vào lãi thực K7.C5 hay không (hiện K7.C5 chỉ nhận xe thuê qua `Purchase Invoice`).
  - M6. Đếm bột sơn theo **thùng** (13,5) nhưng MVP nạp `NVL-BOTSON` theo **Kg**; cần xác nhận 1 thùng = 25 kg (chỉ suy từ KHO7 "÷ 25", Giả định).
  - M7. KHO5 so ba cột Excel · MISA · đếm; trong hệ thống chỉ còn một sổ, cột MISA mất; tồn thành phẩm MISA "chưa ghi" (G30). K9 chưa nói cách đối chiếu tồn MISA với tồn ERPNext sau kiểm kê.
  - M8. Stock User và Sales User đều có quyền **Submit** `Delivery Note` mặc định → phải kiểm khi dựng rằng Workflow "CKKLT Xuất hàng" là cửa duy nhất (KD không tự ghi xuất). Chưa kiểm trên site.
  - M9. MVP 04/12 giao 1 phiếu 100 tủ, không workflow, không chuyến xe; thiết kế mới tách 2 phiếu (72 + 28) theo kịch bản — `KICH-BAN-DEMO.md` cần cập nhật khi dựng K3.
  - M10. Mục 0 chưa ghi hai chỗ nối mà script báo: K7 ghi "Giao" cho K3 (định mức vật tư, để lĩnh) và K8 ghi "Nhận" từ K3 (tồn, xuất nhập cho báo cáo) — K3 cần thêm hai dòng vào mục 0 (Nhận từ K7: định mức; Giao K8: tồn, nhập xuất). Mục 0 giữ nguyên theo yêu cầu, chờ Claude / Lập quyết.
- **Claude rà 09/12:**
  - A1–A11 **đồng ý** (lịch chuyến = `Delivery Trip` nháp, phiếu ghi xuất trước rồi chuyến Submit; kiểm nghiệm chỉ khi nghi ngờ; kiểm kê qua Workflow giám đốc; không tạo vai trò mới).
  - M1 → không mâu thuẫn: 2,5 chuyến/ngày là **bình quân**, ngày cao điểm 11/11 chạy 3 chuyến; `ckklt_chuyen_moi_ngay` chỉ để **cảnh báo**, không chặn.
  - M2 → kiểm khi dựng (3 tủ chênh có thể là thành phẩm nhập trong ngày 11/11; đối chiếu kịch bản ngày ⑥).
  - M3 → biên bản giao nhận ký **theo từng chuyến / phiếu giao** → đính kèm vào từng `Delivery Note`.
  - M4 → khách đại lý / dự án có giao tận nơi phải có địa chỉ giao (`Address`) — thêm vào bước tạo khách K1.C1 (ghi ở K1 mục 6); khách lẻ tự chở không qua `Delivery Trip`.
  - M5 → phí xe **công ty** đã nằm trong chi phí ngoài sản xuất (phân bổ chung, K7 248.357 đ/tủ) → **không cộng riêng vào lãi thực** (tránh tính hai lần); `ckklt_phi_chuyen` chỉ để theo dõi. Chỉ **xe thuê** vào lãi thực (K4.C5).
  - M6 → đồng ý đơn vị thùng = 25 kg (Giả định, quy đổi đơn vị trên `Item`).
  - M7 → chuyển sang K9: chênh lệch kiểm kê xuất kèm Excel cuối tháng để kế toán nhập MISA.
  - M8, M9 → kiểm / cập nhật khi dựng (quyền Submit `Delivery Note` chỉ qua Workflow; `KICH-BAN-DEMO.md`).
  - M10 → đã thêm Nhận K7 (định mức), Giao K8 ở mục 0.
- **Kiểm khi dựng 09/12:** M2 → tồn 6N 98 − 72 = 26, thêm 3 tủ nhập chiều 11/11 (phiếu thay K2) = 29, − 28 = 1 khớp kịch bản. M3 → đã làm: biên bản đính kèm từng phiếu giao (3 tệp vào phiếu 72 tủ, 2 tệp vào phiếu 28 tủ). M4 → đã làm cho khách thử (K3 tạo `Address`); K1.C1 vẫn cần ghi bước tạo địa chỉ. M8 → kiểm: Workflow không phải cửa duy nhất, xem sửa ở C9.3 (mục 3). A1 → kiểm: nhiều chuyến cùng trỏ một phiếu giao chạy được; máy ghi `delivery_trip` và lái xe của chuyến Submit sau cùng lên phiếu. A7 → dùng `Stock Settings` 1%.
