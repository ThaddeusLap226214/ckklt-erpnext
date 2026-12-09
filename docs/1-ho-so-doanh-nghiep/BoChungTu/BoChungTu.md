# Bộ chứng từ hiện trạng CKKLT — file chính (26/10/2026, dựng lại)

**Điểm dừng của bước hiện trạng** (AS-IS — doanh nghiệp làm thế nào khi CHƯA có hệ thống mới) và **đầu vào trực tiếp để thiết kế hệ thống** (dữ liệu nào cần số hóa). Công ty Cơ khí Kim loại tấm (CKKLT, tên hư cấu, Đà Nẵng). Số và vai trò khớp [BucTranh_DoanhNghiep.md](../BucTranh_DoanhNghiep/BucTranh_DoanhNghiep.md) (7 phần đã duyệt) và [NguonLuc_ChiTiet.md](../BucTranh_DoanhNghiep/NguonLuc_ChiTiet.md). Bản này thay [11_BoChungTu_HaiDon.md](../../_cu/1_HienTrang_truoc-26-10/bo_26-10/11_BoChungTu_HaiDon.md) (hai đơn mẫu) bằng bộ chứng từ **đầy đủ theo thực tế vận hành**, kèm kịch bản một tháng.

Quy tắc đọc: hiện trạng tả **độc lập** với ERPNext (phần mềm quản trị doanh nghiệp nguồn mở) — không suy chỗ vướng từ chức năng phần mềm; khâu ổn thì ghi **"ổn"**. Chỉ giữ làm **chỗ vướng** khi do giới hạn công cụ: (i) dữ liệu rải nhiều file/nhóm Zalo, phải chuẩn hóa, nối mã hoặc gõ lại; (ii) bộ phận khác không thấy tức thời; (iii) phép tính phức tạp phải tính thủ công trên Excel; (iv) phụ thuộc người giữ file; (v) giới hạn pháp lý phải gộp từ nhiều file. Thuật ngữ giải nghĩa lần đầu: Zalo (ứng dụng nhắn tin), Excel (bảng tính), Word (soạn văn bản), MISA (phần mềm kế toán đóng gói), HĐĐT (hóa đơn điện tử), UNC (ủy nhiệm chi — lệnh chuyển tiền qua ngân hàng), KD (kinh doanh), K1 (kế hoạch sản xuất tuần), LSX (lệnh sản xuất), `DocType` (loại tài liệu của ERPNext).

| File | Nội dung | Mức |
|---|---|---|
| **BoChungTu.md** (file này) | Phạm vi, danh mục giấy tờ, tóm tắt kịch bản, chỗ vướng, đối chiếu DocType, nguồn, chỗ còn nghi | 1 |
| [TruongDuLieu.md](TruongDuLieu.md) | Trường dữ liệu từng giấy: tên, kiểu, lấy từ đâu, bắt buộc | 2 |
| [KichBan_Thang11.md](KichBan_Thang11.md) | Lịch tháng 11/2026 (+ cuối quý IV, cuối năm), 11 loại ngày (①–⑩, ⑨b), bản mẫu điền số | 3 |

---

## 1. Phạm vi và ba mức

**Phạm vi:** đầy đủ giấy tờ và dữ liệu để **lập, chuyển giao và kiểm tra trong thực tế** — không chỉ theo đơn hàng mà cả định kỳ (hằng ngày, tuần, tháng, quý) và nội bộ (kế toán, hành chính – nhân sự, chấm công, kho, bảo trì, báo cáo cho giám đốc).

| Mức | Làm gì | Ở đâu | Số giấy |
|---|---|---|---|
| **1 — Danh mục** | Mã, tên, mẫu số, bộ phận, chu kỳ, ai lập, từ giấy nào, chuyển cho ai, **ai kiểm tra và kiểm gì**, lưu ở đâu, có trong kịch bản không | mục 2 của file này | **73** |
| **2 — Trường dữ liệu** | Trường cần có để lập, chuyển giao, kiểm tra (tên · kiểu · lấy từ đâu · bắt buộc). Giấy bên ngoài phát hành: "đính kèm" + trường doanh nghiệp phải lấy ra | [TruongDuLieu.md](TruongDuLieu.md) | **69** (65 tự lập + 4 đính kèm) |
| **3 — Bản mẫu điền số** | Mọi giấy xuất hiện trong kịch bản tháng 11/2026 và ngày ⑨ quý IV; mỗi giấy điền đầy đủ một lần ở ngày đầu tiên nó xuất hiện | [KichBan_Thang11.md](KichBan_Thang11.md) | **66** |

**Ranh giới:** sổ sách kế toán, tờ khai thuế, báo cáo tài chính **chỉ ở mức 1, ghi "giữ MISA"** (KT4, KT7, KT8, KT9 — không có mức 2, 3). Còn thiếu mức 3: KT6 (bảng giá thành, làm sau khóa sổ quý), NS12 và QL4 (cuối năm ⑨b, chỉ mô tả).

Nhãn số: mỗi con số mang đúng một nhãn — `Nguồn [n]` ([NguonThamKhao.md](../BucTranh_DoanhNghiep/NguonThamKhao.md) mục A, và [88]–[94] ở mục 8 dưới đây) hoặc `Giả định Gn` (mục B của file đó; `Kn` = giả định riêng kịch bản, ở [KichBan_Thang11.md](KichBan_Thang11.md)). Số tính từ ít nhất một giả định cũng là Giả định.

---

## 2. Danh mục giấy tờ — mức 1

Bộ phận: **KD** kinh doanh · **Kho** · **SX** sản xuất · **Mua** mua hàng · **HCNS** hành chính – nhân sự · **KT** kế toán · **QL** quản lý · **BT** bảo trì · **KTh** kỹ thuật.
Chu kỳ: theo đơn / hằng ngày / hằng tuần / hằng tháng / hằng quý / khi phát sinh.
Cột "KB" = có trong kịch bản tháng 11 không (số ①–⑩ = loại ngày xuất hiện đầu tiên).

### 2.1. Dữ liệu nền

| Mã | Giấy tờ | Mẫu số | Bộ phận | Chu kỳ | Ai lập | Từ giấy nào | Chuyển cho | Ai kiểm, kiểm gì | Lưu ở | KB |
|---|---|---|---|---|---|---|---|---|---|---|
| ND1 | Danh mục khách hàng | — | KD | khi phát sinh | KD từng người | BH1 | KD khác, kế toán (xuất HĐĐT, kiểm hạn mức) | Kế toán kiểm mã số thuế khi xuất hóa đơn; **kế toán kiểm dư nợ + đơn mới so với hạn mức công nợ đại lý trước khi cho xuất, vượt thì giám đốc duyệt**; giám đốc đặt hạn mức; không ai kiểm trùng khách | Zalo, điện thoại, Excel cá nhân KD; MISA | Có (mục 0) |
| ND2 | Danh mục nhà cung cấp | — | Mua | khi phát sinh | Kế toán kiêm mua hàng | báo giá NCC (Zalo) | Thủ kho, giám đốc | Giám đốc duyệt NCC mới | Zalo, MISA | Có (mục 0) |
| ND3 | Mẫu tủ + định mức vật tư + bản vẽ | — | KTh | khi có mẫu mới/sửa | Kỹ thuật | — | Quản đốc, thủ kho, KD | Quản đốc kiểm bản vẽ với mẫu thử | Máy kỹ thuật (bản vẽ, chương trình CNC), Excel định mức; giám đốc giữ thêm Excel giá thành – lãi theo mẫu × kênh | Có (mục 0) |
| ND4 | Danh mục vật tư | — | Kho | khi phát sinh | Thủ kho | — | Kế toán (mã MISA riêng) | Không ai; mã Excel ≠ mã MISA, nối tay | Excel kho (sheet `DanhMuc`), MISA | Có (mục 0) |
| ND5 | Máy và trạm (công suất, phút, tài sản) | — | KTh, BT, KT | khi mua/thanh lý | Kỹ thuật; kế toán (tài sản) | hóa đơn mua máy | Quản đốc, bảo trì | Kế toán đối chiếu bảng khấu hao | Excel kỹ thuật, MISA (tài sản cố định) | Có (mục 0) |
| ND6 | Danh sách nhân viên (vai trò, ca, lương, mã chấm công) | — | HCNS | khi vào/ra | Hành chính – nhân sự | NS1 | Kế toán (lương), máy chấm công | Giám đốc duyệt lương | Excel HCNS, MISA, máy chấm công | Có (mục 0) |

### 2.2. Bán hàng

