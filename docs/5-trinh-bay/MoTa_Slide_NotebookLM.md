# Mô tả bộ slide — Kiến trúc hệ thống thông tin xưởng tủ locker CKKLT

**Bản 1 (27/10/2026)** — đưa nguyên file này cho NotebookLM để dựng slide. Chú thích thuyết trình từng slide: `ChuThich_Slide.md` (cùng thư mục).

## Yêu cầu chung cho người dựng slide

- 9 slide, khổ 16:9, tiếng Việt. Thuật ngữ tiếng Anh để trong ngoặc sau từ tiếng Việt ở lần đầu.
- Mỗi slide **ít chữ**: tiêu đề + tối đa 5 ý ngắn, hoặc một bảng / sơ đồ. Phần giải thích đã có ở chú thích, không đưa lên slide.
- **Chỉ dùng số liệu trong file này**, không thêm, không làm tròn khác đi. Đơn vị: tr = triệu đồng, chưa VAT.
- Màu thống nhất với sơ đồ kiến trúc: **xanh dương** = có sẵn (ERPNext, Frappe HR) · **cam** = tự xây · **xanh lá** = bên ngoài · **xám** = người dùng · **vàng** = hạ tầng. Màu đỏ nhạt chỉ dùng cho "vấn đề".
- Bố cục gợi ý ghi ở mục "Hình" từng slide; slide ghi **[DÁN ẢNH]** là chỗ nhóm tự dán ảnh, chỉ để khung trống có tiêu đề.

Mạch bài: **⓪ Giới thiệu → ① Doanh nghiệp → ② Vấn đề và nhu cầu → ③ Giải pháp và phạm vi → ④ Sơ đồ kiến trúc tổng thể.**

---

## ⓪ GIỚI THIỆU

### Slide 1 — Bìa

- **Tiêu đề:** Kiến trúc hệ thống thông tin xưởng tủ locker CKKLT
- **Phụ đề:** Chủ đề 3 — Hoạch định sản xuất và quản trị nhà xưởng thông minh (Smart Manufacturing & MRP)
- **Môn:** Cơ sở Hệ thống thông tin
- **Nhóm 8:** Nguyễn Thành Lập · Trà Văn Kim · Nguyễn Phan Tuấn Anh
- **Hình:** nền đơn giản, có thể đặt ảnh tủ locker kim loại ở một góc.

---

## ① TỔNG QUAN DOANH NGHIỆP

### Slide 2 — Doanh nghiệp CKKLT: quy mô

- **Tiêu đề:** Doanh nghiệp CKKLT — quy mô doanh nghiệp, nhân sự, sản xuất
- **Ba cột (ba thẻ):**

| Doanh nghiệp | Nhân sự | Sản xuất |
|---|---|---|
| Xưởng gia công kim loại tấm, Đà Nẵng (doanh nghiệp mô phỏng) | **47 người** | **19 máy**, 2 ca |
| Đã hoạt động **4 năm** | Sản xuất trực tiếp **29** (ca 1: 22 · ca 2: 7) | Năng lực **50 tủ quy đổi/ngày** |
| Chỉ làm **tủ locker 1 cột**, **7 mẫu** | Văn phòng **8** (giám đốc, kinh doanh 4, kế toán 2, hành chính) | Sản lượng **~1.365 tủ/tháng** (52,5 tủ/ngày) |
| **80% làm sẵn** để bán từ kho · **20% làm theo đơn** dự án | Hỗ trợ sản xuất **6** (quản đốc, tổ trưởng, kỹ thuật, bảo trì 2, thủ kho) · phục vụ **4** | Ca 1 07:30–16:30 cả chuyền · ca 2 16:30–22:00 đột, chấn, sơn, lò |
| ~**6 đơn/ngày** qua 3 kênh: lẻ 30% · đại lý 30% · dự án 40% | Không có bộ phận IT | Trạm tải cao nhất: hàn MIG **92%** |

- **Hình:** dải nhỏ phía dưới là dây chuyền: Kho vật tư → Cắt → Đột CNC → Chấn CNC → Hàn → Sơn, lò → Lắp ráp → Kho thành phẩm.

### Slide 3 — Vốn và thu nhập: ngành lãi mỏng

- **Tiêu đề:** Vốn đầu tư và thu nhập qua các đơn hàng — ngành lãi mỏng
- **Trái — Vốn đầu tư ban đầu: 12,9 tỷ**
  - Máy, xe, cải tạo xưởng 8,77 tỷ · lỗ thời gian khởi động 2,16 tỷ · cọc thuê, vật tư, lương ứng trước 1,96 tỷ
  - Nguồn: chủ 9,0 tỷ + vay ngân hàng 3,9 tỷ (30%, 5 năm)
