# Lời nói thuyết trình — slide cuối kỳ (slide 10 trở đi)

**Bản 1 (12/12/2026).** Mỗi mục là lời nói khi chiếu slide cùng số trong `MoTa_Slide_CuoiKy_NotebookLM.md`. Dán vào phần ghi chú (notes) của slide; **không đưa lên mặt slide**. Văn phong trung tính như báo cáo, giống lời nói slide 1–9 (`../ChuThich_Slide.md`).
Mỗi mục ghi **người nói**. Số liệu lấy từ báo cáo cuối kỳ (`../bao-cao-cuoi-ky/`); số "Giả định" khi nói nên giữ chữ "giả định".
Thời lượng ước: trang chính khoảng 40–45 phút nếu nói đủ, chưa tính demo. Cần rút ngắn thì nói câu **in đậm đầu mỗi mục** rồi chuyển slide.

---

## ⑤ PHÂN RÃ VÀ CHỌN VIỆC TRỌNG TÂM

### Slide 10 — Lộ trình 9 bước · Lập

**Phần trước đã dừng ở sơ đồ kiến trúc tổng thể với 10 khối. Phần này trình bày cách nhóm đi từ 10 khối đó đến một hệ thống chạy được trên ERPNext.** Quá trình gồm 9 bước: phân rã khối thành việc con; đối chiếu với những gì ERPNext có sẵn; đặt tiêu chí chấp nhận bằng kịch bản tháng 11; viết quy trình nghiệp vụ; viết quy trình trên hệ thống; vẽ luồng chứng từ; dựng; nghiệm thu; cuối cùng là học lại và làm slide. Mỗi bước có một cổng kiểm: chỉ sang bước sau khi có bằng chứng kiểm được, ví dụ script kiểm truy vết chạy ra không lỗi, hoặc số trên hệ thống khớp số tính tay.

### Slide 11 — Phân rã · Lập

**Một hệ thống cho cả xưởng quá lớn để thiết kế một lần, nên nhóm chia hai tầng: khối, rồi việc con.** Nguyên tắc dừng chia là mỗi việc con chỉ có một việc, một vai trò làm, và ra một kết quả rõ. Ví dụ "tính giá thành chuẩn" do kế toán làm, ra giá vốn một tủ; "đặt giá bán theo kênh" do giám đốc làm, ra bảng giá. Hai việc khác người làm, khác kết quả, nên tách thành hai việc con. Nếu gộp lại thì không biết ai chịu trách nhiệm con số nào, và không kiểm được việc đó xong hay chưa. Kết quả: 10 khối được chia thành 67 việc con. Khối nhiều nhất là bán hàng với 11 việc, ít nhất là báo cáo và tra cứu tài liệu, mỗi khối 4 việc.

### Slide 12 — Phân rã K1 · Lập

**Ví dụ thứ nhất là khối bán hàng và công nợ khách, gồm 11 việc con.** Bốn việc lớn nằm trên luồng đơn gấp: lập báo giá và hứa ngày giao lần đầu; duyệt báo giá đơn gấp; chốt đơn và giữ hàng, tức hứa ngày giao lần hai; và kế toán xác nhận điều kiện thanh toán trước khi cho kho xuất hàng. Bảy việc còn lại gồm giữ danh mục khách, ghi yêu cầu khách, yêu cầu xuất hàng, lập hóa đơn, ghi tiền khách trả, đối chiếu công nợ và tiếp nhận bảo hành. Những người thật làm các việc này là kinh doanh, giám đốc và kế toán.

### Slide 13 — Phân rã K2 · Lập

**Ví dụ thứ hai là khối kế hoạch và sản xuất, gồm 7 việc con.** Bốn việc chính đi theo đúng nhịp tuần của xưởng: quản đốc lập kế hoạch sản xuất tuần, gồm phần làm sẵn và phần theo đơn, có so với năng lực; ra lệnh sản xuất tuần; giao việc ngày theo từng trạm máy; và ghi sản lượng từng công đoạn. Ba việc còn lại là ghi sổ giao ca, đề nghị lĩnh vật tư theo lệnh, và báo hỏng, làm lại.

### Slide 14 — Phân rã K7 · Lập

**Ví dụ thứ ba là khối sản phẩm, giá thành và lãi đơn, gồm 5 việc con. Đây là khối trả lời nhu cầu nặng nhất: biết lãi từng đơn.** Năm việc nối nhau theo chiều tính tiền: giữ định mức vật tư của 7 mẫu tủ; tính giá thành chuẩn; đặt giá bán theo kênh; tính lãi dự kiến và phụ phí khi nhận đơn lớn, đơn gấp; và sau khi giao hàng thì tính lãi thực của từng đơn.

### Slide 15 — Tổng hợp, kiểm truy vết · Lập

**Phân rã xong phải chứng minh không sót. Nhóm dùng một script đối chiếu tự động.** Script kiểm ba điều. Thứ nhất, mỗi loại giấy tờ trong bộ 73 giấy tờ của doanh nghiệp phải thuộc một việc con: kết quả 69 giấy có việc con nhận, 4 giấy ghi rõ ngoài phạm vi, là khai và nộp bảo hiểm xã hội, huấn luyện an toàn và tai nạn lao động. Thứ hai, mỗi yêu cầu con trong 14 yêu cầu con phải có ít nhất một việc con đáp ứng: đạt 14 trên 14. Thứ ba, mọi tên DocType dùng trong thiết kế phải có thật trong mã nguồn ERPNext hoặc app của nhóm. Script chạy ra không lỗi. Phần máy không kiểm được là phép tính số liệu; phần đó kiểm tay và qua một lượt phản biện độc lập. Phân rã chi tiết của 7 khối còn lại nằm ở phụ lục.

### Slide 16 — Fit-gap · Lập

