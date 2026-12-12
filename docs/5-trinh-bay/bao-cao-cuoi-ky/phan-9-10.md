# ⑨ KẾT QUẢ ĐẠT ĐƯỢC

> **Cách đọc phần này.** Phần ⑤–⑧ đã kể hệ thống được thiết kế và dựng như thế nào. Phần ⑨ trả lời câu hỏi ngược lại:
> **dựng xong rồi thì doanh nghiệp được gì?** Ta quay về đúng 5 nhu cầu đã nêu ở slide 6, rồi đặt từng nhu cầu bên cạnh
> màn hình và con số mà ERPNext ra được. Mỗi con số ghi nguồn. Ở đây chỉ có hai loại số: **đo thật** (số đọc trên hệ thống
> khi nghiệm thu, có file ghi lại) và **giả định** (số do nhóm tự đặt, có mã G… kèm theo).

## 9.1. Nhắc lại: doanh nghiệp cần gì

Ở slide 5–6, vấn đề gốc của xưởng CKKLT là **"dữ liệu phân tán, không tự liên kết"**. Ví dụ: tồn kho nằm trong Excel trên một
máy kho, kế hoạch tuần nằm trên máy quản đốc, công nợ khách nằm trong Excel riêng của 4 người kinh doanh, còn số liệu chính thức
thì ở MISA. Vấn đề này đẻ ra 5 nhu cầu (Nguồn: `docs/1-ho-so-doanh-nghiep/NhuCau.md` mục 1):

| Nhu cầu | Một câu | Bằng chứng ở hiện trạng (kịch bản tháng 11) |
|---|---|---|
| N1 Hứa ngày giao | Kinh doanh tự thấy còn hàng, còn chỗ trong kế hoạch, còn xe, nên hứa ngày giao có căn cứ | Khách hỏi 03/11 lúc 14:00, đến 04/11 lúc 08:10 quản đốc mới trả lời (~18 giờ) |
| N2 Lãi từng đơn | Biết đơn lớn, đơn gấp lãi bao nhiêu **trước khi nhận** và **sau khi giao** | Đơn bệnh viện không tính phụ phí thì lỗ −3,80 tr; lãi thật phải chờ khóa sổ quý |
| N3 Nhập một lần | Số liệu nhập một lần ở nơi phát sinh, sang MISA và báo cáo mà không phải gộp lại | ~212 giờ/tháng nhập liệu (Giả định G29); công nợ Đại lý E lệch 3.435.432 đ |
| N4 Hạn theo người | Tự nhắc trần tăng ca, hạn nghỉ việc của từng người | Giám đốc duyệt tăng ca trước, hành chính kiểm trần sau |
| N5 Tri thức dùng chung | Dữ liệu và cách làm không nằm trong máy hay trong đầu một người; thợ tra được tại máy | Kế hoạch tuần gốc chỉ có trên máy quản đốc; bản vẽ nằm trên máy kỹ thuật |

5 nhu cầu này được chia thành **14 yêu cầu con** (bản đầu có 15, đã bỏ yêu cầu 4.2 nhắc hạn huấn luyện). Mỗi yêu cầu con có cột
"Xong khi": điều kiện để nói là đã đạt, kiểm lại được bằng kịch bản tháng 11.

## 9.2. Từng nhu cầu: trước kia thế nào, bây giờ hệ thống làm gì

Mỗi mục dưới đây có ba phần: **trước kia** (hiện trạng) → **bây giờ trên ERPNext** (màn hình, báo cáo, chứng từ) → **con số đo
được khi nghiệm thu**. Cột "Khối · người" cho biết khi thầy hỏi thì ai trong nhóm trả lời.

### N1 — Hứa ngày giao có căn cứ

**Trước kia:** kinh doanh hỏi thủ kho thì nhận về một ảnh chụp Excel của ngày hôm trước. Hỏi quản đốc còn chỗ trong kế hoạch
không thì phải chờ cả buổi. Xe còn chuyến hay không thì xem trên bảng trắng.

**Bây giờ:**

