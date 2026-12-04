# K5 — Máy & bảo trì (bản nháp bước ①, 22/11/2026 — CHƯA DUYỆT)

Khung: `../0_KienThucNen/QuyTrinhNghiepVu_TinHocHoa_Module.md` mục 3–4. Mẫu: `K7_SanPham_GiaThanh_Lai.md` mục 1.
Nguồn: `../3_KienTruc/KienTruc_TongThe.md` mục 4 dòng K5 ("báo hỏng, sửa → giờ dừng theo máy, năng lực thực cho K2") ·
`../1_KhaoSat/BoChungTu/BoChungTu.md` dòng danh sách máy và trạm (ND5), phiếu báo máy hỏng (SX7), nhật ký bảo trì (SX8).

Vì sao làm sau K7: đi từ nền lên theo phụ thuộc (Lập chốt 09/11) — K2 (Kế hoạch & sản xuất) cần năng lực máy của K5.

## 1.1. Việc con

| Mã | Việc con | Ai làm | Kết quả rõ | Khi nào |
|---|---|---|---|---|
| C1 | Giữ danh sách máy, trạm và năng lực | Kỹ thuật (máy, trạm, năng lực) · **kế toán (chi phí giờ trạm theo từng khoản, đầu quý)** — sửa 23/11 theo K7 H1 phương án C | Mỗi máy thuộc trạm nào, làm được bao nhiêu (theo cái hoặc theo mẻ), chi phí giờ máy | Khi mua / thanh lý máy · đầu quý (chi phí) |
| C2 | Bảo trì định kỳ | Bảo trì | Máy đã bảo trì theo lịch, có nhật ký | Mỗi thứ Bảy |
| C3 | Báo máy hỏng | Thợ đứng máy | Yêu cầu sửa: máy nào, hỏng lúc nào, hiện tượng | Khi phát sinh |
| C4 | Sửa máy | Bảo trì | Máy chạy lại; ghi giờ dừng, phụ tùng đã dùng, chi phí | Sau C3 |

Luồng: C1 danh sách máy → C2 bảo trì theo lịch · C3 báo hỏng → C4 sửa → giờ dừng → K2 (năng lực giảm), K8 (báo cáo).

## Chỗ Claude tự quyết — chờ Lập xác nhận khi duyệt bước ①

1. ~~Kế toán không có trong C1~~ → **sửa 23/11:** kế toán có trong C1 để giữ chi phí giờ trạm (K7 H1 phương án C). Sổ tài sản, khấu hao chính thức vẫn ở MISA → qua K9.
   Chờ Lập xét: C1 có hai vai trò (kỹ thuật, kế toán) — có nên tách thành hai việc con không.
2. "Tính năng lực thực" không là việc con riêng: số tự tính từ giờ dừng (C4). Dồn sản xuất sang máy khác khi máy hỏng là việc quản đốc → K2.
3. Mua phụ tùng khi sửa (chuỗi tạm ứng → hóa đơn → chi, BoChungTu mục "khi phát sinh") → K4 (Mua hàng) và kế toán; K5 chỉ ghi phụ tùng đã dùng, chi phí.

Liên quan K7: chỗ hở H1 (chi phí ngoài vật tư) — nếu chọn tách hai số, chi phí giờ trạm ở C1 chỉ gồm chi phí sản xuất.
