# Mô tả bộ slide cuối kỳ — Hệ thống thông tin xưởng tủ locker CKKLT trên ERPNext (slide 10 trở đi)

**Bản 1 (12/12/2026).** Đưa nguyên file này cho NotebookLM để dựng slide. Đây là phần **nối tiếp** bộ 9 slide đã có (`../MoTa_Slide_NotebookLM.md`: bìa, doanh nghiệp, vấn đề, giải pháp, sơ đồ kiến trúc). Lời nói từng slide nằm ở file riêng `LoiNoi_Slide_CuoiKy.md`, **không đưa lên slide**.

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

## B. TRANG CHÍNH (slide 10–62)

## ⑤ PHÂN RÃ VÀ CHỌN VIỆC TRỌNG TÂM

### Slide 10 — Lộ trình từ sơ đồ kiến trúc đến hệ thống chạy được

- **Tiêu đề:** Từ 10 khối đến một hệ thống chạy được: 9 bước, mỗi bước có cổng kiểm
- **[KHUNG HÌNH H01 — Lộ trình 9 bước]** chiếm toàn bộ thân slide (một dải ngang 9 ô nối mũi tên).
- Dưới hình, một dòng nhỏ: "Mỗi bước chỉ qua khi có bằng chứng kiểm được".

### Slide 11 — Phân rã: mỗi việc con là một việc, một vai trò, một kết quả

- **Tiêu đề:** Phân rã 10 khối thành 67 việc con
- **Trái (1/3):** ô nhấn chứa nguyên tắc dừng chia, chữ nghiêng:
  > "Mỗi chức năng là một việc, một vai trò làm, ra một kết quả rõ"
- Dưới ô, ví dụ ngắn 2 dòng:
  - Tính giá thành chuẩn — kế toán — ra giá vốn một tủ
  - Đặt giá bán theo kênh — giám đốc — ra bảng giá → **tách hai việc**
- **Phải (2/3):** **[KHUNG HÌNH H02 — Số việc con mỗi khối]** (biểu đồ cột 10 khối).
- Thẻ số góc phải dưới: **67 việc con**.

### Slide 12 — Ví dụ phân rã khối K1 Bán hàng

- **Tiêu đề:** Khối K1 Bán hàng & công nợ khách: 11 việc con
- **[KHUNG HÌNH H03 — Cây việc con K1]** chiếm 2/3 bên trái.
- **Phải (1/3), 4 việc con lớn:**
  - C3 Lập báo giá, hứa ngày giao lần 1
  - C4 Duyệt báo giá đơn gấp
  - C5 Chốt đơn, giữ hàng (hứa lần 2)
  - C7 Kế toán xác nhận điều kiện trước khi xuất
  - *… và 7 việc con khác*
- Một dòng nhỏ cuối: "Vai trò thật làm: kinh doanh, giám đốc, kế toán".

### Slide 13 — Ví dụ phân rã khối K2 Kế hoạch & sản xuất

- **Tiêu đề:** Khối K2 Kế hoạch & sản xuất: 7 việc con
- **[KHUNG HÌNH H04 — Cây việc con K2]** chiếm 2/3 bên trái.
- **Phải (1/3), 4 việc con lớn:**
  - C1 Lập kế hoạch sản xuất tuần
  - C2 Ra lệnh sản xuất tuần
  - C3 Giao việc ngày theo trạm
  - C4 Ghi sản lượng từng công đoạn
  - *… và 3 việc con khác*
- Dòng nhỏ: "Vai trò thật làm: quản đốc, tổ trưởng, thợ, thủ kho".

### Slide 14 — Ví dụ phân rã khối K7 Giá thành & lãi đơn

- **Tiêu đề:** Khối K7 Sản phẩm, giá thành & lãi đơn: 5 việc con
- **[KHUNG HÌNH H05 — Cây việc con K7]** chiếm 2/3 bên trái.
- **Phải (1/3), đủ 5 việc:**
  - C1 Giữ định mức 7 mẫu tủ
  - C2 Tính giá thành chuẩn
  - C3 Đặt giá bán theo kênh
  - C4 Tính lãi dự kiến, phụ phí đơn gấp
  - C5 Tính lãi thực từng đơn
- Dòng nhỏ: "Vai trò thật làm: kỹ thuật, kế toán, giám đốc, kinh doanh".

### Slide 15 — Tổng hợp 10 khối, kiểm không sót