| Yêu cầu con | Màn hình trên ERPNext | Số đo được khi nghiệm thu | Khối · người |
|---|---|---|---|
| 1.1 Tồn khả dụng từng mẫu | Báo cáo **"CKKLT Tủ thiếu cho đơn"**. Báo cáo đọc tồn kho thật (`Bin`, bảng số tồn từng mặt hàng ở từng kho), trừ đi hàng đã giữ cho khách khác, cộng hàng sắp làm xong. Khi chốt đơn, hệ thống tự sinh phiếu giữ hàng `Stock Reservation Entry` | Đơn 3 (80 tủ 6N): khả dụng 22, thiếu 58 (tồn 21, khách chờ 11, làm sẵn 104, bán thường 92) | K2, K1 · Lập |
| 1.2 Kế hoạch tuần một bản chung, thấy năng lực còn trống | Báo cáo **"CKKLT Năng lực còn trống theo tuần"**: tải từng trạm theo tuần, đã trừ giờ máy dừng | Dồn làm sẵn 40 tủ 6N: tải hàn MIG tăng 216,9 phút. Máy chấn hỏng: cột Dừng máy = 680 phút | K2 · Lập; K5 · Tuấn Anh |
| 1.3 Năng lực giao hàng theo ngày (xe còn mấy chuyến) | Lịch chuyến xe `Delivery Trip` (chuyến giao hàng) + báo cáo xe còn trống | Đơn 1 xếp 5 chuyến (24 + 24 + 24 + 24 + 4); Đơn 3 thuê 2 chuyến ngoài, 2 × 3.000.000 tính vào đơn | K3 · Lập |

(Nguồn: `docs/3-module/K2-ke-hoach-san-xuat/trien-khai.md` mục 1; `K1-ban-hang/trien-khai.md` mục 1; `K3-kho-giao-hang/trien-khai.md` mục 1; `K5-may-bao-tri/trien-khai.md` mục 1.)

**Ý nghĩa:** ba con số mà người kinh doanh trước đây phải đi hỏi ba người khác nhau (thủ kho, quản đốc, lái xe) giờ nằm sẵn trên
hệ thống. Các số này tự cập nhật mỗi khi có người lưu chứng từ, không chờ ai gửi ảnh cuối ngày.

### N2 — Biết lãi từng đơn, trước khi nhận và sau khi giao

Đây là nhu cầu **nặng nhất**, cũng là điểm nhấn của bài.

**Trước kia:** với đơn gấp, giám đốc tự cộng chi phí trên Excel rồi chọn phụ phí 12% "theo kinh nghiệm". Lãi thật của từng đơn
thì không ai biết, vì sổ sách ở MISA chỉ khóa theo quý và không tách theo đơn.

**Bây giờ:**

| Yêu cầu con | Màn hình trên ERPNext | Số đo được | Khối · người |
|---|---|---|---|
| 2.1 Lãi dự kiến + phụ phí hòa vốn **trước khi nhận** | Báo giá `Quotation` có thêm các ô tự tính: lãi không phụ phí, phụ phí hòa vốn (%), phụ phí giám đốc chọn, lãi dự kiến cuối. Workflow (quy trình duyệt) **chặn giám đốc duyệt** nếu phụ phí thấp hơn mức hòa vốn mà không ghi lý do | Đơn 3: lãi không phụ phí −3.642.400 · hòa vốn 2,27% · phụ phí 12% = 19.267.200 · lãi dự kiến +15.624.800 | K1, K7 · Lập |
| 2.2 Vật tư xuất ghi được thuộc đơn nào | Phiếu lĩnh vật tư `Stock Entry` (phiếu kho nội bộ) lĩnh **theo lệnh sản xuất**, không lĩnh tự do; thành phẩm nhập kho mang mã hồ sơ đơn `PROJ-0016` | Đơn demo: phiếu lĩnh `MAT-STE-2026-00056` (thân), `…00057` (cánh); nhập 100 tủ `MAT-STE-2026-00061`, giá 1 tủ 1.487.544,50 = giá thành BOM (định mức) | K2, K3 · Lập |
| 2.3 Lãi thực từng đơn **sau khi giao**, so với dự kiến | Báo cáo **"Lãi đơn"**: doanh thu − giá vốn xuất kho − xe thuê − tăng ca − làm lại/bảo hành − 2 khoản phụ phí chi phí chung | Đơn Bệnh viện D (`PROJ-0016`): lãi thực **21.791.003,99** so với lãi dự kiến **21.790.950,50**, chênh +53,49 do làm tròn | K7 · Lập |