| Mã | Giấy tờ | Mẫu số | Bộ phận | Chu kỳ | Ai lập | Từ giấy nào | Chuyển cho | Ai kiểm, kiểm gì | Lưu ở | KB |
|---|---|---|---|---|---|---|---|---|---|---|
| BH1 | Yêu cầu của khách (cuộc gọi, tin Zalo) | — | KD | theo đơn (~6/ngày) | KD ghi lại | — | cùng người nhận | Không ai | Zalo, điện thoại của KD | ① |
| BH2 | Báo giá (có phụ phí gấp khi hạn ngắn) | — (Excel tự làm) | KD | theo đơn | KD | BH1, ND3, KHO4 | Khách; giám đốc (đơn dự án) | Lẻ: áp giá niêm yết, không cần kiểm; đại lý/dự án: giám đốc đối chiếu giá và mức giảm với **bảng giá thành – lãi theo mẫu × kênh** của mình; đơn lớn/gấp giám đốc cộng thêm tay (V1) | Excel máy KD; Zalo, email | ① |
| BH3 | Hợp đồng / đơn đặt hàng (lẻ: tin Zalo; đại lý: phiếu đặt hàng; dự án: hợp đồng Word) | — (Word tự làm) | KD | theo đơn | KD soạn; giám đốc ký (dự án) | BH2 | Khách, kế toán, quản đốc (Zalo) | Giám đốc kiểm giá, giảm, cọc, mức phạt trễ; tải xưởng do quản đốc trả lời (BH4). Hợp đồng ký là **giấy** (scan); điều khoản số liệu (giá, SL, ngày giao, mốc thanh toán, mức phạt) cần **số hóa** | Word, bản giấy kế toán, scan email | ① |
| BH4 | Hỏi tải/ngày giao | — | KD → SX | theo đơn lớn | KD hỏi; quản đốc trả lời | BH1, SX1 | KD → khách (hứa ngày) | Quản đốc tính tải trạm trên K1 (Excel) | Zalo hai người | ④ |
| BH5 | Phiếu xuất kho (giao khách) | **02-VT** (TT133 — Nguồn [86]) | Kho | theo đơn (~160/tháng) | Thủ kho | BH3, KHO4 | Liên 1 nơi lập; liên 2 kế toán; liên 3 lái xe/khách (lái xe nhận lịch chuyến BH12 sau khi thủ kho lập phiếu) | Thủ kho kiểm số lượng soạn so với BH14/BH3 bằng mắt, chỉ soạn khi kế toán đã xác nhận điều kiện thanh toán trong nhóm Zalo | Giấy 3 liên; Excel; MISA | ① |
| BH6 | Biên bản giao nhận / nghiệm thu | — (Word tự làm) | Kho, KD | theo đơn | Thủ kho + lái xe; khách ký | BH5 | Kế toán (bản gốc), khách | Khách kiểm tại chỗ; kế toán kiểm chữ ký trước khi xuất HĐĐT | Giấy, scan Zalo/email | ① |
| BH7 | Hóa đơn điện tử bán ra | NĐ 123/2020 (Nguồn [83]) | KT | theo đơn | Kế toán trên MISA | BH3, BH6, BH5 | Khách (email), giám đốc | Kế toán đối chiếu số tiền giấy báo Có; **giữ MISA** | MISA | ① |
| BH8 | Sổ công nợ khách (Excel KD) | — | KD | hằng ngày | KD (từng người) | BH3, KT3 | Kế toán (đối chiếu) | KD và kế toán báo nhau trong nhóm Zalo khi có tiền về/hóa đơn; kế toán đối chiếu sổ MISA 1 lần/tháng | Excel KD | ④ |
| BH9 | Biên bản đối chiếu công nợ đại lý | — | KT, KD | hằng tháng | Kế toán | MISA, BH8 | Đại lý ký xác nhận | Đại lý kiểm số; KD cập nhật sổ | Giấy/PDF, MISA | ⑧ |
| BH10 | Yêu cầu bảo hành + phiếu bảo hành | — (phiếu in sẵn) | KD, KTh | khi phát sinh | Kỹ thuật in sẵn; KD ghi yêu cầu | BH7 | Quản đốc/thợ sửa | Không ai kiểm hạn (không serial; tra bằng hóa đơn) | Phiếu: khách; yêu cầu: Zalo KD | ⑩ |
| BH11 | Bảng số bán tuần theo mẫu | — (Excel gộp) | KD → SX | hằng tuần (T7) | KD phụ trách tổng hợp (gộp file Excel đơn bán của 4 KD) | BH3, BH8 | Quản đốc | Không ai kiểm; 4 file riêng, mỗi người một cách ghi | Excel, Zalo | ③ |
| BH12 | Lịch chuyến xe giao hàng | — | Kho | hằng ngày | Thủ kho/quản đốc | BH3, BH5 | Lái xe | Không ai tính tải xe trước | Bảng trắng, Zalo | ① |
| BH14 | **Tin báo xuất hàng** (mỗi đơn đã chốt: khách, hàng, giao/lấy, đã thu tiền chưa, xuất hóa đơn) | — (tin Zalo nhóm "Kho – Giao hàng") | KD → Kho, KT | theo đơn / đợt xuất (~160/tháng) | KD phụ trách đơn (yêu cầu xuất + báo khách lịch giao) | BH3 | Thủ kho (ghi xuất, lập 02-VT), lái xe (xếp chuyến), kế toán (xác nhận điều kiện thanh toán, xuất HĐĐT), quản đốc, giám đốc (cùng thấy trong nhóm) | **Kế toán xác nhận điều kiện thanh toán** (cọc đúng hợp đồng / hạn mức / đã thu) trước khi cho xuất; **giám đốc duyệt nếu vượt hạn mức hoặc giao trước cọc**; **quản đốc xác nhận hàng làm theo đơn đã đủ** trước khi KD hẹn ngày; thủ kho đối chiếu với số soạn; không có số phiếu nối tin với dòng Excel | Zalo nhóm | ① ④ ⑥ ⑦ |
| BH13 | Thuê xe ngoài (tin báo giá + hóa đơn hãng xe) — **đính kèm** | — (hãng xe phát hành) | Kho, KT | khi phát sinh | Hãng xe; kế toán nhận | BH12 | Giám đốc (UNC) | Giám đốc duyệt khi chi | Zalo, email, MISA | ⑦ |

### 2.3. Sản xuất

| Mã | Giấy tờ | Mẫu số | Bộ phận | Chu kỳ | Ai lập | Từ giấy nào | Chuyển cho | Ai kiểm, kiểm gì | Lưu ở | KB |
|---|---|---|---|---|---|---|---|---|---|---|
| SX1 | **Kế hoạch sản xuất tuần (K1)** — làm sẵn + phần dự án | — (Excel + bảng trắng) | SX | hằng tuần (chiều T7) | Quản đốc | BH11, KHO8, BH3 | Tổ trưởng (bảng trắng); file Excel gửi nhóm Zalo quản lý (KD, thủ kho, kế toán) | Quản đốc tự lập tự kiểm; các tuần sau còn đổi (V2) | Excel máy quản đốc; bảng trắng xưởng | ③ |
| SX2 | **Lệnh sản xuất tuần** theo mẫu × số lượng + bảng kê phôi (không lập lệnh riêng cho đơn lấy từ kho; việc từng ngày theo trạm ghi ở SX10) | — (Excel tự làm) | SX | hằng tuần (sáng T2) | Quản đốc | SX1, ND3 | Tổ trưởng, thợ cắt, thủ kho | Tổ trưởng đối chiếu bảng trắng (SX10) | Excel; 1 bản in kẹp bảng trắng | ② |
| SX3 | Phiếu lĩnh vật tư — **hằng ngày** (phôi cho trạm đầu cắt/đột theo việc ngày; phụ kiện cho bàn lắp theo số tủ lắp trong ngày; các khâu sau lấy từ bãi bán thành phẩm giữa máy) | — (giấy tự làm) | SX, Kho | hằng ngày (đầu ca 1, ~07:50) | Quản đốc | SX2, SX10 | Thủ kho | Thủ kho đếm phôi; ghi dòng xuất theo phiếu lĩnh ngày (KHO2) | Giấy; sheet `Xuat` | ① (điền ở ②) |
| SX4 | Phiếu theo dõi công đoạn (phiếu đi kèm) | — | SX | hằng ngày | Thợ từng khâu | SX2 | Khâu sau; quản đốc thu cuối ca | Quản đốc kiểm cuối tủ **bằng mắt, không có giấy kiểm** | Giấy → sổ tay quản đốc | ① |
| SX5 | Sổ giao ca | — | SX | hằng ngày (cuối ca 1 và ca 2) | Tổ trưởng ca 1; thợ phụ trách ca 2 | SX4, bảng trắng | Quản đốc (sáng hôm sau) | Quản đốc đọc 07:40 | Sổ bìa cứng | ① |
| SX6 | Phiếu báo hỏng, làm lại | — | SX | khi phát sinh | Quản đốc | SX4 | Tổ trưởng, thủ kho (vật tư) | Quản đốc tự phát hiện, tự xử lý | Giấy; Zalo | ⑩ |
| SX7 | Phiếu báo máy hỏng (yêu cầu sửa) | — | SX → BT | khi phát sinh | Thợ đứng máy | — | Bảo trì, quản đốc | Quản đốc cùng thấy trong nhóm Zalo xưởng | Zalo, điện thoại | ⑩ |
| SX8 | Nhật ký bảo trì máy (định kỳ + sửa chữa) | — (sổ tay bảo trì) | BT | hằng tuần (T7, lịch cố định) + khi hỏng | Bảo trì | SX7 | Quản đốc, kế toán (chi phí) | Không ai xem nhật ký | Sổ tay bảo trì | ③ |
| SX9 | Nhập kho thành phẩm (dòng Excel) | — (không lập 01-VT) | Kho | hằng ngày (~17:00) | Thủ kho | SX4 | KHO4 | Thủ kho đếm tủ; không ghi mã đơn | Excel sheet thành phẩm | ① |
| SX10 | **Bảng trắng xưởng**: kế hoạch tuần (mẫu × SL) · **việc từng ngày theo trạm/máy** (ví dụ ngày 02/11: cắt, đột, chấn, hàn, sơn, lắp mỗi trạm làm mẫu nào bao nhiêu) · ghi chú họp. Sau họp đầu tuần và **họp đầu ngày 5 phút**, tổ trưởng chụp ảnh gửi nhóm Zalo xưởng | — (bảng trắng vật lý + ảnh Zalo) | SX | hằng tuần (họp T2 07:30) + hằng ngày (họp 5 phút đầu ca) | Quản đốc, tổ trưởng viết | SX1, SX2 | Thợ từng máy (nghe giao việc; thợ CNC tự chọn chương trình), thủ kho (đọc để biết phôi), nhóm Zalo xưởng (ảnh lưu vết) | Tổ trưởng đối chiếu với SX2 bằng mắt; không ai tổng hợp số thực làm so với bảng; ảnh trôi trong nhóm, khó tra | Bảng trắng; ảnh nhóm Zalo xưởng | ② (họp đầu ngày: ①) |

### 2.4. Kho

| Mã | Giấy tờ | Mẫu số | Bộ phận | Chu kỳ | Ai lập | Từ giấy nào | Chuyển cho | Ai kiểm, kiểm gì | Lưu ở | KB |
|---|---|---|---|---|---|---|---|---|---|---|
| KHO1 | Phiếu nhập kho (vật tư mua) | **01-VT** (Nguồn [86]) | Kho | theo lô nhập (~12 lần/tháng) | Thủ kho | MUA2, MUA3 | Liên 2 kế toán | Thủ kho đếm/cân; quản đốc kiểm độ dày (không ghi số đo) | Excel in 2 liên; sheet `Nhap` | ⑤ |
| KHO2 | Dòng xuất vật tư theo phiếu lĩnh ngày (gộp các phiếu lĩnh trong ngày) | — (không lập 02-VT từng lần) | Kho | hằng ngày | Thủ kho | SX3 | KHO7 | Không ai; không gắn đơn | Excel sheet `Xuat` | ① |
| KHO3 | Sổ nhập–xuất–tồn (Excel 4 sheet) | — | Kho | hằng ngày | Thủ kho | KHO1, KHO2, SX9 | Kế toán (cuối tháng) | Thủ kho tự kiểm; kế toán chỉ thấy khi hỏi | Excel PC kho (1 máy) | ① |
| KHO4 | Báo cáo tồn cuối ngày (ảnh Excel) | — | Kho | hằng ngày (~17:15) | Thủ kho | KHO3 | KD, quản đốc, giám đốc (Zalo) | Không ai | Ảnh Zalo | ① |
| KHO5 | Biên bản kiểm kê vật tư, thành phẩm | **05-VT** (Nguồn [92]) | Kho, KT | hằng tháng (đếm nhanh) + cuối năm (toàn bộ) | Thủ kho | KHO3, MISA | Giám đốc (ý kiến xử lý lệch) | Kế toán chứng kiến, quản đốc xác nhận dở dang | Giấy; MISA | ⑧ |
| KHO6 | Biên bản kiểm nghiệm vật tư | **03-VT** (Nguồn [92]) | Kho, SX | khi hàng không đạt | Quản đốc, thủ kho | KHO1 | Kế toán (đòi đổi/trừ tiền) | Quản đốc kết luận đạt/không đạt (đo độ dày thép, thử khóa) | Giấy | ⑩ |
| KHO7 | Bảng tổng hợp xuất vật tư tháng | — | Kho | hằng tháng | Thủ kho (in từ sheet `Xuat`) | KHO2 | Kế toán (chuẩn hóa Excel theo mẫu, nhập khẩu MISA 1 lần/tháng) | Không ai | Giấy ký; Excel | ⑧ |
| KHO8 | Bảng chốt tồn tuần | — | Kho | hằng tuần (T7) | Thủ kho | KHO3, đếm | Quản đốc (lập K1) | Thủ kho đếm | Zalo; Excel | ③ |

### 2.5. Mua hàng