- **Tiêu đề:** 10 khối, 67 việc con, kiểm bằng máy không sót giấy tờ nào
- **[KHUNG HÌNH H06 — 10 khối và số việc con]** chiếm 2/3 bên trái (10 ô, mỗi ô tên khối + số việc con + người phụ trách).
- **Phải (1/3), 3 thẻ số xếp dọc:**
  - **73 giấy tờ** → 69 có việc con nhận + 4 ngoài phạm vi
  - **14/14** yêu cầu con có việc con đáp ứng
  - **0 lỗi** khi chạy script kiểm truy vết
- Dòng nhỏ: "Chi tiết 7 khối còn lại: Phụ lục PL-01 → PL-07".

### Slide 16 — Fit-gap: ERPNext có sẵn gì

- **Tiêu đề:** Đối chiếu ERPNext (fit-gap): dùng 9 module, bỏ 12 module
- **Trái (1/3):** định nghĩa ngắn:
  - **Fit** (vừa): phần mềm có sẵn → dùng
  - **Gap** (thiếu): chưa có → phải thêm
  - Ví dụ fit: báo giá có sẵn `Quotation`
  - Ví dụ gap: trần tăng ca 40 giờ/tháng chưa có
- **Phải (2/3):** **[KHUNG HÌNH H07 — 21 module ERPNext dùng / bỏ]**.
- Dòng nhỏ: "ERPNext v16.35.0: 21 module, 529 DocType · Frappe HR là app riêng, có dùng".

### Slide 17 — Bốn mức xây

- **Tiêu đề:** Bốn mức xây: dùng mức thấp trước, chỉ lên mức cao khi cần
- **[KHUNG HÌNH H08 — Bậc thang 4 mức xây]** chiếm toàn bộ thân slide, mỗi bậc có một ví dụ:
  - Có sẵn — Tạo đơn bán từ báo giá
  - Thêm trường — Ô "Đơn lớn/gấp" trên báo giá
  - Cấu hình — Luồng duyệt báo giá đơn gấp
  - Code — Hàm tính lãi dự kiến khi lưu báo giá
- Dòng nhỏ cuối: "Không chỗ nào sửa mã gốc ERPNext".

### Slide 18 — Ba tiêu chí chọn việc trọng tâm

- **Tiêu đề:** Chọn 12 việc trọng tâm theo 3 tiêu chí
- **3 thẻ ngang:**
  1. Nằm trên **luồng demo**: một đơn gấp đi từ báo giá đến lãi thực, sang MISA
  2. **Mỗi người** có từ 2 việc trở lên
  3. **Phủ đủ 5 nhu cầu**
- Dòng nhỏ: "Thời gian bảo vệ chỉ đủ đi qua vài chuỗi việc, không đủ 67 việc".

### Slide 19 — 12 việc trọng tâm

- **Tiêu đề:** 12 việc trọng tâm, chia theo người phụ trách
- **3 cột (3 thẻ dọc), tên người ở đầu cột:**

| Lập (6 việc) | Tuấn Anh (3 việc) | Kim (3 việc) |
|---|---|---|
| 1 Duyệt báo giá đơn gấp, lãi dự kiến | 7 Tăng ca có trần | 10 Báo cáo theo nhịp họp |
| 2 Chốt đơn, giữ hàng | 8 Máy hỏng giảm năng lực | 11 Xuất Excel sang MISA |
| 3 Kế hoạch → lệnh → phiếu công đoạn | 9 Bảng công → bảng lương | 12 Tra cứu tài liệu (RAG) |
| 4 Mua vật tư thiếu | | |
| 5 Giao hàng 3 bước duyệt | | |
| 6 Lãi thực của đơn | | |

- Dòng nhỏ: "Phủ 5/5 nhu cầu: hứa ngày giao · lãi từng đơn · nhập một lần · hạn theo người · tri thức dùng chung".

---

## ⑥ QUY TRÌNH NGHIỆP VỤ VÀ TIN HỌC HÓA (3 việc đại diện)

### Slide 20 — Cách đọc hai loại quy trình

- **Tiêu đề:** Mỗi việc được mô tả hai lần: nghiệp vụ và trên hệ thống
- **Bảng 3 × 3:**

| | Quy trình nghiệp vụ | Quy trình trên hệ thống |
|---|---|---|
| Trả lời | Ai làm, làm gì, giấy gì | Ai bấm gì, chứng từ nào, mức xây nào |
| Phụ thuộc máy tính | Không | Có |
| Ví dụ lập báo giá | Kinh doanh, báo giá Excel + Zalo | `kinhdoanh@` mở báo giá (Quotation), giá tự hiện |

- Dòng nhỏ: "Trình bày 3 việc đại diện; 9 việc còn lại ở Phụ lục PL-08 → PL-15".

### Slide 21 — Đại diện 1, hôm nay: duyệt báo giá đơn gấp

