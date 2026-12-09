# Bước 2 — Nhu cầu của CKKLT (bắt đầu 27/10/2026)

**Một nguồn chuẩn duy nhất** cho nhu cầu. Đầu vào duy nhất: bước 1 — `../1-ho-so-doanh-nghiep/BoChungTu/BoChungTu.md` mục 4 (13 chỗ vướng, 18 khâu "Ổn") và `../1-ho-so-doanh-nghiep/BucTranh_DoanhNghiep/BucTranh_DoanhNghiep.md` mục 5–7.
Bản 20/10 (`../_cu/2_YeuCau_06-20-10/Cau1_NhuCau_20-10.md`) dựa hiện trạng cũ — **không đọc khi làm việc**. Quyết định duyệt: [GhiChu_Duyet.md](GhiChu_Duyet.md).
Nhãn số: `Nguồn [n]` hoặc `Giả định Gn` như bức tranh.

**✅ Bước 2 xong 27/10/2026.** Báo cáo: `../5-trinh-bay/bao-cao-giai-doan/BAO-CAO-2_NhuCau_27-10.md`.
**Bước 2 xong khi:** có 5 nhu cầu, mỗi nhu cầu phân rã thành yêu cầu con trỏ về chỗ vướng (mục 1–2), và ràng buộc ngân sách (mục 3).
Thiết bị ở xưởng (máy tính bảng hay màn hình tại trạm) là việc của **tầng người dùng (Client) ở bước 3**, không chọn ở đây. Lợi ích bằng tiền so với chi phí: **bước 5** (triển khai + chi phí).

---

## 1. Năm nhu cầu (✅ Lập duyệt 27/10)

| # | Tên | Một câu | Gom từ | Mức | Bằng chứng chính (kịch bản tháng 11) |
|---|---|---|---|---|---|
| N1 | **Hứa ngày giao** | Kinh doanh tự thấy còn hàng, còn chỗ trong kế hoạch, còn xe — hứa ngày có căn cứ, không phải hỏi rồi chờ | V2, V3, V12 | Vừa | Hỏi 03/11 14:00, quản đốc trả 04/11 08:10 (~18 giờ); kế hoạch gửi 07/11 đến 17/11 đã cũ; tồn khả dụng 6N gộp tay từ 3 chỗ; phạt trễ 185.760 đ/ngày |
| N2 | **Lãi từng đơn** | Biết đơn lớn, đơn gấp lãi bao nhiêu trước khi nhận và sau khi giao | V1, V7, V11 | **Nặng** | Đơn bệnh viện: không phụ phí −3,80 tr, phụ phí 12% +15,47 tr, hòa vốn 2,4% chưa có công thức; vật tư xuất không gắn đơn; lãi thật chờ khóa sổ quý |
| N3 | **Nhập một lần** | Số liệu nhập một lần ở nơi phát sinh, sang MISA và báo cáo không phải chuẩn hóa, gộp lại | V5, V6, V8 | Vừa | ~212 giờ/tháng nhập liệu của 4 người (Giả định G29); công nợ Đại lý E lệch 3.435.432 đ; tin Zalo đơn mua trôi |
| N4 | **Hạn theo người** | Tự nhắc trần tăng ca, hạn huấn luyện lại, hạn nghỉ việc của từng người | V4 | Nhẹ (pháp lý) | 40 giờ-người tăng ca phải gộp nhiều file để kiểm trần; hạn huấn luyện NV-048 không ai nhắc |
| N5 | **Tri thức dùng chung** | Dữ liệu và cách làm không nằm ở máy/đầu một người; thợ tra được tại máy | V16 + yêu cầu đề tài (chatbot) | Nhẹ | Kế hoạch tuần gốc ở máy quản đốc; Excel kho trên một máy; bản vẽ, chương trình CNC ở máy kỹ thuật; không máy chủ, không ổ chung |

---

## 2. Phân rã — 15 yêu cầu con (✅ Lập duyệt từng nhu cầu 27/10)