**Bước tiếp theo là đối chiếu, gọi là fit-gap: đặt việc xưởng cần làm cạnh những gì ERPNext có sẵn.** Chỗ nào ERPNext đã làm được thì dùng; chỗ nào chưa có thì phải thêm. Ví dụ, xưởng cần báo giá và ERPNext có sẵn chứng từ báo giá, nên dùng thẳng. Xưởng cần chặn tăng ca quá 40 giờ một tháng và 200 giờ một năm, nhưng Frappe HR chỉ có trần theo ngày, nên phải thêm phần kiểm. ERPNext bản 16.35.0 có 21 module với 529 DocType. Nhóm dùng 9 module, trong đó 4 module chỉ dùng một phần, và bỏ 12 module. Ví dụ bỏ module quản lý khách hàng tiềm năng, vì yêu cầu của khách đến qua Zalo được ghi thẳng thành báo giá nháp; thêm màn hình mà kinh doanh không dùng thì chỉ thêm việc. Module kế toán chỉ dùng phần hóa đơn, thu chi và công nợ; sổ sách, thuế và hóa đơn điện tử vẫn giữ ở MISA vì ERPNext không có hệ thống tài khoản Việt Nam. Frappe HR là app riêng, nhóm dùng cho nhân sự, chấm công và lương.

### Slide 17 — Bốn mức xây · Lập

**Khi phải thêm, nhóm theo thứ tự bốn mức, dùng mức thấp trước, chỉ lên mức cao khi mức thấp không đủ.** Mức một là có sẵn: chỉ nhập dữ liệu hoặc chọn tùy chọn, ví dụ bấm nút tạo đơn bán từ báo giá. Mức hai là thêm trường: thêm ô vào chứng từ có sẵn, ví dụ ô "Đơn lớn/gấp" trên báo giá. Mức ba là cấu hình: luồng duyệt, thông báo, quyền, báo cáo, ví dụ luồng duyệt báo giá đơn gấp. Mức bốn là viết mã Python trong app riêng của nhóm, ví dụ hàm tính lãi dự kiến khi lưu báo giá. Không có chỗ nào sửa mã gốc của ERPNext, vì bản cập nhật ERPNext sẽ ghi đè lên chỗ sửa.

### Slide 18 — Ba tiêu chí chọn việc trọng tâm · Lập

**Có 67 việc con nhưng thời gian bảo vệ chỉ đủ đi qua vài chuỗi việc, nên nhóm chọn 12 việc trọng tâm theo ba tiêu chí.** Một, việc đó nằm trên luồng demo: một đơn gấp đi từ báo giá đến lãi thực và sang MISA. Hai, mỗi thành viên có từ hai việc trở lên để tự trình bày được phần mình. Ba, 12 việc phải phủ đủ 5 nhu cầu của doanh nghiệp.

### Slide 19 — 12 việc trọng tâm · Lập

**Kết quả là 12 việc chia theo người.** Phần của Lập là luồng ghi nhận giao dịch của đơn gấp, gồm 6 việc: duyệt báo giá có lãi dự kiến, chốt đơn và giữ hàng, kế hoạch đến lệnh và phiếu công đoạn, mua vật tư thiếu, giao hàng ba bước duyệt, và lãi thực của đơn. Phần của Tuấn Anh là nguồn lực xưởng, gồm người và máy: tăng ca có trần, máy hỏng làm giảm năng lực, và bảng công đến bảng lương. Phần của Kim là khai thác dữ liệu: báo cáo theo nhịp họp, xuất sang MISA, và trợ lý tra cứu tài liệu. 12 việc này phủ đủ 5 nhu cầu.

---

## ⑥ QUY TRÌNH NGHIỆP VỤ VÀ TIN HỌC HÓA

### Slide 20 — Cách đọc · Lập

**Mỗi việc trọng tâm được mô tả hai lần.** Quy trình nghiệp vụ trả lời ai làm, làm gì, dùng giấy gì; phần này không phụ thuộc có máy tính hay không. Quy trình trên hệ thống trả lời bước đó lên ERPNext thì ai bấm gì, chứng từ nào, thuộc mức xây nào. Ví dụ lập báo giá: về nghiệp vụ, kinh doanh lập báo giá trên Excel rồi gửi qua Zalo; trên hệ thống, tài khoản kinh doanh mở chứng từ báo giá, chọn khách, thêm mẫu tủ, giá tự hiện theo kênh. Phần này trình bày ba cặp đại diện, phủ bốn việc trọng tâm; tám việc còn lại nằm ở phụ lục.

### Slide 21 — Báo giá đơn gấp, hôm nay · Lập

**Việc đại diện thứ nhất là duyệt báo giá đơn gấp.** Trong kịch bản tháng 11, bệnh viện D gọi đặt 80 tủ 6 ngăn, cần giao trong khoảng hai tuần. Kinh doanh hỏi quản đốc còn kịp không, quản đốc trả lời thiếu 58 tủ, phải dồn kế hoạch và tăng ca. Sau đó giám đốc cộng phụ phí khoảng 12% rồi kinh doanh gửi báo giá. Ba vấn đề: chi phí phát sinh như tăng ca, xe thuê, cước lô thép được tính tay nên hay bị sót; chưa có công thức phụ phí hòa vốn; và giám đốc chọn phụ phí theo kinh nghiệm. Nếu không thu phụ phí thì đơn này lỗ.

### Slide 22 — Báo giá đơn gấp, trên hệ thống · Lập