- **Tiêu đề:** Báo giá đơn gấp hôm nay: tính tay, phụ phí theo kinh nghiệm
- **[KHUNG HÌNH H09 — Làn vai trò: báo giá đơn gấp hiện tại]** chiếm 2/3 bên trái.
- **Phải (1/3), ô đỏ nhạt "Vấn đề hiện nay":**
  - Chi phí phát sinh hay sót (tăng ca, xe thuê, cước thép)
  - Không có công thức phụ phí hòa vốn
  - Giám đốc chọn phụ phí "theo kinh nghiệm"

### Slide 22 — Đại diện 1, trên hệ thống: máy tính lãi, chặn duyệt lỗ

- **Tiêu đề:** Trên hệ thống: máy tính lãi, giám đốc không thể vô tình duyệt đơn lỗ
- **[KHUNG HÌNH H10 — Làn vai trò: báo giá đơn gấp trên ERPNext]** chiếm 2/3 bên trái.
- **Phải (1/3), 4 thẻ số nhỏ xếp dọc (đơn demo 100 tủ):**
  - Lãi chưa có phụ phí: **−2.293.049,50**
  - Phụ phí hòa vốn: **1,14%**
  - Giám đốc chọn: **12%**
  - Lãi dự kiến: **21.790.950,50**
- Dòng nhỏ: "Phụ phí dưới 1,14% mà không ghi lý do → bị chặn".

### Slide 23 — Đại diện 2, hôm nay: kế hoạch và mua vật tư

- **Tiêu đề:** Kế hoạch và mua vật tư hôm nay: Excel một máy, duyệt qua Zalo
- **[KHUNG HÌNH H11 — Làn vai trò: kế hoạch → mua hiện tại]** chiếm 2/3 bên trái.
- **Phải (1/3), ô đỏ nhạt:**
  - Kế hoạch tuần là Excel trên máy quản đốc
  - Hỏi đơn gấp: chờ **2 giờ 20 phút**
  - Đơn mua là tin Zalo, giám đốc "ok" bằng lời
  - Khớp hóa đơn với đơn mua bằng mắt

### Slide 24 — Đại diện 2, trên hệ thống: một chuỗi chứng từ nối nhau

- **Tiêu đề:** Trên hệ thống: kế hoạch sinh lệnh, định mức sinh đề nghị mua
- **[KHUNG HÌNH H12 — Làn vai trò: kế hoạch → mua trên ERPNext]** chiếm 2/3 bên trái.
- **Phải (1/3), 4 thẻ số (đơn demo 100 tủ):**
  - **3** lệnh sản xuất: 100 tủ, 100 thân, 600 cánh
  - **78** phiếu công đoạn tự sinh
  - **12** dòng đề nghị mua, tự tính từ định mức
  - Đơn mua **34.533.088**, giám đốc duyệt bằng nút

### Slide 25 — Đại diện 3, hôm nay: tăng ca (Tuấn Anh)

- **Tiêu đề:** Tăng ca hôm nay: duyệt trước, kiểm trần sau
- **[KHUNG HÌNH H13 — Làn vai trò: tăng ca hiện tại]** chiếm 2/3 bên trái.
- **Phải (1/3):**
  - Ô to: **Trần 4 giờ/ngày · 40 giờ/tháng · 200 giờ/năm**
  - Dòng nhỏ dưới ô: "Bộ luật Lao động 2019, điều 107"
  - Ô đỏ nhạt: "Giám đốc duyệt 11:30, hành chính gộp file kiểm trần 14:00"
- Góc phải trên: "Tuấn Anh".

### Slide 26 — Đại diện 3, trên hệ thống: chặn ngay khi lưu (Tuấn Anh)

- **Tiêu đề:** Trên hệ thống: máy chặn ngay lúc lập phiếu tăng ca
- **[KHUNG HÌNH H14 — Làn vai trò: tăng ca trên ERPNext]** chiếm 2/3 bên trái.
- **Phải (1/3), 3 dòng kết quả:**
  - Lập phiếu 5 giờ → **bị chặn** (trần ngày)
  - Cộng dồn 198 + 4 = 202 giờ → **bị chặn** (trần năm)
  - 10 người × 4 giờ × 76.000 = **3.040.000** vào chi phí đơn
- Dòng nhỏ: "76.000 đ/giờ là Giả định K8".
- Góc phải trên: "Tuấn Anh".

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

---

## ⑨ KẾT QUẢ

### Slide 47 — Năm nhu cầu, mỗi nhu cầu một kết quả

