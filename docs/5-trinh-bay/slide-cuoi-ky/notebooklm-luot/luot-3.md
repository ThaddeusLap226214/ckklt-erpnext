# Lượt 3/6 — slide 47–62 (16 slide): ⑨ Kết quả, ⑩ Hạn chế và hướng phát triển

Bộ slide cuối kỳ "Hệ thống thông tin xưởng tủ locker CKKLT trên ERPNext". Lượt này **chỉ dựng slide 47–62 (16 slide): ⑨ Kết quả, ⑩ Hạn chế và hướng phát triển**, đúng số slide, đúng thứ tự, giữ nguyên số slide / mã PL ghi trong mô tả. Không thêm slide bìa, slide mục lục, slide cảm ơn hay slide kết luận nào khác ngoài mô tả.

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