**Trên hệ thống, kinh doanh tick ô "Đơn lớn/gấp", nhập các chi phí phát sinh lường trước, và máy tự tính lãi khi lưu.** Với đơn demo 100 tủ, lãi trước phụ phí là âm 2.293.049,50 đồng, tức nếu không thu phụ phí thì đơn lỗ. Máy tính ra mức phụ phí hòa vốn là 1,14%. Báo giá đơn gấp được luồng duyệt đưa sang giám đốc; giám đốc nhập phụ phí chọn 12%, máy thêm một dòng phụ phí vào báo giá, lãi dự kiến cuối là 21.790.950,50 đồng. Nếu giám đốc nhập phụ phí thấp hơn mức hòa vốn mà không ghi lý do thì máy chặn, không cho duyệt. Nghĩa là giám đốc không thể vô tình nhận một đơn lỗ.

### Slide 23 — Kế hoạch và mua, hôm nay · Lập

**Việc đại diện thứ hai là chuỗi kế hoạch, lệnh sản xuất và mua vật tư, đi qua nhiều vai trò nhất.** Hiện nay kế hoạch tuần là file Excel trên máy quản đốc, gửi vào nhóm Zalo mỗi thứ Bảy. Khi có đơn gấp, kinh doanh phải hỏi quản đốc, và trong kịch bản phải chờ 2 giờ 20 phút mới có câu trả lời. Về mua hàng, đơn mua chỉ là một tin nhắn trong nhóm Zalo, giám đốc trả lời "ok" bằng lời, số đơn gõ tay, khi hóa đơn về thì khớp với đơn mua bằng mắt.

### Slide 24 — Kế hoạch và mua, trên hệ thống · Lập

**Trên hệ thống, cả chuỗi là các chứng từ nối nhau, chứng từ sau sinh ra từ chứng từ trước.** Quản đốc lập kế hoạch sản xuất gắn đơn bán; từ kế hoạch bấm tạo lệnh, máy sinh 3 lệnh: 100 tủ, 100 cụm thân và 600 cánh cửa, vì một tủ có một thân và sáu cánh. Xác nhận lệnh thì máy sinh 78 phiếu công đoạn theo từng lô. Cũng từ kế hoạch, một nút lấy vật tư cần mua: máy nhân định mức với 100 tủ rồi trừ tồn kho, ra đề nghị mua 12 dòng. Thủ kho lập đề nghị, kế toán tạo đơn mua 34.533.088 đồng, giám đốc duyệt bằng nút trên hệ thống. Hóa đơn mua thiếu đơn mua hoặc phiếu nhập thì máy chặn.

### Slide 25 — Tăng ca, hôm nay · Tuấn Anh

**Việc đại diện thứ ba là tăng ca có trần.** Theo Bộ luật Lao động 2019, điều 107, giờ làm thêm không quá 4 giờ một ngày, 40 giờ một tháng và 200 giờ một năm. Ở xưởng, quản đốc lập phiếu đề nghị tăng ca, giám đốc duyệt lúc 11 giờ 30, đến 14 giờ hành chính mới mở các file chấm công để gộp giờ của từng người và kiểm trần. Như vậy là duyệt trước, kiểm sau; muốn kiểm trần năm phải gộp 12 file tháng, và không ai kiểm chéo.

### Slide 26 — Tăng ca, trên hệ thống · Tuấn Anh

**Trên hệ thống, máy kiểm trần ngay lúc hành chính lưu phiếu, trước khi giám đốc duyệt.** Mỗi người một dòng phân ca tăng ca, có ô giờ dự kiến và ô đơn hàng. Khi lưu, máy cộng giờ của người đó trong ngày, tháng, năm; vượt trần nào thì không cho lưu và báo còn được thêm bao nhiêu giờ. Ví dụ lập phiếu 5 giờ thì bị chặn vì quá 4 giờ một ngày; một người đã có 198 giờ trong năm, thêm 4 giờ thành 202 giờ, bị chặn vì quá trần năm. Sau buổi tăng ca, máy chấm công cho ra giờ thực, và giờ thực đó tự đi vào chi phí của đơn: 10 người, mỗi người 4 giờ, đơn giá 76.000 đồng một giờ theo giả định, tổng 3.040.000 đồng.

---

## ⑦ DỮ LIỆU TẬP TRUNG TRÊN ERPNEXT

### Slide 27 — Frappe tổ chức thế nào · Lập

**Phần này trả lời câu hỏi: dữ liệu của doanh nghiệp nằm ở đâu và nối nhau thế nào.** ERPNext chạy trên khung Frappe, tổ chức theo các tầng. Ngoài cùng là bench, tức một bộ cài Frappe. Trong bench có site, mỗi site là một đơn vị dùng với một cơ sở dữ liệu riêng; CKKLT là một doanh nghiệp nên có một site. Site cài các app: frappe là khung, erpnext là nghiệp vụ doanh nghiệp, hrms là nhân sự và lương, ckklt là app nhóm tự viết. Mỗi app chia thành module, mỗi module chứa nhiều DocType. Mọi phần nhóm thêm đều nằm trong app ckklt; ERPNext và Frappe giữ nguyên.

### Slide 27a — Sơ đồ Frappe (chèn 12/12) · Lập

Sơ đồ 1 là bản đầy đủ của slide trước: tổng thể Frappe. Khối giữa "Nhiều khách thuê" là bench, tức một bộ cài. Trong bench, thư mục apps là mã dùng chung: frappe màu đỏ, erpnext màu tím, app tự viết màu xanh; thư mục sites là dữ liệu riêng của từng site, màu cam. Hàng dưới là dịch vụ nền: MariaDB, Redis, nginx. Ở CKKLT chỉ có một site ckklt.localhost với bốn app frappe, erpnext, hrms và ckklt. Nhóm không sửa mã gốc, vì bản cập nhật ERPNext sẽ ghi đè; mọi phần thêm nằm trong app ckklt.

### Slide 27b — Sơ đồ Frappe (chèn 12/12) · Lập

