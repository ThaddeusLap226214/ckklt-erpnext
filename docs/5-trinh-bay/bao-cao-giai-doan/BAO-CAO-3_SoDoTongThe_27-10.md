# Báo cáo bước 3 — Sơ đồ kiến trúc tổng thể CKKLT (27/10/2026)

**Giao gì:** sơ đồ kiến trúc tổng thể bản 2 (`../2-kien-truc-tong-the/hinh/SoDo_TongThe.png`, `.svg`, `.drawio`) + file chuẩn `../2-kien-truc-tong-the/KienTruc_TongThe.md`
(vấn đề → nhận định → khâu → khối → sơ đồ) + ghi chú duyệt `../2-kien-truc-tong-the/GhiChu_Duyet.md`. **Cho ai:** Lập (bảo vệ, làm slide), nhóm.
**Trạng thái:** ✅ Lập duyệt từng tầng trên sơ đồ 27/10. Bỏ bước chạy thử kịch bản tháng 11 (Lập 27/10: không cần).

## Yêu cầu ← bằng chứng

| Yêu cầu | Bằng chứng (kiểm cái gì) |
|---|---|
| Mỗi khối lần ngược được về nhu cầu | `KienTruc_TongThe.md` mục 3.3: 43 khâu, mỗi khâu có cột "Yêu cầu con"; mục 4: mỗi khối có cột yêu cầu con — 14/14 yêu cầu con có khối |
| Không để dữ liệu ngoài hệ thống | Mục 3.3: 0 khâu để dữ liệu ngoài; chỉ giữ kênh trao đổi (Zalo, bảng trắng, giấy ký) |
| Chọn sản phẩm có căn cứ | Mục 5.1–5.2: DocType kiểm trong `repo/erpnext` v16.35.0, `repo/hrms` version-16; 9 điểm kiểm chứng có đường dẫn file / trang web |
| Giữ MISA có lý do | Mục 5.2 điểm 1: ERPNext không có hệ thống tài khoản VN, không có hóa đơn điện tử VN (hàm móc trống) → ràng buộc pháp lý |
| Vừa ràng buộc "không có IT" | Hạ tầng PaaS (Frappe Cloud lo máy chủ, CSDL, cập nhật, sao lưu); dịch vụ nền "giám sát → báo nhóm kỹ sư CNTT" |

**Chỗ còn nghi:**
1. MISA SME nhập hóa đơn bán từ Excel — **Giả định** (AMIS có; SME chưa thấy nguồn). Sai thì khối Đồng bộ kế toán đổi cách làm.
2. Gói Frappe Cloud cho phép cài app tự xây (theo hiểu biết: "private bench") và giá — kiểm ở bước 4.
3. Dịch vụ nền (đăng nhập 2 lớp, hàng đợi, nhật ký, sao lưu, giám sát) — theo hiểu biết Frappe / Frappe Cloud có sẵn, **chưa kiểm từng mục**.
4. Công cụ đẩy chấm công theo hãng máy — Giả định.
5. Dữ liệu MISA SME vẫn ở một PC kế toán (đúng kiểu vấn đề N5) — cần quy định sao lưu, hoặc xét MISA AMIS ở bước 4–5.

## Các bước

### 1. Vấn đề → nhận định
- **Ngữ cảnh:** có 5 nhu cầu (bước 2) nhưng chưa nói vấn đề gì; Lập yêu cầu gọi tên vấn đề trước khi nói giải pháp.
- **Thực hiện:** 5 vấn đề (hứa giao theo cảm tính · không biết lời lỗ · nhập nhiều lần · hạn không ai nhắc · thông tin ở máy một người) + **vấn đề gốc "dữ liệu rải rác, không tự nối"** (Lập chỉ ra Claude bỏ sót). Nhận định: cần **một hệ thống thông tin dùng chung**, chỉ thay chỗ vướng, giữ MISA, vừa ngân sách.
- **Kết quả:** vấn đề gốc là lý do có **một CSDL chung ở giữa** sơ đồ.
- **Tự kiểm chứng:** `KienTruc_TongThe.md` mục 1–2.

### 2. Khâu áp dụng (43 khâu)
- **Thực hiện:** bản 1 xếp theo "có vướng không" → 11 khâu để ngoài — **Lập bác**: bài toán là tập trung dữ liệu, các khâu tồn tại cùng lúc. Bản 2 xếp theo **dữ liệu lưu ở đâu, nối gì**; dữ liệu chia 4 loại: danh mục · kế hoạch (theo kỳ × năng lực) · chứng từ · số tự tính.
- **Ra khỏi phạm vi → hướng phát triển:** H1 số lô/serial · H5 huấn luyện an toàn, tai nạn · H6 khai BHXH.
- **Tự kiểm chứng:** mục 3.2, 3.3, 3.4.

### 3. Khối (10 khối logic) → sản phẩm
- **Thực hiện:** gom khâu thành khối theo trách nhiệm; ghép sản phẩm: ERPNext (bán hàng, kế hoạch – sản xuất, kho – giao hàng, mua hàng, máy – bảo trì, sản phẩm – giá thành – lãi, báo cáo) · Frappe HR (nhân sự – lương) · tự xây (trần tăng ca, chatbot hỏi – đáp, xử lý tài liệu RAG, đồng bộ kế toán) · bên ngoài (MISA SME → meInvoice, ngân hàng điện tử, dịch vụ AI, email, kênh khách).
- Lập bỏ 3 khối tự xây chi tiết (giữ chỗ khi ký hợp đồng, bảng phần trống, lãi dự kiến) — tính là việc của ERPNext, xử lý khi làm tới.
- **Tự kiểm chứng:** mục 4, 5.1, 5.2.

### 4. Sơ đồ, duyệt từng tầng
- Tầng 1 người dùng → tầng 2 (dữ liệu → SaaS → tự xây nối SaaS → ERPNext, Frappe HR → dịch vụ nền) → tầng 3 hạ tầng (Frappe Cloud PaaS · SaaS · tại chỗ). Mỗi khối 3 ý: tên · vì sao phải có · không có thì sao (mục 5.3).
- **Luồng (vẽ):** `scripts/3_VeHinh/ve_sodo_tongthe.py` → SVG + drawio → PNG (Edge chạy ẩn).
- **Tự kiểm chứng:** mở `hinh/SoDo_TongThe.png`; chạy lại `python -X utf8 ve_sodo_tongthe.py` trong `scripts/3_VeHinh/`.

## Bước tiếp theo
Theo quy trình: **bước 4 sơ đồ triển khai + chi phí** (số máy tính bảng, wifi xưởng, gói Frappe Cloud, so ngân sách 190 tr + 9,5 tr/tháng) → bước 5 slide.
