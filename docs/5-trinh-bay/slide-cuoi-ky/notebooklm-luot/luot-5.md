# Lượt 5/6 — phụ lục PL-16 → PL-30 (15 trang)

Bộ slide cuối kỳ "Hệ thống thông tin xưởng tủ locker CKKLT trên ERPNext". Lượt này **chỉ dựng phụ lục PL-16 → PL-30 (15 trang)**, đúng số slide, đúng thứ tự, giữ nguyên số slide / mã PL ghi trong mô tả. Không thêm slide bìa, slide mục lục, slide cảm ơn hay slide kết luận nào khác ngoài mô tả.

---

## A. Hướng dẫn chung cho người dựng slide (đọc trước khi dựng)

### A1. Khổ, ngôn ngữ, mạch

- Khổ **16:9**, tiếng Việt. Thuật ngữ tiếng Anh để trong ngoặc sau từ tiếng Việt ở lần đầu xuất hiện trên mỗi slide, ví dụ "báo giá (Quotation)".
- Bộ gồm **trang chính** (slide 10–62, trình bày toàn bộ) và **trang phụ lục** (PL-01 trở đi, chỉ mở khi giảng viên hỏi). Trang phụ lục để **sau** slide 62, có dải nhỏ "PHỤ LỤC" ở góc trên.
- Mạch trang chính: **⑤ Phân rã và chọn trọng tâm → ⑥ Quy trình nghiệp vụ và tin học hóa → ⑦ Dữ liệu tập trung trên ERPNext → ⑧ Triển khai: xây hành lang → ⑨ Kết quả → ⑩ Hạn chế, hướng phát triển.**
- Mỗi phần mở bằng slide đầu có số phần lớn (⑤, ⑥…) ở góc trái, không cần slide ngăn cách riêng.

### A2. Mật độ chữ: slide thoáng, không phải báo cáo

- **Mỗi slide một ý chính.** Tiêu đề viết thành **một câu khẳng định ngắn** nói đúng ý đó (ví dụ "Máy chặn duyệt khi phụ phí thấp hơn hòa vốn"), không viết tiêu đề chung chung kiểu "Kết quả".
- Ngoài bảng và hình: **tối đa 4 ý**, mỗi ý **tối đa 12 từ**. Không viết đoạn văn.
- Bảng: **tối đa 6 hàng × 4 cột**. Bảng dài hơn thì đã được chuyển sang phụ lục, không tự nhồi.
- Con số quan trọng nhất của slide (nếu có) đặt **to, đậm, một mình một ô** (thẻ số).
- Chừa khoảng trắng; chữ thân tối thiểu cỡ 18, chữ trong bảng tối thiểu cỡ 14.

### A3. Hình và ảnh: chừa khung trống

- Slide ghi **[KHUNG HÌNH Hxx]**: sơ đồ do nhóm vẽ riêng bằng mã. **Không tự vẽ lại sơ đồ.** Chỉ để một khung trống viền mảnh, có ghi nhỏ ở giữa "Hxx — tên hình", đúng vị trí và tỉ lệ ghi trong mô tả (ví dụ "chiếm 2/3 bên trái"). Nhóm sẽ dán ảnh sau.
- Slide ghi **[KHUNG ẢNH: tên tệp]**: ảnh chụp màn hình thật của hệ thống. Cũng chỉ để khung trống, ghi tên tệp ở giữa. Ảnh màn hình có tỉ lệ khoảng **16:9**, nên khung chiếm gần hết slide.
- Không thêm ảnh minh họa, biểu tượng hay hình người ngoài những gì mô tả yêu cầu.

### A4. Số liệu

- **Chỉ dùng số trong file này**: không thêm số, không làm tròn khác đi, không đổi dấu thập phân. Viết số kiểu Việt Nam: dấu chấm ngăn nghìn, dấu phẩy thập phân (21.790.950,50).
- Số có chữ "Giả định" thì giữ chữ "Giả định" bên cạnh.
- Đơn vị tiền là đồng, chưa VAT, trừ khi ghi khác.

### A5. Màu (thống nhất với 9 slide đầu và sơ đồ kiến trúc)