Sơ đồ 2 là Frappe khi vận hành, đọc theo đường đi của một yêu cầu từ trái sang phải. Trình duyệt gửi yêu cầu tới nginx, cổng vào trả thẳng tệp tĩnh và chuyển phần còn lại cho máy chủ ứng dụng Gunicorn. Gunicorn chạy mã Python của mọi app; lõi của nó là bộ máy DocType, đọc định nghĩa DocType, kiểm tra rồi ghi vào MariaDB, mỗi site một cơ sở dữ liệu. Redis là bộ đệm và hàng đợi, dữ liệu tạm, mất không ảnh hưởng dữ liệu nghiệp vụ. Worker và scheduler chạy việc nặng và việc định kỳ, ví dụ nạp tài liệu cho trợ lý tra cứu chạy nền. Tệp đính kèm như bản vẽ nằm trong kho tệp của site.

### Slide 28 — Cách truyền thống · Lập

**Để thấy DocType khác gì, trước hết nhắc lại cách làm truyền thống.** Với mỗi loại dữ liệu, ví dụ tài liệu kỹ thuật của xưởng, người lập trình phải tự viết năm thứ: câu lệnh tạo bảng trong cơ sở dữ liệu; lớp chứa dữ liệu; lớp truy cập dữ liệu, thường gọi là DAO, chứa các câu SQL thêm, đọc, sửa, xóa; lớp xử lý nghiệp vụ; và giao diện nhập kèm phần kiểm quyền. Khi nghiệp vụ thêm một ô, phải sửa cả năm chỗ.

### Slide 29 — DocType là viên gạch · Lập

**Trên Frappe, người làm chỉ khai báo một DocType, tức khuôn của một loại dữ liệu, và khung tự sinh phần còn lại.** Ví dụ DocType "Tài liệu xưởng" do nhóm tự tạo cho trợ lý tra cứu. Nhóm khai báo các trường: tiêu đề, loại tài liệu, tệp đính kèm, và ba ô liên kết tới mẫu tủ, trạm máy, công đoạn. Khi chạy lệnh đồng bộ, Frappe tự tạo bảng trong cơ sở dữ liệu, tự sinh biểu mẫu nhập, trang danh sách, cửa giao tiếp cho chương trình khác, và kiểm quyền theo khai báo: quản đốc được thêm, sửa nhưng không được xóa. Trong mã của DocType này không có dòng SQL nào; phần mã chỉ chứa nghiệp vụ riêng, ví dụ khi lưu tài liệu mới thì tự gửi đi nạp vào kho tra cứu.

### Slide 29a — Sơ đồ Frappe (chèn 12/12) · Lập

Sơ đồ 3 là chi tiết của một DocType. Ô tím trên cùng là định nghĩa, gồm 8 thẻ: trường, quyền, cách đặt tên, thiết lập, hành động, liên kết, trạng thái và trang web. Từ định nghĩa, Frappe ghép thành bản mô tả hoàn chỉnh gọi là Meta, rồi từ Meta sinh ra biểu mẫu và danh sách, REST API và báo cáo. Ô cam ở giữa là lớp Document, chỗ đọc ghi dữ liệu và chạy các hàm kiểm tra khi lưu; ô bên phải là bảng thật trong cơ sở dữ liệu. Ví dụ trên hình là đơn mua: bảng tabPurchase Order và bảng con tabPurchase Order Item. Vì vậy khi nghiệp vụ đổi, chỉ cần sửa định nghĩa DocType; bảng, biểu mẫu, API được cập nhật theo.

### Slide 30 — Ba cửa thêm, đọc, sửa, xóa · Lập

**Một bản ghi có thể được thêm, đọc, sửa, xóa qua ba cửa: giao diện, REST API cho chương trình khác gọi qua mạng, và mã Python trong app.** Ba cửa đi qua cùng một lõi, nên quyền và các hàm kiểm tra khi lưu chạy giống nhau ở cả ba. Nhờ vậy nhóm nạp dữ liệu và chạy nghiệm thu bằng REST, với đúng tài khoản từng vai trò, mà kết quả vẫn giống như người bấm trên giao diện.

### Slide 31 — Link và Table · Lập

**Các DocType nối nhau bằng hai cách.** Cách thứ nhất là ô Link, tương đương khóa ngoại: ô "khách" của đơn bán chỉ ghi mã khách, không chép địa chỉ hay mã số thuế. Sửa địa chỉ khách một chỗ thì mọi đơn trỏ tới khách đó thấy địa chỉ mới. Cách thứ hai là Table, tức bảng con: một đơn có nhiều dòng hàng, các dòng hàng nằm ở bảng riêng, mỗi dòng ghi nó thuộc đơn nào. Ví dụ đơn của bệnh viện D chạm bốn bảng: khách hàng, đơn bán, dòng hàng của đơn, và vật tư. Một dòng ở bảng đơn bán, hai dòng ở bảng dòng hàng: một dòng tủ và một dòng phụ phí.

### Slide 32 — Chuỗi chứng từ · Lập

**Từ các bảng nối nhau, một đơn gấp đi qua khoảng 15 loại chứng từ.** Báo giá sinh đơn bán; đơn bán tự mở hồ sơ lãi đơn; từ đơn bán có phiếu thu cọc, kế hoạch sản xuất, lệnh, phiếu công đoạn, đề nghị mua, đơn mua, phiếu nhập, hóa đơn mua, phiếu kho, phiếu giao hàng, hóa đơn bán và phiếu thu nốt. Chứng từ sau mang theo thông tin của chứng từ trước, người dùng không gõ lại. Điểm quan trọng là hồ sơ lãi đơn ở giữa: các chi phí như xe thuê, tăng ca đều gắn về hồ sơ này, nên lãi thực không ai phải gõ, máy cộng từ chứng từ.

### Slide 33 — Đưa lên hệ thống · Lập

