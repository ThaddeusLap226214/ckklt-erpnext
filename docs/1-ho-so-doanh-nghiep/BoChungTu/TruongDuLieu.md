# Trường dữ liệu cần có để lập, chuyển giao và kiểm tra — mức 2

Phần của bộ chứng từ hiện trạng CKKLT. File chính: [BoChungTu.md](BoChungTu.md) (danh mục mức 1, chỗ vướng, DocType). Mẫu điền số: [KichBan_Thang11.md](KichBan_Thang11.md). Đây là **đầu vào cho thiết kế hệ thống**: dữ liệu nào doanh nghiệp phải có thì mới lập được giấy, chuyển được cho người sau, và người kiểm tra có cái để kiểm.

## Cách đọc

- Mỗi bảng: **Trường · Kiểu · Lấy từ đâu · Bắt buộc?** Kiểu: **Số**, **Ngày**, **Giờ**, **Chọn** (từ danh sách cố định), **Chữ**, **Tệp** (ảnh, PDF đính kèm).
- "Lấy từ đâu": mã giấy tờ khác (ví dụ BH2), `ND3` (dữ liệu nền), "nhập tay", "máy chấm công", "ngân hàng".
- Bắt buộc: **B** = bắt buộc để lập hoặc kiểm; **K** = có thể bỏ trống.
- Có **69 giấy tờ** ở mức 2: 65 giấy doanh nghiệp tự lập và 4 giấy do bên ngoài phát hành (ghi "đính kèm" + trường doanh nghiệp phải lấy ra: MUA3, MUA4, KT3, BH13).
- **Không có mức 2** (giữ MISA): KT4 sổ quỹ tiền mặt, KT7 tờ khai thuế, KT8 báo cáo lãi lỗ/BCTC, KT9 sổ sách kế toán.
- Trường chung mọi giấy tự lập (không lặp lại ở từng bảng): **mã giấy** (Chữ, B), **ngày giờ lập** (Ngày + Giờ, B), **người lập** (Chọn từ ND6, B), **trạng thái chuyển giao** (Chọn: nháp / đã gửi / đã nhận / đã kiểm, B). Ghi chú cuối mỗi bảng nêu ai kiểm và kiểm gì.
- Chữ "giữ" trong cột nguồn = hiện doanh nghiệp giữ ở file/sổ đó (xem BoChungTu mục 2).

---

## 1. Dữ liệu nền (ND1–ND6)

### ND1 Khách hàng

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Mã KH | Chữ | tự đặt | B |
| Tên (công ty, trường, người) | Chữ | BH1 | B |
| Kênh | Chọn: lẻ / đại lý / dự án | nhập tay | B |
| Loại khách | Chọn: trường học / văn phòng / siêu thị-bệnh viện / phòng gym / nhà máy | nhập tay | K |
| Mã số thuế | Chữ | khách, tra MST | B nếu xuất hóa đơn công ty |
| Địa chỉ giao, địa chỉ hóa đơn | Chữ | BH1 | B |
| Người liên hệ, số điện thoại | Chữ | BH1 | B |
| Hạn thanh toán | Chọn: trả trước / nợ 30 ngày / cọc 30-70 | hợp đồng | B |
| Mức giảm kênh (theo mẫu; ví dụ đại lý 16% mọi mẫu) | Số (%) | quy ước kênh, giám đốc | B |
| **Hạn mức công nợ** (đại lý; ví dụ Đại lý E 100.000.000 đ — Giả định K17) | Số (đồng) | giám đốc đặt | B (với đại lý nợ) |
| Dư nợ hiện tại (hóa đơn chưa thu) | Số (đồng) | BH8, MISA (kế toán cộng khi kiểm hạn mức) | K |
| Phụ trách (KD) | Chọn | nhập tay | B |

Kiểm: kế toán kiểm mã số thuế khi xuất hóa đơn; kế toán so dư nợ + đơn mới với hạn mức trước khi cho xuất đơn đại lý (vượt thì giám đốc duyệt). Hạn mức hiện ghi trong file Excel công nợ/ghi chú của kế toán hoặc nhớ; bộ phận khác không thấy.

### ND2 Nhà cung cấp

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Mã NCC, tên | Chữ | nhập tay | B |
| Nhóm hàng | Chọn: thép phôi / phụ kiện / sơn-vật tư hàn / bao bì / xe thuê | nhập tay | B |
| Liên hệ, mã số thuế, tài khoản ngân hàng | Chữ | báo giá NCC | B |
| Thời gian giao thông thường, tối đa | Số (ngày) | thỏa thuận | B |
| Hạn trả | Số (ngày sau hóa đơn) | thỏa thuận | B |
| Đơn tối thiểu (MOQ) | Số, ĐVT | thỏa thuận | K |

Kiểm: giám đốc duyệt NCC mới.

### ND3 Mẫu tủ + định mức vật tư + bản vẽ

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Mã mẫu (6N, 4N, 3N, 6V, 1T, 2K, 1K) | Chữ | nhập tay | B |
| Kích thước W×D×H, độ dày thép | Số | bản vẽ | B |
| Làm sẵn / theo đơn | Chọn | quy ước | B |
| Giá niêm yết | Số | giám đốc | B |
| Giá thành và lãi bình quân theo kênh (lẻ / đại lý / dự án) | Số, Số (%) | bảng Excel giá thành – lãi của giám đốc | K |
| Cỡ phôi (dài × rộng), số lượng/tủ, kg/cái | Số | bản vẽ | B |
| Định mức phụ kiện/tủ (khóa, bản lề, suốt treo, tai khóa, chân, đinh rút, nhãn) | Số | bản vẽ | B |
| Định mức bột sơn/tủ, thép mua/tủ (gồm hao hụt) | Số (kg) | kỹ thuật | B |
| Giá vật tư/tủ | Số | tính từ ND4 | B |
| Phút/tủ từng công đoạn | Số | kỹ thuật (chưa bấm giờ) | K |
| Hệ số quy đổi (so với 6N) | Số | kỹ thuật | K |
| Tệp bản vẽ, chương trình CNC, phiên bản | Tệp, Chữ | máy kỹ thuật | B |

Kiểm: quản đốc kiểm bản vẽ với mẫu thử.

### ND4 Vật tư

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Mã vật tư, tên, quy cách | Chữ | nhập tay | B |
| Nhóm | Chọn | nhập tay | B |
| ĐVT, quy đổi (kg/cái) | Chọn, Số | nhập tay | B |
| Đơn giá chuẩn | Số | báo giá NCC | B |
| NCC chính | Chọn từ ND2 | nhập tay | K |
| Mức tồn tối thiểu (hiện: không có, dựa kinh nghiệm) | Số | — | K |
| Mã trong MISA | Chữ | kế toán | K |

### ND5 Máy và trạm

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Mã máy, tên, trạm | Chữ | nhập tay | B |
| Số máy cùng loại | Số | nhập tay | B |
| Phút khả dụng/ca, phút cố định | Số | tính | K |
| Nguyên giá, ngày mua, số năm khấu hao | Số, Ngày | hóa đơn mua | B |
| Tình trạng, ngày bảo trì gần nhất | Chọn, Ngày | SX8 | K |

