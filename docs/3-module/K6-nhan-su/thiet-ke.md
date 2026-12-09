# K6 — Nhân sự – chấm công – lương

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Claude làm 09/12 — **chờ Lập duyệt** |
| Fit-gap thô · tiêu chí chấp nhận · ② · ③ · ④ · triển khai · nghiệm thu | chưa làm |

Nguồn: `../../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 3.3 (khâu Nhân sự), mục 4 (dòng K6) · `../../1-ho-so-doanh-nghiep/BoChungTu/BoChungTu.md` mục 2.1, 2.6 · `NhuCau.md` (3.1, 4.1, 4.3).

## 0. Vai trò trong hệ thống

Giờ công theo từng người: chấm công, phép, tăng ca (trần 40 giờ/tháng, 200 giờ/năm), lương. Chủ quản danh mục **nhân viên, ca**; số tự tính **giờ công, tăng ca lũy kế, bảng công, bảng lương**.
Phạm vi đã bỏ (Lập 27/10): bảo hiểm xã hội (NS7, NS11 → H6), huấn luyện an toàn, tai nạn (NS14, NS15 → H5).

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | Máy chấm công (bên ngoài) | File quét vào / ra |
| Nhận | K2 Sản xuất | Sổ giao ca (quên quét), kế hoạch tuần (cần tăng ca) |
| Giao | K2 Sản xuất | Tăng ca được duyệt (năng lực thêm) |
| Giao | K7 Giá thành | Lương theo trạm; tăng ca thực theo đơn (lãi thực) |
| Giao | K8 Báo cáo | Vào / ra, tăng ca lũy kế so trần, nghỉ phép |
| Giao | K9 MISA | Bảng lương |

## 1. ① Phân rã

| Mã | Việc con | Ai làm | Giấy tờ | Yêu cầu con | Kết quả rõ |
|---|---|---|---|---|---|
| C1 | Giữ hồ sơ nhân viên, hợp đồng | Hành chính – nhân sự | NS1, ND6 | 4.1, 4.3 | Mỗi người một mã: bộ phận, ca, mức lương, mã chấm công, hạn hợp đồng |
| C2 | Tuyển dụng | Hành chính – nhân sự | NS10 | — | Hồ sơ ứng viên → nhân viên mới |
| C3 | Nhận dữ liệu chấm công | Hành chính – nhân sự | NS2 | 4.1 | Giờ vào / ra từng ngày từng người |
| C4 | Duyệt nghỉ phép | Quản đốc | NS4 | 3.1 | Đơn phép được duyệt, trừ ngày phép |
| C5 | Đề nghị tăng ca | Quản đốc | NS5 | 4.1, 2.1 | Đề nghị tăng ca theo người, gắn đơn gấp nếu có |
| C6 | Theo dõi tăng ca lũy kế, cảnh báo trần | Hành chính – nhân sự | NS6 | 4.1 | Giờ tăng ca lũy kế tháng / năm từng người; cảnh báo trước khi vượt |
| C7 | Lập bảng công tháng | Hành chính – nhân sự | NS3 | 3.1 | Bảng công từ chấm công + phép + tăng ca |
| C8 | Lập bảng lương, phiếu lương | Kế toán | NS8, NS9 | 3.1 | Bảng lương kỳ; phiếu lương từng người |
| C9 | Xử lý nghỉ việc | Hành chính – nhân sự | NS13 | 4.3 | Hồ sơ nghỉ việc; nhắc hạn báo trước |
| C10 | Đánh giá cuối năm | Quản đốc | NS12 | — | Phiếu đánh giá, đề xuất mức lương mới |

Luồng: C2 → C1 → C3 · C4 · C5 → (giám đốc duyệt) → C6 → C7 → C8 · C9 khi nghỉ · C10 hằng năm.

## 2. ② Quy trình nghiệp vụ

(chưa làm)

## 3. ③ Tin học hóa + fit-gap tinh

(chưa làm)

## 4. ④ Luồng chứng từ

(chưa làm)

## 5. Tiêu chí chấp nhận

(chưa làm)

## 6. Chỗ hở, Claude quyết

- Claude quyết (09/12): giám đốc duyệt tăng ca là bước trong C5 (không tách việc) — duyệt theo đề nghị, không tạo kết quả riêng.
- Còn treo từ K7: **H3 tăng ca vào lãi thực** (chuyển sang K6 ngày 22/11) — xét ở bước ③ của K6.
- Fit-gap cần kiểm: Frappe HR (`hrms`) chưa cài trên site dev; trần tăng ca tháng / năm (06/10 thấy thiếu) — kiểm lại trong mã nguồn `ma-nguon-doc/hrms`.