| Mã | Giấy tờ | Mẫu số | Bộ phận | Chu kỳ | Ai lập | Từ giấy nào | Chuyển cho | Ai kiểm, kiểm gì | Lưu ở | KB |
|---|---|---|---|---|---|---|---|---|---|---|
| MUA1 | Đề nghị mua — thép tuần = **đúng lượng đã xuất tuần trước** (K12); đơn dự án lớn đặt riêng | — (tin Zalo) | Kho, KT → Mua | hằng tuần (T2) + khi có đơn lớn | **Thủ kho + kế toán** tính; quản đốc chỉ báo nhu cầu (đơn dự án), không duyệt | KHO2, KHO3, SX1 | Kế toán kiêm mua hàng đặt; giám đốc xem | Kế toán kiểm phép tính với sheet `Xuat`; mức đặt lại là quy tắc K12, chưa ghi thành giấy | Zalo | ② |
| MUA2 | Đơn đặt hàng NCC | — (Excel/Word tự làm) | Mua | theo lô (~39 đơn/tháng) | Thủ kho + kế toán tính; kế toán đặt | MUA1 | NCC (Zalo); **nhóm Zalo "Mua hàng – Kho"** (kế toán, thủ kho, giám đốc) — thủ kho có bản trước khi hàng về | **Giám đốc "ok"** giá, khối lượng (người trả tiền); quản đốc không duyệt | Excel kế toán; Zalo | ② |
| MUA3 | Phiếu cân + phiếu giao hàng của NCC — **đính kèm** | — (NCC lập) | Kho | theo lô | NCC; thủ kho cân lại | MUA2 | Thủ kho giữ, kẹp với phiếu nhập | Thủ kho so số kg, số cái | Giấy | ⑤ |
| MUA4 | Hóa đơn mua vào — **đính kèm** | NĐ 123/2020 | Mua, KT | theo lô | NCC gửi | MUA2 | Kế toán → MUA5 | Kế toán khớp với đơn và phiếu nhập | Email; MISA | ⑤ |
| MUA5 | Hồ sơ thanh toán — 3 giấy khớp + đề nghị thanh toán | **05-TT** (Nguồn [90]) | KT | theo lô | Kế toán | MUA2, KHO1, MUA4 | Giám đốc ký | Kế toán khớp đơn – phiếu nhập – hóa đơn; giám đốc kiểm hồ sơ | Giấy kẹp; Excel | ⑤ |
| MUA6 | Ủy nhiệm chi | — (ngân hàng điện tử) | KT, Giám đốc | theo hạn | Giám đốc tự thao tác | MUA5 | Ngân hàng; kế toán ghi giảm nợ | Giám đốc duyệt = người trả | Ngân hàng điện tử; MISA | ⑤ |
| MUA7 | Sổ công nợ NCC | — | KT | hằng ngày/hằng tuần | Kế toán kiêm mua hàng | MUA4, MUA6 | Giám đốc (QL1) | Giám đốc xem hạn trả hằng tuần | Excel; MISA | ⑤ |

### 2.6. Nhân sự, chấm công

| Mã | Giấy tờ | Mẫu số | Bộ phận | Chu kỳ | Ai lập | Từ giấy nào | Chuyển cho | Ai kiểm, kiểm gì | Lưu ở | KB |
|---|---|---|---|---|---|---|---|---|---|---|
| NS1 | Hồ sơ nhân viên + hợp đồng lao động | — | HCNS | khi vào/ra | Hành chính; giám đốc ký | NS10 | Kế toán (lương) | Giám đốc ký | Giấy; Excel | ⑩ |
| NS2 | Dữ liệu máy chấm công (file xuất) | — (phần mềm máy) | HCNS | hằng ngày (quét); file xuất hằng tháng | Máy chấm công | — | Hành chính | Quản đốc xác nhận ngày quên quét | Máy; Excel | ① |
| NS3 | Bảng chấm công tháng | **01a-LĐTL** (Nguồn [88]) | HCNS | hằng tháng (01–03 tháng sau) | Hành chính | NS2, NS4, NS6, SX5 | Kế toán tổng hợp | Quản đốc xác nhận quên quét; kế toán không kiểm lại | Excel hành chính | ⑧ |
| NS4 | Đơn xin nghỉ phép / nghỉ ốm | — (giấy) | HCNS | khi phát sinh | Người lao động | — | Quản đốc duyệt → hành chính ghi sổ | Quản đốc duyệt | Giấy; sổ phép | ⑩ |
| NS5 | Phiếu đề nghị tăng ca (người lao động ký đồng ý) | — (giấy tự làm) | SX → HCNS | khi dồn đơn | Quản đốc | SX1, BH3 | Giám đốc duyệt → hành chính | Giám đốc kiểm số giờ; hành chính kiểm trần | Giấy → Excel | ⑦ |
| NS6 | Sổ cộng dồn giờ làm thêm (≤ 4 giờ/ngày, 40/tháng, 200/năm) | **01b-LĐTL** (Nguồn [88]) | HCNS | khi tăng ca + hằng tháng | Hành chính | NS5, NS2 | Kế toán (NS8) | Hành chính tự kiểm trần; **không ai kiểm chéo** | Excel hành chính | ⑦ |
| NS7 | Khai báo tăng/giảm bảo hiểm xã hội | D02-LT (Nguồn [89]) | HCNS | khi có người vào/ra | Hành chính | NS1 | Cơ quan BHXH | Giám đốc duyệt | Cổng BHXH, Excel | ⑧ |
| NS8 | Bảng thanh toán tiền lương | **02-LĐTL** (Nguồn [88]) | KT | hằng tháng (ngày 3–5) | Kế toán tổng hợp (chuẩn hóa bảng công theo mẫu, nhập khẩu MISA) | NS3, NS6, ND6 | Giám đốc ký → ngân hàng | Giám đốc kiểm tổng | MISA; bản in | ⑧ |
| NS9 | Phiếu lương | — | HCNS | hằng tháng (ngày 15 tháng sau) | Hành chính | NS8 | Người lao động | Không ai | Zalo, giấy | ⑧ |
| NS10 | Hồ sơ tuyển dụng (tin tuyển, phỏng vấn) | — | HCNS | khi phát sinh | Hành chính + quản đốc | — | Giám đốc | Giám đốc nhận | Zalo, Excel | ⑩ |
| NS11 | Chứng từ nộp BHXH + kinh phí công đoàn | — | HCNS, KT | hằng tháng | Hành chính | NS8 | Giám đốc duyệt → ngân hàng | Giám đốc duyệt | Ngân hàng; Excel | ⑧ |
| NS12 | Phiếu đánh giá nhân viên cuối năm, đề xuất điều chỉnh lương | — (Excel/giấy tự làm) | HCNS | hằng năm (12–01) | Quản đốc/tổ trưởng (thợ), giám đốc (gián tiếp); hành chính tổng hợp | NS3, NS4, NS6, SX6 | Giám đốc duyệt → kế toán cập nhật ND6 | Giám đốc duyệt mức mới; người đánh giá tự ghi | Excel hành chính | ⑨b (mô tả) |
| NS13 | Hồ sơ nghỉ việc: đơn xin nghỉ, quyết định chấm dứt hợp đồng, biên bản bàn giao, thanh toán thôi việc | — (giấy tự làm) | HCNS, KT | khi có người nghỉ | Người lao động (đơn); hành chính (quyết định, bàn giao); kế toán (thanh toán) | NS1, NS3 | Giám đốc ký → kế toán, cơ quan BHXH (NS7) | Quản đốc đồng ý; giám đốc ký; hành chính kiểm thời hạn báo trước | Giấy; Excel | ⑩ |
| NS14 | Sổ theo dõi huấn luyện an toàn, cấp đồ bảo hộ | — (sổ tự làm) | HCNS, SX | khi tuyển + định kỳ | Quản đốc (huấn luyện); thủ kho (cấp đồ) | NS1 | Hành chính lưu | Người học ký; không ai kiểm hạn huấn luyện lại | Sổ giấy | ⑩ |
| NS15 | Biên bản tai nạn lao động + sổ theo dõi tai nạn | — (giấy tự làm) | SX, HCNS | khi phát sinh | Tổ trưởng, quản đốc; hành chính ghi sổ | — | Giám đốc; hành chính (báo cáo 6 tháng/năm) | Quản đốc ký; giám đốc duyệt chi y tế | Giấy; sổ | ⑩ |

### 2.7. Kế toán, tiền

| Mã | Giấy tờ | Mẫu số | Bộ phận | Chu kỳ | Ai lập | Từ giấy nào | Chuyển cho | Ai kiểm, kiểm gì | Lưu ở | KB |
|---|---|---|---|---|---|---|---|---|---|---|
| KT1 | Phiếu thu tiền mặt | **01-TT** (Nguồn [86]) | KT | khi phát sinh (hiếm) | Kế toán | BH7 | Giám đốc (thủ quỹ) | Giám đốc nhận tiền, ký | Giấy 2 liên; MISA | ① |
| KT2 | Phiếu chi tiền mặt (chi nhỏ, tạm ứng) | **02-TT** (Nguồn [86]; mẫu mới theo TT 99/2025 chưa xác minh — Nguồn [94]) | KT | khi phát sinh (~20/tháng) | Kế toán (hành chính đề xuất) | — | Người nhận; giám đốc duyệt, chi từ két | Giám đốc duyệt | Giấy 2 liên; MISA | ⑥ |
| KT3 | Giấy báo ngân hàng (báo Có, báo Nợ) — **đính kèm** | — (ngân hàng phát hành) | KT | theo giao dịch | Ngân hàng | — | Giám đốc xem app; kế toán ghi sổ | Kế toán đối chiếu tên + số tiền với đơn | App ngân hàng; MISA | ① |
| KT4 | Sổ quỹ tiền mặt | S07-DNN (TT133 — **giữ MISA**) | KT | hằng ngày | Kế toán | KT1, KT2 | Giám đốc | Giám đốc giữ két | MISA | Không (giữ MISA) |
| KT5 | Bảng tính và phân bổ khấu hao tài sản cố định | **06-TSCĐ** (Nguồn [91]) | KT | hằng tháng | Kế toán (MISA) | ND5 | Giám đốc (báo cáo tháng) | Không ai | MISA | ⑧ |
| KT6 | Bảng tính giá thành | — (MISA) | KT | hằng quý | Kế toán | KHO7, NS8, KT5, SX9 | Giám đốc | Không ai; **không tách theo đơn** | MISA | ⑨ (mô tả) |
| KT7 | Tờ khai thuế GTGT quý, tạm nộp TNDN; quyết toán TNDN, TNCN năm | — (**giữ MISA**) | KT | hằng quý + hằng năm | Kế toán; giám đốc duyệt | MISA | Cơ quan thuế | Giám đốc duyệt | MISA | ⑨, ⑨b (mô tả) |
| KT8 | Báo cáo lãi lỗ, báo cáo tài chính | — (**giữ MISA**) | KT | hằng quý/năm | Kế toán | MISA | Giám đốc | Giám đốc xem | MISA | ⑨, ⑨b (mô tả) |
| KT9 | Sổ sách kế toán (sổ cái, sổ chi tiết, công nợ MISA) | — (**giữ MISA**) | KT | hằng ngày | Kế toán | mọi chứng từ | Giám đốc (khi cần) | Không ai | MISA | ⑨ (mô tả) |

