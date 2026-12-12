# Lượt 2/6 — slide 27–46 (20 slide): ⑦ Dữ liệu tập trung, ⑧ Triển khai

Bộ slide cuối kỳ "Hệ thống thông tin xưởng tủ locker CKKLT trên ERPNext". Lượt này **chỉ dựng slide 27–46 (20 slide): ⑦ Dữ liệu tập trung, ⑧ Triển khai**, đúng số slide, đúng thứ tự, giữ nguyên số slide / mã PL ghi trong mô tả. Không thêm slide bìa, slide mục lục, slide cảm ơn hay slide kết luận nào khác ngoài mô tả.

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

---

## ⑦ DỮ LIỆU TẬP TRUNG TRÊN ERPNEXT

### Slide 27 — Frappe/ERPNext tổ chức thế nào

- **Tiêu đề:** Một bộ cài, một site, bốn app: nơi dữ liệu doanh nghiệp nằm
- **[KHUNG HÌNH H15 — Các tầng bench → site → app → module → DocType]** chiếm 2/3 bên trái.
- **Phải (1/3):**
  - 1 site `ckklt.localhost` = 1 CSDL
  - 4 app: frappe · erpnext v16.35.0 · hrms v16.49.0 · ckklt (nhóm tự viết)
  - Không sửa mã gốc: mọi phần thêm nằm trong app `ckklt`

### Slide 28 — Cách truyền thống: tự viết năm lớp

- **Tiêu đề:** Cách truyền thống: mỗi loại dữ liệu phải tự viết năm lớp
- **[KHUNG HÌNH H16 — Năm lớp tự viết: bảng, lớp dữ liệu, DAO, nghiệp vụ, giao diện + quyền]** chiếm 2/3 bên trái.
- **Phải (1/3), ô đỏ nhạt:**
  - DAO (lớp truy cập CSDL) chứa câu SQL thêm / đọc / sửa / xóa
  - Thêm một ô → sửa cả năm chỗ

### Slide 29 — DocType là viên gạch

- **Tiêu đề:** Trên Frappe: khai báo một DocType, khung tự sinh phần còn lại
- **[KHUNG HÌNH H17 — Một khai báo DocType sinh ra bảng, biểu mẫu, API, quyền]** chiếm 2/3 bên trái.
- **Phải (1/3), ví dụ `Tai Lieu Xuong` (tài liệu xưởng, nhóm tự tạo):**
  - Bảng `tabTai Lieu Xuong` tự tạo
  - 3 ô Link = 3 khóa ngoại: mẫu tủ, trạm, công đoạn
  - Quản đốc: thêm, sửa, **không xóa**
  - Không có dòng SQL nào trong mã

### Slide 30 — Thêm / đọc / sửa / xóa qua ba cửa

- **Tiêu đề:** Thêm, đọc, sửa, xóa đi qua ba cửa, cùng một lõi kiểm quyền
- **Bảng 4 × 3:**

| | Giao diện | REST API (chương trình gọi qua mạng) | Mã Python |
|---|---|---|---|
| Thêm | Nút "+ Thêm" | `POST /api/resource/…` | `frappe.get_doc({…}).insert()` |
| Đọc | Danh sách, biểu mẫu | `GET /api/resource/…/<tên>` | `frappe.get_doc(…)` |
| Sửa | Sửa rồi Lưu | `PUT /api/resource/…/<tên>` | `doc.save()` |
| Xóa | Nút Xóa | `DELETE /api/resource/…/<tên>` | `frappe.delete_doc(…)` |

- Dòng nhỏ: "Ba cửa cùng chạy quyền và hàm kiểm tra khi lưu (validate)".

### Slide 31 — Link và Table: các bảng nối nhau

- **Tiêu đề:** Một đơn 100 tủ chạm 4 bảng, nối bằng Link và Table
- **[KHUNG HÌNH H18 — Bốn bảng: khách, đơn bán, dòng hàng, vật tư]** chiếm 2/3 bên trái.
- **Phải (1/3):**
  - **Link** = khóa ngoại: chỉ ghi mã, không chép
  - **Table** = bảng con: một đơn, nhiều dòng hàng
  - Sửa địa chỉ khách một chỗ → mọi đơn thấy

### Slide 32 — Chuỗi chứng từ của một đơn gấp