**Đưa doanh nghiệp lên hệ thống gồm ba lớp, mỗi lớp một cách.** Dữ liệu nền như vật tư, 7 mẫu tủ, định mức, trạm, giá, khách, nhà cung cấp được nạp bằng script gọi REST, chạy lại được nhiều lần, cái gì đã có thì bỏ qua. Cấu hình làm trên giao diện như trường thêm, luồng duyệt, thông báo, quyền, báo cáo được xuất thành file gọi là fixtures, nằm trong app của nhóm: hiện có 56 trường thêm, 6 luồng duyệt, 10 thông báo, 25 báo cáo, 3 đoạn mã máy chủ và 121 dòng quyền thêm. Môi trường thì có một script dựng lại máy mới từ đầu. Nhờ vậy hệ thống mang sang máy khác được, không phụ thuộc máy của một người.

---

## ⑧ TRIỂN KHAI: XÂY HÀNH LANG

### Slide 34 — Khung 8 tầng · Lập

**Phần triển khai được kể như xây một ngôi nhà.** Viên gạch là một DocType. Phòng là một chứng từ nơi một vai trò làm việc, ví dụ báo giá là phòng của kinh doanh. Cửa là vai trò, quyền và luồng duyệt: ai được vào, ai được bấm. Hành lang là cơ chế nối hai phòng. Xây theo tám tầng, tầng sau cần tầng trước đã có: nền; gạch danh mục; phòng chính; logic gắn vào phòng; cửa và khóa; hành lang sang phòng sau; đóng gói để dựng lại được; và cuối cùng là đi thử cả đường đi bằng kịch bản. Thứ tự này là thứ tự phụ thuộc; thực tế nhóm dựng theo từng khối.

### Slide 35 — Ba hành lang · Lập

**Nhóm không kể hết 10 khối mà chọn ba hành lang đại diện, mỗi hành lang nối vài việc trọng tâm.** Hành lang một là báo giá đơn gấp đến đơn bán và hồ sơ lãi đơn, đại diện cho kiểu thêm trường, thêm logic tự tính và cửa duyệt có điều kiện. Hành lang hai là kế hoạch đến lệnh, đề nghị mua và đơn mua, đại diện cho kiểu dữ liệu chảy theo định mức qua nhiều vai trò. Hành lang ba là tăng ca đến chấm công và lãi đơn, đại diện cho kiểu nối hai app khác nhau; hành lang này nằm ở phụ lục.

### Slide 36 — H1 tầng gạch · Lập

**Hành lang một bắt đầu từ nền: công ty, đơn vị tính, kho.** Tầng gạch danh mục gồm trạm máy và công đoạn, rồi định mức thân, cánh, rồi định mức tủ; mẫu tủ có thêm các ô giá thành tự cập nhật từ định mức; nhóm khách lẻ, đại lý, dự án, mỗi nhóm trỏ về bảng giá niêm yết; ba quy tắc giảm giá theo kênh; mẫu thuế; và các mặt hàng dịch vụ như phụ phí đơn gấp, xe thuê. Phòng chính là báo giá có sẵn, thêm các ô chi phí phát sinh và các ô lãi chỉ đọc. Logic là hàm tính lãi chạy mỗi khi lưu báo giá, đọc giá thành từ mẫu tủ. Cửa là hai vai trò kinh doanh và giám đốc cùng luồng duyệt. Hành lang sang phòng sau là nút tạo đơn bán, mẫu thanh toán cọc 30% và 70%, giữ hàng, và hàm tự mở hồ sơ lãi đơn.

### Slide 37 — H1 đường đi · Lập

**Đây là đường đi của đơn demo qua các vai trò.** Kinh doanh lập báo giá; khi lưu, máy tính lãi và hòa vốn. Kinh doanh bấm gửi giám đốc duyệt; nút này chỉ hiện với đơn gấp. Giám đốc nhập phụ phí và bấm duyệt. Kinh doanh bấm tạo đơn bán từ báo giá, khách và dòng hàng được chép sang, rồi xác nhận đơn; máy tự mở hồ sơ lãi đơn PROJ-0016. Kế toán bấm tạo phiếu thu từ đơn để ghi tiền cọc 30%, và số tiền đã thu tự hiện ngược lại trên đơn.

### Slide 38 — H1 chỗ lắp ráp · Lập

**Có hai chỗ các phòng được lắp vào nhau trong hành lang này.** Chỗ thứ nhất là cửa duyệt có điều kiện: luồng duyệt đọc ô "Đơn lớn/gấp" của báo giá; tick thì phải qua giám đốc, không tick thì kinh doanh gửi khách thẳng. Chỗ thứ hai là khi xác nhận đơn bán, một hàm của nhóm đọc báo giá nguồn và nhóm khách: nếu là đơn gấp hoặc khách dự án thì tự tạo hồ sơ lãi đơn và ghi ngược vào đơn; đã có rồi thì bỏ qua, không tạo trùng. Nghiệm thu khối bán hàng đạt 40 trên 40 mục, khối giá thành và lãi đơn đạt 71 trên 71 mục.

### Slide 39 — H2 tầng gạch · Lập

**Hành lang hai có điểm đặc biệt: bảy phòng đều có sẵn trong ERPNext, gồm kế hoạch, lệnh, phiếu công đoạn, đề nghị mua, đơn mua, phiếu nhập và hóa đơn mua.** Phần nhóm xây chủ yếu ở tầng danh mục và tầng cửa. Danh mục gồm trạm máy với giờ làm 391 phút một ca, công đoạn bật chế độ sinh phiếu theo lô, định mức ba cấp có số tủ mỗi lô, nhà cung cấp mặc định bị khóa cho tới khi giám đốc duyệt, và giá mua. Logic gồm cài đặt lập lịch theo công suất, một đoạn mã nhỏ để xếp lịch từng phiếu theo giờ của lô, hai báo cáo tủ thiếu và năng lực còn trống, và cài đặt bắt buộc hóa đơn mua phải có đơn mua và phiếu nhập. Cửa gồm vai trò tổ trưởng mới và luồng duyệt đơn mua.

