# K2 — Kế hoạch & sản xuất

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Claude làm 09/12 — **chờ Lập duyệt** |
| Tiêu chí chấp nhận · ② · ③ · ④ | Agent đề xuất 09/12 — **chờ Claude rà** (mục 6 liệt kê chỗ cần xét và chỗ cần Lập quyết) |
| Fit-gap thô · triển khai · nghiệm thu | chưa làm |

Nguồn: `../../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 3.3 (khâu Sản xuất), mục 4 (dòng K2) · `../../1-ho-so-doanh-nghiep/BoChungTu/BoChungTu.md` mục 2.3 · `NhuCau.md` (1.2, 2.2, 2.3, 3.4, 5.1).

## 0. Vai trò trong hệ thống

Biến đơn và mức làm sẵn thành kế hoạch tuần, lệnh, việc ngày; ghi lại sản lượng thực. Chủ quản **kế hoạch tuần** (tuần × mẫu × trạm → phần trống).

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | K1 Bán hàng | Đơn đã chốt, hạn giao |
| Nhận | K7 Giá thành | Định mức vật tư, công đoạn |
| Nhận | K5 Máy | Trạm, năng lực, giờ dừng (năng lực thực) |
| Nhận | K3 Kho | Tồn thành phẩm, tồn vật tư |
| Nhận | K6 Nhân sự | Tăng ca được duyệt (năng lực thêm) |
| Giao | K1 Bán hàng | Phần trống tuần (hứa ngày); hàng theo đơn đã đủ |
| Giao | K3 Kho | Đề nghị lĩnh vật tư theo lệnh; thành phẩm làm xong để nhập |
| Giao | K4 Mua | Nhu cầu vật tư theo kế hoạch |
| Giao | K7 Giá thành | Làm lại theo đơn (vật tư làm lại gắn đơn) |
| Giao | K8 Báo cáo | Sản lượng so kế hoạch, hàng lỗi |
| Giao | K6 Nhân sự | Đề nghị tăng ca theo kế hoạch (quản đốc lập ở K6.C5) |

## 1. ① Phân rã

| Mã | Việc con | Ai làm | Giấy tờ | Yêu cầu con | Kết quả rõ |
|---|---|---|---|---|---|
| C1 | Lập kế hoạch sản xuất tuần (làm sẵn + theo đơn, so năng lực) | Quản đốc | SX1, BH11 | 1.2 | Kế hoạch tuần × mẫu × số lượng; tải từng trạm; phần còn trống |
| C2 | Ra lệnh sản xuất tuần | Quản đốc | SX2 | 1.2 | Lệnh theo mẫu × số lượng, gắn đơn nếu làm theo đơn |
| C3 | Giao việc ngày theo trạm | Tổ trưởng | SX10 | 1.2 | Việc từng trạm trong ngày (mẫu, số lượng) |
| C4 | Ghi sản lượng từng công đoạn | Thợ | SX4 | 1.1, 5.1, 3.4 | Số làm xong theo công đoạn, theo lệnh |
| C5 | Ghi sổ giao ca | Tổ trưởng | SX5 | 3.4 | Việc dở, sự cố cuối ca |
| C6 | Đề nghị lĩnh vật tư theo lệnh | Quản đốc | SX3 | 2.2 | Phiếu lĩnh ghi lệnh, đơn |
| C7 | Báo hỏng, làm lại (cả sửa bảo hành) | Quản đốc | SX6, BH10 | 2.3, 3.4 | Số tủ làm lại, vật tư thêm, gắn đơn |

Luồng: C1 → C2 → C3 → C6 (lĩnh, K3) → C4 → C5 · C7 khi hỏng → thành phẩm sang K3 nhập kho.

## 2. ② Quy trình nghiệp vụ

Ví dụ số lấy từ `KichBan_Thang11.md` (tuần 16–21/11 = tuần 47, Đơn 3 ở mục ⑦; ngày thường 03/11, T2 02/11). Nhãn: **Nguồn thật** = số có nguồn ngoài (Nguồn [n]); **Giả định Gn / Kn** = số mô hình / kịch bản tự đặt (mọi số sản lượng, phút, tồn dưới đây đều là Giả định, không có số đo thật). Chữ **Demo** = chạy trên giao diện khi bảo vệ; **Trình bày** = chỉ nói.

### C1 — Lập kế hoạch sản xuất tuần
Neo: **T7 21/11/2026 14:30** (loại ngày ③ cuối tuần: lập K1 tuần sau) và **T3 17/11 15:00** (loại ⑦ đơn gấp: chỉnh kế hoạch cho Đơn 3) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Thủ kho (K3) | Đếm tồn thành phẩm + vật tư, chốt tồn tuần (T7 13:00) | Tồn thực | KHO8 | Giao cho K2: tồn từng mẫu (K3.C6) |
| 2 | KD (K1) | Đưa số bán tuần theo mẫu (T7 10:00) | Đơn bán của 4 KD | BH11 | **Không còn là giấy riêng** (Claude quyết 09/12): quản đốc đọc thẳng đơn bán. Hiện trạng: gộp 4 file Excel, mỗi người một cách ghi (V2) |
| 3 | Quản đốc | Lập kế hoạch tuần tới và cập nhật các tuần tới hạn đơn đã ký: phần **làm sẵn** (mẫu × số lượng) + phần **dự án** (gắn đơn) | BH11, KHO8, hợp đồng (BH3) | SX1 | Ví dụ tuần 48 lập T7 21/11: 6N 130 (110 + 20 dồn) · 4N 53 · 3N 34 · 6V 23 · 1T 12 = 252 làm sẵn, cộng dự án 2K 63 = 315 = 52,5 × 6 (Giả định G5, G28, K19) |
| 4 | Quản đốc | So tải từng trạm với năng lực → **phần còn trống** | SX1 | Phần trống tuần | Hiện tính tay trên Excel; nút thắt hàn MIG 92%, lắp 90%, hàn điểm 87% (Giả định G6). Tuần 49 trống ~41 tủ — số tại 07/11, tuần sau còn đổi (V2) |
| 5 | Quản đốc | Gửi file vào nhóm Zalo quản lý (KD, thủ kho, kế toán); viết kế hoạch tuần lên bảng trắng (16:00) | SX1 | SX10 (phần kế hoạch tuần) | KD vẫn hỏi quản đốc trước khi hứa ngày đơn dự án, vì bản đang giữ có thể cũ (V2) |
| 6 | KD (K1) → quản đốc | Đơn gấp: hỏi tải / ngày giao (17/11 09:10) | BH1 | BH4 | Quản đốc trả sau 2 giờ 20 phút (11:30), tính trên K1 + bảng tồn |
| 7 | Quản đốc | **Tính tủ thiếu** = số đơn cần − khả dụng tới hạn, trong đó khả dụng = tồn − khách lẻ đang chờ + làm sẵn còn phải làm − bán thường | BH4, KHO4, SX1 | Số tủ thiếu | Đơn 3: tồn 21 − chờ 11 = 10; + làm sẵn 104 − bán 92 = **22**; 80 − 22 = **58 tủ thiếu** (Giả định K1, K2, K19). 11 khách chờ nằm ngoài Excel kho (V3) |
| 8 | Quản đốc | **Bước 1: dồn làm sẵn** — chuyển 40 tủ 6N vào làm sẵn tuần 47–48 (+20, +20), bớt mẫu còn tồn nhiều (4N −15 · 3N −12 · 6V −8 · 1T −5); tổ trưởng báo thợ | SX1 | SX1 sửa; bảng trắng | Chỉ bớt mẫu còn ≥ 3 ngày bán sau khi bớt: 78 ÷ 23,7 = 3,3 ngày (ngưỡng 3 ngày suy từ kịch bản K19, quản đốc chưa xác nhận). Không đụng phần dự án 2K: **Đơn 2 không được vỡ lịch**. Kiểm tải MIG: tăng ~1%, trong dự phòng 8% |
| 9 | Quản đốc | **Bước 2: tăng ca phần còn thiếu** 58 − 40 = 18 tủ → lập phiếu đề nghị tăng ca (K6) | SX1 sửa | NS5 (K6) | Dồn trước, tăng ca sau; nếu không dồn phải tăng ca cả 58 tủ (gấp hơn ba lần giờ). 18 ÷ 7,29 = 2,47 giờ → làm tròn ca 4 giờ × 10 người (K4, K5) |
| 10 | Quản đốc → thủ kho, kế toán | Báo nhu cầu thép cho 58 tủ thêm (15:00); thủ kho + kế toán tính và đặt (K4) | SX1 sửa | Nhu cầu 949 cái ≈ 1.316 kg (đưa sang MUA1) | Quản đốc chỉ báo, không duyệt (chính sách tồn thép K12). Hàng về T7 21/11 |

### C2 — Ra lệnh sản xuất tuần
Neo: **T2 02/11/2026 07:45** (loại ② T2 đầu tuần: phát lệnh tuần 45) và **T3 17/11 15:00** (loại ⑦: ghi thêm dòng cho Đơn 3) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Quản đốc | Phát lệnh sản xuất tuần theo mẫu × số lượng (in 1 bản kẹp bảng trắng) | SX1 | SX2 | Tuần 45: 6N 110 · 4N 60 · 3N 40 · 6V 27 · 1T 15 + dự án 63 = 315 (Giả định G28). Quản đốc tự lập tự kiểm |
| 2 | Quản đốc | Kèm bảng kê phôi | SX2, ND3 | Bảng kê phôi | 6N 110 tủ: hông 220 → 225 · lưng 110 → 113 · khay 770 → 786 · cánh 660 → 674 = 1.798 cái (×1,02 hao, làm tròn lên — Giả định G7) |
| 3 | Quản đốc | Phần dự án làm mới: ghi lệnh kèm tên đơn (hợp đồng) | BH3 | SX2 (cột "Cho đơn") | Tuần 45: dự án đã ký trước 63 |
| 4 | Quản đốc | Đơn lấy từ kho cần làm thêm (Đơn 3): **không lập lệnh riêng**, ghi thêm dòng vào lệnh tuần đang chạy | SX1 sửa | SX2 sửa | 17/11 ghi vào lệnh tuần 47: "6N +20 dồn làm sẵn (4N −8, 3N −6, 6V −4, 1T −2), +18 tăng ca, nguồn Đơn 3"; tuần 48 (lập 21/11): 6N +20 (4N −7, 3N −6, 6V −4, 1T −3) |
| 5 | Tổ trưởng | Đối chiếu bảng trắng với lệnh | SX2, SX10 | — | Bằng mắt (hiện không ai đối chiếu số) |

### C3 — Giao việc ngày theo trạm
Neo: **T2 02/11/2026 07:50** (loại ② viết bảng việc ngày) và **T3 03/11 07:42** (loại ① họp đầu ngày 5 phút) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Quản đốc | Viết bảng việc ngày lên bảng trắng: mỗi trạm / máy làm mẫu nào bao nhiêu | SX2 | SX10 (phần việc ngày) | Ví dụ 02/11: cắt 53 · đột ca 1 33 + ca 2 20 · chấn 33 + 20 · hàn điểm + MIG + mài 53 · phosphat-sơn-lò 34 + 19 · lắp 53. Tổng mỗi mẫu = lệnh tuần ÷ 6 ngày (252 ÷ 6 = 42; dự án 63 ÷ 6 ≈ 11) (Giả định G4, G5, G28) |
| 2 | Quản đốc, tổ trưởng, thợ | **Họp đầu ngày 5 phút** trước bảng: giao tên việc cho thợ từng máy | SX10 | SX10 chỉnh | Thợ CNC đủ trình độ tự chọn chương trình, bấm máy. Thiếu người thì điều (02/11 thiếu 1 thợ lắp bàn 3 → điều từ đóng gói); máy hỏng thì dồn sang máy khác (12/11 chấn hỏng ≈ 21 giờ, dồn hai máy còn lại, ca 2 bù 20 bộ) |
| 3 | Tổ trưởng | Chụp ảnh bảng gửi nhóm Zalo xưởng lưu vết (07:57) | SX10 | Ảnh | Hiện bảng bị xóa viết lại hôm sau, không ai tổng hợp số thực làm so với bảng |

### C4 — Ghi sản lượng từng công đoạn
Neo: **T3 03/11/2026 08:00–17:00 và ca 2 đến 21:50** (loại ① ngày thường) và **T5 19/11, T6 20/11 16:30–20:30** (loại ⑦ tăng ca) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Thợ từng khâu | Làm đúng việc ngày; xong mẻ ghi phiếu đi kèm (số xong, ký tắt) | SX10 | SX4 | 03/11 (Giả định G4): cắt 6N 18 bộ + mẫu khác 24 · đột 6N 18 · chấn 18 · hàn điểm, MIG, mài 18 thân · phosphat, sơn, lò 18 · lắp 18 thùng |
| 2 | Quản đốc | Thu phiếu cuối ca, chép sổ tay (16:00); kiểm tủ cuối bằng mắt | SX4 | Sổ tay quản đốc | **Không có giấy kiểm** (hiện trạng). Ca 2 chép sáng hôm sau, chậm 1 ngày |
| 3 | Thủ kho (K3) | Đếm, nhập kho thành phẩm (17:00) | SX4 | SX9 | K2 chỉ báo làm xong (Claude quyết 09/12). Ngày 03/11 nhập 18/10/7/4/3 = 42 = 252 ÷ 6 |
| 4 | Tổ trưởng, thợ | Tăng ca: nhóm hàn–mài 6 người tối 19/11 hàn, mài 18 thân; nhóm lắp 4 người tối 20/11 lắp 18 tủ | NS5 đã duyệt (K6) | SX4 | Thứ tự: hàn tối 19 → phosphat → sơn ca 1 ngày 20/11 → lắp tối 20/11 → nhập kho 21/11 08:00 (nhóm lắp lệch một ngày so nhóm hàn — Giả định G6). Ca 2 đột/chấn ~20 tủ, sơn ~19 tủ mỗi ca (Giả định G6) |

### C5 — Ghi sổ giao ca
Neo: **T3 03/11/2026 16:25 và 21:50** (loại ① ngày thường: bàn giao ca 1 → ca 2, ghi cuối ca 2) · **Trình bày** (thông tin dạng chữ; không có số để chạy)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Tổ trưởng ca 1 | Giao ca 2 (16:25): việc dở, chương trình, màu bột | SX4 | SX5 | 03/11: phôi chưa đột 6N 26 bộ, 4N 14; mã chương trình `CNC-6N-r03`; bột ghi sáng |
| 2 | Thợ phụ trách ca 2 | Ghi cuối ca (21:50): số làm, sự cố | SX4 | SX5 | 03/11: đột, chấn xong 20 bộ; sơn 19 tủ; "máy chấn 30 t số 2 kêu bất thường" (hỏng thật 12/11). Ca 2 không có người ký sổ ngoài thợ phụ trách (Giả định G30) |
| 3 | Quản đốc | Đọc sổ + bảng trắng (07:40 hôm sau) | SX5, SX10 | — | Đọc bằng mắt; sự cố nặng thì thợ gọi điện / Zalo ngay |

### C6 — Đề nghị lĩnh vật tư theo lệnh
Neo: **T3 03/11/2026 07:50** (loại ① lĩnh hằng ngày) và **T2 02/11 08:00** (loại ②) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Quản đốc | Lĩnh phôi cho trạm đầu (cắt, đột) theo việc ngày; phụ kiện cho bàn lắp theo số tủ lắp trong ngày | SX10 | SX3 | Không chuyển cả tuần; các khâu sau lấy từ bãi bán thành phẩm. 03/11: phôi 1.166 kg = 52,5 tủ × 22,2 kg (Giả định G7) |
| 2 | Thủ kho (K3) | Đếm phôi cấp đủ cỡ; ghi dòng xuất gộp theo ngày | SX3 | KHO2 | **Mới:** phiếu ghi mã lệnh và mã đơn (hiện chỉ ghi lệnh tuần, V7) — nền cho lãi thực (K7.C5) |
| 3 | Quản đốc | Đơn lớn / gấp: báo nhu cầu vật tư cho thủ kho + kế toán | SX1 | Nhu cầu vật tư | 17/11: 58 tủ 6N → hông 119 · lưng 60 · khay 415 · cánh 355 = 949 cái ≈ 1.316 kg (K10 + phép tính) |

### C7 — Báo hỏng, làm lại (cả sửa bảo hành)
Neo: **T4 25/11/2026 11:00** (loại ⑩ khi phát sinh: 14 tủ 4N rỗ sơn, phiếu LL-26/1125-01) · **Trình bày**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Quản đốc | Phát hiện lúc kiểm cuối; lập phiếu báo hỏng, làm lại | SX4 | SX6 | 14 tủ 4N làm sẵn, lô sơn ca 2 ngày 24/11, rỗ bột sơn do lò sai nhiệt (K11 ví dụ) |
| 2 | Bảo trì (K5) | Kiểm lò, chỉnh cảm biến lệch ~15 °C (13:00) | SX6 | SX8 | Không biết lệch từ bao giờ (không số lô, không nhật ký nhiệt lò — V13) |
| 3 | Thợ sơn ca 2, thủ kho | Lĩnh bổ sung bột sơn 16,8 kg = 14 × 1,2 (15:00) | SX6 | SX3 bổ sung | Ghi lý do "làm lại LL-26/1125-01" |
| 4 | Thợ sơn ca 2 | Mài, sơn lại tối 25/11 | SX6 | SX4 | Nhập kho lại 26/11 08:00, trễ 1 ngày (SX9); tồn 4N đủ bán, không khách chờ |
| 5 | Quản đốc | Chi phí làm lại báo kế toán (K7) | SX6 | Chi phí làm lại | 14 × 1,2 kg × 70.000 = 1.176.000 + 2 thợ × 3 giờ × 52.888 = 317.328 → **1.493.328 đ** (Nguồn [25] + Giả định G7, G14). Sửa bảo hành (BH10) đi cùng đường: yêu cầu từ K1 → sửa → vật tư lĩnh (KHO2) |

## 3. ③ Tin học hóa + fit-gap tinh

Nguyên tắc (README mục 1): đi đúng luồng màn hình có sẵn của ERPNext (nút "Tạo →" sinh chứng từ sau), không thêm bước nhập tay mà người thật không làm, mỗi việc demo ≤ 1–2 màn hình.
Tên DocType và trường đã **grep trong mã nguồn v16.35.0** (`ma-nguon-doc/erpnext/erpnext/manufacturing/doctype/…`); số sau dấu hai chấm là dòng trong file `.json` trừ khi ghi `.py` / `.js`.
**Cách thợ ghi sản lượng (Giả định K2-1, chờ Lập xác nhận — mục 6, M1):** xưởng chưa phủ wifi, thợ không nhập máy. **Tổ trưởng nhập cuối ca** (≈ 16:00 ca 1; thợ phụ trách ca 2 nhập 21:50) từ số thợ báo / ghi tay trên bảng việc ngày: mỗi trạm một dòng số. Về sau lắp wifi + máy tính bảng tại trạm thì thợ trưởng trạm tự nhập — cùng màn hình, không đổi thiết kế.

| Việc con | # | Bước trên hệ thống | DocType | Trường / kiểm tra | Trạng thái / duyệt | Vai trò | Mức |
|---|---|---|---|---|---|---|---|
| C1 | 1 | Xem số bán tuần trước theo mẫu và tồn khả dụng (thay BH11, KHO8) | `Report`, `Bin` | Báo cáo có sẵn "Sales Analytics" (`selling/report/sales_analytics`) theo mẫu, tuần; tồn: `Bin.actual_qty` (bin.json:75) − `Bin.reserved_qty` (:65, hàng đã hứa chưa giao) | — | Quản đốc | Có sẵn |
| C1 | 2 | Lập kế hoạch tuần = **hai loại** `Production Plan`: (a) một cái "làm sẵn tuần n" không đơn; (b) mỗi đơn làm mới một cái "theo đơn" | `Production Plan`, `Production Plan Item` | `po_items` (production_plan.json:208): `item_code`, `bom_no`, `planned_qty` (:69), `planned_start_date` (:93), `warehouse`; (b) lấy đơn bằng `get_items_from` = Sales Order (:85) → bảng `sales_orders` (:169), dòng mang `sales_order` (:165). **Tách hai loại** vì hook `ckklt/san_xuat.py` gắn dự án cho lệnh cụm theo "đơn trong kế hoạch": trộn làm sẵn với đơn thì cụm làm sẵn bị gắn dự án của đơn | Draft → Submitted (`is_submittable`, :446; `status` :297) | Quản đốc | Có sẵn |
| C1 | 3 | Kế hoạch các tuần tới hạn đơn đã ký: mỗi tuần một cái; tuần chưa tới để Draft | `Production Plan` | `planned_start_date` các dòng nằm trong tuần của kế hoạch; phần dự án (Đơn 2) chia vào các tuần 46–49 | Draft (tuần sau) / Submitted (tuần này) | Quản đốc | Có sẵn |
| C1 | 4 | **Báo cáo "Tủ thiếu cho đơn"**: theo mẫu, tính khả dụng tới hạn giao và số tủ thiếu | `Report` | Query Report. Khả dụng = `Bin.actual_qty` − `Bin.reserved_qty` (không kể đơn đang xét) + Σ(`Production Plan Item.planned_qty` − `produced_qty` :125) của dòng **không** `sales_order`, `planned_start_date` ≤ hạn − bán thường (tham số quản đốc nhập, gợi ý = số bán tuần trước từ bước 1). Thiếu = SL đơn − khả dụng. Nguồn số: Bin (K3), Production Plan Item (K2), đơn bán (K1) | — | Quản đốc, KD (đọc) | Cấu hình |
| C1 | 5 | **Báo cáo "Phần năng lực còn trống theo tuần"** (FIT-GAP C): theo trạm × tuần, đổi ra tủ từng mẫu | `Report` | Script Report trong app (sửa 09/12 khi dựng — Query Report không đủ, A9), công thức ở khung dưới bảng. Nguồn: `Workstation.total_working_hours` (:172), `production_capacity` (:97), `holiday_list` (:89); `Job Card.time_required` (:486), `expected_start_date` (:445); `Production Plan Item.ordered_qty` (:117); `Downtime Entry.downtime` (:63, phút) | — | Quản đốc, KD (đọc, để hứa ngày — K1.C3, C5) | Code |
| C1 | 6 | Dồn làm sẵn: **cộng** = lập thêm một `Production Plan` làm sẵn "bổ sung" cùng tuần; **bớt** = xem C2 bước 5 | `Production Plan` | `po_items` không có `allow_on_submit` → kế hoạch đã nộp không sửa dòng được | Draft → Submitted | Quản đốc | Có sẵn |
| C1 | 7 | Nhu cầu vật tư của kế hoạch → báo K4 | `Production Plan` | Nút "Get Raw Materials for Purchase" (`get_items_for_material_requests`, production_plan.py:1745) → bảng `mr_items` (:261), trừ tồn theo `for_warehouse` (:316), `ignore_existing_ordered_qty` (:236). Quản đốc chỉ xem / báo; `Material Request` do thủ kho lập (K4.C2) | — | Quản đốc | Có sẵn |
| C1 | 8 | Báo kế hoạch đã nộp cho KD, thủ kho, kế toán (thay gửi file Zalo) | `Notification` | Sự kiện Submit trên `Production Plan` → thông báo hệ thống + email các vai trò | — | Quản đốc (người gửi) | Cấu hình |
| C2 | 1 | Phát lệnh tuần: từ kế hoạch đã nộp bấm "Make Work Order" | `Production Plan`, `Work Order` | `make_work_order` (production_plan.py:773): mỗi dòng mẫu thành một `Work Order`, cụm thân / cánh (`sub_assembly_items`, :367) thành lệnh riêng; `production_item`, `bom_no`, `qty`, `production_plan` (work_order.json:468) | Work Order: Draft → Submitted (`is_submittable`, :740); **nộp lệnh tự sinh `Job Card` từng công đoạn** (work_order.py:1219 `create_job_card`) | Quản đốc | Có sẵn |
| C2 | 2 | Lệnh phần dự án / đơn lấy từ kho cần làm thêm gắn đơn | `Work Order`, `Project` | `sales_order` (:241), `project` (:248) chép từ dòng kế hoạch loại (b); hook `ckklt/san_xuat.py` (đã dựng 04/12) gắn dự án cho lệnh cụm thân / cánh | — | Quản đốc | Code |
| C2 | 3 | Xếp thứ tự cụm → tủ (MVP lệch 5) | `Work Order` | ERPNext xếp lịch từng lệnh độc lập → quản đốc đặt `planned_start_date` (:315, cho sửa sau khi nộp) của lệnh tủ sau lệnh cụm thân / cánh ≥ 1 ngày | — | Quản đốc | Có sẵn |
| C2 | 4 | Bật xếp lịch theo công suất, **tắt** tăng ca tự xếp | `Manufacturing Settings` | `capacity_planning_for_days` (:73) = 30; `disable_capacity_planning` (:117) = tắt; `allow_overtime` (:53) = **tắt** để lịch không vượt `working_hours` (tăng ca xếp tay, bước C4.4) | — | Quản đốc (`Manufacturing Manager`) | Cấu hình |
| C2 | 5 | Đổi số lượng sau khi nộp: cộng = kế hoạch bổ sung (C1.6); **bớt = dừng lệnh** khi đủ số mới | `Work Order` | `qty` không sửa được sau nộp; trạng thái `Stopped` có trong `status` (:118). **Chưa kiểm:** dừng lệnh có chặn nhập kho phần còn lại và giữ các `Job Card` chưa làm không (kiểm khi dựng) | In Process → Stopped | Quản đốc | Có sẵn |
| C3 | 1 | **Việc ngày theo trạm** = `Job Card` có `expected_start_date` hôm nay, nhóm theo `workstation` — màn hình thay bảng trắng | `Job Card`, `Report` | Report view lưu sẵn "Việc ngày" trên `Job Card`: cột `workstation`, `operation`, `work_order`, `for_quantity`, `expected_start_date`; có dạng Lịch / Gantt (`job_card_calendar.js`). Ảnh Zalo lưu vết → bỏ (máy lưu lịch sử sửa) | — | Quản đốc, tổ trưởng, thủ kho (đọc) | Cấu hình |
| C3 | 2 | Chia công đoạn thành **lô theo ngày** để mỗi `Job Card` = việc một ngày của trạm | `Operation` | `create_job_card_based_on_batch_size` (operation.json:79) = bật; `batch_size` (:71) = số tủ trạm làm một ngày (Giả định K2-2: 6N 18 → lệnh 110 = 6 × 18 + 2; 4N 10 · 3N 7 · 6V 4 · 1T 3). Logic: `split_qty_based_on_batch_size` (work_order.py:2902). Sửa 09/12 khi dựng: ERPNext xếp giờ mỗi thẻ theo cả lệnh → mixin `LenhSanXuatMixin` trong app (`san_xuat.py`) sửa giờ theo lô | — | Quản đốc (`Manufacturing Manager`) | Code |
| C3 | 3 | Thiếu người / máy hỏng: đổi trạm hoặc người của `Job Card` nháp | `Job Card` | `workstation` (job_card.json:128, bắt buộc) hoặc `employee`; thay họp lại + chụp ảnh. Máy hỏng: K5 ghi `Downtime Entry`, báo cáo trống (C1.5) tự trừ | Open / Work In Progress | Quản đốc, tổ trưởng | Có sẵn |
| C4 | 1 | **Tổ trưởng nhập sản lượng cuối ca** vào `Job Card` của trạm hôm nay | `Job Card` | Thêm một dòng `time_logs` (:191) **chỉ điền `completed_qty`** (job_card_time_log.json:46), bỏ trống giờ vào / ra: `enforce_time_logs` (manufacturing_settings.json:208) giữ **tắt**; `total_completed_qty` (:205) tự cộng (job_card.py:343). Không ghi giờ để tránh lỗi "chồng giờ" khi nhiều mẫu chạy xen trên một trạm (job_card.py:317–400, so với `production_capacity`) | Open → Work In Progress; xong khi `total_completed_qty` + `process_loss_qty` (:465) + `pending_qty` (:661) = `for_quantity` (:162) (job_card.py:890–920) → **Submit** | Tổ trưởng (vai trò mới) | Cấu hình |
| C4 | 2 | Nhập kho thành phẩm theo ngày (K3.C5) | `Stock Entry` | Loại Manufacture từ `Work Order`: `fg_completed_qty` ≤ số công đoạn cuối đã Submit (stock_entry.py:1172–1192; nhập 19 khi mới xong 18 → báo lỗi) | Draft → Submitted | Thủ kho | Có sẵn |
| C4 | 3 | Hỏng, hao trong khâu (không cứu được) | `Job Card` | `process_loss_qty` (:465) | — | Tổ trưởng | Có sẵn |
| C4 | 4 | Tăng ca: làm xong cùng một `Job Card` của lô; **giờ người tăng ca do K6 ghi** | `Job Card` | Số tủ vào `completed_qty` như ngày thường (không dòng riêng); giờ-người, trần 40 / 200 giờ thuộc K6 (NS5, NS6) | — | Tổ trưởng | Có sẵn |
| C4 | 5 | Quản đốc xem sản lượng so kế hoạch (cuối ca, cuối tuần) | `Report` | Báo cáo có sẵn "Job Card Summary", "Work Order Summary", "Production Planning Report" (`manufacturing/report/`); K8 gộp quý | — | Quản đốc | Có sẵn |
| C5 | 1 | Ghi chú việc dở cuối ca | `Job Card` | `remarks` (Small Text, :268) trên các `Job Card` đang dở: "phôi chưa đột 6N 26 bộ, 4N 14; chương trình CNC-6N-r03; bột ghi sáng" | Work In Progress / On Hold | Tổ trưởng, thợ phụ trách ca 2 | Có sẵn |
| C5 | 2 | Sự cố máy cuối ca: ghi giờ dừng (K5); nhận xét không gắn lệnh nào (máy kêu chưa hỏng) | `Downtime Entry`, `Comment` | `Downtime Entry`: `workstation` (:24), `from_time` (:31), `to_time` (:38), `stop_reason` (:69, bắt buộc); `Comment` trên bản ghi `Workstation` cho nhận xét chưa thành sự cố (SX5 chỉ "Một phần" ánh xạ — BoChungTu mục 5) | — | Thợ phụ trách ca | Có sẵn |
| C5 | 3 | Quản đốc đọc "giao ca" 07:40 | `Report` | Report view lưu: `Job Card` trạng thái dở kèm `remarks`, và `Downtime Entry` từ 16:30 hôm qua | — | Quản đốc | Cấu hình |
| C6 | 1 | Quản đốc đề nghị lĩnh theo việc ngày; thủ kho xác nhận xuất | `Work Order`, `Stock Entry` | Từ `Work Order` bấm nút lĩnh vật tư (`make_stock_entry`, work_order.py:2709; loại Material Transfer for Manufacture), nhập số tủ của ngày → `required_items` (work_order.json:300) tự ra phôi / phụ kiện; `transfer_material_against` (:364) = Work Order | Stock Entry: Draft (quản đốc) → Submitted (thủ kho đếm đủ) | Quản đốc, thủ kho | Có sẵn |
| C6 | 2 | Phiếu mang mã lệnh và mã đơn | `Stock Entry` | `work_order` tự điền; `project` chép từ lệnh (đã chạy ở MVP, K7 C5) — **giải quyết V7** | — | Thủ kho | Có sẵn |
| C7 | 1 | Báo hỏng, làm lại khi tủ chưa nhập kho: tạo `Job Card` sửa từ `Job Card` đã Submit | `Job Card`, `Operation` | Nút "Corrective Job Card" (job_card.js:455–496) → `Operation` có `is_corrective_operation` (operation.json:95) ví dụ "Mài và sơn lại"; `is_corrective_job_card` (job_card.json:384), `for_job_card`; lý do + số phiếu ghi `remarks` | Draft → Submitted | Quản đốc | Cấu hình |
| C7 | 2 | Chi phí công làm lại | `Manufacturing Settings` | `add_corrective_operation_cost_in_finished_good_valuation` (:157) giữ **tắt** (Claude quyết tạm: không cộng vào giá tồn; công làm lại 317.328 cộng trong báo cáo Lãi đơn — K7 H5) | — | Quản đốc | Cấu hình |
| C7 | 3 | Vật tư làm lại / sửa bảo hành | `Stock Entry`, `Warranty Claim` | Loại Material Issue, `remarks` ghi mã phiếu LL hoặc mã yêu cầu bảo hành (`Warranty Claim`, K1.C11); `project` của đơn gốc nếu có | Draft → Submitted | Quản đốc (đề nghị), thủ kho (xuất) | Có sẵn |

**Công thức báo cáo "Phần năng lực còn trống theo tuần"** (C1.5; mỗi dòng ghi nguồn trường):

| Đại lượng (theo trạm, theo tuần) | Công thức | Nguồn |
|---|---|---|
| Khả dụng (phút) | (6 − số ngày của tuần nằm trong `Holiday List` của trạm) × `total_working_hours` × 60 × `production_capacity` | `Workstation`, `Holiday List` |
| Đã xếp (phút) | Σ `time_required` của `Job Card` chưa Completed có `expected_start_date` trong tuần | `Job Card` |
| Chưa có lệnh (phút) | Σ (`planned_qty` − `ordered_qty`) của `Production Plan Item` trong tuần × phút/tủ ở trạm (cộng `BOM Operation.time_in_mins` qua 3 cấp BOM, chia `BOM.quantity`) | `Production Plan Item`, `BOM` |
| Dừng máy (phút) | Σ `downtime` của `Downtime Entry` của trạm trong tuần | `Downtime Entry` (K5) |
| **Trống (phút)** | Khả dụng − Đã xếp − Chưa có lệnh − Dừng máy | — |
| Trống quy ra tủ mẫu M | Trống ÷ phút/tủ của mẫu M ở trạm đó | `BOM Operation` |
| Giờ tăng ca cần | Số tủ thiếu × phút/tủ ÷ (số máy × 60 × 0,85) (hệ số 0,85: K4, Giả định G6) | C1.4 |

Rủi ro: nếu SQL cộng 3 cấp BOM quá rối thì chuyển thành Script Report (Python trong app `ckklt`) → mức thành `Code`. Giá trị `working_hours` phải nhập theo **giờ hiệu dụng** (xem mục 6, A5).

**Vai trò hệ thống rút ra từ K2 (cho bảng vai trò chung):**

| Người thật | Vai trò hệ thống | Làm gì trong K2 |
|---|---|---|
| Quản đốc | `Manufacturing User` (cấp `Production Plan`, `Work Order`, `Job Card`, `Stock Entry`) + `Manufacturing Manager` (sửa `Manufacturing Settings`, `Operation`) + `Stock User` (đọc `Sales Order` để lấy đơn vào kế hoạch) | Lập kế hoạch, ra lệnh, giao việc ngày, đề nghị lĩnh, làm lại |
| Tổ trưởng, thợ phụ trách ca 2 | **Vai trò mới `CKKLT Tổ trưởng`** + `Custom DocPerm`: `Job Card` đọc / sửa / Submit, `Downtime Entry` chỉ đọc (chỉ quản đốc ghi — K5 M3), `Work Order` và `Workstation` chỉ đọc. Không dùng `Manufacturing User` vì vai trò đó cũng tạo và nộp `Production Plan`, `Work Order` (production_plan.json, work_order.json: quyền rwcsc) | Nhập sản lượng, ghi chú giao ca |
| Thủ kho | `Stock User` (K3) | Xác nhận xuất, nhập kho thành phẩm |
| Kinh doanh | `Sales User` (đọc báo cáo trống, tủ thiếu) | Hứa ngày giao (K1) |

## 4. ④ Luồng chứng từ

```
(K1) [Sales Order] ──Get Sales Orders──▶ [Production Plan "theo đơn"] ─┐                  ┌─ năng lực: [Workstation] giờ, số máy (K5)
        │ khách chờ → Bin.reserved_qty                                  │ Make Work Order   │  giờ dừng: [Downtime Entry] (K5)
        ▼                                                               ▼                   │  tăng ca được duyệt (K6)