- **Tiêu đề:** Dựng xong, 5 nhu cầu của doanh nghiệp được đáp ứng thế nào
- **5 thẻ ngang, mỗi thẻ: tên nhu cầu + một số:**
  - Hứa ngày giao: đơn 80 tủ, khả dụng **22**, thiếu **58**, máy tự tính
  - Lãi từng đơn: lãi thực **21.791.003,99**, biết trước khi nhận
  - Nhập một lần: Excel MISA **0 dòng** khi xuất lần hai
  - Hạn theo người: tăng ca **5 giờ bị chặn**
  - Tri thức dùng chung: **119/122** câu tra cứu đạt

### Slide 48 — Bằng chứng bằng số

- **Tiêu đề:** Các khối ghép với nhau chạy trơn, chạy lại ra cùng kết quả
- **4 thẻ số lớn:**
  - **96/96** bước luồng trọn đơn gấp khớp số tính tay
  - **526/528** mục nghiệm thu K1–K9 khớp
  - **52/52** bước kiểm giao diện tự động đạt
  - **23/23** kiểm trợ lý tra cứu trong ERPNext
- Dòng nhỏ: "2 mục lệch có từ trước, đã ghi rõ lý do".

### Slide 49 — Ảnh 1: báo giá đơn gấp tự tính lãi

- **Tiêu đề:** Báo giá đơn gấp: máy tự tính lãi và phụ phí hòa vốn
- **[KHUNG ẢNH: `_luu-tru/kiem-giao-dien/anh/1-lai.png`]** chiếm gần hết slide.
- **Chú thích một dòng dưới ảnh:** "Kết quả của việc 1 (K1, K7) · báo giá thử cùng số đơn demo 100 tủ: chưa phụ phí lỗ 2.293.049,50, hòa vốn 1,14%".

### Slide 50 — Ảnh 2: giám đốc duyệt dưới hòa vốn bị chặn

- **Tiêu đề:** Giám đốc duyệt phụ phí 0,5% dưới hòa vốn: bị chặn
- **[KHUNG ẢNH: `Project/docs/5-trinh-bay/bao-cao-cuoi-ky/anh/2-bi-chan.png`]**
- **Chú thích:** "Kết quả của việc 1 · muốn duyệt dưới hòa vốn phải ghi lý do".

### Slide 51 — Ảnh 3: đơn bán của đơn gấp

- **Tiêu đề:** Đơn bán từ báo giá: tủ + dòng phụ phí 24.084.000
- **[KHUNG ẢNH: `_luu-tru/kiem-giao-dien/anh/3-don-ban.png`]**
- **Chú thích:** "Kết quả của việc 2 (K1) · đơn SAL-ORD-2026-00027 đã hoàn thành, tổng chưa VAT 224.784.000, gắn hồ sơ lãi đơn PROJ-0016".

### Slide 52 — Ảnh 4: kế hoạch sinh lệnh sản xuất

- **Tiêu đề:** Kế hoạch sản xuất theo đơn sinh 3 lệnh, 100 tủ đã làm xong
- **[KHUNG ẢNH: `_luu-tru/kiem-giao-dien/anh/B-MFG-PP-2026-00047-quandoc.png`]**
- **Chú thích:** "Kết quả của việc 3 (K2) · quản đốc mở kế hoạch MFG-PP-2026-00047: lấy hàng từ đơn bán, sinh 3 lệnh sản xuất".

### Slide 53 — Ảnh 5: lệnh sản xuất thân tủ

- **Tiêu đề:** Lệnh sản xuất thân tủ: 100 cụm, gắn đúng đơn bán
- **[KHUNG ẢNH: `_luu-tru/kiem-giao-dien/anh/B-MFG-WO-2026-00046-totruong.png`]**
- **Chú thích:** "Kết quả của việc 3 (K2) · tổ trưởng xem lệnh MFG-WO-2026-00046 đã hoàn thành, từ kho dở dang sang kho bán thành phẩm".

### Slide 54 — Ảnh 6: đơn mua đã qua giám đốc duyệt

- **Tiêu đề:** Đơn mua phụ kiện đã qua giám đốc duyệt, khóa sửa
- **[KHUNG ẢNH: `_luu-tru/kiem-giao-dien/anh/B-DH-26-1210-01-ketoan.png`]**
- **Chú thích:** "Kết quả của việc 4 (K4) · đơn mua DH-26-1210-01, số đơn tự sinh theo ngày, luồng duyệt khóa sửa sau khi duyệt".

### Slide 55 — Ảnh 7: tăng ca vượt trần bị chặn (Tuấn Anh)

- **Tiêu đề:** Lập phiếu tăng ca 5 giờ: bị chặn ngay khi lưu
- **[KHUNG ẢNH: `Project/docs/5-trinh-bay/bao-cao-cuoi-ky/anh/B-tang-ca-bi-chan.png`]**
- **Chú thích:** "Kết quả của việc 7 (K6) · trần 4 giờ/ngày".
- Góc phải trên: "Tuấn Anh".

