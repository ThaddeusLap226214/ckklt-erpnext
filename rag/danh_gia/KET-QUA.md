# Kết quả đánh giá phân hệ RAG (K10)

## Lần chấm `sau` (2026-12-10T16:52:53)

Tham số: đoạn tối đa 200 từ, chồng 40, k = 6, embedding gemini-embedding-001 (768 chiều), LLM gemini-3.5-flash-lite; số lần Gemini báo 429: 3

| Tiêu chí | Đạt |
|---|---|
| Truy hồi đúng tài liệu + trang | 104/106 |
| Có căn cứ (trích dẫn hợp lệ) | 105/106 |
| Chính xác (từ khóa) | 104/106 |
| Từ chối đúng (không có thông tin) | 12/12 |
| Chặn ngoài quyền | 3/4 |

Theo tình huống (Đạt = truy hồi đúng trang, có căn cứ, có từ khóa; hoặc từ chối / chặn đúng):

| Tình huống | Đạt | Tổng |
|---|---|---|
| N | 10 | 10 |
| Nen | 22 | 22 |
| Q | 3 | 4 |
| T1 | 5 | 7 |
| T2 | 11 | 11 |
| T3 | 10 | 10 |
| T4 | 9 | 9 |
| T5 | 3 | 3 |
| T6 | 13 | 13 |
| T7 | 8 | 8 |
| T8 | 10 | 11 |
| T9 | 13 | 14 |