(Nguồn: `K1-ban-hang/trien-khai.md` mục 1 kịch bản A; `K7-san-pham-gia-thanh-lai/thiet-ke.md` dòng "Cập nhật 09/12"; `docs/4-trien-khai/KICH-BAN-DEMO.md` kịch bản 6, 8; `LUONG-TRON.md` mục 4.)

**Lưu ý về con số Đơn 3.** Hồ sơ hiện trạng (slide 3, slide 6) ghi "−3,80 tr, hòa vốn 2,4%", còn hệ thống ra "−3.642.400 · 2,27%".
Hai số không mâu thuẫn. Số cũ tính theo chi phí chuyển đổi trong kịch bản gốc (885.910 đ/tủ). Số mới tính theo giá thành đầy đủ
trong máy (1.939.530 đ/tủ), sau khi đã bóc định mức chi tiết. File thiết kế K7 ghi rõ việc cập nhật này. Khi trình bày thì
**dùng số trên hệ thống** và nói một câu về lý do đổi.

**Đọc đúng ý nghĩa của "lãi thực = lãi dự kiến".** Hai số gần như trùng nhau **không** chứng minh hệ thống tính giỏi. Chúng
trùng vì đơn demo chạy đúng kế hoạch: tăng ca đúng 40 giờ × 76.000, xe thuê đúng 6.000.000. Điều kiểm được ở đây là **chuỗi
chứng từ không làm lệch số**. Nếu xe hay tăng ca phát sinh thêm thì cột "Chênh" lớn lên đúng bằng phần đó. Ví dụ đơn `PROJ-0002`
có thêm 1 xe và 8 giờ tăng ca, chênh −3.608.000 (Nguồn: `LUONG-TRON.md` mục 4; `K7-san-pham-gia-thanh-lai/trien-khai.md` mục 1, minh họa B2).

![Giám đốc thử duyệt phụ phí 0,5% thì bị chặn](anh/2-bi-chan.png)

*Hình 9.1 — Giám đốc thử duyệt phụ phí 0,5%, thấp hơn mức hòa vốn 1,14%: hệ thống báo "Nhập 'Lý do duyệt dưới hòa vốn' nếu vẫn
muốn duyệt". Ảnh chụp từ lượt kiểm giao diện tự động 11/12, trên báo giá thử `SAL-QTN-2026-00014` mà lượt kiểm lập lại theo
đúng số của đơn demo 100 tủ rồi tự dọn. Hòa vốn 1,14% là số của đơn 100 tủ (`LUONG-TRON.md` mục 3 bước 6), khác Đơn 3 80 tủ (2,27%),
vì cùng khoản tăng ca + xe thuê được chia cho doanh thu lớn hơn.*

![Báo cáo Lãi đơn của đơn Bệnh viện D](anh/3-lai-don.png)

*Hình 9.2 — Báo cáo "Lãi đơn" mở bằng tài khoản giám đốc, lọc đơn Bệnh viện D: doanh thu 224.784.000, giá vốn xuất kho
148.754.396, xe thuê 6.000.000, tăng ca 3.040.000. Cột lãi thực nằm khuất bên phải, phải cuộn ngang mới thấy.*

### N3 — Nhập một lần ở nơi phát sinh

**Trước kia:** mỗi bộ phận có một kiểu Excel riêng, kế toán chuẩn hóa lại rồi mới nhập vào MISA. Đơn mua chỉ là một tin nhắn trong
nhóm Zalo. Công nợ khách được ghi ở hai sổ, nên hai sổ lệch nhau.

**Bây giờ:**