### 2.8. Quản lý

| Mã | Giấy tờ | Mẫu số | Bộ phận | Chu kỳ | Ai lập | Từ giấy nào | Chuyển cho | Ai kiểm, kiểm gì | Lưu ở | KB |
|---|---|---|---|---|---|---|---|---|---|---|
| QL1 | **Báo cáo công nợ hằng tuần**: phải thu (khách nợ CKKLT) và phải trả (CKKLT nợ nhà cung cấp); cột số dư đầu tuần · phát sinh · đã thu (đã trả) · số dư cuối · quá hạn theo tuổi nợ | — (Excel kế toán) | KT → Giám đốc | hằng tuần (T2) | Kế toán | MISA, BH8, MUA7 | Giám đốc | Giám đốc xem; hai sổ (MISA, Excel KD) lệch tạm thời do thời điểm ghi — V6 | Excel; email/Zalo | ② |
| QL2 | Báo cáo tháng cho giám đốc | — (Excel kế toán, không mẫu cố định) | KT → Giám đốc | hằng tháng (đầu tháng sau, trước **họp tổng kết tháng T7 đầu tiên của tháng sau**) | Kế toán | KT3, MUA6, NS8, KHO5 | Giám đốc | Giám đốc và kế toán nắm **dòng tiền**: tiền đang ở đâu (tiền mặt, tiền gửi, khách nợ theo nhóm và quá hạn, hàng tồn, nợ NCC, lương/bảo hiểm chưa trả), thu – chi trong tháng; **không có lãi/lỗ** (lãi thật biết khi khóa sổ quý — V11, nhẹ) | Excel | ⑧ |
| QL3 | **Báo cáo tổng kết quý**: đơn hàng (số đơn, doanh thu kênh × mẫu, giao đúng hạn, phạt trễ, phụ phí gấp) · sản xuất (sản lượng so K1, tải nút thắt, hàng lỗi) · nhân sự (vào/ra, tăng ca lũy kế so trần, nghỉ phép) · bảo trì (sự cố, giờ dừng, chi phí) · mua hàng (giá thép, NCC giao trễ) · bảo hành · tài chính (dòng tiền quý, nợ quá hạn, tồn chậm luân chuyển, VAT quý); sheet "Kết luận" | — (Excel kế toán gộp) | KT → Giám đốc | hằng quý (đầu quý sau, trước **họp CN ngay sau họp tháng cuối quý**) | Kế toán tổng hợp (gộp phần của hành chính, bảo trì, quản đốc, KD tổng hợp, kế toán kiêm mua hàng) | QL2, QL1, NS3, NS4, NS6, SX1, SX6, SX8, SX9, BH3, BH10, BH11, MUA2–MUA4, MUA7, KHO8 | Giám đốc, quản đốc; kết luận gửi nhóm Zalo quản lý | Mỗi phần do người lập tự kiểm; kế toán chỉ gộp; gộp từ nhiều file (V5) | Excel | ⑨ |
| QL4 | Kế hoạch năm sau (sản lượng mẫu × kênh, tuyển người, lương, bảo trì lớn, mua máy, dòng tiền, trả gốc vay) | — (Excel giám đốc) | QL | hằng năm | Giám đốc; kế toán, quản đốc góp số | QL3, KT8, NS12 | Kế toán, quản đốc, KD | Giám đốc tự quyết | Excel | ⑨b (mô tả) |

---

## 3. Tóm tắt kịch bản — loại ngày → giấy tờ

Chi tiết (giờ, người, mẫu điền số): [KichBan_Thang11.md](KichBan_Thang11.md). Lịch tháng: 25 ngày làm việc, nghỉ Chủ nhật 01, 08, 15, 22, 29.

| Loại ngày | Ngày (ví dụ → lặp) | Giấy lập / chuyển | Kiểm gì, ai |
|---|---|---|---|
| ① Ngày thường | T3 03/11 → mọi ngày làm việc | NS2, SX10 (họp đầu ngày 5 phút), SX3 (lĩnh ngày), SX4, SX5, BH1→BH2→BH3→BH14→BH5→BH6→BH7, KT3, KT1, BH12, KHO2, KHO3, KHO4, SX9 (+ BH8 khi có đơn công nợ) | Quản đốc đọc SX5; kế toán đối chiếu KT3 với đơn; thủ kho đếm |
| ② T2 đầu tuần | T2 02/11 → 02, 09, 16, 23, 30/11 | SX10 (họp tuần + bảng việc ngày + ảnh Zalo xưởng), SX2, SX3, MUA1→MUA2 (gửi nhóm Zalo "Mua hàng – Kho"), QL1 | Tổ trưởng đối chiếu bảng trắng với lệnh; thủ kho + kế toán tính đơn mua, giám đốc "ok" |
| ③ T7 cuối tuần | T7 07/11 → 07, 14, 21, 28/11, 05/12 | BH11, KHO8, SX1, SX8 | Quản đốc tự kiểm K1; bảo trì tự ghi |
| ④ Nhận đơn, ký kết | 03–06/11 | BH1, BH2, BH3, BH4, KT3, BH8, BH14 + kiểm hạn mức ND1 (Đơn 1 THPT B; Đơn 2 Nhà máy C; đại lý E) | Giám đốc ký; kế toán xác nhận cọc |
| ⑤ Nhận vật liệu | T3 10/11 (đơn dự án); T6 06/11 và các T6 khác (thép tuần, ⑤ lặp) | MUA1→MUA2→MUA3→KHO1→MUA4→MUA5→MUA6→MUA7 | Thủ kho đếm/cân; kế toán khớp 3 giấy; giám đốc trả |
| ⑥ Giao hàng lớn | 11–12/11; 27–28/11; 03–04/12 | BH14 (KD yêu cầu xuất), KT3 (kế toán xác nhận cọc), BH5, BH6, BH12, BH7, KT2, BH8, KT3 (70%) | Quản đốc xác nhận hàng đủ; kế toán xác nhận điều kiện thanh toán; giám đốc duyệt nếu vượt; khách ký; kế toán kiểm biên bản |
| ⑦ Đơn gấp, tăng ca | 17–21/11 (giao 01–02/12) | BH1, BH2 (phụ phí), BH4, SX1 sửa, MUA1→MUA2, NS5, NS6, BH13, BH14 (Đơn 3) | Quản đốc tính thiếu, chỉnh K1 trước (dồn 40 tủ làm sẵn), tăng ca sau (18 tủ); giám đốc duyệt tăng ca; hành chính cộng dồn |
| ⑧ Cuối tháng | T2 30/11 → T3 15/12; họp tổng kết tháng **T7 05/12** | KHO5, KHO7, BH9, NS3, NS7, NS8, NS9, NS11, KT5, QL2 (có dòng tiền, 04/12) | Giám đốc ý kiến lệch kiểm kê; ký lương (trả T3 15/12) |
| ⑨ Cuối quý | T2 28/12 → cuối 01/2027; họp **CN 10/01/2027** (sau họp tháng 12 T7 09/01) | QL3 (08/01), NS5, NS6 (làm thêm ngày nghỉ 200%), KHO5, KT9, KT6, KT7, KT8 | Mỗi phần QL3 người lập tự kiểm; giám đốc ghi kết luận; lãi/lỗ thật cuối 01/2027 |
| ⑨b Cuối năm | T5 31/12 kiểm kê, CN 10/01 chiều họp năm → 31/03/2027 (mô tả) | KHO5 (toàn bộ), QL4, NS12, NS8/NS9 (lương tháng 13), KT7 (quyết toán), KT8 (BCTC năm), SX8 (bảo trì lớn) | Giám đốc duyệt lương mới, thưởng, kế hoạch năm |
| ⑩ Khi phát sinh | rải trong tháng (7 sự kiện) | NS13 (nghỉ việc), NS10→NS1→NS14 (tuyển, huấn luyện, bảo hộ), NS4, SX7→SX10→KT2→MUA4→KT1→SX8 (máy hỏng, tạm ứng), KHO6 (khóa lỗi), NS15 (tai nạn), SX6→SX3→SX9 (làm lại), BH10→KHO2 (bảo hành) | Quản đốc duyệt phép, kết luận kiểm nghiệm; giám đốc ký hợp đồng, quyết định nghỉ việc, duyệt tạm ứng |

---

## 4. Chỗ vướng

Chỉ giữ chỗ vướng do **giới hạn công cụ** (năm loại ở đầu file); mỗi chỗ có bằng chứng trỏ vào ngày/giấy trong kịch bản. Doanh nghiệp chạy 4 năm, các bộ phận có Excel riêng, nhóm Zalo "Kho – Giao hàng", "Mua hàng – Kho", xưởng, quản lý; kế toán dùng MISA; giám đốc có bảng Excel giá thành – lãi theo mẫu × kênh. Khâu chạy hợp lý ghi ở bảng "Ổn". Xếp theo mức nặng.