### ND6 Nhân viên

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Mã NV, họ tên | Chữ | NS1 | B |
| Vai trò, ca (1, 2, hành chính) | Chọn | NS1 | B |
| Lương hợp đồng, kiểu lương (tháng / ngày công) | Số, Chọn | NS1 | B |
| Phụ cấp (phụ trách ca) | Số | NS1 | K |
| Mã vân tay/khuôn mặt (mã chấm công) | Chữ | máy chấm công | B |
| Ngày vào, ngày nghỉ việc | Ngày | NS1 | B |
| Số phép năm còn | Số | NS4 | B |
| Mã số BHXH | Chữ | NS1 | B |

---

## 2. Bán hàng (BH1–BH13)

### BH1 Yêu cầu của khách

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Thời điểm, kênh (Zalo, điện thoại, trực tiếp, email) | Ngày, Giờ, Chọn | nhập tay | B |
| Khách (tìm trong ND1) | Chọn | ND1 | B |
| Mẫu, số lượng, màu | Chọn, Số | khách nói | B |
| Hạn cần | Ngày | khách nói | B |
| Nơi giao | Chữ | khách nói | B |
| Có cần hóa đơn VAT không | Chọn | khách nói | B |
| Người nhận (KD) | Chọn | — | B |

### BH2 Báo giá

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Số báo giá | Chữ | tự đặt | B |
| Từ BH1 | Chữ | BH1 | B |
| Dòng hàng: mẫu, mô tả, SL, ĐVT | Chọn, Số | ND3 | B |
| Đơn giá niêm yết | Số | ND3 | B |
| Mức giảm kênh (%) | Số | ND1 | B |
| Phụ phí gấp (%, số tiền) | Số | giám đốc chọn (chưa có công thức) | K |
| VAT (%) | Số | quy định | B |
| Tồn mẫu tại ngày báo giá (khả dụng) | Số | KHO4 | B |
| Ngày giao hứa | Ngày | BH4 (quản đốc trả lời) | B |
| Điều kiện thanh toán (trả trước / nợ 30 ngày / cọc 30-70) | Chọn | ND1 | B |
| Hiệu lực báo giá | Số (ngày) | — | B |
| Lãi dự kiến của đơn | Số | bảng giá thành – lãi của giám đốc (ND3); đơn lớn/gấp tính thủ công trên Excel thêm tăng ca, xe, cước (khó đảm bảo đúng, đủ) | K |

Kiểm: báo giá lẻ áp giá niêm yết; giám đốc đối chiếu đơn đại lý/dự án với bảng giá thành – lãi của mình, đơn lớn/gấp tính thủ công trên Excel thêm (khó đảm bảo đúng, đủ).

### BH3 Hợp đồng / đơn đặt hàng (lẻ, đại lý, dự án)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Số hợp đồng/đơn | Chữ | tự đặt | B |
| Loại | Chọn: lẻ / đại lý / dự án | ND1 | B |
| Từ BH2 | Chữ | BH2 | B |
| Bên mua, người nhận hàng | Chữ | ND1 | B |
| Hàng, SL, đơn giá | Số | BH2 | B |
| Tiền hàng, VAT, tổng | Số | tính | B |
| Cọc (%, số tiền), 70% sau nghiệm thu (số ngày) | Số | điều khoản | B nếu dự án |
| Hạn công nợ | Số (ngày) | điều khoản | B nếu đại lý |
| Ngày giao, đợt giao (SL từng đợt) | Ngày, Số | BH4 | B |
| Mức phạt trễ (%/ngày), căn cứ tính (giá trị phần giao trễ, chưa VAT), trần phạt (%) | Số, Chọn, Số | điều khoản (hiện 0,1%/ngày, tối đa 5% — Giả định K14) | B nếu dự án |
| Nguồn hàng (kho / làm mới) | Chọn | KHO4, quản đốc | B |
| Quyền sở hữu chuyển khi (giao / nghiệm thu) | Chọn | điều khoản | B |
| Bảo hành (tháng) | Số | quy định | B |
| Người ký bên bán, ngày ký | Chọn, Ngày | giám đốc | B nếu dự án |
| Tệp hợp đồng đã ký | Tệp | scan | B nếu dự án |

Kiểm: giám đốc ký đơn dự án; thủ kho đọc số lượng khi soạn.

**Số hóa điều khoản:** bản hợp đồng ký là **giấy** (scan đính kèm, chỉ để đối chiếu). Các điều khoản dạng số liệu phải nhập thành trường: giá, SL, ngày giao từng đợt, mốc thanh toán (cọc %, 70% sau bao nhiêu ngày nghiệm thu), mức phạt trễ và trần phạt, bảo hành, thời điểm chuyển quyền sở hữu.

### BH4 Hỏi ngày giao (Zalo)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Thời điểm hỏi, người hỏi | Giờ, Chọn | — | B |
| Yêu cầu: mẫu, SL, hạn | Chọn, Số, Ngày | BH1 | B |
| Thời điểm trả lời, người trả lời | Giờ, Chọn | — | B |
| Câu trả lời: ngày giao khả thi | Ngày, Chữ | K1 (quản đốc tính) | B |
| Điều kiện (thép về ngày nào, tăng ca) | Chữ | quản đốc | K |

### BH5 Phiếu xuất kho 02-VT (giao khách)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Số phiếu, ngày | Chữ, Ngày | tự đặt | B |
| Người nhận, đơn vị | Chữ | BH3 | B |
| Lý do xuất, đơn gốc | Chữ | BH3 | B |
| Kho xuất | Chọn | — | B |
| Mẫu, ĐVT, SL yêu cầu, **SL thực xuất** | Chọn, Số | BH3, KHO4 | B |
| Đơn giá (giá vật tư), thành tiền | Số | kế toán điền | K |
| Chữ ký 4 bên, liên 1-2-3 | Chữ | — | B |

Kiểm: thủ kho kiểm số lượng soạn so với BH14 (tin báo xuất) và BH3 (bằng mắt); chỉ soạn khi kế toán đã xác nhận điều kiện thanh toán trong nhóm Zalo; kế toán nhận liên 2; lái xe nhận liên 3.

### BH6 Biên bản giao nhận / nghiệm thu

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Số biên bản, giờ giao | Chữ, Giờ | tự đặt | B |
| Theo phiếu xuất | Chữ | BH5 | B |
| Chuyến xe, biển số | Chữ | BH12 | B |
| Mẫu, SL giao, tình trạng (đủ/móp/thiếu) | Chọn, Số | thực tế | B |
| Người nhận bên khách | Chữ | khách | B |
| Chữ ký khách, lái xe, thủ kho | Tệp (scan) | — | B |
| Nghiệm thu đủ/không đủ, SL chấp nhận | Chọn, Số | khách | B nếu dự án |

Kiểm: khách kiểm tại chỗ; kế toán kiểm có chữ ký khách trước khi xuất BH7 (đơn dự án).

### BH7 Hóa đơn điện tử bán ra (MISA)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Ký hiệu, số, ngày lập | Chữ, Ngày | MISA | B |
| Người bán / người mua, mã số thuế | Chữ | ND1 | B |
| Hàng, ĐVT, SL, đơn giá, thành tiền | Chọn, Số | BH3 | B |
| Thuế suất, tiền thuế, tổng | Số | tính | B |
| Hình thức thanh toán | Chọn | KT3 | B |
| Số hợp đồng/biên bản | Chữ | BH3, BH6 | K (hiện không ghi) |

