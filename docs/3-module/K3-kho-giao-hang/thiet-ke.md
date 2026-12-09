# K3 — Kho & giao hàng

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Claude làm 09/12 — **chờ Lập duyệt** |
| Fit-gap thô · tiêu chí chấp nhận · ② · ③ · ④ · triển khai · nghiệm thu | chưa làm |

Nguồn: `../../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 3.3 (khâu Kho, Giao hàng), mục 4 (dòng K3) · `../../1-ho-so-doanh-nghiep/BoChungTu/BoChungTu.md` mục 2.1, 2.2, 2.4, 2.5 · `NhuCau.md` (1.1, 1.3, 2.2, 3.1, 3.4, 5.1).

## 0. Vai trò trong hệ thống

Mọi lần hàng vào / ra kho và mọi chuyến xe. Chủ quản danh mục **vật tư, kho, xe**, kế hoạch **lịch chuyến**; số tự tính **tồn, tồn khả dụng**.

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | K4 Mua | Đơn mua (để nhập) |
| Nhận | K2 Sản xuất | Đề nghị lĩnh theo lệnh; thành phẩm làm xong |
| Nhận | K1 Bán hàng | Yêu cầu xuất đã được cho phép |
| Giao | K1 Bán hàng | Tồn khả dụng; chuyến trống; phiếu xuất (để lập hóa đơn) |
| Giao | K2 Sản xuất | Tồn vật tư, thành phẩm (lập kế hoạch) |
| Giao | K4 Mua | Phiếu nhập, kết quả kiểm nghiệm (khớp 3 giấy, trừ tiền) |
| Giao | K7 Giá thành | Vật tư lĩnh theo đơn, phí vận chuyển (lãi thực) |
| Giao | K9 MISA | Phiếu nhập / xuất, tổng hợp xuất tháng |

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

## 2. ② Quy trình nghiệp vụ

(chưa làm)

## 3. ③ Tin học hóa + fit-gap tinh

(chưa làm)

## 4. ④ Luồng chứng từ

(chưa làm)

## 5. Tiêu chí chấp nhận

(chưa làm)

## 6. Chỗ hở, Claude quyết

- Claude quyết (09/12): kiểm nghiệm (C3) do quản đốc kết luận (BoChungTu: "Quản đốc kết luận đạt/không đạt") → tách khỏi nhập kho.
- Claude quyết (09/12): tổng hợp xuất tháng (KHO7) thuộc K9 (đẩy MISA) — trong hệ thống nó là báo cáo tự ra từ C4.
- Lịch chuyến và phí xe: MVP 04/12 chưa dựng (ngoài MVP) — làm ở đợt này.