| Yêu cầu con | Màn hình trên ERPNext | Số đo được | Khối · người |
|---|---|---|---|
| 3.1 Phiếu nhập, xuất, bảng công nhập một lần, **tự sang MISA đúng mẫu** | 4 báo cáo xuất Excel: "CKKLT Xuất vật tư tháng cho MISA", "… Hóa đơn bán", "… Hóa đơn mua", "… Bảng lương". Mỗi báo cáo ra file đúng cột theo mẫu nhập khẩu của MISA | Tháng 11: 12 phiếu xuất vật tư, 50 dòng, tổng 111.314.556,46, 0 dòng thiếu mã MISA. Bảng lương tháng 11: 3 phiếu, thực lĩnh 29.754.745,45 | K9 · Kim (bảng lương lấy từ K6 · Tuấn Anh) |
| 3.2 Công nợ khách một sổ | Kinh doanh và kế toán cùng xem một báo cáo công nợ, chia theo tuổi nợ. Kế toán chép số hóa đơn điện tử MISA về hóa đơn bán trong ERPNext | Công nợ từng khách = Σ (nợ − có) của sổ cái `GL Entry` (bút toán sổ cái); hóa đơn đã chép số MISA thì không xuất lần hai (báo cáo về 0 dòng) | K8, K9 · Kim; K1 · Lập |
| 3.3 Đơn mua, yêu cầu xuất có số phiếu, tra lại được | Đề nghị mua → đơn mua → giám đốc duyệt bằng Workflow "CKKLT Duyệt đơn mua" → phiếu nhập → hóa đơn mua. Hóa đơn không nối với đơn mua thì máy từ chối | Thép tuần: 5.695 kg → đơn 130.415.500 + VAT → nhập 5.702 kg → hóa đơn 143.633.380; hóa đơn trùng số của nhà cung cấp bị chặn | K4, K3 · Lập |
| 3.4 Báo cáo tháng, quý tự tổng hợp | Khu làm việc **"CKKLT Tổng kết quý"**: 5 thẻ số + 24 liên kết báo cáo gom từ K1–K7 | Ảnh lúc demo: doanh thu quý 913,88 tr · 15 đơn · 16 lệnh đang chạy · 1 bảo hành mở · sửa máy 3,20 tr | K8 · Kim |

(Nguồn: `K9-dong-bo-misa/trien-khai.md` mục 1; `K8-bao-cao/trien-khai.md` mục 1; `K4-mua-hang/trien-khai.md` mục 1; ảnh `anh/B-tong-ket-quy.png`.)

![Xuất Excel cho MISA: 2 dòng](anh/4-misa-2-dong.png)
![Chạy lại báo cáo: 0 dòng](anh/4-misa-0-dong.png)

*Hình 9.3 — Báo cáo "CKKLT Xuất Excel cho MISA - Hóa đơn bán" kỳ 07–10/12. Lần đầu ra 2 dòng (tủ và phụ phí đơn gấp của Bệnh
viện D). Kế toán chép số hóa đơn MISA về rồi chạy lại thì báo cáo ra "Nothing to show" (không có gì). Nhờ vậy cùng một hóa đơn
không bị nhập vào MISA hai lần.*

![Tổng kết quý của giám đốc](anh/B-tong-ket-quy.png)

*Hình 9.4 — Khu "CKKLT Tổng kết quý" mở bằng tài khoản giám đốc. Các thẻ số đọc thẳng từ chứng từ, không ai phải gộp file.*

**Ý nghĩa:** trước kia mỗi quý có "khoảng 1 ngày công kế toán" để gộp file của 5 người × 3 tháng (Nguồn: `NhuCau.md` yêu cầu con 3.4).
Bây giờ số đã có sẵn ngay khi chứng từ được lưu. Còn ~212 giờ/tháng nhập liệu là **Giả định G29**, chưa đo lại sau khi có hệ thống.
Vì vậy không nói "tiết kiệm được X giờ".

### N4 — Tự nhắc hạn theo người

**Trước kia:** giám đốc duyệt tăng ca lúc 11:30, đến 14:00 hành chính mới gộp các file chấm công để kiểm trần. Như vậy là duyệt
trước, kiểm sau.