| # | Mức | Loại | Chỗ vướng | Bằng chứng (ngày · giấy · số) |
|---|---|---|---|---|
| V1 | **Nặng** | (iii) | Giá thành và lãi **thực tế của đơn lớn, đơn gấp, đơn đặc biệt** phải **tính thủ công trên Excel** (hoặc công cụ tự làm) — làm được nhưng **khó đảm bảo đúng, đủ** (dễ sót chi phí phát sinh, công thức mỗi lần một khác, phụ thuộc người tính), ngoài bảng giá thành – lãi theo mẫu × kênh của giám đốc (đơn thường đã có giá theo bảng, không vướng) | ⑦ Đơn 3 (80 6N, hạn 2 tuần): theo bảng +3,3% nhưng cộng tăng ca 3.040.000 và xe thuê 6.000.000 → không phụ phí **−3,80 tr (−2,4%)**, có phụ phí 12% **+15,47 tr (8,6%)** (15% để so: +20,29 tr); giám đốc chọn phụ phí theo kinh nghiệm, hòa vốn 2,4% chưa có công thức. ④ Đơn 2 (200 2K, lô thép ~4 t): **+24,74 tr (8,0%)** là lãi theo bảng, chưa gồm cước lô nhỏ (mục 7 dòng 9) và xe thuê đợt 2 chen Đơn 3. *Không phải chỗ vướng:* Đơn 1 (+3,3% theo bảng); đơn đại lý 6N (giám đốc biết −3,6% sau phân bổ, lãi góp +817.656 đ/tủ, chấp nhận có chủ đích) |
| V2 | Vừa | (ii)(iii) | Kế hoạch tuần (K1): quản đốc **gửi file Excel vào nhóm Zalo quản lý** mỗi thứ Bảy nên kinh doanh có xem được, nhưng **các tuần sau còn đổi** (dồn đơn, đơn mới chen) và mỗi KD hứa ngày riêng → bản KD đang giữ có thể đã cũ, hai KD có thể cùng hứa một phần trống; trước khi hứa ngày đơn dự án KD vẫn phải hỏi quản đốc rồi chờ (quản đốc tính tải trạm, ngày thép về) | ④ BH4: hỏi 03/11 14:00, trả 04/11 08:10 (≈ 18 giờ — mẫu 2K mới, phải tính tải trạm và ngày thép về); ③ SX1: file K1 gửi 07/11 ghi tuần 49 trống ~41 tủ, đến 17/11 Đơn 3 làm K1 tuần 47–49 đổi → bản 07/11 đã cũ; ⑦ BH4 trả sau 2 giờ 20. Hứa ngày có phạt trễ (K14): Đơn 2 đợt 1 (120 tủ, 185.760.000 chưa VAT) trễ 1 ngày phạt 185.760 đ, trần 9.288.000 đ |
| V3 | Vừa | (i)(ii) | Tồn khả dụng từng mẫu phải **gộp từ ba chỗ**: (1) **tồn thực** — sheet `Ton` của Excel kho trên máy kho (KHO3; người khác thấy qua ảnh tồn cuối ngày gửi nhóm "Kho – Giao hàng", KHO4); (2) **hàng đã hứa khách chưa giao** — tin yêu cầu xuất trong nhóm "Kho – Giao hàng" (BH14) và file đơn bán Excel của từng KD (BH8); (3) **hàng sắp làm xong** — phần làm sẵn còn lại trong kế hoạch tuần (SX1) và bảng trắng xưởng (SX10) | ④ Đơn 1: KD báo giá theo ảnh Excel cuối 02/11 (6N = 92); ⑦ Excel 6N = 21, 11 khách chờ trong nhóm Zalo → khả dụng 10; thiếu **58 tủ** so với kế hoạch hiện hành (còn 18 sau khi quản đốc dồn 40 tủ vào làm sẵn) tính thủ công trên Excel từ tồn, làm sẵn, bán thường (KHO4, K1) |
| V5 | Vừa | (i) | Dữ liệu Excel/giấy vào MISA: kế toán **không gõ tay toàn bộ** mà **chuẩn hóa file Excel theo mẫu rồi nhập khẩu** (MISA có chức năng nhập chứng từ từ Excel theo mẫu — Nguồn [95] cho AMIS Kế toán; MISA SME: Giả định, chưa kiểm chứng bản đang dùng). Vướng còn lại: **phải chuẩn hóa/sửa file theo mẫu** (bảng công, phiếu nhập/xuất tổng hợp vốn mỗi bộ phận ghi một kiểu); **nối mã vật tư Excel ↔ MISA** (ND4) — mã chưa khai báo hoặc khác nhau thì nhập khẩu báo lỗi; **làm theo đợt nên chậm**; **lỗi định dạng phải sửa rồi nhập lại** | ⑤ KHO1: 2 phiếu 01-VT chuẩn hóa và nhập khẩu 12/11 (chậm 2 ngày; 1 dòng mã phụ kiện lệch mã MISA, sửa rồi nhập lại — Giả định G30, ví dụ); ⑧ NS3 → NS8: bảng công 47 người chuẩn hóa theo mẫu, nhập khẩu 03–05/12 (sửa lỗi định dạng ngày công); ① BH7 ~5 hóa đơn/ngày lập từ báo giá (lập trực tiếp trên MISA, không qua Excel); ~212 giờ/tháng nhập liệu của 4 người (Giả định G29; chưa tính lại theo cách nhập khẩu — giả định chuẩn hóa + sửa lỗi ≈ thời gian gõ); ⑨ báo cáo tổng kết quý: gộp phần của 5 người × 3 tháng file, số sự cố, giờ dừng máy, giao đúng hạn, tăng ca lũy kế phải đếm lại thủ công trên Excel (≈ 1 ngày công kế toán — Giả định G30) |
| V7 | Nhẹ–vừa | (iii) | Vật tư xuất ghi theo phiếu lĩnh **ngày** của lệnh tuần (nhiều mẫu, nhiều đơn), không tách theo đơn → lãi thực của đơn lớn chỉ ước theo định mức (đi cùng V1); tồn Excel ≠ MISA giữa tháng vì xuất kho nhập khẩu MISA 1 lần/tháng | ① KHO2: dòng xuất ghi mã lệnh tuần, không mã đơn; ⑧ KHO5: thép Excel 9.412 kg / thực đếm 9.325 (−87 kg) / MISA 39.832 (chưa trừ 30.420 kg xuất tháng) |
| V12 | Nhẹ | (ii) | Tải xe tuần giao dồn **tính thủ công trên Excel** từ lịch chuyến — làm được; vướng còn lại là lịch chuyến nằm trên bảng trắng và Excel của quản đốc, lái xe → **lúc hứa ngày giao KD chưa thấy xe ngày đó đã kín chưa** | ⑦ 30/11–04/12: nhu cầu 14,6 chuyến vs xe công ty 12,5 → thuê 2 chuyến **6 tr**; ⑥ 11/11 xe kín 3 chuyến, đơn lẻ dồn sang 12/11 |
| V4 | Nhẹ | (v) | Các **hạn pháp lý theo từng người** phải theo dõi bằng nhiều file: **trần tăng ca** (4 giờ/ngày, 40 giờ/tháng, 200 giờ/năm — giờ thực do máy chấm công ghi, hành chính gộp từ nhiều file tháng, kiểm trước khi giám đốc duyệt phiếu); **hạn huấn luyện an toàn lại** (sổ huấn luyện giấy); **thời hạn báo trước, hạn thanh toán khi nghỉ việc** (đơn giấy, tính ngày trên lịch) | ⑦ NS5 → NS6: 10 người × 4 giờ = **40 giờ-người** (19, 20/11); hành chính gộp các file tháng kiểm trần 14:00 18/11; vượt trần thì phải sửa phiếu (Nguồn [50]); ⑩ NS14: hạn huấn luyện lại của NV-048 không ai nhắc; NS13: đơn nghỉ 14/10 → thanh toán ≤ 14 ngày làm việc (UNC 30/11) |
| V6 | Nhẹ | (i) | Sổ công nợ KD (Excel) và MISA ghi ở hai thời điểm → **lệch tạm thời**; hai bên báo nhau trong nhóm Zalo, cuối tháng đối chiếu mất vài giờ | ⑧ BH9: Đại lý E 30/11 lệch **3.435.432** (MISA 90.677.664 vs Excel KD 94.113.096) = đơn giao 28/11 (2 tủ 3N) KD ghi khi giao, kế toán xuất HĐĐT 01/12; ⑥ BH8: 70% Đơn 1 KD ghi khi báo, MISA khi giấy báo Có về |
| V8 | Nhẹ | (i) | Tin trong nhóm Zalo (đơn mua, tin báo xuất hàng) trôi, tra lại phải lướt; không có số nối tin với dòng Excel/hóa đơn | ② MUA2 `DH-26/1102-01` gửi nhóm 11:40; ⑤ MUA2/MUA3/MUA5: đơn ước 3.950 kg, hóa đơn 3.956 kg, lệch 137.400 đ ghi chú tay, phải lướt nhóm tìm đơn; ① BH14 không số phiếu nối tin với dòng Excel |
| V9 | Nhẹ | (i) | Sự cố máy: thợ báo bảo trì và quản đốc qua nhóm Zalo xưởng hoặc điện thoại, bảo trì sửa và ghi **sổ tay bảo trì (giấy)** — phối hợp ổn; vướng chỉ là **lịch sử từng máy** (dấu hiệu, giờ dừng, phụ tùng thay) nằm trong sổ giấy → muốn xem máy nào hay hỏng, tổng giờ dừng quý phải lật sổ đếm lại | ① SX5 03/11 "máy chấn 30 t số 2 kêu bất thường", quản đốc nhắn bảo trì 04/11 → ③ SX8 07/11 kiểm theo lịch T7 → ⑩ SX7 **12/11 hỏng**, dừng 14:10 → 13/11 11:00; ⑨ báo cáo quý: bảo trì lật sổ đếm giờ dừng |
| V11 | Nhẹ | (iii) | Lãi/lỗ **thực tế** (so với bảng chuẩn của giám đốc) chỉ có khi MISA khóa sổ quý, không tách theo đơn | ⑧ QL2 có phần dòng tiền nhưng không có dòng lãi/lỗ (giám đốc ước theo bảng); ⑨ khóa sổ quý IV ≈ cuối 01/2027 |
| V13 | Nhẹ | (i) | Bảo hành không số serial; lô lỗi không truy ngược | ⑩ BH10 tra hạn bằng số HĐĐT (làm được nhưng chậm); SX6 14 tủ 4N rỗ sơn 25/11: biết cảm biến lò lệch nhưng không biết từ bao giờ (không số lô, không nhật ký nhiệt lò); KHO6 5 khóa kẹt lô 10/11 và bảo hành khóa kẹt 26/11 không nối được vì không số lô khóa |
| V16 | Nhẹ | (iv) | Dữ liệu chính nằm ở máy/file của một người (K1 quản đốc, Excel kho thủ kho, chương trình CNC máy kỹ thuật) → người đó vắng thì bộ phận khác không tra được | ① KHO4 thủ kho phải chụp ảnh vì file nằm 1 máy kho; ③ SX1 bản gốc K1 ở máy quản đốc (bộ phận khác chỉ có bản gửi nhóm); ND3 bản vẽ, CNC ở máy kỹ thuật (BucTranh mục 7 dòng 7) |

**Số chỗ vướng: 13** (Nặng 1 · Vừa 3 · Nhẹ–vừa 1 · Nhẹ 8). Duyệt lại 26/10/2026: V5 hạ Vừa (ngày ⑧), báo cáo quý gộp vào V5; V2 hạ Vừa (K1 có gửi nhóm, vướng là tuần sau còn đổi); V3 ghi rõ ba chỗ; V12 hạ Nhẹ (Excel làm được); V9 viết lại (quản đốc – bảo trì phối hợp ổn, chỉ lịch sử máy ở sổ giấy); V4 mở rộng thành hạn pháp lý theo người; V17 sang "Ổn". Đã bỏ khỏi bảng so với bản trước (17): V10 (giám đốc ký tập trung — sang "Ổn"), V14 (sổ giao ca ca 2 — sang "Ổn"), V15 (công thức phụ phí gấp — gộp vào V1).

### Ổn