- **Giữa — Một tháng:**

| | tr/tháng |
|---|---|
| Doanh thu (1.365 tủ × ~1,91 tr) | 2.614 |
| Vật tư | −1.358 |
| Nhân công 47 người | −687 |
| Thuê mặt bằng | −184 |
| Điện, gas, bảo trì, xe, quản lý | −203 |
| Khấu hao máy 89 · lãi vay 6 · thuế 15 | −110 |
| **Lãi sau thuế** | **~73 (2,8% doanh thu)** |
| Tiền dư thật (= lãi + khấu hao 89 − trả nợ gốc 65) | ~97 |

- **Phải — Lãi qua các đơn hàng tháng 11 (lãi sau phân bổ chi phí):**

| Đơn | Lãi |
|---|---|
| Trường THPT B — 100 tủ 6N, giá dự án | +6,55 tr (3,3%) |
| Nhà máy C — 200 tủ 2K, hạn 1 tháng | +24,7 tr (8,0%) |
| Đại lý E — 24 tủ 6N, giảm 16% | −1,64 tr (−3,6%) — giám đốc chấp nhận để giữ đại lý |
| Bệnh viện — 80 tủ 6N, hạn 2 tuần, **không phụ phí** | **−3,80 tr (−2,4%)** |

- **Dải chốt cuối slide (nổi bật):** Lãi ròng 2,8% — sát đầu trên doanh nghiệp cùng ngành Xuân Hòa (−2% đến +3%). **Giá giảm ~4% là tiền dư về 0 → chi phí hệ thống là ràng buộc thiết kế.**

---

## ② VẤN ĐỀ VÀ NHU CẦU

### Slide 4 — Doanh nghiệp đang làm việc và lưu dữ liệu thế nào

- **Tiêu đề:** Cách làm việc hiện nay: dữ liệu nằm ở đâu
- **Hình chính:** sơ đồ "bản đồ dữ liệu" — mỗi ô là một nơi lưu, ghi bộ phận giữ và dữ liệu bên trong:

| Nơi lưu | Ai giữ | Dữ liệu |
|---|---|---|
| Excel trên **1 máy kho** | Thủ kho | Nhập – xuất – tồn; người khác xem **ảnh chụp** gửi Zalo cuối ngày |
| Excel trên **máy quản đốc** + bảng trắng xưởng | Quản đốc | Kế hoạch sản xuất tuần, việc từng trạm |
| Excel **riêng của 4 kinh doanh** | Kinh doanh | Báo giá, đơn bán, công nợ khách |
| **Nhóm Zalo** | Mọi bộ phận | Yêu cầu xuất hàng, đơn mua, báo nhau tiền về |
| **MISA** (phần mềm kế toán) | Kế toán | Sổ sách, thuế, hóa đơn điện tử, công nợ |
| Máy chấm công → file Excel tháng | Hành chính | Giờ vào ra, tăng ca |
| **Máy kỹ thuật**, USB | Kỹ thuật | Bản vẽ, chương trình CNC |
| Giấy, sổ tay | Xưởng | Phiếu công đoạn, sổ giao ca, sổ bảo trì |

- **Ba con số dưới hình:** 73 loại giấy tờ · 18 khâu chạy ổn · 13 chỗ vướng · không máy chủ, không ổ dữ liệu chung.

### Slide 5 — Vấn đề chính: dữ liệu phân tán

- **Tiêu đề:** Vấn đề gốc: dữ liệu phân tán, không tự liên kết
- **Câu lớn giữa slide:** "Xưởng không thiếu năng lực — **thiếu thông tin kịp lúc**." (kết luận của giám đốc)
- **Ý gốc (khung nổi bật, trên cùng):** Dữ liệu phân tán, không tự liên kết
- **Dẫn đến 5 vấn đề (liệt kê theo thứ tự, mỗi dòng một ý):**
  1. Hứa giao hàng theo cảm tính
  2. Nhận đơn mà không biết lời hay lỗ
  3. Một số liệu phải nhập nhiều lần
  4. Hạn của từng người không ai nhắc
  5. Thông tin nằm ở máy của một người

- **Dòng nhỏ dưới:** doanh nghiệp vẫn chạy được vì **con người gánh** — hỏi nhau, gộp file, tính tay.

### Slide 6 — Phân rã: 5 vấn đề → 5 nhu cầu

- **Tiêu đề:** Phân rã vấn đề thành nhu cầu
- **Bảng chính:**

