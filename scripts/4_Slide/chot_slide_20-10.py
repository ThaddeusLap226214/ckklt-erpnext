from pathlib import Path
from pptx import Presentation

GOC = Path(__file__).resolve().parents[2] / 'docs' / 'KienTrucHeThong'
VAO = GOC / '5_TrinhBay' / '1_BanChot' / 'Kiến_Trúc_Nhà_Xưởng_Thông_Minh_CKKLT_20-10.pptx'
RA = GOC / '5_TrinhBay' / '1_BanChot' / 'TrinhBay_CKKLT_20-10_Chot.pptx'
HINH = {12: GOC / '4_SoDo' / 'SoDo_TongQuan.png', 16: GOC / '4_SoDo' / 'SoDo_TrienKhai.png'}

GHI_CHU = {
2: """Bài trình bày đi theo ba câu hỏi nối tiếp nhau.

• Câu ⓪: doanh nghiệp đang vận hành thế nào — nhóm dựng dữ liệu hiện trạng trước khi nghĩ tới hệ thống.
• Câu ①: doanh nghiệp thực sự cần gì — rút ra từ chính các chỗ vướng ở hiện trạng.
• Câu ②: hệ thống giải quyết thế nào — mỗi khối trên sơ đồ phải trỏ về một nhu cầu.

Nguyên tắc xuyên suốt: khối nào không lần ngược được về một nhu cầu, nhu cầu nào không lần ngược được về một con số hiện trạng, thì bị cắt.""",
3: """Doanh nghiệp khách hàng là Công ty Cơ khí Kim loại tấm, viết tắt CKKLT. Đây là doanh nghiệp mô phỏng; số liệu được dựng theo doanh nghiệp thật cùng ngành.

• Quy mô: 49 người, gồm 18 người văn phòng và 31 người sản xuất — vẫn là doanh nghiệp nhỏ theo Nghị định 80/2021/NĐ-CP.
• Sản phẩm: tủ locker sắt sơn tĩnh điện, 10–12 mẫu cố định. Xưởng làm đều 50 tủ mỗi ngày, khoảng 1.300 tủ mỗi tháng, để tồn kho rồi bán dần.
• Vận hành: 20 máy. Ca 1 từ 7 giờ 30 đến 16 giờ 30 cho cả xưởng; ca 2 bán phần đến 22 giờ chỉ chạy các trạm đột, chấn, sơn và sấy.
• Bán hàng do bộ phận kinh doanh lo; nhóm chỉ thiết kế hệ thống hỗ trợ doanh nghiệp vận hành. Doanh nghiệp không có bộ phận IT, thuê đơn vị bên ngoài.""",
4: """Nhóm chọn một mẫu tủ đại diện là LOCKER-6N và đào thật sâu, thay vì mô tả chung chung cả 12 mẫu.

• Kích thước 378 × 450 × 1830 mm, thép tấm 0,6 mm, 6 ngăn — tham chiếu mẫu TU986 của Hòa Phát.
• Một tủ gồm 16 chi tiết tấm và 65 nếp chấn. Thân tủ hàn liền; cánh, khóa và chân lắp sau khi sơn.
• Mỗi tủ cần đúng 2 tấm thép khổ 1220 × 2440, tức 28 kg, trong đó 22% là phần hao hụt khi cắt.

Con số hao hụt 22% sẽ quay lại ở phần lợi ích: đây là chỗ hệ thống có thể giúp tiết kiệm nhiều nhất.""",
5: """Dây chuyền đi một chiều từ kho vật tư đến kho thành phẩm, số trong ngoặc là số máy ở mỗi trạm.

• Trạm tải cao nhất là cắt và hàn MIG, khoảng 92% công suất. Vì vậy xưởng làm được tối đa khoảng 54 tủ mỗi ngày.
• Ngày thường không tăng ca. Khi dồn đơn, tăng ca đúng luật — không quá 40 giờ mỗi tháng và 200 giờ mỗi năm cho mỗi người — bù thêm được tối đa khoảng 31% sản lượng trong một tháng.
• Một đơn 100 tủ: nếu có sẵn trong kho thì giao trong 2 ngày; nếu phải làm mới thì khoảng 2,8 ngày, nhờ sản xuất gối đầu — tủ trước sang công đoạn sau thì công đoạn trước làm tiếp tủ sau.""",
6: """Bảng này là bức tranh tiền của một tháng.

• Doanh thu khoảng 2,67 tỷ đồng. Riêng vật tư đã chiếm 1,51 tỷ, nhân công 722 triệu, chi phí sản xuất chung 379 triệu.
• Lãi sau thuế âm khoảng 23 triệu, tức gần hòa vốn.
• Con số này khớp thực tế: biên lãi gộp của mô hình là 14,2%, của doanh nghiệp thật Xuân Hòa là 14,6%; lãi ròng bình quân của ngành chỉ 1,7–2%.
• Doanh nghiệp vẫn sống được vì tiền mặt còn dư khoảng 70 triệu mỗi tháng nhờ khấu hao máy.

Kết luận quan trọng cho phần sau: với một doanh nghiệp lãi mỏng như vậy, chi phí hệ thống là ràng buộc thiết kế, không phải chi tiết tính sau.""",
7: """Slide này cho thấy một đơn hàng hôm nay đi qua doanh nghiệp như thế nào, khi chưa có hệ thống.

• Các khâu tô màu là khâu đang vướng: hẹn ngày giao phải gọi hỏi ba nơi; chỉ quản đốc biết đơn đang ở đâu; thủ kho nhìn đống thép để biết lúc nào cần mua; kế toán gõ lại số của kho vào MISA; xuất vật tư ghi gộp theo ngày nên không biết giá thành từng đơn; chấm công và tăng ca ghi giấy, mất 3–5 ngày mỗi tháng.
• Các khâu ký hợp đồng, giao hàng và hóa đơn đang chạy ổn với MISA, nên nhóm giữ nguyên.

Nhóm ghi rõ khâu nào ổn để tránh thổi phồng nhu cầu.""",
8: """Câu hỏi đặt ra: doanh nghiệp vẫn chạy được, vậy có cần hệ thống không?

• Doanh nghiệp chạy được vì con người gánh: quản đốc nhớ, thủ kho nhìn, kế toán gõ lại.
• Rủi ro chỉ lộ ra khi có đơn lớn gấp, người giỏi nghỉ việc, dồn đơn quá năng lực hoặc thép về trễ.
• Người lúng túng đầu tiên khi có đơn 100 tủ gấp là bộ phận kinh doanh: họ không trả lời được khách câu "có kịp không".

Vì vậy doanh nghiệp không cần một ERP đầy đủ, mà cần đúng vài việc, chi phí thấp và ít làm xáo trộn cách làm hiện tại.""",
9: """Từ các chỗ vướng ở hiện trạng, nhóm rút ra 9 nhu cầu, xếp theo mức đau. Mỗi nhu cầu đều có bằng chứng từ dữ liệu hiện trạng.

• Bốn nhu cầu mức cao: hứa ngày giao có căn cứ; biết đơn đang ở khâu nào; biết giá thành thật; đặt mua thép đúng lúc. Bốn việc này nối với nhau: muốn hứa ngày giao thì phải biết tồn kho, biết chuyền còn trống và biết khi nào thép về.
• Năm nhu cầu mức vừa: nối kho với kế toán; đưa tri thức ra khỏi đầu thợ; chấm công đến lương; kế hoạch sản xuất để tồn kho; biết trước nhu cầu phôi để mua thép cắt đúng khổ.""",
10: """Nhóm cũng ghi rõ những gì doanh nghiệp không cần.

• Bán hàng và thị trường do bộ phận kinh doanh chịu trách nhiệm. Thủ quỹ, đội kiểm tra chất lượng riêng và giao nhận không cần hệ thống riêng. Hóa đơn và thuế thì MISA đã làm tốt.
• Ràng buộc thiết kế: ngân sách CNTT khoảng 13 triệu mỗi tháng và tối đa khoảng 170 triệu đầu tư một lần, ước bằng 0,5% doanh thu — một phần tư mức lãi bình quân của ngành. Ngoài ra phải giữ MISA, ít xáo trộn, và IT do đơn vị bên ngoài quản lý.""",
11: """Từ ràng buộc chi phí, nhóm đặt bốn nguyên tắc thiết kế.

• Dùng cái có sẵn trước: ERPNext và Frappe HR đều mã nguồn mở, miễn phí, chỉ cần cấu hình.
• Giữ MISA: nhóm đã kiểm mã nguồn ERPNext bản 16, chưa có hệ thống tài khoản kế toán Việt Nam và chưa có hóa đơn điện tử.
• Chỉ tự xây dựng ba thứ: đồng bộ dữ liệu sang MISA; kiểm trần tăng ca theo Bộ luật Lao động; chatbot tra tài liệu cho thợ.
• Kênh khách 24/7 không tự làm: dùng website có sẵn của ERPNext, Zalo OA và Fanpage.""",
12: """Sơ đồ kiến trúc tổng thể đọc từ trên xuống: tầng người dùng và thiết bị; tầng dịch vụ xử lý; tầng hạ tầng.

• Màu cho biết nguồn gốc: xanh dương là có sẵn, cam là tự xây dựng, xanh lá là thuê ngoài, vàng là hạ tầng. Hình chữ nhật là khối xử lý, hình trụ là nơi lưu dữ liệu.
• Lõi ERPNext dùng chung một cơ sở dữ liệu: đơn nhập một lần ở bán hàng thì kho, sản xuất và kế toán cùng thấy.
• So với bản trình bày ngày 13/10, nhóm đã cắt khối kiểm tra chất lượng, bỏ màn hình lớn ở xưởng, bỏ website tự làm và máy chủ riêng; danh mục và tài liệu được vẽ thành nơi lưu dữ liệu; chatbot tách thành khối nạp tài liệu, khối hỏi đáp và kho vector.""",
13: """Bảng này là phần truy vết: mỗi nhu cầu do khối nào giải quyết.

• Hứa ngày giao: bán hàng nhìn cùng lúc tồn kho, kế hoạch sản xuất và thời gian chờ thép.
• Biết đơn ở khâu nào: lệnh sản xuất và phiếu công đoạn, thợ báo xong tại trạm bằng máy tính bảng.
• Giá thành thật: xuất kho gắn với lệnh sản xuất và định mức vật tư một bản.
• Đặt mua đúng lúc: mức đặt lại tự tạo yêu cầu mua.
• Các nhu cầu còn lại lần lượt do khối đồng bộ MISA, kho tài liệu kỹ thuật, bảo trì máy, chatbot, Frappe HR và kế hoạch sản xuất đảm nhận.

Khối nào không có dòng trong bảng này thì đã bị cắt khỏi sơ đồ.""",
14: """Lấy một đơn thật làm ví dụ: Trường THPT B đặt 100 tủ, so cách cũ với cách mới.

• Kinh doanh mở đơn là thấy ngay tồn kho, chuyền còn trống và thép đủ chưa, nên hứa được ngày giao tại chỗ: 2 ngày nếu lấy từ kho, khoảng 2,8 ngày nếu làm mới.
• Lệnh sản xuất tạo phiếu công đoạn tới từng trạm; thợ báo xong trên máy tính bảng; quản đốc và kinh doanh cùng thấy tiến độ.
• Vật tư xuất ra gắn với đơn, nên có giá thành của đơn; chứng từ được đẩy sang MISA.
• Khi có đơn lẻ chen ngang, hệ thống chỉ ra trạm đang bị tranh để quản đốc quyết định.""",
15: """Lợi ích đo được.

• Lớn nhất: biết trước nhu cầu phôi từng khổ cho tuần tới thì có thể mua thép cắt đúng khổ, hao hụt giảm từ 22% xuống khoảng 2%. Lãi tháng đi từ âm 23 triệu lên khoảng dương 98 triệu.
• Biết giá thành từng đơn, nên không ký phải đơn dự án lỗ mà không biết.
• Hứa ngày giao tại chỗ thay vì gọi hỏi ba nơi.
• Bỏ nhập hai lần ở kho sang MISA và ở chấm công sang lương.

Nhóm nói thật: với 10–12 mẫu cố định, Excel cũng tính được nhu cầu phôi; hệ thống làm nhanh hơn, ít sai hơn và nối thẳng sang đặt mua.""",
16: """Sơ đồ triển khai đặt kiến trúc lên máy móc và đường mạng cụ thể.

• Hệ thống chính ERPNext chạy trên Frappe Cloud; MISA AMIS dùng bản đám mây; dịch vụ AI thuê ngoài; Zalo OA và Fanpage do nền tảng bên ngoài vận hành.
• Tại nhà máy: Internet cáp quang, có 4G dự phòng; wifi phủ 8 khu dây chuyền; máy tính bảng phổ thông dùng chung theo khu thay cho 11 màn hình công nghiệp, để vừa ngân sách.
• Hệ thống phục vụ từ 7 giờ 30 đến 22 giờ, theo ca 1 và ca 2 bán phần.""",
17: """Nhóm nêu rõ các giới hạn của bài.

• Doanh nghiệp là mô phỏng, nên cách làm nội bộ như giao việc, nhập kho, chấm công là giả định của nhóm.
• Thời gian thao tác từng công đoạn là giả định; con số này quyết định trạm nút thắt và quy mô, cần bấm giờ thực tế để kiểm.
• Giá bán bình quân chưa có nguồn công khai và là biến nhạy nhất: giá thay đổi 5% thì lãi thay đổi khoảng 133 triệu mỗi tháng.
• Hai điểm kỹ thuật chưa kiểm chứng: khả năng tự trả lời của Zalo OA, và việc đặt kho vector trong cơ sở dữ liệu ERPNext.""",
18: """Tóm lại ba câu hỏi.

• ⓪ Doanh nghiệp nhỏ, lãi mỏng, đang chạy nhờ con người gánh.
• ① Bốn việc đau nhất: hứa ngày giao có căn cứ, biết đơn đang ở đâu, biết giá thành thật, mua thép đúng lúc.
• ② Hệ thống gọn: dùng ERPNext và Frappe HR có sẵn, giữ MISA, chỉ tự xây dựng ba thứ; mỗi khối đều trỏ về một nhu cầu.

Bước tiếp theo: dựng bộ chứng từ mẫu cho đơn 100 tủ và nhập vào ERPNext để demo cách cũ và cách mới.""",
}

p = Presentation(str(VAO))
for i, s in enumerate(p.slides, 1):
    if i in HINH:
        s.shapes.add_picture(str(HINH[i]), 0, 0, p.slide_width, p.slide_height)
    if i in GHI_CHU:
        s.notes_slide.notes_text_frame.text = GHI_CHU[i]
p.save(str(RA))
print('ok', RA.name)