(K3) [Bin] tồn ──────▶ báo cáo "Tủ thiếu cho đơn" ◀── [Production Plan "làm sẵn tuần n"] ───┘
        ▲                (C1.4)                              │ Make Work Order
        │                                                    ▼
        │                         [Work Order] cụm thân / cánh / tủ  ──gắn──▶ [Project] (K7, hồ sơ lãi đơn)
        │                            │ nộp lệnh                │ nút lĩnh (C6)
        │                            ▼                         ▼
        │                  [Job Card] mỗi trạm × lô ngày    [Stock Entry: Material Transfer for Manufacture]  (K3.C4 xuất)
        │                    │ SL cuối ca (C4), ghi chú dở (C5)
        │                    │ Submit → Work Order Operation.completed_qty
        │                    ▼
        └──────── [Stock Entry: Manufacture] (K3.C5 nhập thành phẩm) ─▶ Bin ─▶ K1 hứa ngày / giao (K3.C9)
[Production Plan].mr_items ──nhu cầu vật tư──▶ K4 [Material Request] (thủ kho lập)
[Job Card sửa] + [Stock Entry: Material Issue] (C7) ──gắn project──▶ K7 lãi thực
[Job Card].completed_qty, process_loss ──▶ K8 báo cáo sản lượng so kế hoạch, hàng lỗi
```

**Chỗ máy tự chuyển tiếp:** đơn → dòng kế hoạch → lệnh → `Job Card` từng công đoạn (nộp lệnh) · lệnh → phiếu lĩnh (nút) · lệnh → `project` xuống phiếu kho · `Job Card` Submit → cho phép nhập kho thành phẩm · lệnh dở → báo cáo trống tính lại.

**Điểm nối với khối khác** (kiểm hai đầu theo `thiet-ke.md` của khối kia, mục 0 / ①):

| # | Khối | Chiều | Chứng từ / dữ liệu | Khớp hai đầu |
|---|---|---|---|---|
| 1 | K1 | K1 → K2 | `Sales Order` (hạn giao `delivery_date`) vào kế hoạch "theo đơn" | Khớp (K1 "Giao K2: đơn đã chốt") |
| 2 | K1 | K2 → K1 | Báo cáo phần trống tuần (hứa ngày, K1.C3, C5); lệnh theo đơn `Completed` = hàng đủ (K1.C6, quản đốc xác nhận) | Khớp (K1 "Nhận: phần trống; hàng theo đơn đã làm đủ") |
| 3 | K3 | K3 → K2 | Tồn vật tư, thành phẩm (`Bin`) | Khớp (K3 "Giao K2: tồn") |
| 4 | K3 | K2 → K3 | `Stock Entry` lĩnh (K3.C4) và Manufacture (K3.C5) gắn `work_order` | Khớp (K3 "Nhận: đề nghị lĩnh theo lệnh; thành phẩm") |
| 5 | K4 | K2 → K4 | `mr_items` của kế hoạch = nhu cầu vật tư; K4 tự quyết lượng mua (K12) | Khớp (K4 "Nhận: nhu cầu vật tư theo kế hoạch, đơn dự án lớn") |
| 6 | K5 | K5 → K2 | `Workstation` (giờ, số máy), `Downtime Entry` → năng lực thực | Khớp (K5 "Giao K2: trạm, năng lực; giờ dừng"); K5 note "dồn việc sang máy khác" nằm ở C3.3 |
| 7 | K6 | K6 → K2 | Tăng ca được duyệt → năng lực thêm | **Chưa khớp cơ chế** (M4, mục 6) |
| 8 | K6 | K2 → K6 | Tủ thiếu, giờ cần → quản đốc lập NS5 (K6.C5) | Khớp (K6 "Nhận: kế hoạch tuần (cần tăng ca)") |
| 9 | K6 | K2 → K6 | Sổ giao ca → xác nhận quên quét | **Không khớp** (M5, mục 6) |
| 10 | K7 | K7 → K2 | `BOM` định mức vật tư + công đoạn (phút) nguồn của lệnh và `Job Card` | Khớp (K7 "Giao K2: định mức vật tư, công đoạn") |
| 11 | K7 | K2 → K7 | `Work Order.project`, `Stock Entry.project` (lĩnh, làm lại), giờ thực | Khớp (K7 "Nhận: làm lại; lệnh có `project`"); xem M2 |
| 12 | K8 | K2 → K8 | Sản lượng so kế hoạch, hàng lỗi | Khớp (K8 chưa làm ②–④) |

## 5. Tiêu chí chấp nhận

Ba kịch bản lấy từ `KichBan_Thang11.md`. Mọi số đầu vào là **Giả định** (mã Gn, Kn ghi cạnh); mọi số kết quả là **phép tính tay** để so với số ERPNext hiện ra khi nghiệm thu.

### KB-1. Tuần có Đơn 3 gấp (loại ngày ⑦, 17–21/11): tính tủ thiếu → dồn làm sẵn → tăng ca · Demo

**Dữ liệu vào:** tồn 6N cuối 16/11 = 21; khách lẻ đang chờ 6N = 11 (đơn bán chưa giao); làm sẵn 6N 17–21/11 = 21 + 21 + 21 + 21 + 20; bán thường 6N 17–21/11 = 18 + 18 + 18 + 19 + 19; tuần 48 và 30/11–01/12 làm = bán (K1, K2, K19). Đơn 3: 80 tủ 6N giao trước 02/12. Tồn bốn mẫu: 4N 50 · 3N 33 · 6V 22 · 1T 13. Hàn MIG: 3 máy, khả dụng 1.143 phút/ngày, 12 ngày làm việc (tuần 47–48), tải 92% (Giả định G6, ND5). Phút MIG/tủ: 6N 21 · 4N 15,9 · 3N 13,3 · 6V 21 · 1T 11,4 (`DinhMuc_CongDoan_7Mau.md` mục 3, Giả định G6, G42–G45).

**Các bước (giao diện):**
1. Quản đốc mở báo cáo "Tủ thiếu cho đơn", chọn Đơn 3 → đọc số thiếu.
2. Lập `Production Plan` làm sẵn "bổ sung" tuần 47 (6N +20) và tuần 48 (6N +20); xử lý bớt 4N, 3N, 6V, 1T (C2.5).
3. Mở báo cáo "Phần năng lực còn trống theo tuần", trạm hàn MIG, tuần 47–48.
4. Lập `Production Plan` "theo đơn" Đơn 3 cho phần còn thiếu (18 tủ); đọc "giờ tăng ca cần".
5. Bấm "Get Raw Materials for Purchase" trên kế hoạch tăng thêm 58 tủ.

**Kết quả mong đợi (phép tính):**

| Mục | Phép tính tay | Kết quả |
|---|---|---|
| Khả dụng tới 01/12 | 21 − 11 + 104 − 92 + 0 + 0 = 22 (104 = 21×4 + 20; 92 = 18×3 + 19×2) | **22** |
| Tủ thiếu | 80 − 22 | **58** |
| Dồn làm sẵn 6N | 20 + 20 | **40** (đúng bằng số bớt: 15 + 12 + 8 + 5 = 40) |
| Tồn bốn mẫu sau dồn | (50 + 33 + 22 + 13) − 40 = 118 − 40 | **78**; bán 4 mẫu (60 + 40 + 27 + 15) ÷ 6 = 23,67 tủ/ngày → 78 ÷ 23,67 = **3,3 ngày** ≥ 3 |
| Còn thiếu sau dồn | 58 − 40 | **18** |
| Tải MIG tăng do thay 40 tủ bốn mẫu bằng 40 tủ 6N | 40 × 21 − (15×15,9 + 12×13,3 + 8×21 + 5×11,4) = 840 − 623,1 | **216,9 phút** (1,6% của 1.143 × 12 = 13.716) |
| Trống MIG tuần 47–48 | trước: 13.716 × (1 − 0,92) = 1.097; sau: 1.097 − 216,9 | **880 phút** (6,4%) ≥ 0 → không vỡ dự phòng. (Khi dựng 09/12: máy cộng phút từng mẫu thay tải gộp 92% → còn trống 2.541 phút; phần tăng 216,9 khớp — `trien-khai.md` mục 5) |
| Giờ tăng ca cần (MIG) | 18 × 21 ÷ (3 × 60 × 0,85) = 378 ÷ 153 | **2,47 giờ** → ca 4 giờ (năng lực 4 × 7,29 = 29 ≥ 18, dư 11) |
| Giờ-người tăng ca (cho K6) | 6 người × 4 giờ + 4 người × 4 giờ | **40** (chi phí 40 × 76.000 = 3.040.000 đ ở K6 / K7, Giả định K8) |
| Nhu cầu thép 58 tủ | 22,57 kg × 58 (Giả định G7); kịch bản làm tròn lên từng tấm 949 cái = 1.316 kg | **1.309 kg** (lệch 0,5%) |
| Đơn 2 không vỡ | `Work Order` 2K tuần 47, 48 (63 + 63): `planned_start_date`, `qty` không đổi | Không đổi |

Ghi chú nguồn số: kịch bản ⑦ tính tải MIG tăng 120 phút (dùng "bình quân ~18 phút" cho bốn mẫu, K19); số **216,9** dùng phút từng mẫu 09/12 nên lớn hơn, kết luận giữ nguyên (mục 6, M3).

### KB-2. Ngày thường 03/11: giao việc ngày, ghi sản lượng, nhập kho · Demo

**Dữ liệu vào:** lệnh tuần 45: 6N 110 · 4N 60 · 3N 40 · 6V 27 · 1T 15 + dự án 63 = 315; `batch_size` 6N = 18 (Giả định K2-2). Sổ giao ca ca 2 03/11: đột, chấn xong 20 bộ (6N 10, 4N 10); sơn 19 tủ (Giả định G6, G4). Tồn đầu 03/11: 6N 92.

**Các bước:** (1) mở "Việc ngày" 03/11 theo trạm; (2) quản đốc lập phiếu lĩnh phôi theo `Work Order`, thủ kho Submit; (3) cuối ca 1 tổ trưởng nhập `completed_qty` cho các `Job Card` của 6N; (4) 21:50 thợ phụ trách ca 2 nhập số đột, chấn, sơn; (5) 17:00 thủ kho nhập kho Manufacture; (6) thử nhập kho 19 tủ 6N.

**Kết quả mong đợi:**

| Mục | Phép tính tay | Kết quả |
|---|---|---|
| Số lô 6N của lệnh tuần | 110 ÷ 18 = 6 dư 2 | 6 `Job Card` × 18 + 1 × 2 cho mỗi công đoạn |
| Đột 6N cả ngày | ca 1 + ca 2 = 8 + 10 | **18** = `total_completed_qty` của `Job Card` đột lô ngày; Submit được (18 + 0 + 0 = `for_quantity` 18) |
| Nhập kho 6N | `Stock Entry` Manufacture 18 ≤ `Work Order Operation.completed_qty` công đoạn lắp = 18 | **Nhập được**; thử 19 → báo lỗi "Operation … is not completed" |
| Tồn 6N cuối ngày | 92 + 18 − 18 xuất | **92** (khớp KHO4) |
| Tổng nhập 5 mẫu làm sẵn | 18 + 10 + 7 + 4 + 3 | **42** = 252 ÷ 6 |
| Phôi lĩnh ngày | 52,5 tủ × 22,2 kg | **1.165,5 kg ≈ 1.166** (khớp KHO2). (Khi dựng 09/12: BOM 6N phôi 22,573 kg/tủ → máy ra 1.185,1 kg; 22,2 là bình quân G7 cũ — `trien-khai.md` mục 5) |

### KB-3. Làm lại ngày 25/11: 14 tủ 4N rỗ sơn (loại ⑩) · Trình bày

**Dữ liệu vào:** 14 tủ 4N làm sẵn tuần 48 chưa nhập kho; bột sơn 1,2 kg/tủ, 70.000 đ/kg (Nguồn [25] + Giả định G7); 2 thợ sơn ca 2 × 3 giờ, lương giờ ca 2 52.888 đ (7.563.000 ÷ 143, Giả định G14).
**Các bước:** quản đốc tạo `Job Card` sửa từ `Job Card` sơn đã Submit; xuất bù bột sơn bằng `Stock Entry` Material Issue; sơn lại; nhập kho 26/11.
**Kết quả mong đợi:** bột sơn 14 × 1,2 = **16,8 kg**; vật tư 16,8 × 70.000 = **1.176.000**; công 2 × 3 × 52.888 = **317.328**; cộng **1.493.328 đ** = số trên SX6 (K7 H5 lấy vào báo cáo Lãi đơn); tồn 4N không tăng thêm (không lập lệnh sản xuất mới).

## 6. Chỗ hở, Claude quyết

- Claude quyết (09/12): bảng số bán tuần (BH11) không còn là giấy riêng — kế hoạch tuần đọc thẳng đơn bán; vì vậy BH11 gắn vào C1.
- Claude quyết (09/12): nhập kho thành phẩm (SX9) thuộc K3 (thủ kho làm), K2 chỉ báo làm xong (C4).
- Claude quyết (09/12): đề nghị tăng ca (NS5) thuộc K6 (dữ liệu giờ theo người), dù quản đốc lập.
- **Agent đề xuất (09/12) — chờ Claude rà:**
  - A1. Việc ngày theo trạm = `Job Card` (lô theo ngày, `Operation.batch_size`), không cần màn hình mới; bảng trắng và ảnh Zalo xưởng bỏ (C3).
  - A2. Thợ ghi sản lượng: tổ trưởng nhập cuối ca (xưởng chưa phủ wifi, Giả định K2-1), chỉ điền số làm xong, không giờ vào / ra.
  - A3. Hai loại `Production Plan`: "làm sẵn tuần n" (không đơn) và "theo đơn" mỗi đơn một cái — vì hook `ckklt/san_xuat.py` gắn dự án cho lệnh cụm theo "đơn trong kế hoạch" (kế hoạch trộn làm sẵn với đơn sẽ gắn nhầm dự án cho lệnh làm sẵn).
  - A4. Vai trò mới `CKKLT Tổ trưởng` (Custom DocPerm) vì `Manufacturing User` cũng tạo / nộp kế hoạch và lệnh.
  - A5. `Workstation.working_hours` nhập theo **giờ hiệu dụng** (ca 1 = 391 phút ≈ 6,52 giờ/máy, Giả định G16 trong NguonThamKhao), không theo giờ treo tường. MVP 04/12 đã nạp 07:30–16:30 (9 giờ) và 07:30–22:00 (14,5 giờ) cho trạm có ca 2 (`nap_du_lieu.py`, hàm `tram_may`) → sửa khi dựng, nếu không báo cáo trống ra số dư quá.
  - A6. Bớt số lượng sau khi nộp: dừng lệnh (`Stopped`), cộng: kế hoạch bổ sung — **chưa kiểm** hành vi dừng lệnh khi còn `Job Card` chưa làm.
  - A7. Làm lại khi tủ chưa nhập kho: `Job Card` sửa (corrective) thay cho "lập lệnh mới" của FIT-GAP B (lệnh mới sẽ nhập kho thêm 14 tủ — sai tồn). `add_corrective_operation_cost_in_finished_good_valuation` giữ tắt.
  - A8. Sổ giao ca (SX5) chỉ ánh xạ một phần: `Job Card.remarks` + `Downtime Entry` + `Comment`; không có màn hình "sổ giao ca" riêng.
  - A9. Báo cáo "Tủ thiếu cho đơn" và "Phần năng lực còn trống" là Query Report (Cấu hình); nếu cộng 3 cấp BOM bằng SQL quá rối thì Script Report (Code).
  - A10. `Manufacturing Settings.allow_overtime` tắt: tăng ca xếp tay ngoài lịch chuẩn, để lịch tự xếp không vượt giờ trạm.
- **Mâu thuẫn / cần Lập quyết:**
  - M1. **Giờ thực trên `Job Card`.** K7 H1-C điểm 4 hẹn "sau 1–2 tháng so giờ thật trên `Job Card` với phút định mức rồi chỉnh". Nhưng A2 (chỉ ghi số lượng) không có giờ thực; ghi giờ thì vướng luật "chồng giờ" của ERPNext (nhiều mẫu chạy xen trên một trạm, vượt `production_capacity`). Chọn: (a) chỉ số lượng — đơn giản, không hiệu chỉnh được phút; (b) giai đoạn đầu ghi giờ từng lô (cần máy tính bảng tại trạm, tổ trưởng chia khoảng giờ nối tiếp) 1–2 tháng rồi bỏ. Claude đề xuất (a) cho demo, (b) là hướng phát triển.
  - M2. **Đơn lấy từ kho (Đơn 1, Đơn 3) với lãi thực K7.** Làm sẵn không gắn đơn nên vật tư tủ không vào `Project`; Đơn 3 chỉ 18 / 80 tủ có lệnh gắn đơn. Đề xuất: lãi thực đơn lấy từ kho = giá thành chuẩn × số lượng (K7) trừ phát sinh thực (tăng ca, xe, làm lại) — chờ K7 và Lập xác nhận.
  - M3. **Phút hàn MIG của bốn mẫu.** Kịch bản ⑦ dùng "bình quân ~18" (tăng tải 120 phút); `DinhMuc_CongDoan_7Mau.md` (09/12) cho 4N 15,9 · 3N 13,3 · 6V 21 · 1T 11,4 → 216,9 phút. Không đổi kết luận (vẫn trong dự phòng 8%) nhưng hai tài liệu của hồ sơ doanh nghiệp lệch nhau.
  - M4. **Điểm nối K6 → K2 (tăng ca duyệt → năng lực thêm):** K6 chưa nói cơ chế; K2 tạm đọc tăng ca ngoài báo cáo trống (xếp tay). Quyết khi làm ③ K6.
  - M5. **Điểm nối K2 → K6 (sổ giao ca xác nhận quên quét, NS3):** K6 nêu nhận SX5 để xác nhận quên quét, nhưng K2.C5 không ghi ai quên quét. Xét khi làm ③ K6 (`Employee Checkin`).
  - Lệch so với MVP 04/12: (1) MVP chạy một `Job Card` / công đoạn / lệnh (13 thẻ cho 3 lệnh), K2 chia lô theo ngày; (2) MVP ghi giờ `Job Card` = phút định mức (M6), K2 ghi số lượng cuối ca; (3) MVP chỉ một kế hoạch theo đơn, K2 thêm kế hoạch làm sẵn; (4) lệnh xếp lịch độc lập (MVP lệch 5) → K2 đặt `planned_start_date` thủ công (C2.3); (5) K7 C4 bước 1 "đơn gấp" tick tay (MVP lệch 2) → khi có báo cáo trống, K7 lấy số thật thay ước lượng 10,5 tủ/ngày.
- **Claude rà 09/12:**
  - A1–A10 **đồng ý**: tổ trưởng nhập sản lượng cuối ca (Giả định K2-1, xưởng chưa phủ wifi — khớp thực tế) · vai trò mới `CKKLT Tổ trưởng` · làm lại khi tủ chưa nhập kho = phiếu công đoạn sửa (corrective `Job Card`), không lập lệnh mới (tránh nhập kho thừa) · tách Production Plan "làm sẵn tuần n" với kế hoạch theo đơn.
  - M2 (đơn lấy từ kho không có lệnh gắn đơn → vật tư không vào lãi thực): **quyết** lãi thực tính theo **giá vốn xuất kho thật** của phiếu giao — báo cáo có sẵn `Gross Profit` nhóm theo hóa đơn / dự án,
    giá vốn lấy từ `Delivery Note` (`ma-nguon-doc/erpnext/erpnext/accounts/report/gross_profit/gross_profit.py:849-876`) — rồi trừ chi phí phát sinh riêng của đơn (xe thuê, tăng ca, làm lại, bảo hành) và chi phí ngoài sản xuất. Làm cụ thể khi rà K7.C5.
  - M3 → dùng 216,9 phút (bảng 7 mẫu 09/12 mới hơn kịch bản); kết luận không đổi.
  - M4, M5 → chuyển sang ③ K6.
  - **M1 → trình Lập** (trái quyết định H1 phương án C ngày 23/11: "phút tự chỉnh từ giờ thật trên phiếu công đoạn").
  - **Lập quyết 09/12 (M1): phương án (a)** — tổ trưởng chỉ ghi **số lượng** cuối ca; giá thành dùng phút định mức (`DinhMuc_CongDoan_7Mau.md`). "Chỉnh phút theo giờ thật" (K7 H1-C điểm 4, 23/11) → **Hướng phát triển** (cần máy tính bảng tại trạm, xưởng chưa phủ wifi).
  - (từ K5 M3, 09/12) Giờ dừng máy chỉ quản đốc ghi `Downtime Entry` ở K5.C5; C5 sổ giao ca chỉ ghi chữ (máy dừng lúc nào) — không lập `Downtime Entry` để tránh ghi trùng. Năng lực trừ theo giờ dừng trong giờ làm.
- **Sửa sau phản biện 09/12 (thay các dòng ③ C2.2, C6.2, ④ dòng 11, A3 ở trên):**
  - Lệnh (`Work Order`) và phiếu lĩnh (`Stock Entry`) **không mang `project`**; bỏ hai hook `gan_du_an_cho_lenh`, `bo_du_an_dong_ban_thanh_pham` (K7 mục 6). Lệnh vẫn gắn `sales_order` để biết làm cho đơn nào. Lý do: lãi thực lấy vật tư qua giá vốn xuất kho — nếu lệnh / phiếu lĩnh còn `project` thì vật tư 18 tủ Đơn 3 bị cộng hai lần.
  - Chỉ phiếu xuất vật tư **làm lại theo đơn** và **bảo hành** gắn `project`. Làm lại **hàng làm sẵn** (vd 14 tủ 4N, kịch bản C) là **chi phí của kỳ**, không vào lãi đơn nào; tiền công làm lại không tính riêng (lương cố định đã nằm trong chi phí giờ trạm) — sửa kết quả kịch bản C: chỉ vật tư 1.176.000 đ là chi phí kỳ.
  - Tách kế hoạch "làm sẵn tuần n" với kế hoạch theo đơn vẫn giữ — lý do còn lại: lệnh làm sẵn không gắn `sales_order`.