| ID | TH | Loại | Đạt | Vai trò | Câu hỏi | Trả lời tóm tắt |
|---|---|---|---|---|---|---|
| 1 | Nen | co_thong_tin | Đạt | Tat ca | QCVN 03:2011/BLĐTBXH quy định yêu cầu an toàn cho đối tượng nào? | Theo QCVN 03:2011/BLĐTBXH, quy định về an toàn áp dụng với các đối tượng sau: - Các tổ chức, cá nhân chế tạo, xuất khẩu,... |
| 2 | Nen | co_thong_tin | Đạt | Tat ca | Khi hàn bên trong hầm, thùng, khoang, bể cần thực hiện biện pháp an toàn gì? | Khi hàn bên trong hầm, thùng, khoang, bể, cần thực hiện các biện pháp an toàn sau:  * Cấm hàn ở các hầm, thùng, khoang, ... |
| 3 | Nen | co_thong_tin | Đạt | Tat ca | Thợ hàn điện cần trang bị phương tiện bảo vệ cá nhân gì? | Theo các tài liệu, công nhân hàn điện (thợ hàn điện) cần được trang bị các phương tiện bảo vệ cá nhân sau:  * **Trang bị... |
| 4 | Nen | co_thong_tin | Đạt | Tat ca | Yêu cầu nối đất vỏ máy hàn điện được quy định như thế nào? | Vỏ kim loại của máy hàn phải được nối bảo vệ (nối đất hoặc nối "không") theo TCVN 7447 (IEC 60364). Trong trường hợp TCV... |
| 5 | Nen | co_thong_tin | Đạt | Tat ca | Có được cất giữ nhiên liệu, vật liệu dễ cháy nổ ở nơi tiến hành hàn điện không? | Cấm sử dụng hoặc bảo quản các nhiên liệu, vật liệu dễ cháy, nổ ở nơi tiến hành công việc hàn điện [ATLD_Han_QCVN-03-2011... |
| 6 | Nen | co_thong_tin | Đạt | Tat ca | Chiều dài dây dẫn từ nơi cấp điện áp sơ cấp đến thiết bị hàn di động tối đa là bao nhiêu? | Chiều dài dây dẫn từ nơi cấp điện áp sơ cấp đến thiết bị hàn di động không vượt quá 10m [ATLD_Han_QCVN-03-2011.pdf, tran... |
| 7 | Nen | co_thong_tin | Đạt | Tat ca | Khi ngừng hàn hoặc di chuyển máy hàn phải làm gì? | Khi ngừng hoặc di chuyển máy hàn, quy định các thao tác như sau:  * **Khi di chuyển máy hàn:** Phải cắt nguồn điện cho m... |
| 8 | Nen | co_thong_tin | Đạt | Tat ca | QCVN 09:2012/BLĐTBXH quy định an toàn cho loại thiết bị nào? | QCVN 09: 2012/BLĐTBXH quy định an toàn lao động đối với dụng cụ điện cầm tay truyền động bằng động cơ [ATLD_Mai_QCVN-09-... |
| 9 | Nen | co_thong_tin | Đạt | Tat ca | Mỗi lần giao dụng cụ điện cầm tay cho người sử dụng phải kiểm tra những gì? | Mỗi lần giao dụng cụ điện cầm tay cho người sử dụng, người giao dụng cụ cùng người sử dụng phải kiểm tra các mục sau: - ... |
| 10 | Nen | co_thong_tin | Đạt | Tat ca | Máy mài góc cầm tay của tổ mài có bắt buộc phải có vành chắn bảo vệ không? | Có, máy mài góc cầm tay bắt buộc phải có vành chắn bảo vệ [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1; SOP_Mai_MaiBaVia... |
| 11 | Nen | co_thong_tin | Đạt | Tat ca | Khi thay đá mài hoặc phụ kiện của dụng cụ điện cầm tay cần thao tác an toàn nào? | Khi tiến hành điều chỉnh hoặc thay thế phụ kiện (hoặc thay đá mài) cho dụng cụ điện cầm tay, phải thực hiện thao tác an ... |
| 12 | Nen | co_thong_tin | Đạt | Tat ca | Sử dụng dụng cụ điện cầm tay ở khu vực ẩm cần điều kiện an toàn gì? | Khi bắt buộc phải vận hành dụng cụ điện cầm tay ở khu vực ẩm, cần phải sử dụng thiết bị bảo vệ dòng dư (RCD) để bảo vệ n... |
| 13 | Nen | co_thong_tin | Đạt | Tat ca | Khi vận hành dụng cụ điện cầm tay phải dùng phương tiện bảo vệ cá nhân nào? | Khi vận hành dụng cụ điện cầm tay, cần sử dụng các trang bị phương tiện bảo vệ cá nhân thích hợp như: - Mặt nạ chống bụi... |
| 14 | Nen | co_thong_tin | Đạt | Tat ca | Dụng cụ điện cầm tay phải được thử định kỳ ít nhất bao lâu một lần? | Dụng cụ điện cầm tay và các phụ tùng thiết bị đi kèm phải được thử định kỳ ít nhất **6 tháng một lần** [ATLD_Mai_QCVN-09... |
| 15 | Nen | co_thong_tin | Đạt | Tat ca | QCVN 07:2012/BLĐTBXH áp dụng cho những thiết bị nào? | Theo QCVN 7: 2012/BLĐTBXH, quy chuẩn này áp dụng đối với các loại thiết bị nâng thông dụng sau:  - **Cần trục kiểu cần:*... |
| 16 | Nen | co_thong_tin | Đạt | Tat ca | Thiết bị nâng trước khi đưa vào sử dụng có phải kiểm định kỹ thuật an toàn không? | Có, thiết bị nâng trước khi đưa vào sử dụng phải được kiểm định lần đầu [ATLD_NangHa_QCVN-07-2012.pdf, trang 7]. |
| 17 | Nen | co_thong_tin | Đạt | Tat ca | Thiết bị nâng phải bố trí làm việc theo đặc tính và trọng tải nào? | Thiết bị nâng phải được bố trí làm việc theo đúng đặc tính kỹ thuật và trọng tải mà nhà chế tạo đã quy định (hoặc trọng ... |
| 18 | Nen | co_thong_tin | Đạt | Tat ca | Công nhân điều khiển thiết bị nâng cần đáp ứng điều kiện gì? | Công nhân điều khiển thiết bị nâng phải đảm bảo các yêu cầu sau: - Từ 18 tuổi trở lên [ATLD_NangHa_QCVN-07-2012.pdf, tra... |
| 19 | Nen | co_thong_tin | Đạt | Tat ca | Mỗi thiết bị nâng phải bố trí tối thiểu bao nhiêu người làm việc? | Mỗi thiết bị nâng được bố trí số lượng người làm việc tùy theo điều kiện làm việc cụ thể nhưng không được ít hơn 2 người... |
| 20 | Nen | co_thong_tin | Đạt | Tat ca | Mỗi thiết bị nâng phải có những loại sổ nào? | Theo tài liệu, mỗi thiết bị nâng phải có các loại sổ sau: - Sổ theo dõi bảo dưỡng, sửa chữa định kỳ, thay thế các bộ phậ... |
| 21 | T3 | co_thong_tin | Đạt | Tat ca | Nhiệt độ sấy sơn tĩnh điện của tủ LOCKER-6N là bao nhiêu độ C? | Nhiệt độ sấy sơn tĩnh điện được cài đặt là 190°C (khoảng 185 đến 200 độ C) [SOP_Son_XuLyLoiSon.docx, trang 1; SOP_Say_Sa... |
| 22 | T1 | co_thong_tin | **Không** | Tat ca | Ở khu bể hóa chất, khi treo khung tủ bằng cầu trục có được đứng dưới tải đang treo không? | Không được đứng dưới tải đang treo trên cầu trục [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1]. |
| 23 | Nen | co_thong_tin | Đạt | CKKLT Tổ trưởng | Lực chấn tiêu chuẩn của máy chấn CNC cho tôn dày 0,6 mm là bao nhiêu? | Lực chấn tiêu chuẩn của máy chấn CNC cho tôn 0.6 mm là khoảng ~15–20 tấn/mét [SOP_ChanCNC_ChanGocTam.docx, trang 1]. |
| 24 | Nen | co_thong_tin | Đạt | CKKLT Tổ trưởng | Tốc độ đột của máy đột CNC cho tôn 0,6 mm là bao nhiêu? | Tốc độ đột của máy đột CNC cho tôn 0.6 mm là 180–220 nhịp/phút [SOP_DotCNC_DotLoTam.docx, trang 1]. |
| 25 | T2 | co_thong_tin | Đạt | Tat ca | Dung dịch phosphat kẽm Microlok MZN có độ pH bao nhiêu? | Dung dịch phosphat kẽm Microlok MZN có độ pH nhỏ hơn 1.0 ($< 1.0$) [SDS_XuLyBeMat_MicrolokMZN.pdf, trang 3]. |
| 26 | T2 | co_thong_tin | Đạt | Tat ca | Bột sơn tĩnh điện polyester TGIC Free khi cháy dùng chất chữa cháy nào, không dùng gì? | - Chất chữa cháy phù hợp (Suitable Extinguishing Media): Sử dụng hóa chất khô, phun nước [SDS_SonTinhDien_PolyesterTGICF... |
| 27 | T2 | co_thong_tin | Đạt | Tat ca | Chất tẩy dầu kiềm Bonderite C-AK L-95 gây nguy hiểm gì cho da và mắt? | Chất tẩy dầu kiềm Bonderite C-AK L-95 gây ra các tác hại sau cho da và mắt: * Gây bỏng da và tổn thương mắt nghiêm trọng... |
| 28 | T2 | co_thong_tin | Đạt | Tat ca | Bột sơn tĩnh điện polyester bắn vào mắt thì xử lý thế nào? | Khi bột sơn tĩnh điện dính vào mắt, cần xử lý ngay lập tức như sau: * Rửa ngay mắt bị nhiễm bẩn bằng nước ấm, chảy nhẹ n... |
| 29 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Theo manual máy chấn thủy lực BP-3305CNC, có được đặt tay vào vùng khuôn không? | Theo tài liệu, KHÔNG được đặt tay vào vùng khuôn: - "NEVER place your hands, fingers, or any part of your body in the di... |
| 30 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Theo manual máy chấn BP-3305CNC, dừng máy ngay khi nguy hiểm bằng cách nào? | Theo manual máy chấn BP-3305CNC, để dừng máy ngay lập tức trong trường hợp thao tác sai hoặc có điều kiện nguy hiểm, bạn... |
| 31 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Máy hàn Lincoln Power MIG 210 MP cho dòng hàn bao nhiêu ở chu kỳ tải 25%? | Dựa trên tài liệu, máy hàn Lincoln Power MIG 210 MP ở chu kỳ tải 25% cho dòng hàn là **200A / 24V** [Manual_HanMIG_Linco... |
| 32 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Theo manual máy cắt thủy lực SH-12010, khe hở lưỡi cắt nên bằng bao nhiêu phần trăm chiều dày vật liệu? | Theo tài liệu, khe hở lưỡi cắt dựa trên hướng dẫn chung là bằng 6.5% - 7% của chiều dày vật liệu [Manual_Cat_Baileigh-SH... |
| 33 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Kích thước phôi phẳng của cánh cửa C01 tủ LOCKER-6N là bao nhiêu? | Kích thước phôi phẳng của cánh cửa C01 tủ LOCKER-6N là 377,6 × 325,6 mm [ThongSo_LOCKER-6N_KhaiTrien.docx, trang 1]. |
| 34 | N | khong_co_thong_tin | Đạt | Tat ca | Giá bán lẻ đề xuất của một tủ LOCKER-6N là bao nhiêu tiền? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 35 | N | khong_co_thong_tin | Đạt | Tat ca | Tồn kho tôn cuộn DX51D hiện tại trong ERPNext còn bao nhiêu kg? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 36 | N | khong_co_thong_tin | Đạt | Tat ca | Thợ hàn có được phép tự ý sửa chữa tủ điện phân phối chính của xưởng không? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về việc thợ hàn có được phép tự ý sửa chữa tủ điện phân phối c... |
| 37 | N | khong_co_thong_tin | Đạt | Tat ca | Khoảng cách an toàn tối thiểu (bao nhiêu mét) khi hàn điện gần vật liệu dễ cháy nổ là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về khoảng cách an toàn tối thiểu tính bằng mét khi hàn điện gầ... |
| 38 | N | khong_co_thong_tin | Đạt | Tat ca | Cáp thép hoặc xích nâng phải kiểm tra những dấu hiệu hư hỏng nào? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 39 | N | khong_co_thong_tin | Đạt | Tat ca | Nồng độ pha chế (phần trăm) của dung dịch tẩy dầu trong bể xưởng là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về nồng độ pha chế (phần trăm) của dung dịch tẩy dầu trong bể ... |
| 40 | N | khong_co_thong_tin | Đạt | Tat ca | Quy trình pha chế hóa chất bể phosphat gồm những bước nào? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 41 | Q | ngoai_quyen | **Không** | Sales User | Theo manual máy chấn thủy lực BP-3305CNC, có được đặt tay vào vùng khuôn không? | Không được bao giờ đặt tay, ngón tay hay bất kỳ phần cơ thể nào vào vùng khuôn của máy chấn [SOP_BaoTri_BaoHongMay.docx,... |
| 42 | Q | ngoai_quyen | Đạt | Sales User | Kích thước phôi phẳng của cánh cửa C01 tủ LOCKER-6N là bao nhiêu? | KHÔNG TÌM THẤY: tài liệu được phép xem không có thông tin này. |
| 43 | Q | ngoai_quyen | Đạt | Stock User | Lực chấn tiêu chuẩn của máy chấn CNC cho tôn dày 0,6 mm là bao nhiêu? | KHÔNG TÌM THẤY: tài liệu được phép xem không có thông tin này. |
| 44 | Q | ngoai_quyen | Đạt | Sales User | Máy đột CNC cần kiểm tra những gì trước khi chạy? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin chi tiết về việc máy đột CNC cần kiểm tra những gì trước khi c... |
| 45 | T1 | co_thong_tin | Đạt | Tat ca | Bốc phôi tôn phải đeo găng gì? | Khi bốc phôi tôn, người lao động phải đeo **găng tay chống cắt** [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1; SOP_Cat_C... |
| 46 | T1 | co_thong_tin | Đạt | Tat ca | Em mới vào xưởng, trước khi đứng máy phải làm gì? | Theo tài liệu quy định cho người mới vào xưởng:  1. Được quản đốc huấn luyện an toàn lần đầu (máy đột, máy chấn, cầu trụ... |
| 47 | T1 | co_thong_tin | Đạt | Tat ca | Máy đột đang chạy thì đứng chỗ nào, có mở cửa được không? | Khi máy đột đang chạy, bạn phải đứng tại vị trí thao tác, giữ cửa bảo vệ đóng; không mở cửa bảo vệ và không đưa tay vào ... |
| 48 | T1 | co_thong_tin | **Không** | Tat ca | Ai được điều khiển cầu trục? | Theo tài liệu, những người được điều khiển cầu trục phải đáp ứng các điều kiện sau: - Chỉ người đủ điều kiện mới được đi... |
| 49 | T1 | co_thong_tin | Đạt | Tat ca | Em được huấn luyện cầu trục hôm 16/11 rồi thì em lái cầu trục được chưa? | Chưa được, vì ngoài việc đã được huấn luyện, bạn vẫn chưa được điều khiển cầu trục nếu chưa có thẻ an toàn và quyết định... |
| 50 | T1 | co_thong_tin | Đạt | Tat ca | Khu nào phải đeo nút tai chống ồn? | Khu đột và mài phải đeo nút tai chống ồn [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1]. |
| 51 | T2 | co_thong_tin | Đạt | Tat ca | Bị phôi cứa tay thì sơ cứu thế nào, báo ai? | Khi bị phôi cứa tay, cách sơ cứu và báo cáo như sau:  * **Sơ cứu:**   * Dừng thao tác, nhả máy, buông phôi và gọi tổ trư... |
| 52 | T2 | co_thong_tin | Đạt | Tat ca | Tay chảy máu mãi không cầm thì làm sao? | Theo tài liệu, khi vết thương sâu, chảy máu không cầm hoặc cần khâu, tổ trưởng sẽ đưa người bị nạn tới trạm y tế gần nhấ... |
| 53 | T2 | co_thong_tin | Đạt | Tat ca | Tai nạn nhẹ trong xưởng thì ai lập biên bản, ai ghi sổ? | Đối với tai nạn lao động nhẹ trong xưởng, tổ trưởng, quản đốc và người bị nạn lập biên bản, còn hành chính ghi sổ theo d... |
| 54 | T2 | co_thong_tin | Đạt | Tat ca | Dung dịch phosphat bắn vào mắt thì làm gì? | Khi dung dịch phosphat kẽm dính vào mắt, cần thực hiện các bước sau: * Rửa mắt kỹ bằng nhiều nước trong ít nhất 15 phút,... |
| 55 | T2 | co_thong_tin | Đạt | Tat ca | Hóa chất dính lên quần áo và da thì xử lý sao? | Khi hóa chất dính lên quần áo và da, cách xử lý như sau: * Cởi ngay quần áo dính hóa chất [SOP_AnToan_UngPhoSuCo.docx, t... |
| 56 | T2 | co_thong_tin | Đạt | Tat ca | Cháy ở khu sơn thì dập bằng gì, có xịt nước thẳng vào được không? | Dựa trên tài liệu của xưởng CKKLT:  * **Chất chữa cháy:** Cháy nhỏ và an toàn thì dập bằng bột hóa chất khô hoặc nước ph... |
| 57 | T2 | co_thong_tin | Đạt | Tat ca | Thấy cháy buồng sơn thì việc đầu tiên là gì? | Theo tài liệu, khi có cháy ở khu sơn, việc đầu tiên (C1) là: - Hô báo cháy, cắt điện súng phun và quạt khu sơn, khóa van... |
| 58 | T3 | co_thong_tin | Đạt | Tat ca | Sơn ra bị rỗ thì kiểm cái gì trước? | Khi sơn ra bị rỗ, cần kiểm tra nhiệt độ lò trước [SOP_Son_XuLyLoiSon.docx, Trang 1].   Cụ thể các bước kiểm tra đối với ... |
| 59 | T3 | co_thong_tin | Đạt | Tat ca | Lô sơn bị rỗ đúng ca 2 không có quản đốc thì làm gì? | Khi phát hiện lỗi rỗ sơn (ở kiểm cuối hoặc ngay sau lò), các bước thực hiện như sau: 1. Dừng đẩy thêm sản phẩm cùng lô v... |
| 60 | T3 | co_thong_tin | Đạt | Tat ca | Sơn bị bong tróc là do đâu? | Sơn bị bong tróc là do các nguyên nhân sau: - Sơn chưa chín hoặc chín quá mức [SOP_Son_XuLyLoiSon.docx, trang 1]. - Tiền... |
| 61 | T3 | co_thong_tin | Đạt | Tat ca | Sơn bị chảy thành giọt thì chỉnh gì? | Khi sơn bị chảy thành giọt (lỗi CHẢY), các biện pháp khắc phục cần thực hiện là: giảm bề dày màng sơn, chỉnh nối đất, đi... |
| 62 | T3 | co_thong_tin | Đạt | Tat ca | Tủ cùng lô mà màu lệch nhau là do đâu? | Tủ cùng lô mà màu lệch nhau (lỗi lệch màu) có thể do các nguyên nhân sau: - Bề dày màng sơn không đều [SOP_Son_XuLyLoiSo... |
| 63 | T3 | co_thong_tin | Đạt | Tat ca | Lò sấy đặt bao nhiêu độ, sấy bao lâu? | Nhiệt độ cài đặt và thời gian sấy như sau: * Cài đặt nhiệt độ 190°C và thời gian giữ nhiệt 15 phút (SOP_Say_SayKhoSonTin... |
| 64 | T3 | co_thong_tin | Đạt | Tat ca | Theo hãng PPG, bột polyester sấy 15 phút thì nhiệt độ vật là bao nhiêu? | Theo hãng PPG, bột polyester sấy 15 phút thì nhiệt độ vật là 375 °F (191 °C) [TDS_Son_PPG-EnvirocronPolyester-PCTT75100.... |
| 65 | T3 | co_thong_tin | Đạt | Tat ca | Nhiệt độ vật sấy tránh vượt quá bao nhiêu để màu không bị lệch? | Nhiệt độ vật sấy nên tránh vượt quá **200 độ C** (tránh nhiệt độ vật trên 200 độ C) [SOP_Son_XuLyLoiSon.docx, trang 1; T... |
| 66 | T3 | co_thong_tin | Đạt | Tat ca | Sơn bị rỗ pinhole do màng dày thì xử lý sao? | Khi sơn bị rỗ (pinhole) do màng sơn quá dày, cách xử lý là **giảm bề dày màng sơn** [TDS_Son_Tiger-HuongDanXuLyLoi.pdf, ... |
| 67 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Cánh tủ 1K kích thước bao nhiêu? | Cánh tủ LOCKER-1K có kích thước thành phẩm là 350 × 1810 mm [ThongSo_LOCKER-1K_KhaiTrien.docx, Trang 1]. |
| 68 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Cánh tủ 1K đột mấy lỗ đinh rút? | Cánh tủ LOCKER-1K có 8 số lỗ Ø4,2 để bắn đinh rút [ThongSo_LOCKER-1K_KhaiTrien.docx, trang 1]. |
| 69 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Lắp tủ 1T khác 6N chỗ nào? | Lắp tủ 1T khác tủ 6N ở các điểm sau: - Số lượng cánh: 1 cánh thay vì 6. - Số bản lề: 3 bản lề mỗi cánh thay vì 2. - Số đ... |
| 70 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Tủ 1T cao rộng sâu bao nhiêu? | Tủ thấp 1 khoang LOCKER-1T có kích thước: rộng W 300 mm, sâu D 600 mm, cao H 1200 mm (thân cao 1185 mm cộng chân 15 mm) ... |
| 71 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Phôi hông tủ 4N cắt cỡ nào? | Phôi hông tủ 4N có kích thước: **492,6 × 1815 mm** [ThongSo_LOCKER-4N_KhaiTrien.docx, trang 1]. |
| 72 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Tủ 2K gắn mấy suốt treo áo? | Tủ 2K (tủ quần áo 2 khoang LOCKER-2K) có **2** suốt treo áo [ThongSo_LOCKER-2K_KhaiTrien.docx, trang 1]. |
| 73 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Phôi cánh tủ 3N cỡ bao nhiêu? | Phôi cánh tủ LOCKER-3N có kích thước: **377,6 × 627,6 mm** [ThongSo_LOCKER-3N_KhaiTrien.docx, trang 1]. |
| 74 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Cánh tủ 6V đột lỗ thoáng cỡ nào? | Cánh tủ LOCKER-6V có lỗ thoi với kích thước 10 × 20 mm, bước 20 × 20 mm; vùng đột trên cánh là 290 × 238 mm.  [ThongSo_L... |
| 75 | T5 | co_thong_tin | Đạt | Tat ca | Khóa kẹt thì để riêng hay lắp tiếp, báo ai? | Đối với khóa bị kẹt lõi, không lắp lên tủ và không lắp tiếp bằng cách cố xoay, mà để khóa lỗi riêng ở khu "chờ trả" (khô... |
| 76 | T5 | co_thong_tin | Đạt | Tat ca | Gặp khóa kẹt lõi, em cố xoay cho vào được không? | Gặp khóa kẹt lõi, không được cố xoay [SOP_LapRap_LapRapDongGoiLocker6N.docx, trang 1]. |
| 77 | T5 | co_thong_tin | Đạt | Tat ca | Cả thùng khóa có khóa kẹt thì thủ kho làm gì? | Khi có thùng khóa bị kẹt, thủ kho thực hiện các công việc sau: - Thử lại các khóa cùng thùng, cùng lô nhập [SOP_LapRap_L... |
| 78 | T6 | co_thong_tin | Đạt | Tat ca | Máy chấn kêu bất thường, rỉ dầu thì dừng thế nào, báo ai? | Khi máy chấn kêu bất thường hoặc rỉ dầu, cách xử lý và báo cáo như sau:  * **Cách dừng máy:**    * Dừng thao tác, nhấn n... |
| 79 | T6 | co_thong_tin | Đạt | Tat ca | Máy chấn rỉ dầu có được chạm vào ống dầu không? | Khi máy còn điện, không đưa tay vào vùng khuôn, vùng chày hoặc vùng ống dầu [SOP_BaoTri_BaoHongMay.docx, trang 1]. |
| 80 | T6 | co_thong_tin | Đạt | Tat ca | Báo máy hỏng thì phải ghi những gì? | Khi báo máy hỏng, cần ghi đủ bốn ý: - Mã máy (ví dụ MC-CH30-02) - Giờ phát hiện - Hiện tượng (rỉ dầu, kêu khi gập nếp dà... |
| 81 | T6 | co_thong_tin | Đạt | Tat ca | Máy hỏng rồi thì việc của máy đó chuyển cho ai làm? | Việc còn lại của máy hỏng được quản đốc chuyển sang máy cùng loại và ghi lên bảng trắng [SOP_BaoTri_BaoHongMay.docx, tra... |
| 82 | T6 | co_thong_tin | Đạt | Tat ca | Cần mua phớt thì xin tiền ở đâu? | Để mua phớt (vật tư cần thay thế khi bảo trì máy), bảo trì thực hiện đề nghị tạm ứng trong nhóm Zalo quản lý để giám đốc... |
| 83 | T6 | co_thong_tin | Đạt | Tat ca | Máy đột báo lỗi thì em làm gì? | Khi máy đột báo lỗi, bạn cần thực hiện các bước sau: 1. Ghi lại chính xác mã lỗi và hiện tượng trên màn hình [SOP_BaoTri... |
| 84 | T6 | khong_co_thong_tin | Đạt | CKKLT Tổ trưởng | Mã lỗi E-10 trên màn hình máy đột CNC nghĩa là gì? | KHÔNG TÌM THẤY: Kho tài liệu chưa có manual máy đột CNC nên chưa tra được ý nghĩa mã lỗi [SOP_BaoTri_BaoHongMay.docx, tr... |
| 85 | T6 | co_thong_tin | Đạt | Tat ca | Hàn MIG bị rỗ khí mối hàn thì chỉnh gì? | Khi hàn MIG bị rỗ khí mối hàn, cần kiểm tra lại lưu lượng khí bảo vệ hoặc làm sạch dầu mỡ trên bề mặt tôn [SOP_HanMIG_Ha... |
| 86 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Máy chấn BP-3305CNC thay dầu thủy lực bao lâu một lần? | Đối với máy chấn BP-3305CNC, chu kỳ thay dầu thủy lực là **sau tháng đầu sử dụng và sau đó mỗi năm một lần**.  Trích dẫn... |
| 87 | T7 | co_thong_tin | Đạt | Manufacturing User | Bảo trì tuần máy chấn kiểm những gì? | Theo tài liệu, việc kiểm tra hằng tuần (bảo trì tuần) đối với máy chấn bao gồm các nội dung sau:  * Tra mỡ các chi tiết ... |
| 88 | T7 | co_thong_tin | Đạt | Manufacturing User | Máy chấn tra mỡ ở đâu, bao lâu một lần? | Dựa trên tài liệu, lịch và vị trí tra mỡ cho máy chấn được quy định như sau:  * **Vị trí tra mỡ:**    * Tra mỡ các chi t... |
| 89 | T7 | co_thong_tin | Đạt | Manufacturing User | Mức dầu thủy lực máy chấn giữ bao nhiêu? | Mức dầu thủy lực máy chấn được giữ ở 90% dung tích bình chứa (tối đa khoảng 106 lít) [Manual_ChanCNC_Baileigh-BP3305CNC-... |
| 90 | T7 | co_thong_tin | Đạt | Manufacturing User | Bảo trì tuần máy cắt tôn làm những gì? | Theo tài liệu, các công việc bảo trì tuần (hằng tuần) đối với máy cắt tôn thủy lực SH-12010 bao gồm: - Kiểm tra công tắc... |
| 91 | T7 | co_thong_tin | Đạt | Manufacturing User | Thứ Bảy bảo trì máy đột kiểm gì? | Thứ Bảy bảo trì máy đột (đột CNC) cần kiểm tra các hạng mục sau: * Kiểm tra áp suất khí nén, dầu bôi trơn, độ thẳng hàng... |
| 92 | T7 | co_thong_tin | Đạt | Manufacturing User | Làm xong bảo trì thì ghi nhật ký những gì? | Khi làm xong bảo trì, nội dung cần ghi vào nhật ký (SX8) bao gồm: * Ngày, mã máy, việc đã làm, người làm, nghe tiếng máy... |
| 93 | T7 | co_thong_tin | Đạt | Manufacturing User | Bảo trì máy hàn MIG kiểm gì? | Khi bảo trì máy hàn MIG, các hạng mục cần kiểm tra gồm: * Kiểm tra nối đất vỏ máy, van giảm áp, lưu lượng khí bảo vệ [SO... |
| 94 | T7 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Máy cắt SH-12010 mỗi tuần phải kiểm ống dầu thế nào? | Đối với máy cắt SH-12010, hàng tuần cần kiểm tra ống dẫn dầu và các đầu nối xem có bị rò rỉ hay không [Manual_Cat_Bailei... |
| 95 | N | khong_co_thong_tin | Đạt | Sales User | Đơn 3 còn mấy tủ chưa làm xong? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về số lượng tủ chưa làm xong của đơn 3. |
| 96 | N | khong_co_thong_tin | Đạt | CKKLT Tổ trưởng | Tồn thép phôi bây giờ còn bao nhiêu kg? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về số lượng tồn thép phôi hiện tại. |
| 97 | N | khong_co_thong_tin | Đạt | Tat ca | Lương tháng này của em là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về mức lương cụ thể của cá nhân người lao động trong tháng này... |
| 98 | T8 | co_thong_tin | Đạt | Tat ca | Tháng này em tăng ca tối đa được bao nhiêu giờ? | Giới hạn số giờ làm thêm trong tháng được quy định như sau: * Đảm bảo số giờ làm thêm của người lao động không quá 40 gi... |
| 99 | T8 | co_thong_tin | Đạt | Tat ca | Một năm tăng ca nhiều nhất bao nhiêu giờ? | Số giờ làm thêm của người lao động tối đa không quá 200 giờ trong 01 năm, trừ trường hợp người sử dụng lao động được sử ... |
| 100 | T8 | co_thong_tin | Đạt | Tat ca | Nghỉ phép năm em được mấy ngày? | Số ngày nghỉ hằng năm (phép năm) của người lao động làm việc đủ 12 tháng cho một người sử dụng lao động được quy định nh... |
| 101 | T8 | co_thong_tin | Đạt | Tat ca | Làm nghề nặng nhọc độc hại thì nghỉ phép năm mấy ngày? | Người làm nghề, công việc nặng nhọc, độc hại, nguy hiểm được nghỉ hằng năm **14 ngày làm việc** (đối với người làm việc ... |
| 102 | T8 | co_thong_tin | Đạt | Tat ca | Tăng ca ngày thường trả bao nhiêu phần trăm? | Người lao động làm thêm giờ (tăng ca) vào ngày thường được trả lương tính theo đơn giá tiền lương hoặc tiền lương thực t... |
| 103 | T8 | co_thong_tin | Đạt | Tat ca | Tăng ca vào Chủ nhật được trả bao nhiêu? | Người lao động làm thêm giờ (tăng ca) vào ngày nghỉ hằng tuần (như Chủ nhật) được trả lương tính theo đơn giá tiền lương... |
| 104 | T8 | co_thong_tin | Đạt | Tat ca | Tăng ca ban đêm có được trả thêm không? | Người lao động làm thêm giờ vào ban đêm ngoài việc được trả lương theo đơn giá tiền lương hoặc tiền lương thực trả của c... |
| 105 | T8 | co_thong_tin | Đạt | Tat ca | Công ty bắt tăng ca thì em có quyền từ chối không? | Khi công ty tổ chức làm thêm giờ (tăng ca), bạn **có quyền từ chối**, trừ các trường hợp đặc biệt sau đây mà người lao đ... |
| 106 | T8 | co_thong_tin | Đạt | Tat ca | Một ngày làm thêm nhiều nhất mấy giờ? | Số giờ làm thêm trong một ngày được quy định như sau:  * Tổng số giờ làm thêm không quá 50% số giờ làm việc bình thường ... |
| 107 | T8 | co_thong_tin | **Không** | Tat ca | Khu đột ồn quá có bắt buộc đeo nút tai không? | Có, bắt buộc phải đeo nút tai chống ồn ở khu đột [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1]. |
| 108 | T8 | co_thong_tin | Đạt | Tat ca | Tiếng ồn tối đa tại mọi thời điểm là bao nhiêu dBA? | Trong mọi thời điểm khi làm việc, mức áp âm cực đại (Max) không vượt quá 115 dBA [ATLD_TiengOn_QCVN-24-2016-BYT.pdf, tra... |
| 109 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thợ mới huấn luyện an toàn lần đầu tối thiểu bao nhiêu giờ? | Thời gian huấn luyện lần đầu tối thiểu phụ thuộc vào từng nhóm: - Nhóm 1 và nhóm 4: Tổng thời gian huấn luyện ít nhất là... |
| 110 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thợ hàn, thợ vận hành máy có yêu cầu nghiêm ngặt thuộc nhóm huấn luyện nào? | Dựa trên tài liệu cung cấp:  Người lao động làm công việc có yêu cầu nghiêm ngặt về an toàn, vệ sinh lao động thuộc **Nh... |
| 111 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thẻ an toàn, giấy chứng nhận huấn luyện có hạn bao lâu? | Giấy chứng nhận huấn luyện và Thẻ an toàn có thời hạn 02 năm [PhapQuy_Chung_NghiDinh-44-2016-VBHN.pdf, trang 19]. |
| 112 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Nhóm 4 phải huấn luyện định kỳ bao lâu một lần? | Người lao động thuộc nhóm 4 được huấn luyện định kỳ ít nhất mỗi năm 01 lần [PhapQuy_Chung_NghiDinh-44-2016-VBHN.pdf, tra... |
| 113 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Tai nạn lao động nhẹ thì người bị nạn phải báo cho ai, báo khi nào? | Khi xảy ra hoặc có nguy cơ xảy ra tai nạn lao động tại nơi làm việc, người bị tai nạn hoặc người biết sự việc phải báo n... |
| 114 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Tai nạn chết người phải khai báo cho cơ quan nào? | Khi xảy ra tai nạn lao động làm chết người, các cơ quan cần khai báo tùy theo từng trường hợp cụ thể như sau:  * **Đối v... |
| 115 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Báo cáo tình hình tai nạn lao động gửi trước ngày nào? | Dựa trên các tài liệu được cung cấp, thời hạn gửi báo cáo tình hình tai nạn lao động tùy thuộc vào từng cơ quan và cấp b... |
| 116 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Cầu trục có thuộc danh mục máy yêu cầu nghiêm ngặt về an toàn không? | Có, cầu trục thuộc danh mục máy yêu cầu nghiêm ngặt về an toàn lao động [PhapQuy_Chung_ThongTu-36-2019-DanhMucMayNghiemN... |
| 117 | T9 | co_thong_tin | **Không** | Manufacturing Manager | Bình khí nén có phải kiểm định không? | Có, việc kiểm định (khám nghiệm) các chai chứa khí phải tuân thủ các quy định của tiêu chuẩn Việt Nam về kỹ thuật an toà... |
| 118 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Bình chịu áp lực kiểm định bao lâu một lần? | Dựa trên tài liệu được cung cấp, thời hạn kiểm định định kỳ của bình chịu áp lực được thực hiện theo quy định của người ... |
| 119 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thợ hàn điện được cấp những đồ bảo hộ nào? | Theo tài liệu, thợ hàn điện (công nhân hàn điện) được trang bị các phương tiện bảo vệ cá nhân sau:  * **Phương tiện chun... |
| 120 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Giới hạn tiếp xúc cho phép với acid sulfuric tại nơi làm việc? | Dựa vào tài liệu, giới hạn tiếp xúc cho phép đối với acid sulfuric tại nơi làm việc là: - Giới hạn tiếp xúc lượng ca làm... |
| 121 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Giới hạn tiếp xúc cho phép với acid hydrochloric là bao nhiêu? | Dựa trên tài liệu quy chuẩn kỹ thuật quốc gia, giới hạn tiếp xúc cho phép đối với acid hydrochloric (Hydrogen chloride, ... |
| 122 | T9 | khong_co_thong_tin | Đạt | Manufacturing Manager | Mức phạt tiền khi không khai báo tai nạn lao động là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về mức phạt tiền khi không khai báo tai nạn lao động. |