Mỗi yêu cầu con là một việc hệ thống **phải làm được**: khi nào cần · ai cần · hiện đang làm thế nào, bị ảnh hưởng gì · kiểm lại bằng kịch bản tháng 11 (cột "Xong khi").

### N1 — Hứa ngày giao (✅ Lập duyệt 27/10; 1.3 "giữ chỗ" gộp: giữ hàng vào 1.1, giữ năng lực vào 1.2)

| Mã | Yêu cầu con | Khi nào | Ai cần | Hiện tại → ảnh hưởng | Từ | Xong khi |
|---|---|---|---|---|---|---|
| 1.1 | **Tồn khả dụng từng mẫu** = tồn thực − hàng đã hứa chưa giao + sắp làm xong; kinh doanh hứa đơn lấy từ kho là trừ ngay | Mỗi lần khách hỏi đơn lấy từ kho, trước khi báo giá (~5 lẻ/ngày, ~4 đại lý/tuần, đơn trường học) | 4 kinh doanh; thủ kho (người bị hỏi) | Hỏi thủ kho → ảnh Excel cuối ngày hôm trước, tự trừ khách chờ trong nhóm Zalo. 03/11 báo giá 100 tủ 6N trên ảnh hôm trước (92), "ước đủ", chưa hỏi quản đốc → hứa trên số cũ; 17/11 gộp tay ra 10; thủ kho bị hỏi nhiều lần/ngày | V3 | Ngày ⑦: ra 6N khả dụng = 10 không gộp tay; hai kinh doanh không hứa trùng một lô tồn |
| 1.2 | **Kế hoạch tuần một bản chung**, thấy phần năng lực dự án còn trống từng tuần; hứa đơn làm mới là trừ ngay | Khi có yêu cầu đơn dự án (1–2/tuần); khi kế hoạch đổi (thứ Bảy, đơn chen) | Kinh doanh (hỏi); quản đốc (trả lời); giám đốc | Excel trên máy quản đốc, gửi nhóm Zalo thứ Bảy; hỏi 03/11 14:00 → trả 04/11 08:10 (~18 giờ) → khách chờ một ngày mới có báo giá; bản 07/11 đến 17/11 đã cũ; quản đốc bị kéo khỏi xưởng; hai yêu cầu dự án cùng sáng 03/11 có thể hứa trùng phần trống (tháng 11 chưa xảy ra — rủi ro: phạt trễ 0,1%/ngày, Đơn 2 đợt 1 185.760 đ/ngày, trần 9,29 tr) | V2 | Ngày ④: kinh doanh tự thấy tuần 46–49 còn trống, không chờ 18 giờ; ngày ⑦: bản kinh doanh xem đã có Đơn 3 |
| 1.3 | **Năng lực giao hàng theo ngày**: ngày đó xe còn mấy chuyến | Khi hứa ngày giao, nhất là ngày giao dồn | Kinh doanh; thủ kho (lập lịch chuyến); lái xe | Lịch chuyến trên bảng trắng, Excel thủ kho; 11/11 xe kín 3 chuyến, đơn lẻ dời 12/11; 30/11–04/12 cần 14,6 chuyến vs 12,5 → thuê 2 chuyến 6 tr, biết ngày 24/11, sau khi đã hứa | V12 | 11/11 thấy xe kín trước khi hứa; tuần giao dồn biết thiếu chuyến lúc hứa |

### N2 — Lãi từng đơn (✅ Lập duyệt 27/10)

