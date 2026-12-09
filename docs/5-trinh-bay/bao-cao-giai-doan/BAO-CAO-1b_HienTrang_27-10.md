# Báo cáo bước 1 — Hiện trạng doanh nghiệp CKKLT (đi lại 26–27/10/2026)

**Giao cái gì — cho ai — dùng thế nào:** bản chuẩn hiện trạng của Công ty Cơ khí Kim loại tấm (CKKLT, hư cấu, Đà Nẵng) cho Lập và nhóm, làm **đầu vào duy nhất của bước 2 (nhu cầu)**. Mở theo thứ tự: `1-ho-so-doanh-nghiep/BucTranh_DoanhNghiep/BucTranh_DoanhNghiep.md` → `1-ho-so-doanh-nghiep/BoChungTu/BoChungTu.md` → (khi cần) `TruongDuLieu.md`, `KichBan_Thang11.md`, `GhiChu_Duyet.md`.
**Trạng thái:** đủ, Lập đã duyệt từng phần. Chưa gửi ai (đồ án cá nhân trong nhóm — nếu nhóm cần dùng thì Lập báo nhóm đường dẫn).

## Yêu cầu ← bằng chứng

| Yêu cầu (Lập đặt) | Bằng chứng — kiểm cái gì |
|---|---|
| Bức tranh doanh nghiệp đủ để "biết sự tồn tại của doanh nghiệp là hợp lý" | `BucTranh_DoanhNghiep.md` 7 phần, mỗi phần ✅; mục 6: thu ~2,61 tỷ/tháng, ~97 tr vào túi giám đốc, lãi 2,8–3,0% — so với Xuân Hòa (Nguồn [79]) sát đầu trên |
| Mọi số chỉ 2 nhãn: Nguồn thật hoặc Giả định | `NguonThamKhao.md` mục A (nguồn [1]–[95]), mục B (G1–G32); kịch bản K1–K21 |
| Bộ chứng từ đầy đủ để lập, chuyển giao, kiểm tra (cả kế toán, hành chính, chấm công) | `BoChungTu.md` mục 2: **73 giấy** mức 1 (ai lập · từ giấy nào · chuyển cho ai · ai kiểm, kiểm gì · lưu ở đâu); `TruongDuLieu.md` **69 giấy** mức 2; `KichBan_Thang11.md` **66 giấy** điền số |
| Kịch bản theo loại ngày, ngày giống nhau viết một lần | `KichBan_Thang11.md`: lịch tháng 11/2026 + quý IV, **11 loại ngày** (①–⑩, ⑨b), mỗi bước đủ ai yêu cầu · duyệt · làm · nhận |
| Hiện trạng hợp lý, không gượng ép; chỉ giữ vướng do giới hạn công cụ | `BoChungTu.md` mục 4: **13 chỗ vướng** (Nặng 1 · Vừa 3 · Nhẹ–vừa 1 · Nhẹ 8), mỗi chỗ trỏ ngày/giấy/số; **18 khâu "Ổn"** |
| Đối chiếu giấy tờ với ERPNext | `BoChungTu.md` mục 5: 73 giấy ↔ `DocType` — tên **đã kiểm trong mã nguồn v16 ở `repo/`**; đủ 38 · một phần 25 · không có 10 |
| Mọi quyết định duyệt không mất khi nén ngữ cảnh | `GhiChu_Duyet.md` ghi theo từng loại ngày và lần duyệt lại |

**Chỗ còn nghi** (đầy đủ: `BoChungTu.md` mục 7, 23 dòng): phút thao tác chưa bấm giờ (G6) · biên gộp 19% > Xuân Hòa 14,6% · khách lẻ trả bình quân ~96% niêm yết là giả định giữ giá bình quân 88% · MISA SME nhập khẩu Excel chưa kiểm chứng bản đang dùng · mốc pháp lý (hạn thuế quý/năm, báo trước nghỉ việc, huấn luyện an toàn) ghi theo hiểu biết, chưa mở văn bản · phôi 4N, 3N, 6V, 1T, 1K chưa bóc chi tiết · **phần nhân sự – lương cần app Frappe HR, chưa có trong `repo/`**.

## Các bước đã làm