- **Tiêu đề:** Một đơn gấp đi qua 15 loại chứng từ, gom về một hồ sơ lãi đơn
- **[KHUNG HÌNH H19 — Chuỗi chứng từ đơn demo, hồ sơ lãi đơn ở giữa]** chiếm toàn bộ thân slide.
- Dòng nhỏ dưới hình: "Lãi thực không ai gõ: cộng từ hóa đơn bán, giá vốn xuất kho, xe thuê, tăng ca".

### Slide 33 — Đưa dữ liệu và cấu hình lên hệ thống

- **Tiêu đề:** Ba lớp đưa lên hệ thống, dựng lại được trên máy mới
- **[KHUNG HÌNH H20 — Ba lớp: dữ liệu nền, cấu hình, môi trường]** chiếm 2/3 bên trái.
- **Phải (1/3), thẻ "Cấu hình đóng gói trong app" (đếm từ fixtures):**
  - 56 trường thêm (Custom Field)
  - 6 luồng duyệt (Workflow) · 10 thông báo
  - 25 báo cáo · 3 Server Script
  - 121 dòng quyền thêm

---

## ⑧ TRIỂN KHAI: XÂY HÀNH LANG

### Slide 34 — Khung 8 tầng xây

- **Tiêu đề:** Xây hệ thống như xây nhà: 8 tầng, tầng sau cần tầng trước
- **[KHUNG HÌNH H21 — Tháp 8 tầng xây]** chiếm 2/3 bên trái.
- **Phải (1/3), chú giải hình ảnh:**
  - Viên gạch = một DocType
  - Phòng = chứng từ một vai trò làm việc
  - Cửa = vai trò, quyền, luồng duyệt
  - Hành lang = cơ chế nối hai phòng

### Slide 35 — Ba hành lang đại diện

- **Tiêu đề:** Ba hành lang đại diện, nối từ 12 việc trọng tâm
- **Bảng 3 × 3:**

| Hành lang | Nối việc trọng tâm | Đại diện cho kiểu xây |
|---|---|---|
| **H1** Báo giá → đơn bán → hồ sơ lãi đơn | 1 + 2 | Thêm trường + logic tự tính + duyệt có điều kiện |
| **H2** Kế hoạch → lệnh → đề nghị mua → đơn mua | 3 + 4 | Dữ liệu chảy theo định mức, qua nhiều vai trò |
| H3 Tăng ca → chấm công → lãi đơn | 7 → 6 | Nối hai app khác nhau bằng Server Script |

- Dòng nhỏ: "Trình bày H1, H2; H3 ở Phụ lục PL-16 → PL-17".

### Slide 36 — H1: các tầng gạch

- **Tiêu đề:** H1 Báo giá đơn gấp: xây từ danh mục đến hồ sơ lãi đơn
- **[KHUNG HÌNH H22 — H1: tầng gạch 0 → 7]** chiếm toàn bộ thân slide.

### Slide 37 — H1: đường đi theo vai trò

- **Tiêu đề:** H1: một báo giá đi qua kinh doanh, giám đốc, kế toán
- **[KHUNG HÌNH H23 — H1: đường đi theo vai trò]** chiếm toàn bộ thân slide.

### Slide 38 — H1: chỗ lắp ráp

- **Tiêu đề:** H1: hai chỗ các phòng được lắp vào nhau
- **Hai ô ngang:**
  - **Ô trái — Cửa duyệt có điều kiện:** luồng duyệt chỉ đưa báo giá qua giám đốc khi tick "Đơn lớn/gấp"; đơn thường duyệt thẳng.
  - **Ô phải — Đơn bán tự mở hồ sơ lãi đơn:** khi xác nhận đơn, máy đọc báo giá nguồn; đơn gấp hoặc khách dự án thì tự tạo hồ sơ lãi đơn (Project).
- **Thẻ số dưới:** nghiệm thu **K1 40/40 · K7 71/71**.

### Slide 39 — H2: các tầng gạch

- **Tiêu đề:** H2 Kế hoạch → mua vật tư: bảy phòng đều có sẵn
- **[KHUNG HÌNH H24 — H2: tầng gạch 0 → 7]** chiếm toàn bộ thân slide.

### Slide 40 — H2: đường đi theo vai trò

- **Tiêu đề:** H2: quản đốc, tổ trưởng, thủ kho, kế toán, giám đốc cùng một chuỗi
- **[KHUNG HÌNH H25 — H2: đường đi theo vai trò]** chiếm toàn bộ thân slide.

### Slide 41 — H2: định mức là sợi dây nối