### Slide 56 — Ảnh 8: báo cáo lãi đơn

- **Tiêu đề:** Báo cáo Lãi đơn: lãi thực so với lãi dự kiến của từng đơn
- **[KHUNG ẢNH: `Project/docs/5-trinh-bay/bao-cao-cuoi-ky/anh/3-lai-don.png`]**
- **Chú thích:** "Kết quả của việc 6 (K7) · giám đốc lọc đơn Bệnh viện D: doanh thu, giá vốn, xe thuê, tăng ca đọc thẳng từ chứng từ".

### Slide 57 — Ảnh 9: xuất Excel đúng mẫu MISA (Kim)

- **Tiêu đề:** Xuất Excel cho MISA: lần đầu 2 dòng, lần sau 0 dòng
- **[KHUNG ẢNH: `Project/docs/5-trinh-bay/bao-cao-cuoi-ky/anh/4-misa-2-dong.png`]**
- **Chú thích:** "Kết quả của việc 11 (K9) · đã chép số hóa đơn MISA về thì không xuất lần hai".
- Góc phải trên: "Kim".

### Slide 58 — Ảnh 10: tổng kết quý của giám đốc (Kim)

- **Tiêu đề:** Tổng kết quý: giám đốc mở là thấy, không ai phải gộp file
- **[KHUNG ẢNH: `Project/docs/5-trinh-bay/bao-cao-cuoi-ky/anh/B-tong-ket-quy.png`]**
- **Chú thích:** "Kết quả của việc 10 (K8) · thẻ số đọc thẳng từ chứng từ".
- Góc phải trên: "Kim".

### Slide 59 — Chuyển sang demo

- **Tiêu đề:** Demo trực tiếp: một đơn gấp từ báo giá đến lãi thực và sang MISA
- Giữa slide, 4 bước lớn nối mũi tên: **Báo giá có lãi dự kiến → Đơn bán, hồ sơ lãi đơn → Lãi thực → Xuất MISA**
- Dòng nhỏ: "Khoảng 10 phút, trên hệ thống thật".

---

## ⑩ HẠN CHẾ VÀ HƯỚNG PHÁT TRIỂN

### Slide 60 — Hạn chế

- **Tiêu đề:** Những gì chưa làm được, nói trước
- **5 dòng, mỗi dòng một biểu tượng nhỏ màu xám:**
  - Doanh nghiệp và số liệu là **mô phỏng**
  - Chạy trên máy nhóm, **chưa đưa lên đám mây**
  - **Chưa thử nhập** file vào phần mềm MISA thật
  - Trợ lý tra cứu: thiết kế ban đầu lệch chuẩn, **còn thiếu bước mở rộng câu hỏi**
  - Phiếu công đoạn **chỉ ghi số lượng**, chưa ghi giờ thật

### Slide 61 — Hướng phát triển

- **Tiêu đề:** Hướng phát triển
- **5 dòng:**
  - Trợ lý hỏi tiến độ, tồn kho bằng lời
  - Số lô, số serial để truy lỗi, bảo hành
  - Thêm bước mở rộng câu hỏi cho trợ lý tra cứu, đo lại 122 câu
  - Phiếu công đoạn ghi giờ thật, giá thành theo giờ thật
  - Đưa lên Frappe Cloud, đo chi phí thật so trần 9,5 triệu/tháng

### Slide 62 — Kết

- **Tiêu đề:** Từ dữ liệu phân tán đến một hệ thống dùng chung
- **5 dòng nối mũi tên dọc:**
  - Vấn đề gốc: dữ liệu phân tán, không tự liên kết
  - Giải pháp: nhập một lần, lưu một chỗ, tự liên kết
  - 10 khối → 67 việc con → dựng trên ERPNext bằng 4 mức xây
  - Dữ liệu nằm trong các DocType nối nhau bằng Link
  - Một đơn gấp đi trọn, **96/96 bước khớp**
- Dòng cuối, cỡ lớn: "Cảm ơn thầy đã lắng nghe".

---

## C. TRANG PHỤ LỤC (sau slide 62, chỉ mở khi giảng viên hỏi)

Quy ước chung phụ lục: dải "PHỤ LỤC" góc trên; tiêu đề bắt đầu bằng mã PL-xx; vẫn giữ quy tắc thoáng ở mục A2.

### PL-A. Phân rã 7 khối còn lại

Mỗi trang: **tiêu đề** "PL-0x — Khối Kx [tên]: N việc con" · **[KHUNG HÌNH H3x — Cây việc con Kx]** chiếm 2/3 trái · phải: vai trò thật làm + người phụ trách.

