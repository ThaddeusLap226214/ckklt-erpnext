# Lượt 4/6 — phụ lục PL-01 → PL-15 (15 trang)

Bộ slide cuối kỳ "Hệ thống thông tin xưởng tủ locker CKKLT trên ERPNext". Lượt này **chỉ dựng phụ lục PL-01 → PL-15 (15 trang)**, đúng số slide, đúng thứ tự, giữ nguyên số slide / mã PL ghi trong mô tả. Không thêm slide bìa, slide mục lục, slide cảm ơn hay slide kết luận nào khác ngoài mô tả.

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

### PL-A. Phân rã 7 khối còn lại

Mỗi trang: **tiêu đề** "PL-0x — Khối Kx [tên]: N việc con" · **VẼ:** chiếm 2/3 trái là sơ đồ cây: một ô gốc tên khối bên trái, mỗi việc con là một ô nhánh bên phải (ghi đủ các việc con trong cột "Việc con") · phải: vai trò thật làm + người phụ trách.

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