Nội dung theo NĐ 123/2020 Điều 10 — chưa đối chiếu văn bản gốc (Nguồn [83]).

### BH8 Sổ công nợ khách (Excel KD)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Khách, kênh | Chọn | ND1 | B |
| Số hợp đồng / số HĐĐT | Chữ | BH3, BH7 | B |
| Ngày lập, hạn thanh toán | Ngày | BH3 | B |
| Phải thu, đã thu, còn nợ | Số | tính | B |
| Ngày và số tiền từng lần thu | Ngày, Số | KT3 | B |
| Người phụ trách | Chọn | ND1 | B |
| Ngày nhắc nợ gần nhất | Ngày | nhập tay | K |

Kiểm: KD và kế toán báo nhau trong nhóm Zalo khi có tiền về/hóa đơn; kế toán đối chiếu sổ MISA 1 lần/tháng (BH9); giữa tháng hai sổ lệch tạm thời do thời điểm ghi (KD ghi khi giao, kế toán ghi khi có hóa đơn/tiền).

### BH9 Biên bản đối chiếu công nợ đại lý (hằng tháng)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Đại lý, kỳ đối chiếu | Chọn, Ngày | ND1 | B |
| Danh sách hóa đơn: số, ngày, hạn, số tiền | Chữ, Ngày, Số | MISA | B |
| Số theo MISA / theo sổ KD / lệch | Số | MISA, BH8 | B |
| Nguyên nhân lệch | Chữ | kế toán | B |
| Xác nhận của đại lý (ký, ngày) | Tệp | đại lý | B |

### BH10 Yêu cầu bảo hành + phiếu bảo hành

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Khách, thời điểm báo, kênh | Chọn, Giờ | BH1 | B |
| Sản phẩm (mẫu), SL, số serial (hiện không có) | Chọn, Số | khách | B |
| Hóa đơn gốc (số, ngày mua) | Chữ, Ngày | BH7 | B |
| Trong hạn (12 tháng)? | Chọn | tính từ ngày giao | B |
| Hiện tượng lỗi | Chữ, Tệp (ảnh) | khách | B |
| Xử lý: người, ngày, vật tư thay, vật tư lấy từ kho nào | Chữ, Ngày | thợ | B |
| Kết quả, khách xác nhận | Chọn, Tệp | khách | B |

### BH11 Tin báo số bán theo mẫu (Zalo, KD → quản đốc)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Tuần | Chọn | — | B |
| Mẫu, số bán | Chọn, Số | KD tự tổng hợp | B |
| Đơn lớn đã ký chưa giao (mã, SL, hạn) | Chữ, Số | BH3 | B |
| Ghi chú nhu cầu sắp tới | Chữ | KD | K |

### BH12 Lịch chuyến xe giao hàng

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Ngày, chuyến, giờ xuất | Ngày, Số, Giờ | — | B |
| Xe (công ty / thuê ngoài), lái xe | Chọn | — | B |
| Đơn, khách, điểm đến | Chữ | BH3 | B |
| Mẫu, SL (≤ 24 tủ/chuyến) | Số | BH5 | B |
| Người bốc xếp | Chọn | ND6 | K |

### BH14 Tin báo xuất hàng (Zalo nhóm "Kho – Giao hàng")

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Mã đơn, mã báo giá | Chữ | BH3, BH2 | B |
| Khách, người nhận, SĐT, địa chỉ giao | Chọn, Chữ | ND1 | B |
| Mẫu × số lượng, lấy từ kho thành phẩm / phần dự án | Chọn, Số | BH3 | B |
| Giao hay khách tự lấy; ngày giờ | Chọn, Ngày giờ | BH3 | B |
| Thanh toán: đã thu / thu khi giao / công nợ (hạn) / cọc (dự án) | Chọn, Số | BH3, KT3 | B |
| Xuất hóa đơn: tên, mã số thuế | Chữ | ND1 | B (nếu khách lấy hóa đơn) |
| Người yêu cầu xuất (KD phụ trách đơn); đợt giao (số đợt, ngày, chuyến) | Chọn, Ngày | BH3 | B |
| **Kế toán xác nhận điều kiện thanh toán** (đã nhận cọc đúng hợp đồng / còn trong hạn mức ND1 / đã chuyển khoản hoặc thu khi giao); người xác nhận, giờ | Chọn, Giờ | KT3, ND1, BH8 | B |
| **Giám đốc duyệt nếu vượt** (vượt hạn mức hoặc giao trước cọc): duyệt/không, lý do | Chọn, Chữ | tin trả lời trong nhóm | K (chỉ khi xảy ra) |
| Quản đốc xác nhận hàng làm theo đơn đã đủ (đơn làm mới): số đã nhập kho thành phẩm | Số | SX9, KHO3 | K (đơn lấy từ kho thì không có) |
| Báo khách lịch giao (đã báo / chưa; người báo) | Chọn | — | K |
| Người báo (KD) | Chọn | — | B |

Kiểm: kế toán xác nhận điều kiện thanh toán trước khi thủ kho soạn; thủ kho đối chiếu với số soạn thực tế; kế toán đối chiếu tiền. Hiện **không có số phiếu** nối tin Zalo với dòng xuất Excel và hóa đơn.

### BH13 Thuê xe ngoài (đính kèm: tin báo giá và hóa đơn hãng xe)

| Trường lấy ra | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Hãng xe (ND2), ngày đặt | Chọn, Ngày | Zalo | B |
| Chuyến: ngày, tuyến, hàng, SL | Ngày, Chữ, Số | BH12 | B |
| Đơn giá/chuyến, thành tiền | Số | báo giá | B |
| Số hóa đơn, ngày | Chữ, Ngày | hóa đơn | B |
| Hình thức, ngày thanh toán (≥ 5 triệu: chuyển khoản) | Chọn, Ngày | MUA6 | B |
| Tệp hóa đơn | Tệp | hãng xe | B |

---

## 3. Sản xuất (SX1–SX10)

### SX1 K1 — Kế hoạch sản xuất tuần

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Tuần (ngày đầu–cuối) | Chọn | — | B |
| Số bán tuần trước theo mẫu | Số | BH11 | B |
| Tồn thành phẩm theo mẫu cuối tuần | Số | KHO8 | B |
| Hợp đồng dự án chưa giao: mã, mẫu, SL, hạn | Chữ, Số, Ngày | BH3 | B |
| Làm sẵn: mẫu × SL (tổng ≤ 252) | Chọn, Số | tính thủ công trên Excel | B |
| Dự án: đơn × SL theo ngày (tổng ≤ 63) | Số | BH3 | B |
| Tăng ca (mẫu, SL, giờ) | Số | NS5 | K |
| Phần dự án còn trống | Số | tính | K (KD xem trong file gửi nhóm; tuần sau có thể đổi — hỏi quản đốc qua BH4) |
| Ngày thép/phụ kiện về | Ngày | MUA2 | B |
| Ghi chú của quản đốc | Chữ | — | K |

Kiểm: quản đốc tự lập, tự kiểm; không đối chiếu với BH11, KHO8. Chỉ có tuần này và tuần sau.