| Trang | Khối | Số việc con | Việc con (ghi đủ trong hình) | Vai trò thật làm | Phụ trách |
|---|---|---|---|---|---|
| PL-01 | K3 Kho & giao hàng | 10 | Giữ danh mục vật tư, kho · Nhập kho vật tư mua · Kiểm nghiệm vật tư · Xuất vật tư theo phiếu lĩnh · Nhập kho thành phẩm · Theo dõi tồn, tồn khả dụng · Kiểm kê · Lập lịch chuyến xe · Xuất kho giao khách · Ghi chuyến thực, thuê xe ngoài | Thủ kho, quản đốc | Lập |
| PL-02 | K4 Mua hàng & công nợ nhà cung cấp | 6 | Giữ danh mục nhà cung cấp · Lập đề nghị mua · Lập đơn mua · Duyệt đơn mua · Nhận hóa đơn mua, khớp 3 giấy · Trả tiền, theo dõi công nợ | Kế toán kiêm mua hàng, thủ kho, giám đốc | Lập |
| PL-03 | K5 Máy & bảo trì | 5 | Giữ danh sách máy, trạm, năng lực · Giữ chi phí giờ trạm · Bảo trì định kỳ · Báo máy hỏng · Sửa máy, ghi giờ dừng | Kỹ thuật, kế toán, bảo trì, thợ | Tuấn Anh |
| PL-04 | K6 Nhân sự – chấm công – lương | 10 | Giữ hồ sơ nhân viên · Tuyển dụng · Nhận dữ liệu chấm công · Duyệt nghỉ phép · Đề nghị tăng ca · Theo dõi tăng ca lũy kế · Lập bảng công tháng · Lập bảng lương, phiếu lương · Xử lý nghỉ việc · Đánh giá cuối năm | Hành chính – nhân sự, quản đốc, kế toán | Tuấn Anh |
| PL-05 | K8 Báo cáo | 4 | Báo cáo công nợ tuần · Báo cáo tháng · Báo cáo tổng kết quý · Lấy số cho kế hoạch năm | Kế toán, giám đốc | Kim |
| PL-06 | K9 Đồng bộ kế toán (MISA) | 5 | Xuất tổng hợp xuất vật tư tháng · Phát hành hóa đơn điện tử ở MISA, chép số về · Xuất bảng lương · Xuất hóa đơn mua · Nhận chi phí chung từ MISA | Kế toán | Kim |
| PL-07 | K10 Tài liệu & tra cứu (RAG) | 4 | Giữ tài liệu kỹ thuật · Viết, duyệt quy trình vận hành và an toàn · Nạp tài liệu vào kho tra cứu · Tra cứu tại máy | Kỹ thuật, quản đốc, thợ | Kim |

### PL-B. Quy trình nghiệp vụ và tin học hóa của 8 việc trọng tâm còn lại

Mỗi việc **1 trang**: tiêu đề "PL-xx — [tên việc]: trước và sau" · trái: ô đỏ nhạt "Hôm nay" (2–3 ý) · phải: ô xanh "Trên hệ thống" (2–3 ý) · dưới: thẻ số nghiệm thu.

| Trang | Việc | Hôm nay | Trên hệ thống | Thẻ số |
|---|---|---|---|---|
| PL-08 | Chốt đơn, giữ hàng, thu cọc (việc 2) | Kinh doanh hỏi thủ kho bằng ảnh Excel hôm trước; cọc theo dõi tay | Xác nhận đơn → tự sinh phiếu giữ hàng; tự mở hồ sơ lãi đơn; nút tạo phiếu thu cọc; máy chặn đơn vượt hạn mức nợ | Cọc 30% = 74.178.720 · K1 40/40 |
| PL-09 | Giao hàng 3 bước duyệt (việc 5) | Yêu cầu xuất là tin Zalo trôi; kho chờ kế toán "ok" trong nhóm | Một phiếu giao, một luồng duyệt: kinh doanh gửi → kế toán xác nhận → thủ kho ghi xuất | 2 phiếu giao 60 + 40 = 100 tủ · K3 50/50 |
| PL-10 | Lãi thực của đơn (việc 6) | Lãi thật chờ khóa sổ quý, không tách theo đơn | Mọi chi phí gắn hồ sơ lãi đơn; báo cáo Lãi đơn so thực với dự kiến | Chênh +53,49 · K7 71/71 |
| PL-11 | Máy hỏng giảm năng lực (việc 8) | Máy hỏng ghi giấy, năng lực trạm không ai trừ | Yêu cầu sửa máy ghi giờ dừng; báo cáo năng lực trạm trừ đúng giờ dừng | Dừng 680 phút = năng lực giảm 5,78% · K5 56/56 |
| PL-12 | Bảng công → bảng lương (việc 9) | Gộp file chấm công, tính lương Excel | Chấm công → bảng lương kỳ → phiếu lương hàng loạt; tiền tăng ca vào lương một lần | Thực lĩnh 3 người 29.754.745 · K6 76/76 |
| PL-13 | Báo cáo theo nhịp họp (việc 10) | Mỗi quý ~1 ngày công gộp file của 5 người × 3 tháng | 3 khu làm việc tuần, tháng, quý; mỗi vai trò thấy đúng bộ báo cáo | Đại lý E còn nợ 92.163.456 · K8 65/65 |
| PL-14 | Xuất Excel sang MISA (việc 11) | Kế toán chuẩn hóa Excel từng bộ phận rồi gõ vào MISA | 4 báo cáo xuất Excel đúng cột MISA; điền ô "đã xuất" thì chứng từ biến mất khỏi lần sau | Hóa đơn bán 2 dòng, Σ 224.784.000 · K9 58/58 |
| PL-15 | Tra cứu tài liệu (việc 12) | Bản vẽ, quy trình nằm trên máy một người | Trang tra cứu trong ERPNext, trả lời có nguồn, lọc theo vai trò | Kinh doanh mở manual máy chấn: bị chặn · 23/23 |

