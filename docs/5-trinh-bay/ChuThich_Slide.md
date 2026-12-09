# Chú thích thuyết trình — dán vào phần ghi chú (notes) của từng slide

**Bản 2 (27/10/2026)** — slide 1, 3–9 rút gọn theo đúng nội dung hiển thị trên slide NotebookLM. Mỗi mục dưới đây là nội dung nói khi trình bày slide tương ứng trong `MoTa_Slide_NotebookLM.md`.
Văn phong trung tính như báo cáo. Số liệu kinh doanh của CKKLT là số mô phỏng (doanh nghiệp tự cung cấp, nhóm dựng từ số liệu ngành), nguồn và giả định ghi ở `../1-ho-so-doanh-nghiep/BucTranh_DoanhNghiep/NguonThamKhao.md`.

---

## Slide 1 — Bìa

Đề tài của nhóm 8 thuộc Chủ đề 3 — Hoạch định sản xuất và quản trị nhà xưởng thông minh, môn Cơ sở Hệ thống thông tin. Nội dung trình bày là kiến trúc hệ thống thông tin cho xưởng tủ locker CKKLT, gồm bốn phần: tổng quan doanh nghiệp; vấn đề và nhu cầu; giải pháp và phạm vi áp dụng; sơ đồ kiến trúc tổng thể.

## Slide 2 — Doanh nghiệp CKKLT: quy mô

CKKLT là doanh nghiệp giả lập do nhóm thiết kế, tên hư cấu. Nhóm xây dựng quy mô, nhân sự, sản phẩm và hoạt động kinh doanh của doanh nghiệp ở mức có thể tồn tại được trên thị trường, có tham khảo thông tin thị trường của các doanh nghiệp cùng lĩnh vực: giá và thông số sản phẩm của Hòa Phát, số liệu tài chính của Xuân Hòa. Bên cạnh đó, nhóm xây dựng 73 loại chứng từ, tức các giấy tờ và dữ liệu chưa được số hóa mà doanh nghiệp dùng để trao đổi trong hoạt động hằng ngày, kèm một kịch bản chi tiết về hoạt động của doanh nghiệp và nhà xưởng trong một tháng.

Doanh nghiệp là một xưởng gia công kim loại tấm ở Đà Nẵng, đã hoạt động bốn năm. Doanh nghiệp chỉ sản xuất tủ locker một cột bằng thép tấm, gồm bảy mẫu. Khoảng 80% sản lượng là hàng làm sẵn để bán từ kho, 20% là hàng làm theo đơn của các dự án, chủ yếu là nhà máy trong khu công nghiệp. Mỗi ngày có khoảng sáu đơn hàng, đến từ ba kênh: khách lẻ chiếm 30%, đại lý 30% và dự án 40% số tủ.

Về nhân sự, doanh nghiệp có 47 người. Sản xuất trực tiếp có 29 người, trong đó ca 1 có 22 người và ca 2 có 7 người. Văn phòng có 8 người gồm giám đốc, bốn nhân viên kinh doanh, hai kế toán và một người hành chính – nhân sự. Bộ phận hỗ trợ sản xuất có 6 người gồm quản đốc, tổ trưởng, kỹ thuật, hai người bảo trì và thủ kho. Ngoài ra có 4 người phục vụ. Doanh nghiệp không có bộ phận công nghệ thông tin; khi có sự cố, doanh nghiệp gọi nhà mạng hoặc bên bán thiết bị.

Về sản xuất, xưởng có 19 máy, chạy hai ca. Ca 1 từ 7 giờ 30 đến 16 giờ 30 chạy cả dây chuyền và ra sản phẩm hoàn chỉnh. Ca 2 từ 16 giờ 30 đến 22 giờ chỉ chạy các trạm đột, chấn, sơn và lò để chuẩn bị bán thành phẩm cho ca 1 sáng hôm sau. Năng lực của xưởng khoảng 50 tủ quy đổi mỗi ngày, sản lượng thực khoảng 52,5 tủ mỗi ngày, tương đương 1.365 tủ mỗi tháng. Trạm có tải cao nhất là hàn MIG, ở mức 92%, nghĩa là xưởng đang chạy gần hết công suất.

## Slide 3 — Vốn và thu nhập: ngành lãi mỏng

Vốn đầu tư ban đầu là 12,9 tỷ đồng, gồm 8,77 tỷ cho máy, xe và cải tạo xưởng; 2,16 tỷ là lỗ trong thời gian khởi động; 1,96 tỷ cho cọc thuê, vật tư và lương ứng trước. Nguồn vốn gồm 9,0 tỷ của chủ và 3,9 tỷ vay ngân hàng, tương đương 30%, trong 5 năm.