**Bây giờ:**

| Yêu cầu con | Màn hình trên ERPNext | Số đo được | Khối · người |
|---|---|---|---|
| 4.1 Giờ tăng ca lũy kế, **cảnh báo trước khi duyệt** | Phiếu phân ca tăng ca `Shift Assignment` có ô "Giờ tăng ca dự kiến". Khi lưu, máy kiểm trần **4 giờ/ngày, 40 giờ/tháng, 200 giờ/năm**. Báo cáo "CKKLT Tăng ca lũy kế" cho thấy mỗi người còn bao nhiêu giờ | Lập phiếu 5 giờ → bị chặn "vượt trần 4 giờ/ngày". NV-014 lũy kế 198 (minh họa) + 4 = 202 → bị chặn trần năm | K6 · Tuấn Anh |
| 4.3 Hạn báo trước, hạn thanh toán khi nghỉ việc | Thông báo tự gửi `Notification` "CKKLT Sắp đến ngày nghỉ việc" (trước 7 ngày) | **Chỉ cấu hình, chưa chạy kịch bản**: việc con K6.C9 ghi "Trình bày", chưa tạo nhân viên NV-041 vì thiếu nguồn bảo hiểm | K6 · Tuấn Anh |

(Nguồn: `K6-nhan-su/trien-khai.md` mục 1, mục 2 dòng "C1 #4, C9 #2", dòng 67, dòng 214.)

![Phiếu tăng ca 5 giờ bị chặn](anh/B-tang-ca-bi-chan.png)

*Hình 9.5 — Hành chính lập phiếu tăng ca 5 giờ cho thợ CNC 014: hệ thống báo "giờ tăng ca 5 vượt trần 4 giờ/ngày. Bớt giờ hoặc
bỏ dòng này rồi lưu lại." Bộ luật Lao động giới hạn giờ làm thêm, nên hệ thống chặn ngay lúc lập phiếu, không đợi đến lúc kiểm sau.*

### N5 — Tri thức dùng chung

**Trước kia:** không có máy chủ, không có ổ dữ liệu chung. Ai giữ file vắng mặt thì người khác phải chờ.

**Bây giờ:**

| Yêu cầu con | Màn hình trên ERPNext | Số đo được | Khối · người |
|---|---|---|---|
| 5.1 Dữ liệu chính ở chỗ chung, có phân quyền | Mọi bộ phận đăng nhập cùng một hệ thống, mỗi người thấy theo vai trò. Ví dụ tổ trưởng ghi được sản lượng nhưng không tạo được lệnh sản xuất. Tài liệu kỹ thuật mở theo quyền | Tổ trưởng mở manual máy chấn: được (200). Kinh doanh mở manual máy chấn: **bị chặn (403)** | K2 · Lập; K10 · Kim |
| 5.2 Thợ tra tài liệu tại máy, trả lời có trích nguồn | Trang tra cứu trong ERPNext (RAG: AI trả lời dựa trên tài liệu tìm được): 44 tài liệu, 648 đoạn | 122 câu hỏi thử: **119 câu đạt**. Tìm đúng tài liệu 106/106, từ chối đúng khi tài liệu không có 12/12, chặn câu ngoài quyền 4/4. Nghiệm thu trong ERPNext 23/23 | K10 · Kim |

(Nguồn: `K10-tai-lieu-rag/trien-khai.md` mục 1, mục 8.3; `K2-ke-hoach-san-xuat/trien-khai.md` mục 1 dòng "Quyền Tổ trưởng".)

**Nói trung thực về RAG:** thêm bước xếp hạng lại (reranking) **không** làm kết quả tốt lên. Trước khi thêm là 120/122, sau khi
thêm là 119/122, nằm trong mức dao động, trong khi mỗi câu chậm từ ~2 lên ~4 giây (Nguồn: `K10-tai-lieu-rag/trien-khai.md` mục 8.3).
Chi tiết ở phần 8.10.

## 9.3. Hệ thống chạy ổn định: bằng chứng bằng số