| Mã | Yêu cầu con | Khi nào | Ai cần | Hiện tại → ảnh hưởng | Từ | Xong khi |
|---|---|---|---|---|---|---|
| 2.1 | **Lãi dự kiến + phụ phí hòa vốn trước khi nhận** đơn lớn/gấp, theo một mẫu cố định (vật tư, tăng ca, xe thuê, cước lô thép) | Trước khi báo giá: đơn dự án 1–2/tuần, đơn gấp vài lần/quý | Giám đốc (duyệt giá); kinh doanh (báo giá) | Đơn thường có bảng giá thành – lãi của giám đốc; đơn gấp ngoài bảng, giám đốc tự cộng trên Excel, chọn 12% theo kinh nghiệm (17/11); Đơn 3 không phụ phí −3,80 tr, hòa vốn 2,4% chưa có công thức; Đơn 2 +24,7 tr theo bảng chưa gồm cước lô thép nhỏ, xe thuê | V1 | Đơn 3 ra −3,80 tr và hòa vốn 2,4% trong một lần tính |
| 2.2 | **Vật tư xuất ghi được thuộc đơn nào** | Mỗi lần lĩnh phôi, phụ kiện buổi sáng cho đơn làm mới | Thủ kho (ghi); kế toán, giám đốc (dùng) | Phiếu lĩnh ngày ghi mã lệnh tuần, gộp nhiều mẫu, nhiều đơn → không biết Đơn 2 thực tốn bao nhiêu thép, chỉ ước theo định mức | V7 | Phiếu lĩnh ngày có dòng tách theo Đơn 2 |
| 2.3 | **Lãi thực từng đơn sau khi giao**, so với dự kiến | Sau nghiệm thu đơn lớn/gấp (Đơn 3 02/12, Đơn 2 05/12); họp tháng | Giám đốc; kế toán | Báo cáo tháng có dòng tiền, không có lãi/lỗ; lãi thật chờ MISA khóa sổ quý (quý IV → cuối 01/2027), không tách theo đơn → giám đốc không biết phụ phí 12% đã đủ chưa trước đơn gấp tiếp theo | V11 | Đơn 2 nghiệm thu 05/12 có lãi thực trong tuần |

### N3 — Nhập một lần (✅ Lập duyệt 27/10)

| Mã | Yêu cầu con | Khi nào | Ai cần | Hiện tại → ảnh hưởng | Từ | Xong khi |
|---|---|---|---|---|---|---|
| 3.1 | **Phiếu nhập/xuất, bảng công nhập một lần, tự sang MISA đúng mẫu nhập khẩu**, một bộ mã vật tư | Hàng về (thép, phụ kiện, mỗi tuần) · xuất hằng ngày · bảng công đầu tháng (03–05) | Thủ kho, hành chính (lập); kế toán (nhập MISA) | Mỗi bộ phận một kiểu Excel, kế toán chuẩn hóa rồi nhập khẩu; phiếu nhập 10/11 vào MISA 12/11 (chậm 2 ngày), 1 dòng lệch mã sửa rồi nhập lại; bảng công sửa lỗi định dạng; xuất kho vào MISA 1 lần/tháng → giữa tháng thép MISA 39.832 kg vs thực 9.325 kg; ~212 giờ/tháng nhập liệu của 4 người (Giả định G29, chưa tính lại theo cách nhập khẩu) | V5, V7 | Ngày ⑤: phiếu nhập 10/11 sang MISA không phải sửa mã |
| 3.2 | **Công nợ khách một sổ**, kinh doanh và kế toán cùng xem | Giao hàng công nợ · tiền về · giám đốc xem công nợ tuần (thứ Hai) · đối chiếu cuối tháng | Kinh doanh; kế toán; giám đốc | Kinh doanh ghi Excel lúc giao, kế toán ghi MISA lúc xuất hóa đơn/tiền về → 30/11 Đại lý E lệch 3,44 tr; báo nhau qua Zalo, cuối tháng đối chiếu vài giờ | V6 | Ngày ⑧: không còn lệch 3.435.432 đ |
| 3.3 | **Đơn mua, yêu cầu xuất có số phiếu**, tra lại được, nối với hóa đơn | Đặt mua (thứ Hai) · hàng và hóa đơn về, khớp 3 giấy · mỗi yêu cầu xuất | Kế toán; thủ kho; kinh doanh | Đơn mua là tin trong nhóm Zalo; 10/11 hóa đơn 3.956 kg vs đơn ước 3.950 kg, lệch 137.400 đ → lướt nhóm tìm đơn; tin yêu cầu xuất không số, không nối với dòng Excel | V8 | Ngày ⑤: tìm đơn mua `DH-26/1102-01` theo số |
| 3.4 | **Báo cáo tháng/quý tự tổng hợp** từ dữ liệu đã nhập | Báo cáo tháng (thứ Sáu đầu tháng sau, họp thứ Bảy) · báo cáo quý | Kế toán (lập); giám đốc (đọc) | Báo cáo quý gộp file của 5 người × 3 tháng, đếm tay sự cố, giờ dừng, giao đúng hạn, tăng ca lũy kế ≈ 1 ngày công kế toán/quý | V5 | Ngày ⑨: số sự cố, giờ dừng, giao đúng hạn ra không phải đếm tay |