### Slide 40 — H2 đường đi · Lập

**Đường đi của hành lang hai qua năm vai trò.** Quản đốc lập kế hoạch theo đơn và xác nhận; máy gửi thông báo cho kinh doanh, thủ kho và kế toán. Quản đốc tạo lệnh từ kế hoạch; xác nhận lệnh thì máy sinh phiếu công đoạn; tổ trưởng ghi số lượng từng phiếu cuối ca. Từ kế hoạch, thủ kho lấy vật tư cần mua và lập đề nghị mua. Kế toán tạo đơn mua từ đề nghị và gửi giám đốc duyệt, có thông báo cho giám đốc. Giám đốc duyệt. Hàng về thì thủ kho lập phiếu nhập, kế toán lập hóa đơn mua từ phiếu nhập.

### Slide 41 — H2 định mức · Lập

**Sợi dây nối kế hoạch với kho và mua hàng là định mức vật tư.** Một tủ gồm một thân và sáu cánh, nên 100 tủ sinh ra lệnh 100 thân và 600 cánh. Lấy định mức nhân với 100 tủ rồi trừ tồn kho, máy ra 12 dòng cần mua; không có thép vì tồn 13.027 kg, nhiều hơn mức cần 2.257 kg. Một quyết định thiết kế đáng nói: đề nghị mua và đơn mua không gắn hồ sơ lãi đơn, vì vật tư đã vào lãi đơn qua giá vốn khi xuất kho giao hàng; gắn thêm ở chỗ mua là tính chi phí hai lần. Nghiệm thu khối sản xuất đạt 51 trên 52 mục, một mục lệch có chủ ý về định mức phôi; khối mua hàng đạt 59 trên 59.

### Slide 42 — Rút ra · Lập

**Nhìn lại cả ba hành lang, nhóm không tạo phòng mới nào; mọi chứng từ đều có sẵn trong ERPNext.** Phần nhóm xây là gạch thêm, cửa và hành lang. Hành lang có bốn loại lặp lại ở mọi nơi: ô Link, trỏ tới bản ghi khác mà không chép; nút tạo, chép chứng từ trước sang chứng từ sau; hook hoặc đoạn mã máy chủ, để máy tự làm khi có sự kiện như lưu hay xác nhận; và luồng duyệt kèm thông báo, để chuyển việc giữa người với người. Điều này khớp với thứ tự ưu tiên: có sẵn, rồi thêm trường, rồi cấu hình, cuối cùng mới viết mã.

### Slide 43 — Lãi thực so với lãi dự kiến · Lập

**Điểm cuối của các hành lang là lãi thực của đơn.** Báo cáo Lãi đơn lấy doanh thu từ hóa đơn bán, trừ giá vốn xuất kho, xe thuê, tăng ca và hai khoản phụ phí chi phí chung. Với đơn bệnh viện D, lãi thực là 21.791.003,99 đồng, lãi dự kiến lúc báo giá là 21.790.950,50 đồng, chênh 53,49 đồng do làm tròn. Hai số gần như trùng không chứng minh hệ thống tính giỏi; chúng trùng vì đơn demo chạy đúng kế hoạch. Điều kiểm được là chuỗi chứng từ không làm lệch số. Khi thực tế khác kế hoạch, ví dụ một đơn khác phát sinh thêm một chuyến xe và 8 giờ tăng ca, cột chênh lệch lớn lên đúng bằng phần phát sinh đó, âm 3.608.000 đồng.

### Slide 44 — Báo cáo theo nhịp họp và MISA · Kim

**Cùng dữ liệu đã ghi ở các hành lang, phần khai thác dữ liệu chỉ đọc, không tạo chứng từ.** Thứ nhất là báo cáo theo nhịp họp: ba khu làm việc cho họp tuần, họp tháng và tổng kết quý. Họp tuần xem công nợ theo tuổi nợ; họp tháng có năm thẻ số về công nợ, tiền thu chi và giá trị tồn; tổng kết quý có năm thẻ số và 24 báo cáo cho giám đốc. Mỗi vai trò chỉ thấy khu của mình. Thứ hai là đẩy số sang MISA: bốn báo cáo xuất Excel đúng cột mẫu nhập của MISA. MISA không tự chặn nhập trùng, nên chống trùng làm ở phía ERPNext: kế toán nhập xong thì điền ô "đã xuất", lần sau chứng từ đó không hiện nữa.

### Slide 45 — Trợ lý tra cứu, kiến trúc · Kim

**Trợ lý tra cứu tài liệu dùng kỹ thuật RAG: trước khi cho mô hình AI trả lời, hệ thống tìm các đoạn tài liệu liên quan nhất và yêu cầu mô hình chỉ trả lời dựa trên các đoạn đó, kèm nguồn.** Lý do là mô hình tự trả lời có thể bịa; ép trả lời theo tài liệu và ghi nguồn thì thợ kiểm lại được. Có hai giai đoạn. Nạp: tài liệu được trích chữ, chia thành đoạn ngắn, đổi thành vector số và lưu. Truy vấn: câu hỏi kèm vai trò người hỏi; hệ thống lọc các đoạn người đó được xem, tìm đoạn gần nghĩa nhất, xếp hạng lại, rồi đưa cho mô hình. Lọc quyền làm trước khi tìm, nên đoạn ngoài quyền không bao giờ tới tay mô hình. Không có trong tài liệu thì trả lời "không tìm thấy".

### Slide 46 — Trợ lý tra cứu, kết quả · Kim

