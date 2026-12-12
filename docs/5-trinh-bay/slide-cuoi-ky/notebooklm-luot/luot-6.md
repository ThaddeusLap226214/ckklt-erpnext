# Lượt 6/6 — phụ lục PL-31 → PL-40 (10 trang ảnh)

Bộ slide cuối kỳ "Hệ thống thông tin xưởng tủ locker CKKLT trên ERPNext". Lượt này **chỉ dựng phụ lục PL-31 → PL-40 (10 trang ảnh)**, đúng số slide, đúng thứ tự, giữ nguyên số slide / mã PL ghi trong mô tả. Không thêm slide bìa, slide mục lục, slide cảm ơn hay slide kết luận nào khác ngoài mô tả.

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

Quy ước chung phụ lục: dải "PHỤ LỤC" góc trên; tiêu đề bắt đầu bằng mã PL-xx; vẫn giữ quy tắc thoáng ở mục A2.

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
