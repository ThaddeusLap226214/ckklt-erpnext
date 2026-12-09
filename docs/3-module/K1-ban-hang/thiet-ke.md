# K1 — Bán hàng & công nợ khách

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Claude làm 09/12 — **chờ Lập duyệt** |
| Fit-gap thô · tiêu chí chấp nhận · ② · ③ · ④ · triển khai · nghiệm thu | chưa làm |

Nguồn: `../../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 3.3 (khâu Bán hàng, Giao hàng, Kế toán), mục 4 (dòng K1) ·
`../../1-ho-so-doanh-nghiep/BoChungTu/BoChungTu.md` mục 2.1, 2.2, 2.7 · `../../1-ho-so-doanh-nghiep/NhuCau.md` (1.1, 1.2, 1.3, 2.1, 3.2, 3.3).

## 0. Vai trò trong hệ thống

Đầu của mọi luồng tiền vào: khách hỏi → báo giá → đơn → cho xuất → hóa đơn → tiền về. Chủ quản danh mục **khách hàng** (nhóm, kênh, hạn mức) và **công nợ theo khách**.

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | K7 Giá thành | Bảng giá theo kênh; lãi dự kiến, phụ phí cho đơn lớn/gấp |
| Nhận | K3 Kho | Tồn khả dụng (hứa lần 1, giữ hàng lần 2); chuyến còn trống; đã giao (phiếu xuất) |
| Nhận | K2 Sản xuất | Phần trống kế hoạch tuần (hứa ngày giao); hàng theo đơn đã làm đủ |
| Nhận | K9 MISA | Số + ngày hóa đơn điện tử; tiền về |
| Giao | K2 Sản xuất | Đơn đã chốt (vào kế hoạch tuần) |
| Giao | K3 Kho | Yêu cầu xuất đã được cho phép |
| Giao | K7 Giá thành | Doanh thu, chi phí bảo hành của đơn (lãi thực) |
| Giao | K8 Báo cáo | Công nợ theo khách, số bán theo mẫu × kênh |

## 1. ① Phân rã

| Mã | Việc con | Ai làm | Giấy tờ | Yêu cầu con | Kết quả rõ |
|---|---|---|---|---|---|
| C1 | Giữ danh mục khách hàng (nhóm, kênh, hạn mức, điều kiện thanh toán) | Kinh doanh | ND1 | 3.1 | Mỗi khách một mã, không trùng; hạn mức do giám đốc đặt |
| C2 | Ghi yêu cầu của khách | Kinh doanh | BH1 | — | Yêu cầu có khách, mẫu, số lượng, hạn mong muốn |
| C3 | Lập báo giá, hứa ngày giao dự kiến (hứa lần 1) | Kinh doanh | BH2, BH4 | 2.1, 1.1, 1.2 | Báo giá có giá theo kênh, ngày dự kiến có căn cứ (tồn + phần trống) |
| C4 | Duyệt báo giá đơn gấp / đại lý / dự án | Giám đốc | BH2 | 2.1 | Báo giá được duyệt hoặc trả lại, có lãi dự kiến khi đơn gấp |
| C5 | Chốt đơn, hứa ngày chốt, giữ hàng / chỗ (hứa lần 2) | Kinh doanh | BH3, BH4 | 1.1, 1.2, 1.3 | Đơn bán đã xác nhận, hợp đồng ký đính kèm, hàng / chỗ được giữ |
| C6 | Yêu cầu xuất hàng cho đơn | Kinh doanh | BH14 | 3.3, 1.3 | Yêu cầu xuất gắn đơn, gửi kho cùng lúc |
| C7 | Xác nhận điều kiện thanh toán trước khi cho xuất | Kế toán | BH14 | 3.2, 3.3 | Đơn được phép xuất (cọc đủ / trong hạn mức) hoặc chờ giám đốc |
| C8 | Lập hóa đơn bán | Kế toán | BH7 | 3.2 | Hóa đơn bán trong hệ thống, có số hóa đơn điện tử chép từ MISA |
| C9 | Ghi tiền khách trả | Kế toán | KT1, KT3 | 3.2 | Tiền về gắn hóa đơn / đơn; công nợ giảm |
| C10 | Đối chiếu công nợ khách, đại lý | Kế toán | BH8, BH9 | 3.2 | Số dư từng khách, biên bản đối chiếu đại lý tháng |
| C11 | Tiếp nhận yêu cầu bảo hành | Kinh doanh | BH10 | — | Yêu cầu bảo hành gắn hóa đơn, mẫu; chuyển K2 sửa |

Luồng: C1 → C2 → C3 → (C4 khi gấp / đại lý / dự án) → C5 → C6 → C7 → giao (K3) → C8 → C9 → C10 · C11 khi có bảo hành.

## 2. ② Quy trình nghiệp vụ

(chưa làm)

## 3. ③ Tin học hóa + fit-gap tinh

(chưa làm)

## 4. ④ Luồng chứng từ

(chưa làm)

## 5. Tiêu chí chấp nhận

(chưa làm)

## 6. Chỗ hở, Claude quyết

- Claude quyết (09/12): tách **duyệt báo giá** (C4, giám đốc) và **xác nhận thanh toán** (C7, kế toán) thành việc riêng — khác người với việc lập. Giám đốc duyệt khi vượt hạn mức là bước trong C7, không tách.
- Claude quyết (09/12): **phát hành** hóa đơn điện tử nằm ở K9 (H4, Lập 23/11); K1.C8 chỉ lập hóa đơn bán trong hệ thống.
- Claude quyết (09/12): bảo hành — K1 chỉ tiếp nhận; sửa nằm ở K2.C7 (làm lại); chi phí về K7 (lãi thực).