**Kho tra cứu có 44 tài liệu, cắt thành 648 đoạn. Trên bộ 122 câu hỏi thử, 119 câu đạt.** Tìm đúng tài liệu và đúng trang 106 trên 106 câu; từ chối đúng khi tài liệu không có 12 trên 12; chặn đúng câu hỏi ngoài quyền 4 trên 4. Ví dụ tài khoản kinh doanh mở hướng dẫn vận hành máy chấn thì bị chặn, còn tổ trưởng thì mở được. Có hai điều nhóm nói thẳng. Một, bước xếp hạng lại không làm điểm tăng: trước khi thêm là 120 câu, sau khi thêm là 119, nằm trong mức dao động, mỗi câu chậm thêm khoảng 2 giây. Hai, thiết kế ban đầu chưa đối chiếu với sơ đồ RAG chuẩn trong giáo trình; phần lớn chỗ lệch đã sửa, còn thiếu bước mở rộng câu hỏi, để ở hướng phát triển.

---

## ⑨ KẾT QUẢ

### Slide 47 — Năm nhu cầu · Lập

**Quay lại 5 nhu cầu đã nêu ở phần đầu, mỗi nhu cầu có một kết quả đo được.** Hứa ngày giao: với đơn 80 tủ, báo cáo tự tính khả dụng 22 tủ, thiếu 58 tủ, trước đây phải hỏi quản đốc. Lãi từng đơn: biết lãi dự kiến trước khi nhận, và lãi thực 21.791.003,99 đồng sau khi giao. Nhập một lần: Excel cho MISA lấy thẳng từ chứng từ, xuất lần hai thì ra 0 dòng. Hạn theo người: phiếu tăng ca vượt trần bị chặn ngay khi lập. Tri thức dùng chung: thợ tra tài liệu tại chỗ, 119 trên 122 câu đạt.

### Slide 48 — Bằng chứng bằng số · Lập

**Ngoài từng chức năng, nhóm kiểm cả việc các khối ghép với nhau.** Luồng trọn một đơn gấp 100 tủ, từ báo giá đến xuất MISA, đạt 96 trên 96 bước khớp số tính tay; chạy lại lần hai không nhân đôi chứng từ. Chạy lại toàn bộ nghiệm thu chín khối đạt 526 trên 528 mục; hai mục lệch có từ trước và đã ghi lý do. Kiểm giao diện tự động, tức trình duyệt tự đăng nhập từng tài khoản và bấm theo kịch bản, đạt 52 trên 52 bước. Trợ lý tra cứu kiểm trong ERPNext đạt 23 trên 23.

### Slide 49 — Ảnh báo giá · Lập

**Đây là báo giá đơn gấp trên hệ thống, lập thử với đúng số liệu của đơn demo 100 tủ.** Ô "Đơn lớn/gấp" đã tick; bên trái là các chi phí phát sinh lường trước: tăng ca 3.040.000, xe thuê 6.000.000. Bên phải là các ô máy tự tính: giá thành đầy đủ nhân số lượng, lãi theo bảng, lãi chưa phụ phí âm 2.293.049,50, và phụ phí hòa vốn 1,14%.

### Slide 50 — Ảnh bị chặn · Lập

**Đây là lúc giám đốc thử duyệt với phụ phí 0,5%, thấp hơn mức hòa vốn 1,14%.** Hệ thống báo phải nhập lý do duyệt dưới hòa vốn nếu vẫn muốn duyệt, và không cho chuyển trạng thái.

### Slide 51 — Ảnh đơn bán · Lập

**Đây là đơn bán của bệnh viện D, tạo từ báo giá đã duyệt.** Đơn có hai dòng: 100 tủ 6 ngăn và một dòng phụ phí đơn gấp 24.084.000 đồng; tổng chưa VAT 224.784.000 đồng. Đơn đã hoàn thành và gắn hồ sơ lãi đơn PROJ-0016.

### Slide 52 — Ảnh kế hoạch · Lập

**Đây là kế hoạch sản xuất theo đơn, mở bằng tài khoản quản đốc.** Kế hoạch lấy dòng hàng từ đơn bán, sinh 3 lệnh sản xuất; thanh trên cùng cho thấy 100 tủ đã làm xong.

### Slide 53 — Ảnh lệnh thân · Lập

**Đây là lệnh sản xuất 100 cụm thân tủ, mở bằng tài khoản tổ trưởng.** Lệnh gắn đúng đơn bán của bệnh viện D, làm ở kho dở dang rồi nhập vào kho bán thành phẩm; đã làm xong 100 trên 100.

### Slide 54 — Ảnh đơn mua · Lập

**Đây là đơn mua phụ kiện cho đơn gấp, mở bằng tài khoản kế toán.** Trạng thái "đơn mua đã duyệt", tức đã qua giám đốc; thanh xanh phía trên báo biểu mẫu không sửa được do luồng duyệt. Số đơn tự sinh theo ngày.

### Slide 55 — Ảnh tăng ca bị chặn · Tuấn Anh

**Đây là lúc hành chính lập phiếu tăng ca 5 giờ cho một thợ CNC.** Hệ thống báo giờ tăng ca 5 vượt trần 4 giờ một ngày, yêu cầu bớt giờ hoặc bỏ dòng rồi lưu lại. Phiếu bị chặn ngay lúc lập, không đợi tới lúc kiểm sau.

### Slide 56 — Ảnh lãi đơn · Lập

**Đây là báo cáo Lãi đơn mở bằng tài khoản giám đốc, lọc đơn bệnh viện D.** Các cột doanh thu 224.784.000, giá vốn xuất kho, xe thuê 6.000.000, tăng ca 3.040.000 đều đọc thẳng từ chứng từ. Cột lãi thực nằm bên phải, cần cuộn ngang mới thấy.

### Slide 57 — Ảnh Excel MISA · Kim