- **Xanh dương** = có sẵn trong ERPNext / Frappe HR · **cam** = nhóm tự xây (thêm trường, cấu hình, mã) · **xanh lá** = bên ngoài (MISA, Gemini, máy chấm công) · **xám** = người dùng, vai trò · **vàng** = hạ tầng (máy chủ, CSDL).
- **Đỏ nhạt** chỉ dùng cho "vấn đề hiện nay" và "bị chặn".
- Nền trắng, chữ xám đậm, một màu nhấn chính là xanh dương đậm (#2b5797).

### A6. Chân trang

- Góc phải dưới: số slide. Góc trái dưới: tên phần hiện tại (ví dụ "⑦ Dữ liệu tập trung").
- Slide có người trình bày khác Lập thì góc phải trên ghi nhỏ tên người nói (ví dụ "Tuấn Anh").

---


> **Lượt này khác mục A3:** trang nào ghi "VẼ:" thì **tự vẽ** sơ đồ đơn giản bằng ô chữ và mũi tên theo đúng nội dung ghi, không để khung trống. Phong cách: nền trắng, viền khung xanh đậm, chân trang ghi tên phần và số trang PL-xx, giống bộ trang chính.

---

Quy ước chung phụ lục: dải "PHỤ LỤC" góc trên; tiêu đề bắt đầu bằng mã PL-xx; vẫn giữ quy tắc thoáng ở mục A2.

### PL-C. Hành lang H3: tăng ca → chấm công → lãi đơn

- **PL-16 — H3: các tầng gạch** · tiêu đề "H3 Tăng ca: nối app nhân sự với app ERPNext, không sửa mã" · **VẼ:** tháp 8 tầng, tầng 0 ở dưới cùng, mỗi tầng một dải ngang: nhãn tầng bên trái, các ô chữ nhỏ bên phải:
  - 0 Nền: cài app hrms sau erpnext, trước ckklt · bật Server Script
  - 1 Gạch danh mục: Employee (11 người) · Shift Type Ca 1, Ca 2, Ca 1 tăng ca · Overtime Type trần 4 giờ/ngày · Activity Type "Tăng ca đơn hàng" 76.000 đ/giờ (Giả định K8)
  - 2 Phòng chính: Shift Assignment (có sẵn) + 2 ô thêm: giờ tăng ca dự kiến, đơn (Link tới Project)
  - 3 Logic: Server Script "Trần tăng ca": kiểm 4 giờ/ngày, 40 giờ/tháng, 200 giờ/năm khi lưu · báo cáo Tăng ca lũy kế
  - 4 Cửa và khóa: Workflow "Duyệt tăng ca", chỉ giám đốc (HR Manager) duyệt
  - 5 Hành lang: Server Script "Tăng ca vào đơn": công ngày được xác nhận → tạo bảng chấm giờ (Timesheet) gắn hồ sơ lãi đơn
  - 6 Đóng gói: fixtures · script dữ liệu k6_du_lieu.py
  - 7 Đi thử: K6 76/76 · đơn demo 10 phiếu → 3.040.000 vào PROJ-0016
- **PL-17 — H3: đường đi theo vai trò** · tiêu đề "H3: hành chính, giám đốc, máy chấm công, rồi tự vào hồ sơ lãi đơn" · **VẼ:** chiếm 2/3 trái, sơ đồ làn: 4 làn ngang (Hành chính · Máy ERPNext · Giám đốc · Máy chấm công), các ô nối mũi tên theo thứ tự:
  Hành chính lập phân ca tăng ca (mỗi người một dòng, ghi đơn) → Máy kiểm trần khi lưu (vượt thì chặn) → Giám đốc bấm Duyệt tăng ca → Máy chấm công: quét vào/ra, giờ thực 4,0 → Máy tạo bảng chấm giờ gắn hồ sơ đơn → Hồ sơ lãi đơn PROJ-0016: 3.040.000 ·
  phải 3 dòng: "Chỉ giờ **thực** mới sinh chi phí đơn" · "Phiếu không ghi đơn thì không vào lãi" · "10 bảng chấm giờ = 3.040.000".

### PL-D. Triển khai từng khối: đã cấu hình gì, đổi nghiệp vụ thì sửa ở đâu

Mỗi trang: tiêu đề "PL-xx — Kx: [câu khẳng định]" · trái: 3–4 dòng "Đã cấu hình" · phải: bảng 3 hàng "Muốn đổi → sửa ở đâu".

| Trang | Khối | Đã cấu hình (chọn 3–4) | Muốn đổi → sửa ở |
|---|---|---|---|
| PL-18 | K1 + K7 báo giá | 12 trường trên báo giá · hàm tính lãi khi lưu · luồng duyệt có điều kiện · 3 quy tắc giảm theo kênh (Giả định G3) | % giảm kênh → Pricing Rule (không mã) · thêm bước duyệt → Workflow (không mã) · đổi công thức hòa vốn → `bao_gia.py` (có mã) |
| PL-19 | K2 sản xuất | 2 báo cáo tủ thiếu, năng lực trống · chia lô theo ngày · vai trò Tổ trưởng | Số tủ mỗi lô → BOM · phút công đoạn → BOM, Workstation · quyền tổ trưởng → Role Permission Manager |
| PL-20 | K4 mua hàng | Luồng duyệt đơn mua + tắt quyền tự xác nhận · số đơn theo ngày · chặn hóa đơn thiếu đơn mua | Ai duyệt → Workflow · mẫu thanh toán NCC → Payment Terms Template |
| PL-21 | K5 máy | Máy nối trạm · máy không khấu hao trong ERPNext · 2 báo cáo sửa, bảo trì | Lịch bảo trì → Asset Maintenance · ai được báo hỏng → quyền Asset Repair |
| PL-22 | K6 tăng ca, lương | 3 Server Script · luồng duyệt tăng ca · công thức lương theo công | Trần tháng/năm → Server Script · đơn giá giờ tăng ca → Activity Type · công thức lương → Salary Structure |
| PL-23 | K8 báo cáo | 3 khu làm việc · 10 thẻ số · 12 báo cáo lưu | Thêm báo cáo vào họp tuần → Workspace · ai thấy khu nào → vai trò của Workspace |
| PL-24 | K9 MISA | 4 báo cáo Excel · ô "đã xuất" chống trùng · ô mã MISA | Tên, thứ tự cột → sửa SQL báo cáo · mã MISA thật → ô Mã MISA trên vật tư, khách, NCC |

### PL-E. Dữ liệu

- **PL-25 — Bốn loại dữ liệu → DocType** · bảng 4 hàng: Danh mục (Item, BOM, Customer, Supplier, Workstation…) · Kế hoạch (Production Plan, Work Order) · Chứng từ (Quotation, Sales Order, Purchase Order, Delivery Note, Sales Invoice, Payment Entry…) · Số tự tính (tồn kho Bin, sổ cái GL Entry, hồ sơ lãi đơn Project, báo cáo Lãi đơn). Dòng nhỏ: "Số tự tính: không ai gõ".
- **PL-26 — Dữ liệu nền đã nạp** · thẻ số: 22 vật tư · 10 trạm · 11 công đoạn · 3 định mức · 7 giá · 3 khách · 4 nhà cung cấp · 10 kho (nạp 04/12) · dòng: "Giá thành tủ 6N theo định mức: 1.487.544 đ".
- **PL-27 — Thứ tự nạp dữ liệu nền** · **VẼ:** chuỗi ô nối mũi tên, 2 hàng: đơn vị tính → nhóm vật tư → 5 kho → vật tư (13 vật tư, 2 bán thành phẩm, 7 mẫu tủ) → lịch nghỉ → thành phần chi phí → 10 trạm → 10 công đoạn → định mức CANH-01, THAN-01, LOCKER-6N → nhóm khách, khách, nhà cung cấp → bảng giá Niêm yết + 7 giá. Dòng nhỏ: "nạp bằng script gọi REST, chạy lại được"..

### PL-F. Trợ lý tra cứu chi tiết (Kim)

- **PL-28 — Đối chiếu sơ đồ RAG chuẩn** · bảng 5 hàng: Lọc quyền trước khi tìm — Có · Xếp hạng lại — Có, không tăng điểm · Tìm kiếm lai (từ khóa + ngữ nghĩa) — Không · Mở rộng câu hỏi — Không, hướng phát triển · CSDL vector riêng — Không, 648 đoạn so trực tiếp vài mili giây.
- **PL-29 — Quyền theo vai trò** · bảng 3 vai trò × 3 hành động: Tổ trưởng mở manual máy chấn: được · Kinh doanh mở manual máy chấn: bị chặn · Kinh doanh mở phiếu an toàn hóa chất (dành cho tất cả): được.
- **PL-30 — Bốn lần chấm** · bảng 2 hàng: tắt xếp hạng lại 120/122, trung vị 2,0 giây · bật xếp hạng lại (bản đang dùng) 119/122, trung vị 3,9 giây. Dòng: "Chênh 1 câu nằm trong dao động của mô hình".