### SX2 Lệnh sản xuất tuần + bảng kê phôi

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Mã lệnh (theo tuần) | Chữ | tự đặt | B |
| Từ K1 | Chữ | SX1 | B |
| Dòng: mẫu, SL tuần, nguồn (làm sẵn / dự án), cho đơn (mã hợp đồng) — chi tiết đến mẫu × SL; việc từng ngày theo trạm không ghi ở đây mà ở SX10 | Chọn, Số, Chữ | SX1 | B |
| Bảng kê phôi: cỡ, SL/tủ, SL lệnh, SL lĩnh (+2% hao) | Số | ND3 | B |
| Ngày bắt đầu / cần xong từng dòng | Ngày | SX1 | B |
| Ghi chú bổ sung giữa tuần (tăng ca, đơn gấp) | Chữ | quản đốc | K |

Kiểm: tổ trưởng đối chiếu lệnh với bảng trắng (SX10).

### SX3 Phiếu lĩnh vật tư — hằng ngày

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Ngày, người lĩnh, trạm nhận (trạm đầu cắt/đột; bàn lắp) | Ngày, Chọn | — | B |
| Từ lệnh tuần; việc ngày | Chữ | SX2, SX10 | B |
| Phôi cho trạm đầu: cỡ phôi (ND4), SL, kg, ĐVT — theo việc ngày (≈ 1/6 lệnh tuần) | Chọn, Số | SX10, SX2 | B |
| Phụ kiện cho bàn lắp: loại, SL — theo số tủ lắp trong ngày | Chọn, Số | SX10 | B |
| Mã đơn (nếu lĩnh riêng cho một đơn) | Chữ | SX2 | K (hiện không ghi) |
| Chữ ký người lĩnh, thủ kho | Chữ | — | B |

Kiểm: thủ kho đếm cái; sau đó ghi dòng xuất theo các phiếu lĩnh trong ngày (KHO2). Các khâu sau trạm đầu lấy bán thành phẩm từ bãi giữa các máy, không có phiếu lĩnh.

### SX4 Phiếu theo dõi công đoạn (phiếu đi kèm A5)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Lô/lệnh, mẫu | Chữ, Chọn | SX2 | B |
| Khâu (cắt, đột, chấn, hàn điểm, MIG, mài, phosphat, sơn, lò, lắp, đóng gói) | Chọn | ND5 | B |
| Ngày, ca | Ngày, Chọn | — | B |
| SL xong, SL hỏng | Số | thợ đếm | B |
| Ký tắt thợ, tên người thay (nếu thợ dự phòng) | Chữ | — | B |
| Giờ vào/ra khâu | Giờ | — | K (hiện không ghi) |

Kiểm: quản đốc thu cuối ca, chép sổ tay lúc 16:00; kiểm tủ cuối bằng mắt, không có giấy kiểm.

### SX5 Sổ giao ca

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Ngày, ca giao → ca nhận | Ngày, Chọn | — | B |
| Phôi/bán thành phẩm còn theo trạm, mẫu | Số | thực tế | B |
| Mã chương trình CNC, màu bột | Chữ | ND3 | B |
| Sản lượng ca 2 theo khâu | Số | thợ phụ trách ca 2 | B |
| Máy bất thường, lỗi, người vắng | Chữ | thợ phụ trách ca 2 | B |
| Người ghi (giờ ghi) | Chọn, Giờ | — | B |

Kiểm: quản đốc đọc 07:40 sáng hôm sau.

### SX6 Phiếu báo hỏng, làm lại

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Số phiếu, ngày | Chữ, Ngày | — | B |
| Mẫu, SL hỏng, lô/lệnh gốc | Chọn, Số, Chữ | SX2, SX4 | B |
| Khâu gây lỗi, ca | Chọn | SX4 | B |
| Mô tả lỗi, ảnh | Chữ, Tệp | quản đốc | B |
| Nguyên nhân (máy, vật tư, tay nghề) | Chọn | điều tra | K |
| Xử lý: làm lại / hủy | Chọn | — | B |
| Chi phí làm lại: vật tư, công | Số | tính | K |

### SX7 Phiếu báo máy hỏng (yêu cầu sửa)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Máy (ND5), thời điểm báo | Chọn, Giờ | — | B |
| Người báo, ca | Chọn | — | B |
| Hiện tượng | Chữ, Tệp | thợ | B |
| Ảnh hưởng (trạm nào dừng, đơn nào bị) | Chữ | quản đốc | K |
| Người nhận (bảo trì), thời điểm nhận | Chọn, Giờ | — | B |

### SX8 Nhật ký bảo trì máy

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Ngày, máy | Ngày, Chọn | ND5 | B |
| Loại (định kỳ / sửa chữa) | Chọn | — | B |
| Việc làm, vật tư thay, chi phí | Chữ, Số | bảo trì | B |
| Thời gian dừng máy (từ–đến) | Giờ | SX7 | B nếu sửa |
| Người làm | Chọn | — | B |
| Kết quả chạy thử | Chọn | — | B |
| Lần bảo trì định kỳ kế tiếp | Ngày | lịch (hiện chưa có) | K |

### SX9 Nhập kho thành phẩm (dòng Excel)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Ngày, giờ nhập | Ngày, Giờ | — | B |
| Mẫu, SL nhập | Chọn, Số | thủ kho đếm | B |
| Tồn trước, tồn sau | Số | tính | B |
| Mã đơn / lệnh (nếu làm cho đơn) | Chữ | SX2 | K (hiện không ghi) |
| Ghi chú (hàng làm lại, trưng bày) | Chữ | — | K |

### SX10 Bảng trắng xưởng (kế hoạch tuần, việc ngày theo trạm/máy, ghi chú họp)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Tuần; ngày của bảng việc | Chọn, Ngày | — | B |
| Phần 1 — Kế hoạch tuần: mẫu × SL (làm sẵn, dự án) | Chọn, Số | SX1, SX2 | B |
| Phần 2 — Việc ngày: trạm/máy (ND5), ca, mẫu, SL trong ngày | Chọn, Số | SX2 (chia theo ngày) | B |
| Tên việc giao cho thợ từng máy (thợ CNC tự chọn chương trình) | Chữ | họp đầu ngày | K (nói miệng, thường không viết) |
| Phần 3 — Ghi chú họp (ai thiếu người, máy hỏng, ưu tiên) | Chữ | họp đầu tuần / đầu ngày | K |
| Người viết (quản đốc/tổ trưởng), giờ viết | Chọn, Giờ | — | B |
| Ảnh chụp gửi nhóm Zalo xưởng (lưu vết) | Tệp | tổ trưởng chụp | B |

Kiểm: tổ trưởng đối chiếu bảng với SX2 bằng mắt; bảng bị xóa viết lại hằng ngày, ảnh trôi trong nhóm Zalo; không ai tổng hợp số thực làm so với bảng việc ngày.

---

## 4. Kho (KHO1–KHO8)

### KHO1 Phiếu nhập kho 01-VT

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Số phiếu, ngày giờ | Chữ, Ngày | — | B |
| Người giao, NCC, theo đơn mua | Chữ | MUA2, MUA3 | B |
| Kho nhập | Chọn | — | B |
| Vật tư (ND4), ĐVT | Chọn | MUA3 | B |
| SL theo chứng từ / **SL thực nhập** | Số | MUA3, đếm/cân | B |
| Đơn giá, thành tiền | Số | MUA4 | B |
| Quản đốc đã kiểm chất lượng? (đạt/không) | Chọn | quản đốc | B (hiện không ghi số đo) |
| Chữ ký người giao, thủ kho, kế toán; liên 1-2 | Chữ | — | B |