### N4 — Hạn theo người (✅ Lập duyệt 27/10)

| Mã | Yêu cầu con | Khi nào | Ai cần | Hiện tại → ảnh hưởng | Từ | Xong khi |
|---|---|---|---|---|---|---|
| 4.1 | **Giờ tăng ca lũy kế từng người** (tháng, năm) từ máy chấm công; **cảnh báo trước khi duyệt phiếu tăng ca** | Mỗi lần lập phiếu tăng ca khi dồn đơn (vài lần/quý) | Quản đốc (lập); giám đốc (duyệt); hành chính (kiểm trần); thợ | 18/11 giám đốc duyệt 11:30, hành chính 14:00 mới gộp các file tháng máy chấm công cho 10 người → duyệt trước, kiểm trần sau, vượt 40 giờ/tháng, 200 giờ/năm thì sửa phiếu; trần năm gộp 12 file; vượt là vi phạm Bộ luật Lao động Điều 107 (Nguồn [50]) | V4 | Ngày ⑦: 10 người × 4 giờ biết còn trong trần trước khi giám đốc duyệt |
| ~~4.2~~ | ~~**Nhắc hạn huấn luyện an toàn lại**~~ — **bỏ khỏi phạm vi 27/10 (bước 3, Lập: cho đơn giản) → H5** | Theo chu kỳ huấn luyện từng nhóm thợ; khi có người mới | Hành chính; quản đốc | Sổ huấn luyện giấy; NV-048 huấn luyện lúc vào, hạn huấn luyện lại không ai nhắc (chu kỳ: theo hiểu biết, chưa mở văn bản — Giả định) | V4 | Ngày ⑩: NV-048 có nhắc |
| 4.3 | **Hạn báo trước, hạn thanh toán khi nghỉ việc** | Khi có đơn nghỉ (vài lần/năm) | Hành chính; kế toán; giám đốc | Đơn giấy, tính tay trên lịch: NV-041 đơn 14/10 → nghỉ 14/11 → thanh toán ≤ 14 ngày làm việc, chuyển 30/11 (4,63 tr); dễ trễ hạn (mốc 30 ngày, 14 ngày: theo hiểu biết, chưa mở văn bản) | V4 | Ngày ⑩: NV-041 ra hạn thanh toán |

### N5 — Tri thức dùng chung (✅ Lập duyệt 27/10)

