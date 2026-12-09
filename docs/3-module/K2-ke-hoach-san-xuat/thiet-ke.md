# K2 — Kế hoạch & sản xuất

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Claude làm 09/12 — **chờ Lập duyệt** |
| Fit-gap thô · tiêu chí chấp nhận · ② · ③ · ④ · triển khai · nghiệm thu | chưa làm |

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
| Giao | K7 Giá thành | Làm lại, giờ thực theo đơn (lãi thực) |
| Giao | K8 Báo cáo | Sản lượng so kế hoạch, hàng lỗi |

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

(chưa làm)

## 3. ③ Tin học hóa + fit-gap tinh

(chưa làm)

## 4. ④ Luồng chứng từ

(chưa làm)

## 5. Tiêu chí chấp nhận

(chưa làm)

## 6. Chỗ hở, Claude quyết

- Claude quyết (09/12): bảng số bán tuần (BH11) không còn là giấy riêng — kế hoạch tuần đọc thẳng đơn bán; vì vậy BH11 gắn vào C1.
- Claude quyết (09/12): nhập kho thành phẩm (SX9) thuộc K3 (thủ kho làm), K2 chỉ báo làm xong (C4).
- Claude quyết (09/12): đề nghị tăng ca (NS5) thuộc K6 (dữ liệu giờ theo người), dù quản đốc lập.