Kiểm: thủ kho đếm/cân; quản đốc kiểm độ dày (không ghi); kế toán khớp 3 giấy.

### KHO2 Dòng xuất vật tư gộp theo ngày (sheet `Xuat`)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Ngày | Ngày | — | B |
| Vật tư, ĐVT, SL xuất trong ngày (= cộng các phiếu lĩnh SX3 trong ngày) | Chọn, Số | SX3, thủ kho đếm cuối ngày | B |
| Trạm nhận | Chọn | — | K |
| **Mã đơn / lệnh** | Chữ | SX2 | K (hiện bỏ trống) |

### KHO3 Sổ nhập–xuất–tồn (Excel, sheet `Nhap`, `Xuat`, `Ton`, `DanhMuc`)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Vật tư/mẫu (từ `DanhMuc`) | Chọn | ND4 | B |
| Tồn đầu kỳ | Số | tồn kỳ trước | B |
| Tổng nhập (từ `Nhap`), tổng xuất (từ `Xuat`) | Số | KHO1, KHO2, SX9, BH5 | B |
| Tồn cuối = đầu + nhập − xuất | Số | công thức | B |
| Tồn thực tế sau kiểm kê, lệch | Số | KHO5 | K |

### KHO4 Báo cáo tồn cuối ngày (ảnh Excel gửi Zalo)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Ngày | Ngày | — | B |
| Mẫu × (tồn đầu, nhập, xuất, tồn cuối) | Số | SX9, BH5 | B |
| Hàng đã hứa cho khách lẻ chưa giao | Số | — | K (hiện không có; nằm trong Zalo) |
| Người gửi, nhóm Zalo nhận | Chọn | — | B |

### KHO5 Biên bản kiểm kê 05-VT

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Ngày kiểm kê, hội đồng (thủ kho, kế toán, quản đốc) | Ngày, Chọn | — | B |
| Hạng mục (ND4), ĐVT | Chọn | ND4 | B |
| Tồn theo Excel, theo MISA, thực tế (đếm) | Số | KHO3, MISA, đếm | B |
| Lệch (Excel − thực), lệch (MISA − thực) | Số | tính | B |
| Nguyên nhân lệch | Chữ | thủ kho, kế toán | B |
| Ý kiến xử lý (giám đốc) | Chữ | giám đốc | B |
| Chữ ký | Chữ | — | B |

### KHO6 Biên bản kiểm nghiệm 03-VT (khi hàng không đạt)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Số, ngày | Chữ, Ngày | — | B |
| Lô hàng (KHO1), NCC | Chữ | KHO1 | B |
| Chỉ tiêu: độ dày đo được, gỉ, trầy, móp | Số, Chọn | quản đốc đo | B |
| Kết quả: đạt / không đạt; SL không đạt | Chọn, Số | — | B |
| Đề xuất (đổi, trừ tiền) | Chữ | — | K |
| Ảnh | Tệp | — | K |

### KHO7 Bảng tổng hợp xuất vật tư tháng

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Tháng | Chọn | — | B |
| Vật tư, ĐVT, tổng xuất tháng | Chọn, Số | KHO2 | B |
| Ký thủ kho, ngày chuyển kế toán | Chữ, Ngày | — | B |

### KHO8 Bảng chốt tồn tuần (thứ Bảy)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Ngày chốt | Ngày | — | B |
| Thành phẩm theo mẫu: Excel, đếm thực tế, lệch | Số | KHO3, đếm | B |
| Vật tư chính (phôi thép, bột sơn, khóa): Excel, đếm, lệch | Số | KHO3, đếm | B |
| Người đếm | Chọn | — | B |


---

## 5. Mua hàng (MUA1–MUA7)

### MUA1 Đề nghị mua (Zalo, thủ kho + kế toán tính → kế toán đặt)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Ngày giờ, người tính (thủ kho + kế toán); người báo nhu cầu nếu đơn dự án (quản đốc, không duyệt) | Ngày, Giờ, Chọn | — | B |
| Vật tư (ND4), SL cần, ĐVT — thép tuần = lượng đã xuất tuần trước | Chọn, Số | KHO2, KHO3 | B |
| Lý do (thiếu tồn / đơn mới / đơn gấp), đơn liên quan | Chọn, Chữ | SX1, BH3 | B |
| Tồn hiện có (đủ bao nhiêu ngày) | Số | KHO3 | B |
| Ngày cần về | Ngày | SX1 | B |

### MUA2 Đơn đặt hàng NCC

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Số đơn, ngày | Chữ, Ngày | — | B |
| NCC | Chọn | ND2 | B |
| Từ đề nghị mua | Chữ | MUA1 | B |
| Hàng, quy cách, SL (cái, kg), ĐVT | Chọn, Số | ND4 | B |
| Đơn giá, thành tiền ước, VAT, tổng | Số | báo giá NCC | B |
| Tính tiền theo (kg cân thực / cái) | Chọn | thỏa thuận | B |
| Ngày giao dự kiến, hạn trả | Ngày, Số | ND2 | B |
| Người tính, người đặt | Chọn | thủ kho + kế toán | B |
| Duyệt: giám đốc "ok" (người trả tiền), khi nào, hình thức (Zalo/chữ ký); quản đốc không duyệt | Chọn, Giờ | giám đốc | B |
| Bản đơn đã gửi nhóm Zalo "Mua hàng – Kho" chưa (kế toán, thủ kho, giám đốc); giờ gửi | Chọn, Giờ | kế toán | B |
| Ngày nhập kho dự kiến, số phiếu nhập (KHO1) khi hàng về | Ngày, Chữ | KHO1 | B (mọi đơn mua phải có nhập kho) |

Kiểm: giám đốc "ok" giá và khối lượng; thủ kho có bản trong nhóm trước ngày hàng về; tin trôi, khó tra khi đối chiếu.

### MUA3 Phiếu cân + phiếu giao hàng của NCC (đính kèm)

| Trường lấy ra | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Số phiếu NCC, ngày giờ giao | Chữ, Ngày, Giờ | phiếu NCC | B |
| Số đơn tham chiếu | Chữ | phiếu NCC, MUA2 | B |
| Hàng, SL từng cỡ/mã (cái, thùng) | Số | phiếu NCC | B |
| Khối lượng theo NCC; **khối lượng thủ kho cân** | Số (kg) | phiếu, cân sàn | B |
| Biển số xe, người giao | Chữ | phiếu NCC | K |
| Tệp ảnh phiếu | Tệp | thủ kho chụp | B |

### MUA4 Hóa đơn điện tử mua vào (đính kèm)

| Trường lấy ra | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Ký hiệu, số, ngày | Chữ, Ngày | hóa đơn | B |
| NCC, mã số thuế | Chữ | hóa đơn | B |
| Hàng, SL, đơn giá, thành tiền | Số | hóa đơn | B |
| Thuế suất, tiền thuế, tổng | Số | hóa đơn | B |
| Số đơn mua / phiếu nhập tương ứng (hiện không ghi) | Chữ | MUA2, KHO1 | K |
| Hạn trả (ngày) | Ngày | tính từ ND2 | B |
| Tệp hóa đơn | Tệp | email | B |