| Khâu | Bằng chứng |
|---|---|
| Chấm công giờ vào/ra | ① NS2: 47 người quét vân tay/khuôn mặt mỗi ngày, kể cả ca 2 |
| Hỏi giá, đặt hàng qua Zalo giữa hai bên quen | ⑤ MUA2: giám đốc "ok" trong 30 phút, NCC giao đúng ngày |
| Thu cọc, thu tiền bằng chuyển khoản | ④ KT3: cọc về trong ngày ký, giám đốc thấy ngay trên app; nội dung chuyển khoản không có số đơn nhưng kế toán đối chiếu bằng tên và số tiền, hỏi KD trong nhóm Zalo khi chưa rõ |
| Khớp 3 giấy rồi giám đốc trả | ⑤ MUA5/MUA6: người tính–đặt (thủ kho + kế toán) ≠ người "ok" và trả (giám đốc); quản đốc kiểm chất lượng nhận; kế toán khớp 3 giấy |
| Hóa đơn điện tử bán ra | ① BH7 xuất cuối ngày; ⑥ lập sau nghiệm thu |
| Giao hàng đơn thường | ① BH12: 2 chuyến/ngày, khách ký biên bản tại chỗ |
| Tiền mặt | ① KT1: một khoản tiền mặt, giám đốc giữ két — không phát sinh sai |
| Kiểm kê cuối tháng có làm | ⑧ KHO5: ba nơi, thủ kho + kế toán + quản đốc cùng ký (lệch −87 kg ≈ 0,9% được phát hiện đúng nhờ kiểm kê) |
| Báo giá theo bảng giá của giám đốc | ① BH2: lẻ áp giá niêm yết; ④ Đơn 1 (+3,3%) và đại lý theo bảng giá thành – lãi theo mẫu × kênh, KD không phải tính lại |
| Chiết khấu đại lý 16% mọi mẫu có chủ đích | ④ BH2: 16% (K15; 6N 1.873.200), lãi sau phân bổ 6N −3,6% nhưng lãi góp +817.656 đ/tủ; giám đốc biết và chấp nhận để giữ đại lý, sản lượng |
| Giám đốc duyệt, ký tập trung | ④ BH3, ⑤ MUA2/MUA6, ⑥ KT2, ⑧ NS8 đều giám đốc — người trả tiền; "ok" Zalo trong 30 phút; không thấy trễ trong kịch bản |
| Sổ giao ca ca 2 | ① SX5: ghi 21:50, quản đốc đọc 07:40 hôm sau; sự cố thì thợ phụ trách gọi điện/Zalo ngay |
| Tin báo xuất hàng và đơn mua trong nhóm Zalo | ① BH14: thủ kho, lái xe, kế toán cùng thấy một tin; ② MUA2: thủ kho có bản trước ngày hàng về (chỉ khó tra lại — V8) |
| Bảo trì định kỳ và sửa máy | ③ SX8: lịch mỗi thứ Bảy chạy đều; ⑩ máy chấn hỏng 12/11 sửa xong sau ≈ 21 giờ, chấn dồn sang hai máy khác, ca 2 bù 20 bộ |
| Báo cáo tháng cho thấy tiền đang ở đâu | ⑧ QL2 04/12 (họp T7 05/12): tiền mặt + tiền gửi, khách đang nợ theo nhóm và quá hạn, hàng tồn, nợ NCC, lương/bảo hiểm chưa trả, thu – chi trong tháng; giám đốc và kế toán nắm dòng tiền (lãi/lỗ thật chưa có — V11 nhẹ) |
| Trả lương ngày 15 tháng sau | ⑧ NS8/NS9: bảng công chốt đầu tháng, ký và chuyển khoản T3 15/12; chủ ý giữ chân thợ (K20) |
| Tồn vật liệu đầu tuần cao — đánh đổi có chủ đích | ② MUA1: tồn ≈ công suất tối đa kể cả tăng ca ≈ 9.314 kg thép ≈ 213 tr (K12), hơn tồn 7,1 ngày khoảng 24 tr; giám đốc chọn để "chắc cú", đơn dự án lớn vẫn đặt riêng; sản phẩm đa dạng hơn thì thành bài toán mở rộng (BucTranh mục 7) |
| Họp tổng kết tháng, quý định kỳ | ⑧ T7 05/12 (tháng 11), ⑨ CN 10/01/2027 (quý, năm): giám đốc, kế toán, quản đốc cùng đọc số; kết luận gửi nhóm Zalo quản lý; làm thêm ngày nghỉ trả đúng 200% |

**Số mục "Ổn": 18** (bản trước: 8 → 14 → 16 → 17; thêm tồn vật liệu cao có chủ đích, cũ là V17).

---

## 5. Giấy tờ ↔ DocType ERPNext v16

Đối chiếu **sau khi** đã tả hiện trạng. "Đủ" = thay được phần ghi số liệu; "một phần" = thay phần ghi, còn phần pháp lý/ngoài hệ thống ở nơi khác; "không có" = không có tương ứng (ghi giữ MISA khi là sổ sách/thuế). Tên `DocType` **đã đối chiếu mã nguồn ERPNext v16 và Frappe trong `repo/`** (26/10/2026, quét thư mục `doctype/`, `report/`). Tên đánh dấu **(HR)** thuộc app Frappe HR (`hrms`, kho mã riêng `frappe/hrms` của Frappe trên GitHub) — chưa có trong `repo/`. **Quyết định 26/10/2026 (Lập): cài thêm Frappe HR** → đưa vào sơ đồ tổng thể và sơ đồ triển khai; kiểm tên HR khi cài (xem mục 7 dòng 5).

| Mã | Giấy tờ | `DocType` ERPNext / Frappe HR | Khớp | Ghi chú |
|---|---|---|---|---|
| ND1 | Khách hàng | `Customer`, `Contact`, `Address` | Đủ | |
| ND2 | Nhà cung cấp | `Supplier` | Đủ | |
| ND3 | Mẫu tủ + định mức + bản vẽ | `Item`, `BOM`, `Operation`; bản vẽ đính kèm | Một phần | Bản vẽ CAD, chương trình CNC vẫn ở máy kỹ thuật |
| ND4 | Vật tư | `Item`, `Item Group`, `UOM` | Đủ | |
| ND5 | Máy và trạm | `Workstation`, `Asset` | Đủ | |
| ND6 | Nhân viên | `Employee` | Đủ | |
| BH1 | Yêu cầu của khách | `Lead`, `Opportunity` | Đủ | |
| BH2 | Báo giá | `Quotation` | Một phần | Lãi theo BOM và phụ phí gấp cần cấu hình; chưa kiểm chứng v16 |
| BH3 | Hợp đồng / đơn đặt hàng | `Sales Order` (+ `Payment Terms Template`) | Một phần | Hợp đồng pháp lý Word/giấy vẫn đính kèm |
| BH4 | Hỏi ngày giao | Không có `DocType` trực tiếp (liên quan `Production Plan`) | Không có | Tính tải/ngày giao phải xem ở bước nhu cầu |
| BH5 | Phiếu xuất kho 02-VT | `Delivery Note` | Đủ | Mẫu in 02-VT tùy chỉnh |
| BH6 | Biên bản giao nhận | `Delivery Note` + file ký; `Delivery Trip` | Một phần | Chữ ký khách vẫn là giấy/scan |
| BH7 | Hóa đơn điện tử bán ra | `Sales Invoice` (ghi nhận nội bộ) | Không có — **giữ MISA** | Hóa đơn hợp lệ phát hành ở MISA |
| BH8 | Sổ công nợ khách | báo cáo `Accounts Receivable` | Đủ | Sổ kế toán chính thức giữ MISA |
| BH9 | Đối chiếu công nợ đại lý | `Process Statement Of Accounts` (có trong v16) | Một phần | Đại lý ký xác nhận ngoài hệ thống |
| BH10 | Yêu cầu bảo hành | `Warranty Claim`, `Serial No` | Một phần | Đủ nếu đánh số serial; hiện không đánh |
| BH11 | Bảng số bán tuần theo mẫu | báo cáo `Sales Analytics` | Đủ | Tự sinh từ đơn bán |
| BH12 | Lịch chuyến xe | `Delivery Trip`, `Vehicle`, `Driver` | Đủ | |
| BH13 | Thuê xe ngoài | `Purchase Invoice` (dịch vụ) | Một phần | Hóa đơn đính kèm |
| BH14 | Tin báo xuất hàng | `Delivery Note` (nháp) / `Pick List` từ `Sales Order` | Đủ | Thay tin Zalo bằng phiếu có số nối tới đơn |
| SX1 | K1 kế hoạch tuần | `Production Plan` | Một phần | Dự báo bán: `Sales Forecast` có trong v16; lịch nhiều tuần cần xem ở bước nhu cầu |
| SX2 | Lệnh sản xuất tuần | `Work Order` + `BOM`; `Production Plan` | Đủ | |
| SX3 | Phiếu lĩnh vật tư hằng ngày | `Stock Entry` (Material Transfer for Manufacture), `Material Request` | Đủ | Gắn `Work Order` → xuất vật tư gắn đơn; chu kỳ ngày chỉ là cách lập phiếu |
| SX4 | Phiếu theo dõi công đoạn | `Job Card` | Đủ | |
| SX5 | Sổ giao ca | `Shift Type` (HR), `Shift Assignment` (HR) (ca); lời nhắn `Comment` | Một phần | Không có tương ứng nguyên mẫu |
| SX6 | Phiếu báo hỏng, làm lại | `Quality Inspection`, `Work Order` mới | Một phần | `Non Conformance` có trong v16 (module Quality) |
| SX7 | Phiếu báo máy hỏng | `Asset Repair`, `Issue` | Một phần | |
| SX8 | Nhật ký bảo trì | `Asset Maintenance`, `Asset Maintenance Log` | Đủ | Lịch định kỳ + yêu cầu sửa khi có sự cố |
| SX9 | Nhập kho thành phẩm | `Stock Entry` (Manufacture) | Đủ | |
| SX10 | Bảng trắng xưởng (kế hoạch tuần, việc ngày theo trạm, ghi chú họp) | Việc ngày theo trạm ≈ `Job Card` / `Work Order` (chưa kiểm chứng); ghi chú họp ≈ `Comment` | Một phần | Không có `DocType` nguyên mẫu cho bảng trắng; ảnh Zalo xưởng không có tương ứng |
| KHO1 | Phiếu nhập 01-VT | `Purchase Receipt` | Đủ | |
| KHO2 | Xuất vật tư gộp | `Stock Entry` (Material Consumption / Manufacture) | Đủ | |
| KHO3 | Sổ nhập–xuất–tồn | `Stock Ledger Entry` | Đủ | |
| KHO4 | Báo cáo tồn cuối ngày | báo cáo `Stock Balance` | Đủ | |
| KHO5 | Kiểm kê 05-VT | `Stock Reconciliation` | Đủ | Biên bản ký tay đính kèm |
| KHO6 | Kiểm nghiệm 03-VT | `Quality Inspection` | Đủ | |
| KHO7 | Tổng hợp xuất tháng | báo cáo `Stock Ledger` | Đủ | |
| KHO8 | Chốt tồn tuần | báo cáo `Stock Balance` | Đủ | |
| MUA1 | Đề nghị mua | `Material Request` | Đủ | |
| MUA2 | Đơn mua | `Purchase Order` | Đủ | |
| MUA3 | Phiếu cân/giao NCC | đính kèm `Purchase Receipt` | Không có | Không `DocType` riêng |
| MUA4 | Hóa đơn mua vào | `Purchase Invoice` | Một phần | Hóa đơn điện tử NCC giữ email/MISA |
| MUA5 | Hồ sơ 3 giấy khớp | `Purchase Order` ← `Purchase Receipt` ← `Purchase Invoice` | Một phần | Ràng buộc "3 chiều" mặc định: chưa kiểm chứng |
| MUA6 | Ủy nhiệm chi | `Payment Entry` (Pay) | Đủ | Lệnh chuyển tiền vẫn ở ngân hàng điện tử |
| MUA7 | Sổ công nợ NCC | báo cáo `Accounts Payable` | Đủ | |
| NS1 | Hồ sơ NV + HĐLĐ | `Employee`, `Job Offer` (HR) | Một phần | Hợp đồng lao động ký giấy |
| NS2 | Dữ liệu máy chấm công | `Employee Checkin` (HR) | Đủ | Nối máy cần cấu hình |
| NS3 | Bảng công 01a-LĐTL | `Attendance` (HR) | Đủ | |
| NS4 | Nghỉ phép | `Leave Application` (HR) | Đủ | |
| NS5 | Phiếu đề nghị tăng ca | `Overtime Slip` (HR) | Một phần | |
| NS6 | Sổ cộng dồn giờ làm thêm | Không có ràng buộc trần 40/200 giờ mặc định (chưa kiểm chứng) | Không có | |
| NS7 | Khai báo tăng/giảm BHXH | Không có — kê khai ở cổng BHXH | Không có | `Employee` chỉ lưu thông tin |
| NS8 | Bảng lương 02-LĐTL | `Payroll Entry` (HR), `Salary Slip` (HR) | Một phần | Bảo hiểm VN, thuế TNCN cần cấu hình |
| NS9 | Phiếu lương | `Salary Slip` (HR) | Đủ | |
| NS10 | Tuyển dụng | `Job Opening` (HR), `Job Applicant` (HR), `Interview` (HR) | Đủ | |
| NS11 | Nộp BHXH + công đoàn | `Journal Entry`/`Payment Entry`; kê khai cổng BHXH | Một phần | |
| NS12 | Đánh giá nhân viên cuối năm | `Appraisal` (HR), `Appraisal Cycle` (HR)  | Đủ | Điều chỉnh lương → `Salary Structure Assignment` (HR) |
| NS13 | Hồ sơ nghỉ việc | `Employee Separation` (HR), `Full and Final Statement` (HR)  | Một phần | Quyết định, biên bản ký giấy đính kèm; chưa kiểm chứng v16 |
| NS14 | Huấn luyện an toàn, cấp bảo hộ | `Training Event` (HR), `Training Result` (HR) ; cấp đồ = `Stock Entry` | Một phần | Hạn huấn luyện lại cần nhắc tự làm |
| NS15 | Tai nạn lao động | — | Không có | Báo cáo tai nạn theo mẫu nhà nước ngoài hệ thống |
| KT1 | Phiếu thu 01-TT | `Payment Entry` (Receive, tiền mặt) | Đủ | |
| KT2 | Phiếu chi 02-TT | `Payment Entry` (Pay), `Employee Advance` (HR) | Đủ | |
| KT3 | Giấy báo ngân hàng | `Bank Transaction`, `Bank Reconciliation Tool` | Đủ | Giấy gốc ở ngân hàng |
| KT4 | Sổ quỹ tiền mặt | — | Không có — **giữ MISA** | Sổ sách |
| KT5 | Bảng khấu hao 06-TSCĐ | `Asset`, `Depreciation Schedule` | Một phần | Sổ khấu hao thuế giữ MISA |
| KT6 | Bảng giá thành | `BOM` cost, `Work Order` costing | Một phần | Giá thành theo chế độ VN: giữ MISA |
| KT7 | Tờ khai thuế GTGT/TNDN | — | Không có — **giữ MISA** | |
| KT8 | Báo cáo lãi lỗ, BCTC | báo cáo `Profit and Loss Statement` (nội bộ) | Không có — **giữ MISA** | BCTC theo chế độ VN ở MISA |
| KT9 | Sổ sách kế toán | `General Ledger` (nội bộ) | Không có — **giữ MISA** | |
| QL1 | Báo cáo phải thu/phải trả | `Accounts Receivable`, `Accounts Payable` | Đủ | |
| QL2 | Báo cáo tháng | `Dashboard`, Report Builder (trình tạo báo cáo của Frappe) | Một phần | |
| QL3 | Báo cáo tổng kết quý | `Dashboard`, Report Builder (trình tạo báo cáo của Frappe), các báo cáo sẵn (`Sales Analytics`, `Stock Balance`, `Accounts Receivable`) | Một phần | Phần kết luận của giám đốc ≈ `Comment`/file đính kèm |
| QL4 | Kế hoạch năm sau | `Budget`, `Sales Forecast`, `Production Plan` (có trong v16) | Một phần | Kế hoạch tuyển người, mua máy ngoài hệ thống |