Mỗi tháng doanh nghiệp thu khoảng 2.614 triệu đồng từ 1.365 tủ. Sau khi trừ vật tư, nhân công, thuê mặt bằng, chi phí vận hành, khấu hao, lãi vay và thuế, lãi sau thuế khoảng 73 triệu đồng, bằng 2,8% doanh thu; tiền dư thật khoảng 97 triệu đồng.

Lãi theo từng đơn hàng tháng 11: đơn 100 tủ cho Trường THPT B lãi 6,55 triệu, tương đương 3,3%; đơn 200 tủ cho Nhà máy C với hạn một tháng lãi 24,7 triệu, tương đương 8%; đơn 24 tủ cho Đại lý E được giảm 16% lỗ 1,64 triệu, do giám đốc duyệt; đơn 80 tủ cho bệnh viện với hạn hai tuần, không thu phụ phí, lỗ 3,80 triệu.

Lãi ròng 2,8% nằm sát đầu trên của doanh nghiệp cùng ngành Xuân Hòa, dao động từ âm 2% đến dương 3%. Giá bán giảm khoảng 4% là tiền dư về không, vì vậy chi phí của hệ thống là ràng buộc thiết kế.

## Slide 4 — Doanh nghiệp đang làm việc và lưu dữ liệu thế nào

Hiện nay mỗi bộ phận lưu dữ liệu ở một nơi riêng. Thủ kho ghi nhập – xuất – tồn trên Excel ở một máy kho; người khác chỉ xem ảnh chụp gửi qua Zalo. Quản đốc giữ kế hoạch sản xuất tuần và việc từng trạm trên máy riêng và bảng trắng xưởng. Bốn nhân viên kinh doanh mỗi người một file báo giá, đơn bán và công nợ khách. Yêu cầu xuất hàng, đơn mua và tin báo tiền về được trao đổi qua nhóm Zalo. Kế toán dùng MISA cho sổ sách, thuế, hóa đơn điện tử và công nợ. Hành chính lấy giờ vào ra, tăng ca từ file Excel xuất ra từ máy chấm công. Bản vẽ và chương trình CNC nằm trên máy kỹ thuật, chép qua USB. Phiếu công đoạn, sổ giao ca và sổ bảo trì vẫn là giấy.

Doanh nghiệp có 73 loại giấy tờ, trong đó 18 khâu đang chạy ổn và 13 chỗ vướng. Doanh nghiệp không có máy chủ và không có ổ dữ liệu chung.

## Slide 5 — Vấn đề chính: dữ liệu phân tán

Từ hiện trạng trên, vấn đề gốc được xác định là dữ liệu phân tán, không tự liên kết. Đây cũng là nhận xét của giám đốc: xưởng không thiếu năng lực, mà thiếu thông tin kịp lúc.

Vấn đề gốc biểu hiện thành năm vấn đề: hứa giao hàng theo cảm tính; nhận đơn mà không biết lời hay lỗ; một số liệu phải nhập nhiều lần; hạn của từng người không ai nhắc; và thông tin nằm ở máy của một người.

Doanh nghiệp vẫn chạy được vì con người gánh phần việc này: hỏi nhau, gộp file và tính tay.

## Slide 6 — Phân rã: 5 vấn đề → 5 nhu cầu

Mỗi vấn đề được phân rã thành một nhu cầu, có bằng chứng từ kịch bản tháng 11.

Với vấn đề hứa giao theo cảm tính: khách hỏi lúc 14 giờ, gần 18 giờ sau quản đốc mới trả lời. Nhu cầu là hứa ngày giao có căn cứ, tức tự thấy tồn kho, chỗ trống trong kế hoạch và xe.

Với vấn đề không biết đơn lời hay lỗ: đơn bệnh viện không thu phụ phí bị lỗ 3,8 triệu. Nhu cầu là biết lãi từng đơn trước khi nhận và sau khi giao.

Với vấn đề số liệu nhập nhiều lần: công nợ lệch 3,4 triệu giữa Excel và MISA, và khoảng 212 giờ mỗi tháng dành cho nhập liệu. Nhu cầu là nhập một lần tại nơi phát sinh.

Với vấn đề hạn không ai nhắc: giám đốc duyệt tăng ca trước, hành chính kiểm trần 40 giờ mỗi tháng sau. Nhu cầu là tự nhắc hạn theo từng người.