### MUA5 Hồ sơ thanh toán — 3 giấy khớp + đề nghị thanh toán (05-TT)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Số hồ sơ, ngày | Chữ, Ngày | — | B |
| NCC, số hóa đơn | Chọn, Chữ | MUA4 | B |
| Đơn (MUA2) / phiếu nhập (KHO1) / hóa đơn (MUA4): SL, đơn giá, tiền | Số | ba giấy | B |
| Lệch (SL, đơn giá, tiền), nguyên nhân, cách xử lý | Số, Chữ | kế toán | B |
| Số tiền đề nghị trả, hạn trả | Số, Ngày | MUA4 | B |
| Chữ ký người đề nghị, giám đốc | Chữ | — | B |

Kiểm: kế toán khớp; giám đốc kiểm hồ sơ trước khi trả. Người đặt ≠ người nhận ≠ người trả.

### MUA6 Ủy nhiệm chi

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Ngày, số tham chiếu giao dịch | Ngày, Chữ | ngân hàng | B |
| Người nhận (NCC), tài khoản | Chọn, Chữ | ND2 | B |
| Số tiền | Số | MUA5 | B |
| Nội dung (số hóa đơn) | Chữ | MUA4 | B |
| Người ký/thao tác (giám đốc) | Chọn | — | B |
| Ảnh màn hình/chứng từ ngân hàng | Tệp | ngân hàng | B |

### MUA7 Sổ công nợ NCC (Excel kế toán + MISA)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| NCC | Chọn | ND2 | B |
| Số hóa đơn, ngày, hạn | Chữ, Ngày | MUA4 | B |
| Phát sinh, đã trả, còn | Số | MUA6 | B |
| Ngày và số tiền từng lần trả | Ngày, Số | MUA6 | B |
| Đã khớp 3 giấy chưa | Chọn | MUA5 | B |

---

## 6. Nhân sự, chấm công (NS1–NS15)

### NS1 Hồ sơ nhân viên + hợp đồng lao động

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Mã NV, họ tên, ngày sinh, giới tính | Chữ, Ngày | CCCD | B |
| CCCD, địa chỉ, điện thoại | Chữ | giấy tờ | B |
| Vị trí, ca, ngày vào | Chọn, Ngày | NS10 | B |
| Loại hợp đồng (thử việc, có thời hạn, không trọn thời gian) | Chọn | thỏa thuận | B |
| Lương (tháng / ngày công), phụ cấp | Số | thỏa thuận | B |
| Mã số BHXH, tài khoản nhận lương | Chữ | NV | B |
| Giấy khám sức khỏe, sơ yếu lý lịch | Tệp | NV | B |
| Chữ ký giám đốc, ngày ký | Chữ, Ngày | — | B |

Kiểm: giám đốc ký hợp đồng.

### NS2 Dữ liệu máy chấm công (file xuất)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Mã vân tay/khuôn mặt | Chữ | máy | B |
| Ngày, giờ vào, giờ ra | Ngày, Giờ | máy | B |
| Ca | Chọn | ND6 | B |
| Dòng thiếu lượt (quên quét) | Chọn | máy | B |

### NS3 Bảng chấm công tháng — 01a-LĐTL

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Tháng, bộ phận | Chọn | — | B |
| Mã NV | Chọn | ND6 | B |
| Ngày công từng ngày (đi làm, phép, ốm, nghỉ không lương) | Chọn | NS2, NS4 | B |
| Quên quét sửa tay: ngày, người xác nhận | Ngày, Chọn | quản đốc | B |
| Người thay (thợ dự phòng làm thay ai) | Chọn | SX4 | K |
| Giờ tăng ca | Số | NS6 | B |
| Tổng ngày công | Số | tính | B |
| Người chấm công, phụ trách bộ phận, người duyệt | Chọn | — | B |

Kiểm: quản đốc kiểm ngày quên quét; hành chính tính; kế toán không kiểm lại.

### NS4 Đơn xin nghỉ phép

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Ngày nộp, người xin | Ngày, Chọn | ND6 | B |
| Loại (phép năm / ốm / không lương) | Chọn | — | B |
| Từ ngày – đến ngày, số ngày | Ngày, Số | — | B |
| Số phép còn trước/sau | Số | ND6 | B |
| Người duyệt, ngày duyệt | Chọn, Ngày | quản đốc | B |
| Người thay | Chọn | ND6 | K |

### NS5 Phiếu đề nghị tăng ca

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Số phiếu, ngày lập, người đề nghị | Chữ, Ngày | — | B |
| Lý do (đơn, số tủ thiếu) | Chữ | BH3, SX1 | B |
| Ngày, giờ bắt đầu–kết thúc | Ngày, Giờ | — | B |
| Danh sách người: mã NV, công việc, giờ/ngày | Chọn, Số | ND6 | B |
| Giờ thường + làm thêm trong ngày (≤ 12) | Số | tính | B |
| **Chữ ký đồng ý của từng người** | Tệp | NV | B (Điều 107) |
| Người duyệt (giám đốc), giờ duyệt | Chọn, Giờ | — | B |

Kiểm: giám đốc kiểm số giờ, số người; không kiểm trần từng người.

### NS6 Sổ cộng dồn giờ làm thêm (Excel hành chính; mẫu 01b-LĐTL)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Mã NV | Chọn | ND6 | B |
| Giờ làm thêm từng ngày (máy chấm công ghi quét vào/ra) | Số | NS2 (file xuất của máy); NS5 chỉ là giờ dự kiến | B |
| Cộng dồn tháng (≤ 40), cộng dồn năm (≤ 200) — gộp từ nhiều file tháng | Số | tính từ các file NS2 các tháng | B |
| Còn lại tháng / năm | Số | tính | B |
| Hệ số (150%, 200%, 300%, đêm +30%…) | Số | ngày thường/nghỉ/lễ | B |
| Cảnh báo vượt trần | Chọn | tính | K (hiện: không tự cảnh báo) |

### NS7 Khai báo tăng/giảm lao động BHXH (D02-LT)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Đơn vị, kỳ khai | Chữ, Ngày | — | B |
| Loại biến động (tăng / giảm / điều chỉnh lương) | Chọn | NS1 | B |
| Họ tên, mã số BHXH, ngày sinh | Chữ, Ngày | NS1 | B |
| Tiền lương đóng, phụ cấp | Số | NS1 | B |
| Từ tháng/năm – đến tháng/năm | Ngày | NS1 | B |
| Lý do giảm (nghỉ việc, nghỉ thai sản…) | Chọn | NS1 | B |
| Ngày nộp, hồ sơ kèm | Ngày, Tệp | — | B |

Mẫu và hạn nộp: xem Chỗ còn nghi (Nguồn [89]).