### PL-C. Hành lang H3: tăng ca → chấm công → lãi đơn

- **PL-16 — H3: các tầng gạch** · tiêu đề "H3 Tăng ca: nối app nhân sự với app ERPNext, không sửa mã" · **[KHUNG HÌNH H40 — H3: tầng gạch 0 → 7]** toàn slide.
- **PL-17 — H3: đường đi theo vai trò** · tiêu đề "H3: hành chính, giám đốc, máy chấm công, rồi tự vào hồ sơ lãi đơn" · **[KHUNG HÌNH H41 — H3: đường đi theo vai trò]** chiếm 2/3 trái · phải 3 dòng: "Chỉ giờ **thực** mới sinh chi phí đơn" · "Phiếu không ghi đơn thì không vào lãi" · "10 bảng chấm giờ = 3.040.000".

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
- **PL-27 — Thứ tự nạp dữ liệu nền** · **[KHUNG HÌNH H42 — Thứ tự nạp: đơn vị tính → kho → vật tư → trạm → công đoạn → định mức → khách → giá]**.

### PL-F. Trợ lý tra cứu chi tiết (Kim)

- **PL-28 — Đối chiếu sơ đồ RAG chuẩn** · bảng 5 hàng: Lọc quyền trước khi tìm — Có · Xếp hạng lại — Có, không tăng điểm · Tìm kiếm lai (từ khóa + ngữ nghĩa) — Không · Mở rộng câu hỏi — Không, hướng phát triển · CSDL vector riêng — Không, 648 đoạn so trực tiếp vài mili giây.
- **PL-29 — Quyền theo vai trò** · bảng 3 vai trò × 3 hành động: Tổ trưởng mở manual máy chấn: được · Kinh doanh mở manual máy chấn: bị chặn · Kinh doanh mở phiếu an toàn hóa chất (dành cho tất cả): được.
- **PL-30 — Bốn lần chấm** · bảng 2 hàng: tắt xếp hạng lại 120/122, trung vị 2,0 giây · bật xếp hạng lại (bản đang dùng) 119/122, trung vị 3,9 giây. Dòng: "Chênh 1 câu nằm trong dao động của mô hình".

### PL-G. Ảnh kết quả dự phòng (khi demo trục trặc)

Mỗi trang một ảnh, tiêu đề "PL-xx — [kết quả của việc gì]", **[KHUNG ẢNH: tên tệp]** gần hết slide. Tất cả ảnh ở `_luu-tru/kiem-giao-dien/anh/`.

| Trang | Tệp ảnh | Tiêu đề |
|---|---|---|
| PL-31 | `B-SAL-QTN-2026-00011-kinhdoanh.png` | Báo giá đơn demo đã duyệt (việc 1) |
| PL-32 | `B-MAT-MR-2026-00005-kho.png` | Đề nghị mua 12 dòng tự tính từ định mức (việc 4) |
| PL-33 | `B-MAT-PRE-2026-00015-kho.png` | Phiếu nhập vật tư mua (việc 4) |
| PL-34 | `B-ACC-PINV-2026-00011-ketoan.png` | Hóa đơn mua nối đơn mua, phiếu nhập (việc 4) |
| PL-35 | `B-MAT-STE-2026-00061-kho.png` | Nhập kho 100 tủ thành phẩm (việc 3) |
| PL-36 | `B-MAT-DN-2026-00014-kho.png` | Phiếu giao đợt 1, đã ghi xuất (việc 5) |
| PL-37 | `B-ACC-PAY-2026-00008-ketoan.png` | Phiếu thu nốt tiền khách (việc 2, 6) |
| PL-38 | `B-PROJ-0016-ketoan.png` | Hồ sơ lãi đơn PROJ-0016 (việc 6) |
| PL-39 | `B-ACC-ASR-2026-00001-quandoc.png` | Yêu cầu sửa máy, giờ dừng (việc 8) |
| PL-40 | `4-misa-0-dong.png` | Chạy lại báo cáo MISA: 0 dòng (việc 11) |