Với vấn đề thông tin ở máy một người: kế hoạch tuần bản gốc chỉ có trên máy quản đốc. Nhu cầu là tri thức dùng chung, thợ tra được tại máy.

Năm nhu cầu được phân rã thành 14 yêu cầu con, kiểm lại được bằng kịch bản tháng 11. Nhu cầu nặng nhất là biết lãi từng đơn.

## Slide 7 — Giải pháp: một hệ thống thông tin dùng chung

Giải pháp là một hệ thống thông tin dùng chung, theo nguyên tắc: số liệu nhập một lần tại nơi phát sinh, lưu một chỗ, tự liên kết, ai cần thì tự xem đúng lúc.

Hệ thống có một cơ sở dữ liệu chung cho mọi bộ phận. Dữ liệu chia bốn loại: danh mục, kế hoạch, chứng từ và số tự tính. Tồn kho, công nợ, giờ tăng ca và lãi đơn được tự tính, không ai phải gõ.

Hệ thống có ba ràng buộc. Thứ nhất, giữ MISA cho sổ sách, thuế và hóa đơn điện tử vì yêu cầu pháp lý. Thứ hai, doanh nghiệp không có bộ phận IT nên thuê hạ tầng có người quản lý, kỹ sư duy trì từ xa. Thứ ba, ngân sách không quá 190 triệu đồng cho lần đầu và 9,5 triệu đồng mỗi tháng.

## Slide 8 — Phạm vi áp dụng: giữ gì, mới gì

Phần giữ lại gồm: MISA SME kèm meInvoice cho sổ sách, thuế và hóa đơn điện tử, vì ERPNext không có hệ thống tài khoản và hóa đơn điện tử Việt Nam; Zalo, mạng xã hội và điện thoại làm kênh trao đổi nội bộ, với khách và nhà cung cấp; bảng trắng xưởng và giấy ký, giấy đã ký được chụp đính kèm vào hệ thống; máy chấm công, 11 máy tính, Internet và ngân hàng điện tử.

Phần mới gồm: ERPNext cho bán hàng và công nợ, kế hoạch và sản xuất, kho và giao hàng, mua hàng và công nợ nhà cung cấp, máy và bảo trì, sản phẩm, giá thành, lãi và báo cáo; Frappe HR cho nhân sự, chấm công và lương; phần tự xây gồm kiểm trần tăng ca, đồng bộ kế toán sang MISA, chatbot tra tài liệu và khối xử lý tài liệu theo RAG; hạ tầng gồm Frappe Cloud theo hình thức thuê nền tảng, máy tính bảng và wifi ở xưởng.

Những cách làm thôi dùng gồm Excel riêng từng bộ phận, ảnh chụp tồn kho gửi Zalo, file kế hoạch trên máy quản đốc và việc gộp 12 file chấm công. Để sau gồm số lô và serial, tính phôi cho sản phẩm mới, chatbot hỏi tiến độ, tự trả lời khách, huấn luyện an toàn và khai bảo hiểm xã hội.

## Slide 9 — Sơ đồ kiến trúc tổng thể

Sơ đồ kiến trúc tổng thể gồm ba tầng. Màu thể hiện nguồn gốc: xanh dương là có sẵn trong ERPNext và Frappe HR, cam là tự xây, xanh lá là bên ngoài, xám là người dùng, vàng là hạ tầng.

Tầng 1 là người dùng: khách hàng và nhà cung cấp; máy tính văn phòng và điện thoại qua trình duyệt web; máy tính bảng ở xưởng; nhóm kỹ sư CNTT duy trì từ xa.

Tầng 2 là dịch vụ và dữ liệu. ERPNext với các khối nghiệp vụ và Frappe HR cùng ghi vào cơ sở dữ liệu chung; bên cạnh là kho tệp và kho vector. Các khối tự xây gồm trần tăng ca, chatbot hỏi đáp, xử lý tài liệu theo RAG và đồng bộ kế toán. Bên ngoài gồm kênh khách, máy chấm công, dịch vụ AI, MISA kèm meInvoice và ngân hàng điện tử. Hàng dưới là các dịch vụ nền: đăng nhập và phân quyền, thông báo và nhắc hạn, hàng đợi việc chạy nền, nhật ký thao tác, sao lưu, giám sát và email.

Tầng 3 là hạ tầng: Frappe Cloud theo hình thức thuê nền tảng; meInvoice, dịch vụ AI và email thuê dạng phần mềm; tại chỗ có cáp quang kèm 4G, wifi xưởng mới, máy tính chấm công và máy tính kế toán chạy MISA SME.