| Vấn đề | Bằng chứng (tháng 11) | Nhu cầu |
|---|---|---|
| ① Hứa giao theo cảm tính | Khách hỏi 14:00, gần 18 giờ sau quản đốc mới trả lời ngày giao | **Hứa ngày giao có căn cứ**: tự thấy tồn, chỗ trống kế hoạch, xe |
| ② Không biết đơn lời hay lỗ | Đơn bệnh viện không phụ phí → lỗ 3,8 tr; lãi thật chờ khóa sổ quý | **Biết lãi từng đơn** trước khi nhận và sau khi giao |
| ③ Một số liệu nhập nhiều lần | Công nợ Đại lý E lệch 3,4 tr giữa Excel và MISA; ~212 giờ/tháng nhập liệu | **Nhập một lần** tại nơi phát sinh |
| ④ Hạn của từng người không ai nhắc | Giám đốc duyệt tăng ca trước, hành chính kiểm trần 40 giờ/tháng sau | **Tự nhắc hạn theo người** |
| ⑤ Thông tin ở máy của một người | Kế hoạch tuần bản gốc chỉ có trên máy quản đốc | **Tri thức dùng chung**, thợ tra được tại máy |

- **Dòng nhỏ dưới:** 5 nhu cầu → 14 yêu cầu con, mỗi yêu cầu con kiểm lại được bằng kịch bản tháng 11. Nặng nhất: ② lãi từng đơn.

---

## ③ GIẢI PHÁP VÀ PHẠM VI

### Slide 7 — Giải pháp: một hệ thống thông tin dùng chung

- **Tiêu đề:** Giải pháp: một hệ thống thông tin dùng chung
- **Câu nhận định (khung nổi bật):** Số liệu **nhập một lần** tại nơi phát sinh, **lưu một chỗ**, **tự liên kết**, ai cần thì **tự xem đúng lúc**.
- **Hai cột:**

| Hệ thống làm | Giới hạn (ràng buộc) |
|---|---|
| Một cơ sở dữ liệu chung cho mọi bộ phận |  |
| Dữ liệu chia 4 loại: danh mục · kế hoạch · chứng từ · số tự tính | **Giữ MISA** cho sổ sách, thuế, hóa đơn điện tử (pháp lý) |
| Tồn kho, công nợ, giờ tăng ca, lãi đơn **tự tính**, không ai gõ | Doanh nghiệp **không có IT** → thuê hạ tầng có người quản lý, kỹ sư duy trì từ xa |
| | Ngân sách: **≤ 190 tr lần đầu, ≤ 9,5 tr/tháng** |


### Slide 8 — Phạm vi áp dụng: giữ gì, mới gì

- **Tiêu đề:** Phạm vi áp dụng: cái giữ và cái mới
- **Hai cột (trái xanh lá "Giữ", phải xanh dương / cam "Mới"):**

| **Giữ** | **Mới** |
|---|---|
| **MISA SME → meInvoice**: sổ sách, thuế, hóa đơn điện tử — ERPNext không có hệ thống tài khoản, hóa đơn điện tử Việt Nam | **ERPNext** (phần mềm quản trị doanh nghiệp nguồn mở): bán hàng & công nợ khách · kế hoạch & sản xuất · kho & giao hàng · mua hàng & công nợ nhà cung cấp · máy & bảo trì · sản phẩm, giá thành, lãi · báo cáo |
| **Zalo, trang quảng cáo trên mạng xã hội, điện thoại**: kênh trao đổi với khách, nhà cung cấp, nội bộ | **Frappe HR**: nhân sự – chấm công – lương |
| **Bảng trắng xưởng, giấy ký** (hợp đồng, biên bản — chụp đính kèm vào hệ thống) | **Tự xây**: kiểm trần tăng ca · đồng bộ kế toán sang MISA · chatbot tra tài liệu + xử lý tài liệu (RAG) |
| **Máy chấm công, 11 PC, Internet, ngân hàng điện tử** | **Hạ tầng**: Frappe Cloud (thuê nền tảng — PaaS) · máy tính bảng ở xưởng · wifi xưởng |

- **Dải dưới (chữ nhỏ) — Thôi dùng:** Excel riêng từng bộ phận · ảnh chụp tồn kho gửi Zalo · file kế hoạch trên máy quản đốc · gộp 12 file chấm công.
- **Dải dưới cùng — Để sau (hướng phát triển):** số lô, số serial · tính phôi cho sản phẩm mới · chatbot hỏi tiến độ · tự trả lời khách · huấn luyện an toàn, tai nạn · khai bảo hiểm xã hội.

---

## ④ SƠ ĐỒ KIẾN TRÚC TỔNG THỂ

### Slide 9 — Sơ đồ kiến trúc tổng thể

- **Tiêu đề:** Sơ đồ kiến trúc tổng thể hệ thống
- **[DÁN ẢNH]** — khung trống chiếm gần hết slide; nhóm dán `../2-kien-truc-tong-the/hinh/SoDo_TongThe.png`.
- Không thêm chữ khác ngoài tiêu đề.