Mục 9.2 cho thấy từng chức năng làm được. Mục này trả lời câu hỏi rộng hơn: **các khối ghép với nhau có chạy trơn không, chạy
lại có ra cùng kết quả không?**

| Lần kiểm | Kiểm cái gì | Kết quả | Nguồn |
|---|---|---|---|
| Luồng trọn đơn gấp | Một đơn 100 tủ 6N đi từ báo giá → … → xuất Excel MISA, qua K1 → K9, bằng chứng từ thật. Mỗi bước so số trên máy với số tính tay | **96/96 bước khớp** | `docs/4-trien-khai/LUONG-TRON.md` mục 1, 3 |
| Nghiệm thu lại K1–K9 | Chạy lại toàn bộ kịch bản nghiệm thu của 9 khối, sau khi đã sửa các chỗ nối giữa khối | **526/528 mục khớp** (lần chạy 10/12). 2 mục lệch có từ trước, không do lần sửa này: định mức phôi 22,2 so với 22,573 kg/tủ (K2); tên đơn mua so với ngày hôm nay (K4). Sau đó K9 sửa cho khớp mẫu MISA và nghiệm thu riêng 58/58 (thay cho 46/46 trong tổng trên); **chưa chạy lại tổng K1–K9** sau lần sửa này | `LUONG-TRON.md` mục 6 điểm 8, mục 7; `K9-dong-bo-misa/trien-khai.md` |
| Kiểm giao diện tự động | Trình duyệt tự đăng nhập từng người dùng, bấm theo kịch bản demo, chụp màn hình | **52/52 bước đạt** (đọc từ `ket-qua.json`, 11/12) | `_luu-tru/kiem-giao-dien/ket-qua.json` |
| RAG trong ERPNext | Hỏi đáp qua ERPNext bằng đúng người dùng, có kiểm quyền | **23/23** | `K10-tai-lieu-rag/trien-khai.md` mục 8.3 |

**"Kịp thời" thể hiện ở đâu.** Ta không có số đo kiểu "trước kia 18 giờ, nay 5 phút", vì đây là doanh nghiệp mô phỏng, không
có người dùng thật để bấm giờ. Cái chứng minh được là **cơ chế**: mọi báo cáo ở trên đọc thẳng từ chứng từ vừa lưu (báo cáo
"Lãi đơn" chạy trong 0,012 giây theo ảnh 9.2). Vì vậy không còn bước "chờ ai gửi file" ở giữa. Còn câu "kinh doanh trả lời khách
nhanh hơn bao nhiêu" là [suy luận], chưa đo.

[Slide: 1 slide bảng 5 nhu cầu → màn hình → số (chỉ một số chính mỗi nhu cầu) · 4–5 slide ảnh 9.1–9.5, mỗi slide một ảnh và một câu ·
1 slide bảng 9.3.]

---

# ⑩ HẠN CHẾ VÀ HƯỚNG PHÁT TRIỂN

## 10.1. Hạn chế: nói trước khi thầy hỏi

Phần này viết thẳng những gì **chưa làm được** hoặc **chưa chắc**, vì thầy hay hỏi đúng vào chỗ này.