| Mã | Yêu cầu con | Khi nào | Ai cần | Hiện tại → ảnh hưởng | Từ | Xong khi |
|---|---|---|---|---|---|---|
| 5.1 | **Dữ liệu chính ở chỗ chung, có phân quyền** (kế hoạch tuần, tồn kho, bản vẽ, chương trình CNC); người giữ file vắng vẫn tra được — **khi quản đốc vắng, tổ trưởng và giám đốc xem được kế hoạch tuần và số tủ đã nhập kho theo từng đơn** | Hằng ngày khi bộ phận khác cần tra · khi quản đốc, thủ kho, kỹ thuật nghỉ | Kinh doanh; giám đốc; tổ trưởng; quản đốc; thủ kho; kỹ thuật | Không máy chủ, không ổ chung; Excel kho một máy → thủ kho chụp ảnh gửi Zalo 17:15; kế hoạch tuần bản gốc ở máy quản đốc; bản vẽ, chương trình CNC ở máy kỹ thuật, chép USB → người giữ file vắng thì bộ phận khác phải chờ | V16 | Quản đốc nghỉ, tổ trưởng vẫn thấy Đơn 2 tuần này xong bao nhiêu / kế hoạch bao nhiêu |
| 5.2 | **Thợ tra tài liệu tại máy** — quy trình vận hành, an toàn, bản vẽ và thông số từng mẫu tủ; trả lời có trích nguồn, tài liệu không có thì nói không có | Thợ mới vào · quên cách làm mẫu ít làm (1K, 1T theo đơn) · ca 2 không có quản đốc · máy báo lỗi cần tra hướng dẫn hãng | Thợ (nhất là thợ mới, ca 2); tổ trưởng; kỹ thuật | Hỏi tổ trưởng, quản đốc, kỹ thuật; ca 2 gọi điện quản đốc; giám đốc tự nhận "quản đốc, kỹ thuật nghỉ là chậm" (bức tranh mục 7). **Bằng chứng yếu nhất** — kịch bản không có việc làm sai vì không tra được; lý do chính là đề tài bắt buộc chatbot; phần đắt là viết tài liệu, không phải phần mềm | đề tài + bức tranh mục 7 | Bộ 30 câu hỏi soạn trước (cuối kỳ) |

**Thứ tự phụ thuộc** (dùng ở bước 3 khi chia giai đoạn):

```
3.1 nhập một lần ──→ 2.2 vật tư gắn đơn ──→ 2.3 lãi thực từng đơn
1.1 tồn khả dụng + 1.2 kế hoạch chung (đều trừ ngay khi hứa) ──→ 2.1 lãi dự kiến (hạn ngắn tốn thêm bao nhiêu)
N4, N5: độc lập, làm song song được
```

### Đã bỏ so với bản 20/10 (không còn bằng chứng)

| Nhu cầu cũ | Lý do bỏ |
|---|---|
| Định mức đúng một bản, hao hụt 22% | Xưởng đặt thép cắt đúng khổ bằng Excel; không nặn hiện trạng |
| Đặt mua thép đúng lúc | Đặt bù = xuất tuần trước, tồn vật liệu cao có chủ đích → "Ổn" |
| Biết trước nhu cầu phôi | Xưởng đã làm |
| Biết đơn/lô đang ở khâu nào | Không có chỗ vướng làm bằng chứng; phần "sắp làm xong" nằm trong 1.1 |

### Hướng phát triển (không làm trong đồ án)

