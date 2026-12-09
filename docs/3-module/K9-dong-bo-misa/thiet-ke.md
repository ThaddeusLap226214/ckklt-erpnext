# K9 — Đồng bộ kế toán (MISA)

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Claude làm 09/12 — **chờ Lập duyệt** |
| Fit-gap thô · tiêu chí chấp nhận · ③ · triển khai · nghiệm thu | chưa làm (khối hỗ trợ: không có ② nghiệp vụ riêng) |

Nguồn: `../../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 3.1, 3.3 (khâu Kế toán), mục 4 (dòng K9) · `../../1-ho-so-doanh-nghiep/BoChungTu/BoChungTu.md` mục 2.4, 2.5, 2.7 · `NhuCau.md` (2.3, 3.1, 3.2).

## 0. Vai trò trong hệ thống

Cầu nối với MISA SME (cài tại PC kế toán) — nơi giữ **bản chính theo luật**: sổ sách, thuế, hóa đơn điện tử. Hệ thống chung giữ số và trạng thái.
Quyết định Lập 23/11 (H4): **không kết nối tự động** — xuất Excel để kế toán nhập MISA, chép số hóa đơn điện tử về ERPNext.

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | K3 Kho | Phiếu nhập, phiếu xuất, tổng hợp xuất tháng |
| Nhận | K1 Bán hàng | Hóa đơn bán (để phát hành ở MISA) |
| Nhận | K4 Mua | Hóa đơn mua |
| Nhận | K6 Nhân sự | Bảng lương |
| Giao | K1 Bán hàng | Số + ngày hóa đơn điện tử |
| Giao | K4 Mua | Đã trả NCC |
| Giao | K5, K7 | Chi phí chung (khấu hao, điện, thuê, quản lý) cho giá thành, lãi thực |
| Giao | K8 Báo cáo | Chi phí chung, đã trả NCC theo MISA (báo cáo tháng, quý) |

## 1. ① Phân rã

| Mã | Việc con | Ai làm | Giấy tờ | Yêu cầu con | Kết quả rõ |
|---|---|---|---|---|---|
| C1 | Xuất tổng hợp xuất vật tư tháng sang MISA | Kế toán | KHO7 | 3.1 | File Excel đúng mẫu nhập khẩu MISA, một lần / tháng |
| C2 | Phát hành hóa đơn điện tử ở MISA, chép số về | Kế toán | BH7 | 3.2 | Hóa đơn bán trong hệ thống có số + ngày hóa đơn điện tử |
| C3 | Xuất bảng lương sang MISA | Kế toán | NS8 | 3.1 | Bảng lương nhập MISA không gõ lại |
| C4 | Xuất hóa đơn mua sang MISA, nhận lại đã trả | Kế toán | MUA4, MUA6 | 3.2 | Hóa đơn mua ở MISA; trạng thái đã trả về hệ thống |
| C5 | Nhận chi phí chung, sổ sách từ MISA | Kế toán | KT2, KT4, KT5, KT6, KT7, KT8, KT9 | 2.3 | Chi phí chung kỳ (khấu hao, điện, thuê, chi nhỏ) vào hệ thống cho giá thành, lãi |

## 2. ② Quy trình nghiệp vụ

Không có quy trình nghiệp vụ mới (kế toán vẫn làm sổ sách ở MISA như hiện trạng); chỉ đổi cách đưa số sang.

## 3. ③ Tin học hóa + fit-gap tinh

(chưa làm)

## 4. ④ Luồng chứng từ

(chưa làm)

## 5. Tiêu chí chấp nhận

(chưa làm)

## 6. Chỗ hở, Claude quyết

- Còn **Giả định**: MISA SME nhập khẩu được hóa đơn bán, phiếu kho, bảng lương từ Excel (`KienTruc_TongThe.md` mục 5.1 dòng K9 "chưa kiểm") — kiểm nguồn ở bước ③.
- Claude quyết (09/12): KT4, KT7, KT8, KT9 giữ hẳn ở MISA — K9.C5 chỉ nhận về **số chi phí** cần cho giá thành, lãi; không chép sổ sách.