### NS8 Bảng thanh toán tiền lương — 02-LĐTL

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Tháng, bộ phận | Chọn | — | B |
| Mã NV, lương hợp đồng, kiểu lương | Chọn, Số | ND6 | B |
| Ngày công, ngày phép hưởng lương (bảng công chuẩn hóa theo mẫu, nhập khẩu vào MISA) | Số | NS3 | B |
| Giờ tăng ca × hệ số × lương giờ | Số | NS6 | B |
| Phụ cấp (phụ trách ca), ăn ca | Số | ND6 | B |
| Hoa hồng KD (không đóng BH) | Số | KD | K |
| Lương đóng bảo hiểm | Số | tính | B |
| Người lao động đóng 10,5% | Số | tính | B |
| Thuế TNCN | Số | tính | B |
| Thực lĩnh | Số | tính | B |
| Chữ ký giám đốc, ngày ký | Chữ, Ngày | — | B |
| Hạn trả lương (ngày 15 tháng sau) | Ngày | quy định công ty (K20) | B |

### NS9 Phiếu lương

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Tháng, mã NV | Chọn | ND6 | B |
| Các khoản thu nhập, khấu trừ, thực lĩnh | Số | NS8 | B |
| Ngày chuyển khoản (ngày 15 tháng sau) | Ngày | ngân hàng | B |
| Kênh gửi (Zalo / giấy) | Chọn | — | B |

### NS10 Hồ sơ tuyển dụng

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Vị trí, lý do tuyển (thay ai) | Chọn, Chữ | ND6 | B |
| Kênh đăng tin, ngày đăng | Chọn, Ngày | — | K |
| Ứng viên: họ tên, liên hệ, nguồn | Chữ | CV | B |
| Ngày phỏng vấn, người phỏng vấn, kết quả | Ngày, Chọn | — | B |
| Lương đề nghị | Số | ND6 | B |

### NS11 Chứng từ nộp BHXH + công đoàn (hằng tháng)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Tháng | Chọn | — | B |
| Tổng lương đóng bảo hiểm, tổng lương làm căn cứ công đoàn | Số | NS8 | B |
| Tiền BH doanh nghiệp 21,5%, người lao động 10,5%, công đoàn 2% | Số | tính | B |
| Hạn nộp, ngày nộp, số tham chiếu | Ngày, Chữ | ngân hàng | B |
| Duyệt (giám đốc) | Chọn | — | B |

### NS12 Phiếu đánh giá nhân viên cuối năm (⑨b)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Năm, mã NV, vai trò, người đánh giá | Chọn | ND6 | B |
| Ngày công, ngày phép, số lần quên quét | Số | NS3, NS4 | B |
| Giờ tăng ca cả năm | Số | NS6 | K |
| Lỗi, làm lại do người đó (nếu ghi được) | Số, Chữ | SX6 | K |
| Nhận xét tay nghề, chấp hành, xếp loại | Chữ, Chọn | người đánh giá | B |
| Lương hiện tại → đề xuất mới, ngày áp dụng | Số, Ngày | ND6 | B |
| Duyệt (giám đốc) | Chọn | — | B |

Kiểm: người đánh giá tự ghi; hành chính gộp; giám đốc duyệt mức lương mới; kế toán cập nhật ND6.

### NS13 Hồ sơ nghỉ việc (⑩)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Mã NV, loại hợp đồng, ngày nộp đơn, ngày nghỉ xin | Chọn, Ngày | ND6, NS1 | B |
| Số ngày báo trước, đủ / chưa đủ theo loại hợp đồng | Số, Chọn | tính | B |
| Ý kiến tổ trưởng, quản đốc; giám đốc ký nhận | Chữ, Chọn | — | B |
| Số, ngày, hiệu lực quyết định chấm dứt hợp đồng | Chữ, Ngày | — | B |
| Đồ bàn giao (bảo hộ, dụng cụ, thẻ), người nhận; xóa vân tay | Chữ | NS14 | B |
| Lương ngày công cuối, ăn ca, phép chưa nghỉ, khấu trừ → số thanh toán, ngày trả (≤ 14 ngày làm việc) | Số, Ngày | NS3, sổ phép, ND6 | B |
| Ngày báo giảm bảo hiểm, ngày trả sổ BHXH | Ngày | NS7 | B |

Kiểm: hành chính kiểm thời hạn báo trước; giám đốc ký quyết định; kế toán tính thanh toán.

### NS14 Sổ theo dõi huấn luyện an toàn, cấp đồ bảo hộ (⑩)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Mã NV, vị trí, ngày vào | Chọn | ND6, NS1 | B |
| Loại huấn luyện (lần đầu / định kỳ), ngày, giờ, người huấn luyện, nội dung | Chọn, Ngày, Chữ | — | B |
| Người học ký | Chọn | — | B |
| Đồ bảo hộ cấp: loại, số lượng, ngày; người nhận ký | Chữ, Số | KHO2 | B |
| Hạn huấn luyện lại | Ngày | tính | K |

Kiểm: người học ký; hiện không ai nhắc hạn huấn luyện lại.

### NS15 Biên bản tai nạn lao động + sổ theo dõi (⑩)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Số, thời điểm, nơi xảy ra | Chữ, Ngày | — | B |
| Người bị nạn (mã NV, vị trí) | Chọn | ND6 | B |
| Diễn biến, mức độ, nơi sơ cứu/điều trị, số ngày nghỉ | Chữ, Số | — | B |
| Chi phí y tế, ngày nghỉ hưởng lương | Số | KT2, NS3 | B |
| Nguyên nhân, biện pháp | Chữ | — | B |
| Ký: người bị nạn, tổ trưởng, quản đốc | Chọn | — | B |

Kiểm: quản đốc ký; giám đốc duyệt chi; hành chính ghi sổ, gộp báo cáo định kỳ.

---

## 7. Kế toán, tiền (KT1, KT2, KT3, KT5, KT6)

### KT1 Phiếu thu 01-TT (tiền mặt)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Số phiếu, ngày | Chữ, Ngày | — | B |
| Người nộp, địa chỉ | Chữ | ND1 | B |
| Lý do thu, đơn/HĐĐT liên quan | Chữ | BH7, BH3 | B |
| Số tiền (số, chữ) | Số, Chữ | — | B |
| Chứng từ gốc kèm theo | Chữ | BH7 | B |
| Chữ ký: người lập, người nộp, thủ quỹ, kế toán trưởng/giám đốc | Chữ | — | B |

### KT2 Phiếu chi 02-TT (chi nhỏ tiền mặt)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Số phiếu, ngày | Chữ, Ngày | — | B |
| Người nhận | Chọn | ND6 | B |
| Lý do chi (tạm ứng / thanh toán), đơn/chuyến liên quan | Chữ | BH12 | B |
| Số tiền (số, chữ) | Số, Chữ | — | B |
| Chứng từ gốc nộp lại sau (hóa đơn, biên lai) | Tệp | người nhận | B |
| Chữ ký: người lập, giám đốc duyệt, thủ quỹ, người nhận | Chữ | — | B |

### KT3 Giấy báo ngân hàng (đính kèm; báo Có/báo Nợ)

| Trường lấy ra | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Ngày giờ giao dịch, số tham chiếu | Ngày, Giờ, Chữ | ngân hàng | B |
| Chiều (Có / Nợ), số tiền | Chọn, Số | ngân hàng | B |
| Người chuyển / người nhận, tài khoản | Chữ | ngân hàng | B |
| **Nội dung chuyển khoản** (hiện thường không có số đơn) | Chữ | ngân hàng | B |
| Đơn / hóa đơn được đối chiếu | Chữ | kế toán đối chiếu thủ công | B |
| Tệp ảnh/PDF | Tệp | app ngân hàng | B |

