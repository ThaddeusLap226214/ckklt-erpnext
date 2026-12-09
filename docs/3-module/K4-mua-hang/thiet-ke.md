# K4 — Mua hàng & công nợ nhà cung cấp

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Claude làm 09/12 — **chờ Lập duyệt** |
| Fit-gap thô · tiêu chí chấp nhận · ② · ③ · ④ · triển khai · nghiệm thu | chưa làm |

Nguồn: `../../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 3.3 (khâu Mua hàng), mục 4 (dòng K4) · `../../1-ho-so-doanh-nghiep/BoChungTu/BoChungTu.md` mục 2.1, 2.5 · `NhuCau.md` (3.2, 3.3).

## 0. Vai trò trong hệ thống

Từ nhu cầu vật tư đến trả tiền nhà cung cấp (Procure-to-Pay). Chủ quản danh mục **nhà cung cấp**; số tự tính **công nợ theo NCC**.
Hiện trạng: kế toán kiêm mua hàng — một người, hai vai trò hệ thống.

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | K3 Kho | Tồn, xuất tuần trước; phiếu nhập; kết quả kiểm nghiệm |
| Nhận | K2 Sản xuất | Nhu cầu vật tư theo kế hoạch, đơn dự án lớn |
| Nhận | K9 MISA | Đã trả NCC (ủy nhiệm chi) |
| Giao | K3 Kho | Đơn mua (để nhập, đối chiếu số lượng) |
| Giao | K7 Giá thành | Giá mua gần nhất; cước lô thép |
| Giao | K8 Báo cáo | Công nợ phải trả theo NCC, NCC giao trễ |
| Giao | K9 MISA | Hóa đơn mua |

## 1. ① Phân rã

| Mã | Việc con | Ai làm | Giấy tờ | Yêu cầu con | Kết quả rõ |
|---|---|---|---|---|---|
| C1 | Giữ danh mục nhà cung cấp | Kế toán kiêm mua hàng | ND2 | 3.1 | Mỗi NCC một mã; NCC mới có giám đốc duyệt |
| C2 | Lập đề nghị mua | Thủ kho | MUA1 | 3.3 | Đề nghị mua = lượng cần theo quy tắc đặt lại (đã xuất tuần trước) hoặc theo đơn lớn |
| C3 | Lập đơn mua | Kế toán kiêm mua hàng | MUA2 | 3.3 | Đơn mua gắn đề nghị, NCC, giá, ngày giao |
| C4 | Duyệt đơn mua | Giám đốc | MUA2 | 3.3 | Đơn mua được duyệt (giá, khối lượng) — thay "ok" qua Zalo |
| C5 | Nhận hóa đơn mua, khớp 3 giấy | Kế toán | MUA4, MUA5 | 3.3 | Hóa đơn mua khớp đơn mua – phiếu nhập; đề nghị thanh toán |
| C6 | Trả tiền NCC, theo dõi công nợ NCC | Kế toán | MUA6, MUA7 | 3.2 | Đã trả gắn hóa đơn; số dư, hạn trả từng NCC |

Luồng: C1 → C2 → C3 → C4 → (K3 nhập, kiểm nghiệm) → C5 → C6.

## 2. ② Quy trình nghiệp vụ

(chưa làm)

## 3. ③ Tin học hóa + fit-gap tinh

(chưa làm)

## 4. ④ Luồng chứng từ

(chưa làm)

## 5. Tiêu chí chấp nhận

(chưa làm)

## 6. Chỗ hở, Claude quyết

- Claude quyết (09/12): đề nghị mua (C2) giao **thủ kho** — BoChungTu ghi "Thủ kho + kế toán tính", thủ kho nắm số xuất; kế toán kiểm phép tính ở C3.
- Claude quyết (09/12): ủy nhiệm chi (MUA6) vẫn làm ở ngân hàng điện tử (bên ngoài); hệ thống ghi "đã trả" ở C6.