---

## D. Danh sách hình nhóm tự vẽ (Claude viết mã vẽ, chưa vẽ)

Thư mục ảnh: `hinh/` (cùng thư mục file này). Phong cách chung: nền trắng, màu theo mục A5, chữ tiếng Việt, xuất PNG khổ 16:9 (1920 × 1080), chữ tối thiểu tương đương cỡ 18 khi chiếu.

| Mã | Slide | Nội dung cần vẽ |
|---|---|---|
| H01 | 10 | 9 bước: phân rã → fit-gap thô → tiêu chí chấp nhận → quy trình nghiệp vụ → tin học hóa → luồng chứng từ → dựng → nghiệm thu → học, slide; dưới mỗi bước một dòng "ra cái gì" |
| H02 | 11 | Cột số việc con: K1 11 · K2 7 · K3 10 · K4 6 · K5 5 · K6 10 · K7 5 · K8 4 · K9 5 · K10 4 |
| H03–H05 | 12–14 | Cây việc con K1 (11), K2 (7), K7 (5); việc con lớn tô đậm, mỗi lá ghi vai trò làm |
| H06 | 15 | 10 ô khối: tên, số việc con, người phụ trách (Lập K1–K4, K7 · Tuấn Anh K5, K6 · Kim K8–K10) |
| H07 | 16 | Lưới 21 ô module: 9 dùng (xanh dương; 4 ô "dùng một phần" viền đứt) · 12 bỏ (xám); ô Frappe HR riêng bên cạnh |
| H08 | 17 | Bậc thang 4 mức, mỗi bậc một ví dụ (xem slide 17) |
| H09, H10 | 21, 22 | Làn vai trò báo giá đơn gấp: hiện tại (kinh doanh, quản đốc, giám đốc, khách; Excel, Zalo) / trên ERPNext (kinh doanh, máy, giám đốc; Quotation, Workflow) |
| H11, H12 | 23, 24 | Làn vai trò kế hoạch → mua: hiện tại / trên ERPNext (quản đốc, tổ trưởng, thủ kho, kế toán, giám đốc) |
| H13, H14 | 25, 26 | Làn vai trò tăng ca: hiện tại / trên ERPNext (hành chính, giám đốc, máy chấm công, máy) |
| H15 | 27 | Tầng bench → site → app → module → DocType, ví dụ CKKLT |
| H16 | 28 | Năm lớp tự viết (cách truyền thống) |
| H17 | 29 | Một khai báo DocType → bảng, biểu mẫu, API, quyền; ví dụ Tai Lieu Xuong |
| H18 | 31 | 4 bảng của đơn 100 tủ (theo báo cáo mục 7.2) |
| H19 | 32 | Chuỗi chứng từ đơn demo (theo báo cáo mục 7.4), Project ở giữa |
| H20 | 33 | Ba lớp: dữ liệu nền → script REST · cấu hình → fixtures · môi trường → setup.ps1 |
| H21 | 34 | Tháp 8 tầng: nền · gạch danh mục · phòng chính · logic · cửa và khóa · hành lang · đóng gói · đi thử |
| H22, H23 | 36, 37 | H1: tầng gạch / đường đi theo vai trò (theo báo cáo mục 8.0b) |
| H24, H25 | 39, 40 | H2: tầng gạch / đường đi theo vai trò |
| H26 | 42 | 4 loại hành lang, mỗi loại một ví dụ thật |
| H27 | 44 | ERPNext → Excel → nhập MISA → điền ô đã xuất → báo cáo 0 dòng |
| H28 | 45 | RAG: nạp (tệp → trích chữ → chia đoạn → vector → kho đoạn) và truy vấn (câu hỏi + vai trò → lọc quyền → tìm đoạn → xếp hạng lại → AI → trả lời + nguồn) |
| H31–H37 | PL-01 → PL-07 | Cây việc con 7 khối còn lại |
| H40, H41 | PL-16, PL-17 | H3: tầng gạch / đường đi theo vai trò |
| H42 | PL-27 | Thứ tự nạp dữ liệu nền |