**Đây là báo cáo xuất Excel hóa đơn bán cho MISA.** Lần đầu ra 2 dòng: tủ và phụ phí đơn gấp của bệnh viện D. Kế toán chép số hóa đơn điện tử từ MISA về rồi chạy lại thì báo cáo không còn dòng nào, nên cùng một hóa đơn không bị nhập vào MISA hai lần.

### Slide 58 — Ảnh tổng kết quý · Kim

**Đây là khu tổng kết quý mở bằng tài khoản giám đốc.** Các thẻ số như doanh thu quý, số đơn, lệnh đang chạy, bảo hành đang mở, chi phí sửa máy đều đọc thẳng từ chứng từ, không ai phải gộp file. Phía dưới là các liên kết tới báo cáo của các khối.

### Slide 59 — Chuyển sang demo · Lập

**Tiếp theo nhóm demo trực tiếp trên hệ thống, khoảng 10 phút.** Đường đi là một đơn gấp: báo giá có lãi dự kiến và giám đốc duyệt; đơn bán tự mở hồ sơ lãi đơn; báo cáo lãi thực; và xuất Excel sang MISA. Sau phần demo chung, nếu thầy hỏi khối nào thì thành viên phụ trách khối đó demo phần của mình.

---

## ⑩ HẠN CHẾ VÀ HƯỚNG PHÁT TRIỂN

### Slide 60 — Hạn chế · Lập

**Nhóm nêu trước những gì chưa làm được.** Một, doanh nghiệp và số liệu là mô phỏng; các con số chứng minh hệ thống tính đúng theo dữ liệu đưa vào, không chứng minh doanh nghiệp thật sẽ lãi bao nhiêu. Hai, hệ thống chạy trên máy của nhóm, chưa đưa lên đám mây, nên chưa kiểm tốc độ, sao lưu và chi phí thật. Ba, nhóm không có phần mềm MISA nên chưa thử nhập file thật; mẫu cột lấy từ trang trợ giúp của MISA, mã MISA là mã thử. Bốn, trợ lý tra cứu có thiết kế ban đầu lệch chuẩn, đã sửa phần lớn, còn thiếu bước mở rộng câu hỏi. Năm, phiếu công đoạn chỉ ghi số lượng, chưa ghi giờ thật, nên giá thành dùng phút định mức.

### Slide 61 — Hướng phát triển · Lập

**Các hướng phát triển.** Trợ lý hỏi tiến độ, tồn kho bằng lời, đọc thẳng dữ liệu ERPNext. Số lô, số serial để truy lô lỗi và bảo hành. Thêm bước mở rộng câu hỏi cho trợ lý tra cứu và đo lại trên cùng 122 câu. Phiếu công đoạn ghi giờ thật để giá thành tự chỉnh theo thực tế. Và đưa hệ thống lên Frappe Cloud, đo chi phí thật so với trần 9,5 triệu đồng mỗi tháng mà giám đốc đặt ra.

### Slide 62 — Kết · Lập

**Tóm lại, vấn đề gốc của xưởng là dữ liệu phân tán, không tự liên kết.** Giải pháp là một hệ thống dùng chung: nhập một lần, lưu một chỗ, tự liên kết. Nhóm chia 10 khối thành 67 việc con, đối chiếu với ERPNext và dựng bằng bốn mức xây, không sửa mã gốc. Dữ liệu nằm trong các DocType nối nhau bằng liên kết, và một đơn gấp đi trọn từ báo giá tới lãi thực và sang MISA với 96 trên 96 bước khớp. Phần trình bày của nhóm đến đây là hết. Nhóm cảm ơn thầy đã lắng nghe.

---

## PHỤ LỤC — câu nói khi mở trang phụ lục

Phụ lục chỉ mở khi thầy hỏi. Mỗi nhóm trang chỉ cần một câu dẫn, sau đó đọc theo nội dung trên trang.

- **PL-01 → PL-07 (phân rã 7 khối còn lại) · người phụ trách khối:** "Đây là phân rã khối [tên], gồm [N] việc con; vai trò thật làm là [vai trò]. Các việc nằm trên luồng demo là […]."
- **PL-08 → PL-15 (8 việc trọng tâm còn lại) · người phụ trách việc:** "Hôm nay xưởng làm việc này bằng […], vướng ở […]. Trên hệ thống, […]. Nghiệm thu khối đạt […]."
- **PL-16, PL-17 (hành lang H3) · Tuấn Anh:** "Hành lang ba nối app nhân sự với app ERPNext mà không sửa mã: phiếu tăng ca có ô trỏ tới hồ sơ lãi đơn; khi công ngày được xác nhận, một đoạn mã máy chủ tạo bảng chấm giờ gắn hồ sơ đó. Chỉ giờ thực mới vào chi phí đơn, nên không tính hai lần."
- **PL-18 → PL-24 (triển khai từng khối):** "Khối này đã cấu hình […]. Nếu nghiệp vụ đổi, ví dụ […], thì sửa ở […], [cần / không cần] viết mã."
- **PL-25 → PL-27 (dữ liệu):** "Dữ liệu chia bốn loại: danh mục, kế hoạch, chứng từ và số tự tính; số tự tính như tồn kho, công nợ, lãi đơn thì không ai gõ, máy cộng từ chứng từ."
- **PL-28 → PL-30 (trợ lý tra cứu chi tiết) · Kim:** "So với sơ đồ RAG chuẩn, hệ thống có lọc quyền trước khi tìm và có xếp hạng lại; chưa có tìm kiếm lai và mở rộng câu hỏi, lý do là […]."
- **PL-31 → PL-40 (ảnh dự phòng):** dùng khi demo trục trặc: "Phần này đã chạy và chụp lại từ hệ thống; đây là [chứng từ], kết quả của việc [số]."