- **Tiêu đề:** H2: định mức vật tư nối kế hoạch với kho và mua hàng
- **Dòng tính to ở giữa:**
  - 1 tủ = 1 thân + 6 cánh → 100 tủ = **100 thân + 600 cánh**
  - Định mức × 100 − tồn kho → **12 dòng cần mua**, không có thép
- **Hai dòng nhỏ:**
  - Thép không mua vì tồn 13.027 kg ≥ cần 2.257 kg
  - Đơn mua không gắn hồ sơ lãi đơn: tránh tính chi phí hai lần
- **Thẻ số:** nghiệm thu **K2 51/52 · K4 59/59**.

### Slide 42 — Rút ra từ các hành lang

- **Tiêu đề:** Không tạo phòng mới nào: nhóm chỉ xây gạch thêm, cửa và hành lang
- **[KHUNG HÌNH H26 — Bốn loại hành lang]** chiếm 2/3 trên: Link (trỏ, không chép) · Nút Tạo → (chép chứng từ trước sang sau) · Hook / Server Script (máy tự làm khi có sự kiện) · Luồng duyệt + thông báo (chuyển việc giữa người).
- Dòng dưới: "Đúng thứ tự: có sẵn → thêm trường → cấu hình → code".

### Slide 43 — Lãi thực so với lãi dự kiến

- **Tiêu đề:** Lãi thực của đơn khớp lãi dự kiến: chuỗi chứng từ không làm lệch số
- **Bảng (đơn Bệnh viện D, hồ sơ PROJ-0016):**

| Khoản | Dự kiến (báo giá) | Thực (báo cáo Lãi đơn) |
|---|---|---|
| Doanh thu chưa VAT | 224.784.000 | 224.784.000 |
| Giá vốn xuất kho | 148.754.449 | 148.754.393,77 |
| Xe thuê + tăng ca | 9.040.000 | 9.040.000 |
| Hai khoản phụ phí chi phí chung | 45.198.600 | 45.198.600 |
| **Lãi** | **21.790.950,50** | **21.791.003,99** |

- Thẻ số góc phải: **Chênh +53,49 đ** (làm tròn).

### Slide 44 — Khai thác dữ liệu: báo cáo theo nhịp họp và MISA (Kim)

- **Tiêu đề:** Cùng dữ liệu đó: báo cáo theo nhịp họp, đẩy sang MISA không gõ lại
- **Trái (1/2), 3 thẻ dọc "Nhịp họp":**
  - Họp tuần: công nợ theo tuổi nợ — kế toán, giám đốc
  - Họp tháng: 5 thẻ số tiền, tồn — kế toán, giám đốc
  - Tổng kết quý: 5 thẻ + 24 báo cáo — giám đốc
- **Phải (1/2):** **[KHUNG HÌNH H27 — Luồng xuất MISA chống trùng]**.
- Góc phải trên: "Kim".

### Slide 45 — Trợ lý tra cứu tài liệu: kiến trúc (Kim)

- **Tiêu đề:** Trợ lý tra cứu tài liệu (RAG): trả lời chỉ dựa trên tài liệu xưởng, có nguồn
- **[KHUNG HÌNH H28 — RAG: nạp và truy vấn]** chiếm 2/3 bên trái.
- **Phải (1/3):**
  - RAG: tìm đoạn tài liệu liên quan trước, rồi mới cho AI trả lời
  - Lọc theo quyền **trước** khi tìm
  - Không có trong tài liệu → "KHÔNG TÌM THẤY"
- Góc phải trên: "Kim".

### Slide 46 — Trợ lý tra cứu: quyền và kết quả (Kim)

- **Tiêu đề:** 119/122 câu đạt, chặn đúng câu ngoài quyền
- **3 thẻ số ngang:** **44** tài liệu · **648** đoạn · **119/122** câu đạt
- **Bảng nhỏ:**

| Thước đo | Kết quả |
|---|---|
| Tìm đúng tài liệu, đúng trang | 106/106 |
| Từ chối đúng khi tài liệu không có | 12/12 |
| Chặn câu ngoài quyền | 4/4 |

- **Ô viền xám "Nói thẳng":** thêm bước xếp hạng lại không làm điểm tăng (120 → 119), chậm thêm khoảng 2 giây; thiết kế ban đầu chưa đối chiếu sơ đồ RAG chuẩn, đã sửa phần lớn.
- Góc phải trên: "Kim".