### 1. Bức tranh doanh nghiệp (7 phần)
- **Ngữ cảnh:** bản cũ rải ở `HienTrang/ChiTiet/02–14` (nay ở `_cu/1_HienTrang_truoc-26-10/ChiTiet/`), nhiều số mâu thuẫn (18N lỗ, 70/30).
- **Thực hiện:** dựng lại theo góc nhìn **kỹ sư được thuê** — doanh nghiệp tự cung cấp sản phẩm, giá, quy mô; lỗ hổng nhìn từ giám đốc tự kiểm kê (môn Cơ sở HTTT: khảo sát hiện trạng trước khi xác định nhu cầu).
- **Luồng:** giả định G1–G32 → script `scripts/2_MoHinh_DoanhNghiep/` (`mo_hinh_quy_mo.py`, `giam_doc_nhin_dn.py`, `lai_tung_mau.py`) → số ở mục 3, 5, 6 → lỗ hổng mục 7.
- **Kết quả:** 52,5 tủ/ngày, 47 người, 19 máy, vốn 12,9 tỷ, 80% 6N / 20% 2K; 7 mẫu tủ có hình (`SanPham_ChiTiet.md`).
- **Tự kiểm chứng:** `cd scripts/2_MoHinh_DoanhNghiep; python -X utf8 giam_doc_nhin_dn.py` → so dòng "Tiền dư thật" với mục 6 (97,4 tr, chạy lại 27/10).

### 2. Bộ chứng từ 3 mức + kịch bản tháng 11
- **Ngữ cảnh:** bản cũ chỉ có 2 đơn mẫu, thiếu kế toán, nhân sự, định kỳ.
- **Thực hiện:** danh mục theo 8 nhóm; trường dữ liệu; kịch bản 3 đơn (Trường THPT B lấy từ kho · Nhà máy C hạn 1 tháng · Bệnh viện D gấp 2 tuần: dồn kế hoạch 40 tủ + tăng ca 18 tủ, phụ phí 12%) và đại lý E; duyệt từng loại ngày ①–⑩ với Lập.
- **Luồng:** khách → báo giá → hợp đồng → kế hoạch tuần → lệnh, lĩnh vật tư ngày → sản xuất → nhập kho → tin yêu cầu xuất → giao, nghiệm thu → hóa đơn → thu tiền; song song mua hàng (đặt bù = xuất tuần trước), nhân sự – lương (trả ngày 15 tháng sau), báo cáo tháng/quý/năm.
- **Kết quả:** 73 / 69 / 66 giấy; 13 chỗ vướng là đầu vào trực tiếp của bước 2.
- **Tự kiểm chứng:** mở `KichBan_Thang11.md` mục ⑦ → bảng lãi Đơn 3: −3.796.320 (không phụ phí), +15.470.880 (12%).

### 3. Duyệt lại chỗ vướng, DocType, đồng bộ ngược
- **Thực hiện:** quét `repo/erpnext`, `repo/frappe` tìm thư mục `doctype/`, `report/` theo tên; sửa 2 tên; phát hiện 20 tên nhân sự – lương thuộc Frappe HR → **Lập quyết cài thêm Frappe HR**. Bảng chỗ vướng 14 → 13. Bức tranh mục 2, 3, 4, 7 sửa theo bộ chứng từ; giá bình quân giữ 88% (phương án B), không chạy lại mô hình.
- **Kết quả & ý nghĩa:** bước 2 dùng 13 chỗ vướng làm nhu cầu; bước 3–4 phải có app Frappe HR cạnh ERPNext, giữ MISA cho sổ sách/thuế.
- **Tự kiểm chứng:** tìm thư mục `repo/erpnext/erpnext/quality_management/doctype/non_conformance` (có) và `employee_checkin` (không có trong `repo/` → thuộc Frappe HR).

## Mở đường cho bước sau
- **Bước 2 nhu cầu:** mỗi chỗ vướng → một nhu cầu, truy vết ngược về ngày/giấy trong kịch bản.
- **Bước 3–4:** ERPNext + Frappe HR + MISA (giữ); Zalo vẫn dùng cho trao đổi ngoài.
- Cần báo ai: nếu nhóm dùng chung bản hiện trạng → Lập báo nhóm đường dẫn hai thư mục `BucTranh_DoanhNghiep/`, `BoChungTu/`.