**Tổng 73:** đủ **38** · một phần **25** · không có **10**. Giấy tờ **không có `DocType`**: BH4, BH7 (HĐĐT — giữ MISA), MUA3, NS6, NS7, NS15, KT4, KT7, KT8, KT9 (bốn giấy sổ sách/thuế giữ MISA).

---

## 6. Số then chốt của kịch bản (đối chiếu với bức tranh)

| Mục | Số | Nhãn |
|---|---|---|
| Ngày làm việc tháng 11/2026 | 25 | — |
| Sản lượng | 52,5 tủ/ngày; 315 tủ/tuần (252 làm sẵn + 63 dự án) | Giả định G5 |
| Đơn 1: 100 tủ 6N, 2.007.000 đ/tủ | 200.700.000 + VAT = 220.770.000; lãi +6.554.600 | Giả định G1, G3, G7, G9 + phép tính |
| Đơn 2: 200 tủ 2K, 1.548.000 đ/tủ | 309.600.000 + VAT = 340.560.000; lãi +24.741.680 | như trên |
| **Đơn 3: 80 tủ 6N, hạn 2 tuần** | **Thiếu 58 tủ** so với kế hoạch hiện hành → quản đốc **dồn 40 tủ 6N vào làm sẵn tuần 47–48** (bớt 4N −15, 3N −12, 6V −8, 1T −5; tồn bốn mẫu 118 → ~78, tải MIG +~1%) → **18 tủ tăng ca** (**2 nhóm, 10 người × 4 giờ = 40 giờ-người**; hàn – mài tối 19/11, lắp tối 20/11) ≈ **3.040.000 đ**; thuê xe ngoài 2 chuyến **6.000.000 đ**; lãi **−3.796.320 (không phụ phí)**, **+15.470.880 (phụ phí 12%)**, +20.287.680 (15%, so sánh); phụ phí hòa vốn 2,4% | Giả định G1, G6, G7, G9, K4–K8, K19 + phép tính |
| Đại lý E 24 tủ 6N: 1.873.200 đ/tủ (chiết khấu 16%) | 44.956.800 + VAT = 49.452.480; lãi sau phân bổ **−1.638.096 (−3,6%)**; lãi góp +817.656 đ/tủ (19.623.744 cho 24 tủ) | Giả định G1, G3, G7, G9, K15 + phép tính |
| Đại lý E các mẫu khác (16% — K15): 24 tủ 4N 1.617.840 đ/tủ; 24 tủ 3N 1.561.560 đ/tủ | 4N: 38.828.160 + VAT = 42.710.976; 3N: 37.477.440 + VAT = 41.225.184; công nợ MISA cuối tháng 90.677.664 | Giả định K15 + niêm yết 4N 1.926.000, 3N 1.859.000 |
| Phạt trễ hợp đồng dự án | 0,1%/ngày trên giá trị phần giao trễ, tối đa 5% (ví dụ Đơn 2 đợt 1: 185.760 đ/ngày, trần 9.288.000 đ) | Giả định K14 |
| Công nợ lệch tạm thời đại lý E (30/11) | 3.435.432 (2 tủ 3N × 1.561.560 + VAT) | Giả định (ví dụ) |
| Tổng chi cho người | ~687 tr/tháng cho 47 người | Giả định G13–G16 |
| Lương trả **ngày 15 tháng sau** (K20) | Lương, bảo hiểm chưa trả tại một ngày = 30 ngày lương ≈ **686,8 tr** (bản cũ: trả ngày 10, 572 tr) | Giả định G22 sửa (căn cứ: giữ chân thợ, tránh nghỉ đột ngột ngay sau khi nhận lương) + phép tính của `giam_doc_nhin_dn.py` |
| QL2 dòng tiền (một ngày bình thường) | Tiền mặt + gửi 500,0 · khách nợ 1.538,1 · hàng tồn 1.088,7 · nợ NCC 1.060,0 · lương chưa trả 686,8 (tr) | Giả định G22, G24 + phép tính (bản in `kq_giam_doc_nhin_dn.md` mục B) |
| **Tồn thép phôi đầu tuần (chính sách)** | **≈ 9.314 kg** = 315 × 1,31 × 22,57 (≈ 213 tr chưa VAT ở 22.900 đ/kg); đặt bù mỗi T2 = lượng xuất tuần trước | Giả định K12 (G5, G31, K10, G8) + phép tính |
| Phải thu khách đầu tuần; thu trong tuần | ~1.538 tr; ≈ 603 tr (= doanh thu tuần 2.614 ÷ 26 × 6) | Giả định K13 (G22, G1, G5) + phép tính |
| Khấu hao | ≈ 89 tr/tháng | Giả định G10, G12 |

---

## 7. Chỗ còn nghi