### KT5 Bảng khấu hao tài sản cố định (MISA; mẫu 06-TSCĐ)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Tháng | Chọn | — | B |
| Tài sản (ND5), nhóm | Chọn | ND5 | B |
| Nguyên giá, số năm, ngày bắt đầu khấu hao | Số, Ngày | hóa đơn mua | B |
| Khấu hao tháng, lũy kế, giá trị còn lại | Số | tính | B |
| Bộ phận sử dụng (để phân bổ giá thành) | Chọn | — | K |

### KT6 Bảng tính giá thành (MISA, cuối quý)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Quý, mẫu tủ | Chọn | ND3 | B |
| Vật tư tiêu hao thực tế | Số | KHO7 | B |
| Nhân công trực tiếp, phân bổ chung (lương, điện, khấu hao, thuê) | Số | NS8, KT5, MISA | B |
| Sản lượng nhập kho thành phẩm | Số | SX9 | B |
| Giá thành đơn vị | Số | tính | B |
| Đơn nào dùng bao nhiêu (hiện không có) | Số | — | K |

Kiểm: kế toán lập; giám đốc xem khi có tờ khai quý.

---

## 8. Quản lý (QL1–QL4)

### QL1 Báo cáo công nợ hằng tuần (Excel kế toán → giám đốc)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Ngày báo cáo, tuần báo cáo | Ngày | — | B |
| **Phải thu** (khách đại lý, dự án **nợ CKKLT**), theo khách/kênh: số dư đầu tuần · phát sinh trong tuần · đã thu trong tuần · số dư cuối tuần | Số | MISA, BH8, KT3 | B |
| Phải thu quá hạn theo tuổi nợ (1–30 · 31–60 · > 60 ngày quá hạn) | Số | MISA, BH8 (hạn từng hóa đơn) | B |
| **Phải trả** (**CKKLT nợ** nhà cung cấp), theo NCC: số dư đầu tuần · phát sinh · đã trả · số dư cuối · hạn · quá hạn | Số | MUA7, MUA6 | B |
| Số dư ngân hàng, tiền mặt | Số | app, két | B |
| Cảnh báo hạn trong 7 ngày | Chữ | tính thủ công trên Excel | K |

### QL2 Báo cáo tháng cho giám đốc (Excel kế toán)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Tháng | Chọn | — | B |
| Thu (cọc, 70%, lẻ, đại lý) theo khách | Số | KT3 | B |
| Chi NCC, lương, thuê, khác | Số | MUA6, NS8 | B |
| **Tiền mặt** cuối tháng | Số | KT1 (két) | B |
| **Tiền gửi ngân hàng** cuối tháng | Số | KT3, app ngân hàng | B |
| **Khách đang nợ** theo nhóm (đại lý · dự án · lẻ) và phần **quá hạn** theo tuổi nợ | Số | BH8, MISA | B |
| **Hàng tồn**: vật tư (thép, khác) · dở dang · thành phẩm, cuối tháng | Số | KHO5, KHO3 | B |
| **Nợ nhà cung cấp** (thép · vật tư khác), phần sắp đến hạn / quá hạn | Số | MUA7, MUA6 | B |
| **Lương, bảo hiểm chưa trả** (hạn ngày 15 tháng sau) | Số | NS8, NS11 | B |
| Thu, chi trong tháng (thu bán hàng · chi NCC · lương · thuê · khác · lãi vay · thuế · trả gốc) → tiền dư trong tháng | Số | KT3, MUA6, NS8, NS11 | B |
| Tăng ca, thuê xe ngoài | Số | NS6, BH13 | K |
| Lãi/lỗ tháng | Số | — | K (hiện không có; khóa sổ theo quý — V11, nhẹ) |

Kiểm: kế toán cộng từ MISA và các Excel vào một file Excel; giám đốc và kế toán đọc để nắm dòng tiền — không có lãi/lỗ.

### QL3 Báo cáo tổng kết quý (Excel kế toán gộp; ⑨)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Quý, ngày lập, ngày họp | Chọn, Ngày | — | B |
| **Đơn hàng**: số đơn theo kênh; doanh thu theo kênh × mẫu; số tủ giao theo mẫu | Số | BH11 (các tuần), BH3, MISA | B |
| Giao đúng hạn / trễ theo đợt; tiền phạt trễ; phụ phí gấp thu được | Số | BH3, BH6, K14 | B |
| **Sản xuất**: sản lượng theo mẫu so K1; tải trạm nút thắt; số tủ lỗi/làm lại, chi phí; tủ tăng ca theo đơn | Số | SX1, SX9, SX6, NS5 | B |
| **Nhân sự**: số người đầu/cuối quý, vào, ra; giờ tăng ca quý và lũy kế năm từng người so trần 200 giờ; ngày nghỉ phép | Số | NS1, NS7, NS6, NS4, NS3 | B |
| **Bảo trì**: số sự cố, giờ dừng từng máy, chi phí sửa; số buổi định kỳ đã làm | Số | SX7, SX8 | B |
| **Mua hàng**: giá thép từng lô, NCC giao trễ, lệch cân | Số | MUA2, MUA3, MUA4 | B |
| **Bảo hành**: số yêu cầu, loại lỗi, chi phí | Số, Chữ | BH10 | B |
| **Tài chính**: thu – chi quý, tiền dư; khách nợ quá hạn theo tuổi nợ; tồn chậm luân chuyển theo mẫu; VAT đầu ra/đầu vào quý | Số | QL2 (3 tháng), QL1, KHO8, MISA | B |
| Lãi/lỗ quý (giám đốc ước lúc họp; số thật ở báo cáo lãi lỗ sau khóa sổ) | Số | bảng giá giám đốc, KT8 | K (V11) |
| Kết luận, việc giao (ai, hạn) | Chữ | giám đốc ghi trong họp | B |

Kiểm: mỗi phần do người lập tự kiểm (hành chính, bảo trì, quản đốc, KD tổng hợp, kế toán kiêm mua hàng); kế toán tổng hợp gộp; giám đốc đọc ở họp Chủ nhật ngay sau họp tháng cuối quý (gộp nhiều file — V5).

### QL4 Kế hoạch năm sau (Excel giám đốc; ⑨b)

| Trường | Kiểu | Lấy từ đâu | B? |
|---|---|---|---|
| Năm kế hoạch, bản (đầu / chốt) | Chọn | — | B |
| Sản lượng, doanh thu dự kiến theo mẫu × kênh × quý | Số | QL3 (4 quý), BH11 | B |
| Nhân sự: số người theo vai trò, tuyển thêm, quỹ lương, thưởng tháng 13 | Số | NS12, NS8 | B |
| Bảo trì lớn, mua máy: hạng mục, tháng, chi phí | Chữ, Số | SX8, ND5 | B |
| Dòng tiền theo quý: thu, chi, trả gốc và lãi vay | Số | QL2, KT8 | B |
| Giá bán, chiết khấu đại lý, phụ phí gấp áp dụng năm sau | Số | bảng giá giám đốc (K16) | K |

Kiểm: giám đốc tự quyết; kế toán, quản đốc góp số.