| # | Hạn chế | Vì sao | Ảnh hưởng tới kết quả ở phần ⑨ |
|---|---|---|---|
| 1 | **Doanh nghiệp và số liệu là mô phỏng** | Nhóm dựng doanh nghiệp CKKLT từ nguồn tham khảo (slide 2 ghi "doanh nghiệp mô phỏng"). Nhiều số là Giả định có mã G… | Các con số chứng minh hệ thống **tính đúng theo dữ liệu đưa vào**, không chứng minh doanh nghiệp thật sẽ lãi bao nhiêu |
| 2 | **Hệ thống chạy trên máy của nhóm (Docker), chưa đưa lên đám mây** | Kiến trúc chọn Frappe Cloud (slide 8), nhưng đồ án dựng ở máy để kiểm | Chưa kiểm tốc độ, sao lưu, chi phí thật trên Frappe Cloud. Frappe không tự sao lưu khi chạy tại máy; sao lưu thuộc phần hạ tầng [cần tra lại trước khi nói chi tiết] |
| 3 | **Luồng demo bị nén ngày** | Đơn demo chạy từ 07 đến 10/12 thay vì vài tuần như thật; dùng 100 tủ, trong khi kịch bản gốc là 80 tủ; tồn thép đủ nên luồng này không phải mua thép | Phần mua thép được kiểm ở kịch bản riêng của K4, không nằm trong luồng trọn (Nguồn: `LUONG-TRON.md` mục 6) |
| 4 | **Chưa thử nhập file vào phần mềm MISA thật** | Nhóm không có MISA. Mẫu cột lấy từ trợ giúp MISA SME 2026; mã khách, mã hàng MISA là mã thử | Mã MISA là **Giả định G-K9-3** (Nguồn: `K9-dong-bo-misa/trien-khai.md` mục 1) |
| 5 | **Một số việc con chỉ cấu hình, chưa chạy kịch bản** | Thiếu nguồn dữ liệu (ví dụ bảo hiểm của nhân viên nghỉ việc) | K6.C2 tuyển dụng (chỉ thử một bước), C9 nghỉ việc, C10 đánh giá là "Trình bày" |
| 6 | **Phiếu công đoạn chỉ ghi số lượng, không ghi giờ thật** | Lập chốt 09/12 cho đơn giản | Giá thành dùng phút định mức, chưa tự chỉnh theo giờ làm thật |
| 7 | **RAG: thiết kế ban đầu lệch chuẩn** | Khi thiết kế không đối chiếu sơ đồ RAG chuẩn. Đã sửa: giữ kho vector trong Redis, nạp tài liệu chạy nền trong ERPNext. Đã thêm xếp hạng lại nhưng không cải thiện. **Còn thiếu bước mở rộng câu hỏi (Query Augmentation)**, chưa đo ảnh hưởng | 119/122 câu đạt; còn 3 câu bị trừ vì ghi nguồn sai khuôn hoặc từ chối nhầm (câu 21, 87, 119) (Nguồn: `K10-tai-lieu-rag/trien-khai.md` mục 8.3) |
| 8 | **RAG dùng gói Gemini miễn phí** | Giới hạn 500 lượt mỗi ngày, mỗi câu hỏi tốn 2 lượt | Không chấm lại 122 câu trong ngày demo; doanh nghiệp thật cần gói trả phí [chi phí chưa tính] |
| 9 | **Chưa thử tạo mới từng bước mua hàng, sản xuất, giao hàng bằng tay trên giao diện** | Các bước này đã chạy bằng script và được kiểm lại bằng màn hình; người chưa tự bấm tạo mới từ đầu | Demo những phần này ở dạng **mở chứng từ đã có** ("Xem"), không tạo mới |

## 10.2. Hướng phát triển

Gồm những việc đã ghi từ bước nhu cầu (Nguồn: `NhuCau.md` mục 2, bảng "Hướng phát triển") và những việc phát sinh khi làm.

| # | Việc | Vì sao chưa làm |
|---|---|---|
| H1 | Số lô, số serial để truy lô lỗi và bảo hành | Nhẹ, Lập quyết bỏ khỏi phạm vi (27/10) |
| H2 | Tính cỡ phôi và lượng đặt khi nhận thêm sản phẩm khác | Chưa xảy ra ở xưởng |
| H3 | Chatbot hỏi tiến độ, tồn kho bằng lời (AI agent đọc dữ liệu ERPNext) | Chatbot đồ án chỉ tra tài liệu (RAG) |
| H4 | Tự trả lời khách trên Zalo, trang bán hàng | Hỏi giá qua Zalo đang "Ổn"; bot dễ hứa trên số cũ |
| H5 | Nhắc hạn huấn luyện an toàn, cấp bảo hộ, sổ tai nạn lao động | Bỏ cho đơn giản (27/10) |
| H6 | Khai tăng/giảm, nộp bảo hiểm xã hội từ dữ liệu nhân sự | Để sau; hành chính vẫn khai tay |
| — | RAG: thêm bước mở rộng câu hỏi (Query Augmentation), đo lại trên 122 câu | Phát hiện khi đối chiếu sơ đồ chuẩn 10/12 |
| — | Phiếu công đoạn ghi giờ thật, giá thành tự chỉnh theo giờ thật | Lập chốt 09/12 |
| — | Đưa lên Frappe Cloud, đo chi phí thật so với trần ≤ 9,5 tr/tháng | Ngoài thời gian đồ án |