| # | Nội dung | Việc cần làm |
|---|---|---|
| 1 | **Mẫu số chứng từ** lấy từ trang thứ cấp, chưa mở văn bản gốc TT133: 01-VT, 02-VT, 03-VT, 05-VT, 01-TT, 02-TT, 05-TT, 06-TSCĐ, 01a/01b/02-LĐTL. Mẫu **03-TT** (giấy đề nghị tạm ứng) tìm không thấy nguồn xác nhận nên không dùng. Trang [88] ghi 06-LĐTL là bảng thanh toán tiền làm thêm giờ — chưa đối chiếu | Mở phụ lục TT133 |
| 2 | **TT 99/2025** (hiệu lực 01/01/2026) có thay mẫu cho doanh nghiệp nhỏ không; quyết định chọn tiếp tục TT133 là giả định | Hỏi kế toán |
| 3 | **D02-LT**: có thể đã thay bằng mẫu mới theo QĐ 366/2026 (hiệu lực 01/5/2026 — Nguồn [89], chưa xác minh). **Hạn nộp báo tăng/giảm** và **cách đóng khi vào/ra giữa tháng** chưa kiểm chứng | Mở văn bản BHXH |
| 4 | **Thời điểm lập hóa đơn** đơn dự án: hiện lập sau nghiệm thu vì hợp đồng ghi chuyển quyền khi nghiệm thu; nếu hợp đồng không ghi, phải lập từ ngày giao (NĐ 123/2020 Điều 9, sửa bởi NĐ 70/2025). Danh sách trường hóa đơn (Điều 10) chưa đối chiếu | Mở văn bản gốc |
| 5 | **Tên `DocType`**: đã đối chiếu ERPNext v16 trong `repo/` (26/10) — `Process Statement Of Accounts`, `Non Conformance`, `Sales Forecast`, `Budget`, `Pick List` có; `Bank Reconciliation` → `Bank Reconciliation Tool`; `Profit and Loss` là báo cáo `Profit and Loss Statement`. **Toàn bộ phần nhân sự – lương (20 tên, đánh dấu HR: chấm công, nghỉ phép, tăng ca, bảng lương, tuyển dụng, đánh giá, nghỉ việc, huấn luyện) nằm ở app Frappe HR, không có trong `repo/` và chưa có trong cấu hình triển khai** → **quyết định 26/10: cài thêm Frappe HR** (kho `frappe/hrms`, nhánh khớp v16 — kiểm khi cài; cài thêm app, không sửa lõi). Còn chưa kiểm: ràng buộc 3 chiều đơn–nhập–hóa đơn, cấu hình bảo hiểm VN trong bảng lương | Kiểm tên HR khi cài; đưa vào sơ đồ triển khai |
| 6 | **Phút thao tác chưa bấm giờ** (G6): năng suất tăng ca 7,29 tủ/giờ và "đột, chấn, sơn còn trống ≥ 30%" (K3, K4) quyết định số tủ thiếu → giờ tăng ca → lãi Đơn 3. Giá trị lệch 10% đổi giờ cần ±0,25 giờ, vẫn nằm trong ca 4 giờ làm tròn nên chi phí tăng ca không đổi; nhưng phút MIG của bốn mẫu kia (~18) quyết định tải +~1% khi dồn 40 tủ (K19) | Bấm giờ thật |
| 7 | **Tồn 6N cuối 31/10 = 92** (K1) và **bán thường 110 tủ/tuần** (K2) là giả định dựng kịch bản; thiếu 58 tủ nhạy theo hai số này (tồn đầu thêm 10 tủ → thiếu 48, tăng ca chỉ còn 8 tủ sau khi dồn 40) | Số bán thật theo mẫu |
| 8 | **Phụ phí 12%** (K7) là số giám đốc chọn theo kinh nghiệm; phụ phí hòa vốn 2,4% chưa có công thức doanh nghiệp; 15% là phương án cho hạn dưới 10 ngày, chưa có quy tắc | Giám đốc chọn |
| 9 | **Cước thép lô nhỏ** (đơn 3.950 kg, 1.316 kg) thấp hơn lô ≥ 5 t của giả định 1.000 đ/kg (G8): cước thực có thể cao hơn; **giá thuê xe 3 tr/chuyến** chưa có báo giá; **lô 58 tủ 6N thêm (40 dồn + 18 tăng ca) lấy thép từ tồn** nên không có phụ phí mua gấp (chưa tính) | Hỏi báo giá |
| 10 | **Phôi bốn mẫu 4N, 3N, 6V, 1T chưa bóc chi tiết** (nội suy G7): bảng kê phôi và đơn thép tuần chỉ đầy đủ cho 6N, 2K | Bóc chi tiết |
| 11 | **Khấu hao xe tải, cầu trục, máy nén khí 10 năm** là giả định (G12 không liệt kê riêng); tổng 88,6 tr khớp ≈ 89 tr nhưng chưa đối chiếu từng dòng với NguonLuc_ChiTiet mục 2 | Đối chiếu |
| 12 | **Đại lý chiết khấu 16% mọi mẫu** (K15; thay 20%). Đại lý E 6N → giá 1.873.200, lãi sau phân bổ −1.638.096 (−3,6%), lãi góp +817.656 đ/tủ. Giá bình quân 6N 88% (G1) **được giữ** (quyết định 26/10, phương án B): khách lẻ thực trả bình quân ~96% niêm yết nên 30% × 0,96 + 40% × 0,90 + 30% × 0,84 = 0,90 niêm yết CKKLT như cũ — không phải chạy lại mô hình (G3 sửa). Mức ~96% của khách lẻ là Giả định. Mọi mẫu đã tính 16%; chưa có lãi sau phân bổ riêng cho 4N, 3N — chưa có số liệu thật | Giám đốc xác nhận |
| 13 | **Ngày giờ, số giấy, số hóa đơn** trong mẫu là ví dụ (G30); số hóa đơn dãy ~6/ngày | — |
| 14 | **Tiền mặt khách lẻ** (KT1): giả định hiếm; thực tế khách lẻ chuyển khoản | — |
| 15 | **Lương NV-041/NV-048** (làm dưới 14 ngày trong tháng): bảo hiểm tháng đó chưa kiểm chứng | Mở quy tắc BHXH |
| 16 | **K12**: hệ số +31% (G31, độ tin cậy thấp) và 22,57 kg/tủ 6N lấy làm đại diện (G4) quyết định mức tồn 9.314 kg; các số tồn phôi ví dụ (8.280 ở MUA1, 8.610 ở KHO8, 9.412 ở KHO5) không dẫn từ một dòng nhập–xuất liên tục nên chưa khớp mức K12. Thủ kho vừa tính đề nghị vừa nhận hàng: người đặt không còn độc lập người nhận, chỉ còn quản đốc kiểm chất lượng và kế toán khớp 3 giấy | Giám đốc xác nhận mức tồn; hỏi cách phân tách nhiệm vụ |
| 17 | **K13**: số thu trong tuần ≈ doanh thu tuần (603 tr) là dòng ổn định dựng cho QL1, bỏ qua VAT và khách lẻ trả ngay; cột quá hạn = 0 là số ví dụ; bảng phải trả chưa tổng hợp phát sinh – đã trả theo tuần | Số công nợ thật từ MISA |
| 18 | **K14 phạt trễ 0,1%/ngày, tối đa 5%** là giả định (chưa có nguồn thị trường); căn cứ tính (giá trị phần giao trễ chưa VAT) là cách đọc của người dựng kịch bản | Mở hợp đồng thật |
| 19 | **K16 bảng giá thành – lãi của giám đốc** mô tả theo lời người dùng, chưa có file thật; các số lãi ở V1 tính lại từ G1, G3, G7, G9, chưa đối chiếu với bảng thật | Xin file bảng giá |
| 20 | **MISA SME nhập khẩu từ Excel theo mẫu** (V5): mới thấy hướng dẫn của MISA cho AMIS Kế toán và phần mềm MISA nói chung (Nguồn [95], qua kết quả tìm kiếm, chưa mở trang); **MISA SME có chức năng này — chưa kiểm chứng bản đang dùng**. Số giờ G29 chưa tính lại theo cách nhập khẩu | Hỏi kế toán / mở trang hướng dẫn |
| 21 | **Lương trả ngày 15 tháng sau** (K20) là quyết định giả định (giữ chân thợ), chưa có quy chế lương; số "lương, bảo hiểm chưa trả" 686,8 tr là phép tính 30 ngày lương, chưa tách bảo hiểm nộp ngày 07 (NS11) | Giám đốc xác nhận |
| 22 | **QL2 dòng tiền**: các số dòng tiền lấy từ mô hình "một ngày bình thường" (tồn thành phẩm 210 tủ 6N + 10 tủ 2K = 342,1 tr), khác số tủ 204 theo kịch bản (KHO5) — hai nguồn, cả hai là ví dụ; chưa dựng dòng tiền chạy theo ngày trong tháng 11 | Dựng nếu cần |
| 23 | **Ngày ⑨, ⑨b**: hạn nộp tờ khai GTGT quý, tạm nộp TNDN (31/01), quyết toán TNDN, TNCN và BCTC năm (31/03) theo hiểu biết Luật Quản lý thuế 2019, **chưa mở văn bản**; QL3 tháng 10, 12 lấy bằng tháng mẫu của mô hình; kết luận họp, mức thưởng tháng 13 là ví dụ; giám đốc có chọn Chủ nhật hay không là quyết định của người dùng (làm thêm ngày nghỉ 200% — Nguồn [51]) | Mở văn bản thuế; số quý thật |

---

## 8. Nguồn bổ sung

Nguồn dùng lại: danh mục [1]–[87] ở [NguonThamKhao.md](../BucTranh_DoanhNghiep/NguonThamKhao.md) (cụ thể ở đây: [1] bảo hành, kích thước · [23] khóa · [24] bản lề · [25] bột sơn · [28] dây hàn · [46] khung khấu hao · [50] làm thêm giờ · [51] hệ số · [54] phép · [56] BH 21,5% · [57] công đoàn · [81] thuế TNDN · [82] MISA · [83] NĐ 123/2020 · [86] mẫu TT133) và giả định G1–G32 cùng file.

Nguồn mới bổ sung, mở trong bước này (26/10/2026, **3 lần tra web**):

| # | Nguồn | URL | Trạng thái | Dùng cho |
|---|---|---|---|---|
| [88] | Kế toán Lê Ánh — chứng từ lao động tiền lương theo TT133/2016 | https://ketoanleanh.edu.vn/kinh-nghiem-ke-toan/tong-hop-chung-tu-ke-toan-lao-dong-tien-luong-theo-thong-tu-1332016tt-btc.html | mở 26/10 (trang thứ cấp): 01a-LĐTL bảng chấm công · 01b-LĐTL bảng chấm công làm thêm giờ · 02-LĐTL bảng thanh toán tiền lương · 06-LĐTL bảng thanh toán tiền làm thêm giờ | NS3, NS5, NS6, NS8 |
| [89] | Thư viện pháp luật — mẫu D02-LT | https://thuvienphapluat.vn/lao-dong-tien-luong/tai-mau-d02lt-moi-nhat-2026-theo-quyet-dinh-366-59760.html | qua kết quả tìm kiếm 26/10, **chưa mở trang**: D02-LT theo QĐ 1040/QĐ-BHXH (2020), báo tăng/giảm; QĐ 366/2026 hiệu lực 01/5/2026 chưa xác minh | NS7 |
| [90] | MISA AMIS — mẫu 05-TT giấy đề nghị thanh toán | https://amis.misa.vn/90693/de-xuat-thanh-toan/ | qua kết quả tìm kiếm 26/10, chưa mở trang: 05-TT theo TT133/2016 còn hiệu lực | MUA5 |
| [91] | Kế toán Lê Ánh — bảng tính và phân bổ khấu hao TSCĐ theo TT133 | https://ketoanleanh.edu.vn/kinh-nghiem-ke-toan/mau-bang-tinh-va-phan-bo-khau-hao-tscd-theo-thong-tu-133.html | qua kết quả tìm kiếm 26/10, chưa mở trang | KT5 |
| [92] | MISA SME — 37 mẫu chứng từ TT133 | https://sme.misa.vn/63169/tong-hop-37-mau-chung-tu-ke-toan-quan-trong-cho-doanh-nghiep-vua-va-nho/ | mở trước (19/10), chưa mở lại: mẫu mang tính hướng dẫn (Điều 84); 7 chứng từ hàng tồn kho (01–07-VT) | KHO5, KHO6, MUA5 |
| [93] | MISA AMIS — hóa đơn từ 5 triệu đồng phải thanh toán không dùng tiền mặt | https://amis.misa.vn/51249/quy-dinh-thanh-toan-khong-dung-tien-mat/ | mở trước (19/10), chưa mở lại: Điều 26 NĐ 181/2025/NĐ-CP | MUA4, BH13 |
| [94] | Gonnapass — so sánh TT133 và TT99 | https://gonnapass.com/sanh-che-ke-toan-thong-tu-133-va-thong-tu-99/ | mở trước (19/10), chưa mở lại: khoản 3 Điều 31 TT99 cho doanh nghiệp nhỏ và vừa tiếp tục dùng TT133 | KT2, mục 7 dòng 2 |

Nguồn bổ sung ngày ⑧ (26/10/2026, **1 lần tra web**, trên giới hạn 3):

| # | Nguồn | URL | Trạng thái | Dùng cho |
|---|---|---|---|---|
| [95] | MISA Help — nhập khẩu chứng từ từ file Excel theo mẫu (AMIS Kế toán) | https://helpact.misa.vn/?p=20084 ; lỗi nhập khẩu: https://helpact.misa.vn/?p=79857 | qua kết quả tìm kiếm 26/10, **chưa mở trang**: có file mẫu, tải lên, ghép cột, kiểm tra rồi nhập; lỗi "không hợp lệ" do mã khách/mã hàng chưa khai báo hoặc ghép nhầm cột. Chưa thấy trang riêng cho MISA SME | V5, KHO1, NS8, KHO7 |

Số lần tra web trong bước này: **3** (trên giới hạn 5): chứng từ lao động TT133 (mở trang), D02-LT, 05-TT/06-TSCĐ/03-TT.
