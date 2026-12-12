# Lượt 1/6 — slide 10–26 (17 slide): ⑤ Phân rã và chọn trọng tâm, ⑥ Quy trình nghiệp vụ và tin học hóa

Bộ slide cuối kỳ "Hệ thống thông tin xưởng tủ locker CKKLT trên ERPNext". Lượt này **chỉ dựng slide 10–26 (17 slide): ⑤ Phân rã và chọn trọng tâm, ⑥ Quy trình nghiệp vụ và tin học hóa**, đúng số slide, đúng thứ tự, giữ nguyên số slide / mã PL ghi trong mô tả. Không thêm slide bìa, slide mục lục, slide cảm ơn hay slide kết luận nào khác ngoài mô tả.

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