[Slide: 1 slide hạn chế (chọn 4–5 dòng quan trọng: mô phỏng · chưa lên mây · chưa nhập MISA thật · RAG lệch chuẩn) · 1 slide hướng phát triển.]

## 10.3. Kết

Mạch của cả bài khép lại như sau:

```
Vấn đề gốc: dữ liệu phân tán, không tự liên kết (slide 5)
   → Giải pháp: một hệ thống dùng chung, nhập một lần, lưu một chỗ, tự liên kết (slide 7)
   → 10 khối → 67 việc con → fit-gap → dựng trên ERPNext bằng 4 mức xây (phần ⑤–⑧)
   → Dữ liệu nằm trong các bảng DocType nối nhau bằng trường liên kết (phần ⑦)
   → Một đơn gấp đi trọn từ báo giá tới lãi thật và sang MISA, 96/96 bước khớp (phần ⑨)
```

[Slide: slide cuối "Chuyển sang demo" → Phần A kịch bản demo (~10 phút); sau đó mỗi người demo phần mình khi thầy hỏi.]

---

## Chỗ còn nghi (phần ⑨⑩)

1. **Số trên thẻ Tổng kết quý thay đổi theo ngày chạy.** File `K8-bao-cao/trien-khai.md` ghi 14 đơn · 689.096.160 (trước luồng trọn).
   Kịch bản demo ghi 15 đơn · 913.880.160 (sau luồng trọn). Ảnh 9.4 khớp số sau luồng trọn. Lúc demo, **đọc số trên màn hình**.
2. **Ảnh 9.1 là báo giá thử** do lượt kiểm tự động lập lại theo số đơn demo 100 tủ (hòa vốn 1,14%) rồi dọn, không phải Đơn 3 80 tủ (2,27%).
   Lên slide thì ghi rõ "đơn 100 tủ", hoặc chụp lại khi bấm Phần A.
3. **4.3 hạn nghỉ việc** chỉ có Notification, chưa chạy kịch bản. Nếu thầy hỏi N4 thì nói 4.1 là chính.
4. **Sao lưu trên Frappe Cloud** (hạn chế 2): đã ghi "cần tra lại" từ 10/12, chưa tra.

## Tự kiểm (phần ⑨⑩)

- Đã đọc: `NhuCau.md` mục 1–2; bảng "Yêu cầu ← bằng chứng" (mục 1) của 10 file `3-module/K*/trien-khai.md`; `K6-nhan-su/trien-khai.md`
  (dòng 30, 48, 67, 214); `K7-san-pham-gia-thanh-lai/thiet-ke.md` (dòng 166–171, 292–293); `LUONG-TRON.md` mục 1, 4, 6, 7;
  `K10-tai-lieu-rag/trien-khai.md` mục 8.3; `KICH-BAN-DEMO.md` kịch bản 5, 6, 8, 9, 10; `_luu-tru/kiem-giao-dien/ket-qua.json` (đếm 52 mục `dat: True`).
- Ảnh: đã mở xem trước khi viết chú thích các ảnh `2-bi-chan`, `3-lai-don`, `B-tong-ket-quy`, `B-tang-ca-bi-chan`, `4-misa-2-dong`, `4-misa-0-dong`.
- Đo thật: mọi số trong bảng 9.2, 9.3 (lấy từ file nghiệm thu). Giả định: G29 (212 giờ), G-K9-3 (mã MISA), NV-014 198 giờ (minh họa).
- Chưa kiểm: thời gian trả lời khách sau khi có hệ thống (không có số đo, đã ghi [suy luận]).