| # | Việc | Từ | Lý do |
|---|---|---|---|
| H1 | Số lô, số serial để truy lô lỗi và bảo hành | V13 | Nhẹ; Lập quyết 27/10. **Sửa 27/10 (bước 3):** "lịch sử từng máy" (V9) bỏ khỏi H1 — dữ liệu bảo trì vào hệ thống chung nên lịch sử máy tự có (`../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 3) |
| H2 | Tính cỡ phôi và lượng đặt theo kế hoạch khi nhận thêm sản phẩm khác | Bức tranh mục 7 | Chưa xảy ra |
| H3 | Chatbot hỏi tiến độ, tồn kho bằng lời (AI Agent đọc dữ liệu ERPNext — giáo trình Chương 11) | Lập nêu 27/10 | Phần dữ liệu đã có ở 1.2, 5.1; chatbot đồ án chỉ tra tài liệu (RAG) |
| H5 | Nhắc hạn huấn luyện an toàn lại, cấp bảo hộ (yêu cầu con 4.2 cũ); sổ theo dõi tai nạn lao động | V4 | Lập 27/10 (bước 3): bỏ cho đơn giản, chi tiết quá |
| H6 | Khai tăng / giảm, nộp bảo hiểm xã hội từ dữ liệu Nhân sự (nối cổng dịch vụ công BHXH) | — | Lập 27/10 (bước 3): để sau; hành chính vẫn khai tay trên cổng |
| H4 | Tự động trả lời khách trên Zalo / trang bán hàng | Lập nêu 27/10 | Không có chỗ vướng (hỏi giá qua Zalo "Ổn"); bán hàng là việc kinh doanh (chốt 20/10); bot dễ hứa trên số cũ khi N1 chưa chạy |

---

## 3. Ngân sách công nghệ thông tin và ràng buộc khác (✅ Lập duyệt 27/10)

Lập góp ý 27/10: IT thuê ngoài doanh nghiệp **không có** (sự cố mạng gọi nhà mạng, thiết bị gọi bên bán bảo hành); giá từng khoản tính lại; trần 13 tr không phải Lập chọn mà là Giả định bản 20/10 (0,5% doanh thu, Claude đặt).

### 3.1. Đang chi bao nhiêu (tính lại 27/10)

| Khoản | Trả cho ai | tr/tháng | Căn cứ |
|---|---|---|---|
| Internet cáp quang gói doanh nghiệp + SIM 4G dự phòng | Nhà mạng (FPT/Viettel) | 1,2 (1,0 + 0,2) | Giả định — gói doanh nghiệp FPT ~1 tr/tháng chỉ thấy qua kết quả tìm kiếm (07 [26]); gói gia đình thấp nhất 165–195 nghìn (tin 2026, trang bán lẻ) |
| MISA SME Enterprise, 3 người dùng | MISA | 0,76 | Nguồn [82]: 9.150.000 đ/năm ÷ 12 |
| Hóa đơn điện tử (~160 hóa đơn/tháng ≈ 1.920/năm → 2 gói 1.000) | Nhà cung cấp hóa đơn điện tử (MISA meInvoice) | 0,18 | meinvoice.vn bảng giá: gói 1.000 hóa đơn 1.050.000 đ (trang không ghi ngày) → 2,1 tr/năm ÷ 12 |
| Chữ ký số doanh nghiệp (ký hóa đơn, tờ khai thuế, bảo hiểm), gia hạn hằng năm | Nhà cung cấp chữ ký số (Viettel CA…) | 0,1 | Đại lý ketoananpha.vn: gia hạn 1 năm 1.050.000–1.276.000 đ |
| IT thuê ngoài | — | **0** | Lập 27/10: doanh nghiệp không có |
| **Cộng** | | **≈ 2,24** (0,09% doanh thu) | bản cũ 5,06 |
| Máy mua lúc đầu (11 PC kèm Office mua đứt, 2 máy in, máy chấm công) | Bên bán | 150 tr một lần | Giả định G10; NguonLuc_ChiTiet mục 2.3 |

**Đã chạy lại mô hình 27/10** (Lập yêu cầu cuối phiên): chi công nghệ thông tin 5,06 → 2,24 tr → lãi sau thuế **73,0** (cũ 70,7), tiền dư **97,4** (cũ 95,0), sau khi hết nợ 166,8 tr/tháng; bức tranh, sản phẩm, nguồn tham khảo, báo cáo tháng đã cập nhật. Bảng lãi Đơn 1–3 trong kịch bản giữ chi phí chuyển đổi cũ (lệch ≤ 0,33 tr/đơn).

### 3.2. Giám đốc muốn chi bao nhiêu (✅ Lập chọn phương án A, 27/10 — ước lượng ban đầu, sẽ đổi khi bàn với kỹ sư)

Giám đốc nói với nhóm kỹ sư được thuê:

| | Trần | Gồm những gì | Căn cứ của giám đốc |
|---|---|---|---|
| **Lần đầu** | **≤ ~190 tr** (chưa VAT) | **Trọn gói** để hệ thống chạy được: công kỹ sư (phân tích, cài đặt, cấu hình, nhập dữ liệu ban đầu, đào tạo) **+ thiết bị thêm** (máy tính bảng/màn hình ở xưởng, wifi xưởng) | ≈ 2 tháng tiền dư; trả từ tiền dư tích lũy, không đụng 500 tr tiền mặt quay vòng, không vay |
| **Mỗi tháng sau** | **≤ ~9,5 tr** (chưa VAT) | Phí đám mây (ERPNext + Frappe HR, sao lưu — Giả định ~3,5 tr) + phí duy trì, sửa lỗi, chỉnh nhỏ cho kỹ sư; chưa gồm 2,24 tr đang chi | ≈ 10% tiền dư |
| Ngoài trần | — | Tính năng lớn mới (giai đoạn 2) là dự án riêng, bàn sau khi hết nợ vay (tiền dư ~165 tr/tháng, năm sau) | bức tranh mục 6 |

**Kiểm chịu được:** 190 tr chia 36 tháng = 5,3 + 9,5 = 14,8 tr chi phí/tháng → lãi sau thuế giảm ~12,3 tr: ~73,0 → ~60,7 tr (−17%). Thước đo giám đốc tự kiểm: 14,8 tr ≈ chi phí thật một người văn phòng (hành chính 13,2 · kế toán ~16 tr) → hệ thống phải giúp gộp được việc khoảng một người, hoặc tránh được lỗ kiểu đơn gấp, thì mới hòa — so ở bước 5.
**Phương án B (không chọn):** chờ hết nợ năm sau, lần đầu ≤ ~330 tr, mỗi tháng ≤ ~16,5 tr.

### 3.3. Ràng buộc khác

| # | Ràng buộc | Nghĩa cho thiết kế | Căn cứ |
|---|---|---|---|
| R1 | Ít xáo trộn | Giữ 18 khâu "Ổn"; chỉ thay chỗ nhập hai lần và chỗ phải hỏi nhau | BoChungTu mục 4 |
| R2 | Giữ MISA | Kế toán, thuế, hóa đơn điện tử ở MISA; hệ thống mới đẩy số sang | ERPNext v16.35.0 không có hệ thống tài khoản Việt Nam, hóa đơn điện tử |
| R3 | Nhân sự – lương bằng Frappe HR | Cài thêm app Frappe HR cạnh ERPNext (Lập quyết 26/10) | GhiChu_Duyet bước 1 |
| R4 | **Không có IT** (không thuê ngoài, không ai trực) | Tự chạy, tự sao lưu; nhóm kỹ sư duy trì từ xa trong phần 9,5 tr/tháng; các file sơ đồ cũ còn ghi "IT thuê ngoài" — sửa ở bước 3 | Lập 27/10 |
| R5 | Hạ tầng hiện có | 11 PC, một mạng, Internet cáp quang + 4G; **xưởng chưa phủ wifi**; không máy chủ | bức tranh mục 5 |
| R6 | 1 cơ sở, phục vụ tới 22:00; 47 người, ~6 đơn/ngày | Quy mô nhỏ | bức tranh mục 2, 4, 5 |

---

## Chỗ còn nghi

1. Phí vận hành 3,5 tr/tháng là Giả định; Frappe HR có làm tăng phí không — kiểm ở bước 5.
2. Máy tính mua lúc đầu khấu hao 3 năm, doanh nghiệp đã chạy 4 năm — có thể đến lúc thay; chưa đưa vào ngân sách.
3. Bảng lãi Đơn 1–3 trong kịch bản tháng 11 giữ chi phí chuyển đổi 885.910 (mô hình mới 883.740) — lệch ≤ 0,33 tr/đơn, ghi ở đầu `KichBan_Thang11.md`; các file `_cu/1_HienTrang_truoc-26-10/ChiTiet/` (06, 07, 13) còn số cũ như trước.
4. Giá Internet gói doanh nghiệp, hóa đơn điện tử (trang không ghi ngày), chữ ký số (giá đại lý) chưa có báo giá chính thức.
5. Mốc pháp lý ở N4 (chu kỳ huấn luyện, 30 ngày báo trước, 14 ngày thanh toán) theo hiểu biết, chưa mở văn bản.
6. 5.2 có bằng chứng yếu nhất (giữ vì đề tài bắt buộc); 1.2 phần "hứa trùng" là rủi ro, tháng 11 chưa xảy ra.
