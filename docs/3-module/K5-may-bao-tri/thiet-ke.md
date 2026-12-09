# K5 — Máy & bảo trì

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Bản nháp 22/11 (4 việc con) → Claude làm lại 09/12 theo khung chung — **chờ Lập duyệt** |
| Fit-gap thô · tiêu chí chấp nhận · ② · ③ · ④ · triển khai · nghiệm thu | chưa làm |

Nguồn: `../../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 3.3 (máy hỏng, bảo trì), mục 4 (dòng K5) · `../../1-ho-so-doanh-nghiep/BoChungTu/BoChungTu.md` ND5, SX7, SX8 · `NhuCau.md` (1.2, 3.4).

## 0. Vai trò trong hệ thống

Năng lực máy và trạm — nền của kế hoạch tuần. Chủ quản danh mục **máy / trạm** (năng lực, chi phí giờ), kế hoạch **lịch bảo trì**; số tự tính **giờ dừng theo máy**.

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | K9 MISA | Khấu hao, điện, thuê (chi phí giờ trạm) |
| Nhận | K4 Mua | Phụ tùng mua khi sửa |
| Giao | K2 Sản xuất | Trạm, năng lực; giờ dừng → năng lực thực |
| Giao | K7 Giá thành | Chi phí giờ trạm (giá thành chuẩn — K7 H1 phương án C, Lập 23/11) |
| Giao | K8 Báo cáo | Sự cố, giờ dừng, chi phí bảo trì (báo cáo quý) |
| Giao | K10 Tài liệu | Danh sách máy (để gắn tài liệu, quy trình vận hành theo máy) |

## 1. ① Phân rã

| Mã | Việc con | Ai làm | Giấy tờ | Yêu cầu con | Kết quả rõ |
|---|---|---|---|---|---|
| C1 | Giữ danh sách máy, trạm và năng lực | Kỹ thuật | ND5 | 1.2 | Mỗi máy thuộc trạm nào, làm được bao nhiêu (cái hoặc mẻ) |
| C2 | Giữ chi phí giờ trạm theo từng khoản (đầu quý) | Kế toán | ND5 | 2.1, 2.3 | Chi phí giờ từng trạm: lương, khấu hao, điện, thuê |
| C3 | Bảo trì định kỳ | Bảo trì | SX8 | 3.4 | Máy đã bảo trì theo lịch thứ Bảy, có nhật ký |
| C4 | Báo máy hỏng | Thợ | SX7 | 1.2, 3.4 | Yêu cầu sửa: máy, lúc hỏng, hiện tượng |
| C5 | Sửa máy, ghi giờ dừng | Bảo trì | SX8 | 1.2, 3.4 | Máy chạy lại; giờ dừng, phụ tùng, chi phí |

Luồng: C1 → C2 · C1 → C3 theo lịch · C4 → C5 → giờ dừng → K2 (năng lực giảm), K8.

## 2. ② Quy trình nghiệp vụ

(chưa làm)

## 3. ③ Tin học hóa + fit-gap tinh

(chưa làm)

## 4. ④ Luồng chứng từ

(chưa làm)

## 5. Tiêu chí chấp nhận

(chưa làm)

## 6. Chỗ hở, Claude quyết

- Claude quyết (09/12) — trả lời câu chờ Lập ở bản 22/11 ("C1 có hai vai trò, có nên tách"): **tách** thành C1 (kỹ thuật) và C2 (kế toán) theo nguyên tắc một việc, một vai trò.
- "Tính năng lực thực" không là việc con riêng: số tự tính từ giờ dừng (C5). Dồn việc sang máy khác khi máy hỏng là việc quản đốc → K2.
- Mua phụ tùng khi sửa → K4; K5 chỉ ghi phụ tùng đã dùng, chi phí. Sổ tài sản, khấu hao chính thức ở MISA → K9.
- Lưu ý từ 06/10 (`KienTruc_TongThe.md` mục 5.1): bảo trì của ERPNext phần Hỗ trợ là bảo trì cho khách → dùng phân hệ Tài sản — kiểm lại ở bước fit-gap.
