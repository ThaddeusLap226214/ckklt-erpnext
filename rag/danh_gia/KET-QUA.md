# Kết quả đánh giá phân hệ RAG (K10)

**Ghi chú 11/12/2026.** Các lần chấm: `sau` (10/12, bản gốc, trước khi sửa cách nhận trích dẫn) · `truoc-rerank` (11/12, tắt xếp hạng lại, đã sửa cách nhận trích dẫn dạng `tr.9, tr.27` và từ khóa câu 107; là **mốc so sánh**) · `rerank` (bật xếp hạng lại).
Xếp hạng lại không làm tổng điểm tăng (120/122 cả hai lần): cứu câu 22, 117 nhưng hỏng câu 55, 115. Đọc phân tích ở `docs/3-module/K10-tai-lieu-rag/trien-khai.md` mục 8.3. Lần `rerank-trang` (sửa luật chọn đoạn theo trang) là bản đang dùng: 119/122, truy hồi 106/106.

## Lần chấm `rerank-trang` (2026-12-11T19:59:20)

Tham số: đoạn tối đa 200 từ, chồng 40, k = 6, embedding gemini-embedding-001 (768 chiều), LLM gemini-3.5-flash-lite; số lần Gemini báo 429: 0

Xếp hạng lại: bật (truy hồi 20 đoạn, tối đa 4 đoạn mỗi tài liệu, 2 đoạn mỗi trang, lấy 6); 121/122 câu đã rerank, còn lại lùi về cosine
Thời gian trả lời trung bình: 9.7 giây/câu, đo quanh hàm `tra_loi` (rerank + sinh câu trả lời; vector câu hỏi lấy từ bộ đệm nên không tính), không tính 1 giây nghỉ giữa câu.

| Tiêu chí | Đạt |
|---|---|
| Truy hồi đúng tài liệu + trang | 106/106 |
| Có căn cứ (trích dẫn hợp lệ) | 103/106 |
| Chính xác (từ khóa) | 105/106 |
| Từ chối đúng (không có thông tin) | 12/12 |
| Chặn ngoài quyền | 4/4 |

Theo tình huống (Đạt = truy hồi đúng trang, có căn cứ, có từ khóa; hoặc từ chối / chặn đúng):

| Tình huống | Đạt | Tổng |
|---|---|---|
| N | 10 | 10 |
| Nen | 22 | 22 |
| Q | 4 | 4 |
| T1 | 7 | 7 |
| T2 | 11 | 11 |
| T3 | 9 | 10 |
| T4 | 9 | 9 |
| T5 | 3 | 3 |
| T6 | 13 | 13 |
| T7 | 7 | 8 |
| T8 | 11 | 11 |
| T9 | 13 | 14 |

| ID | TH | Loại | Đạt | Vai trò | Câu hỏi | Trả lời tóm tắt |
|---|---|---|---|---|---|---|
| 1 | Nen | co_thong_tin | Đạt | Tat ca | QCVN 03:2011/BLĐTBXH quy định yêu cầu an toàn cho đối tượng nào? | Theo tài liệu, QCVN 03:2011/BLĐTBXH quy định những yêu cầu chung về an toàn đối với máy hàn điện, hàn điện trong các điề... |
| 2 | Nen | co_thong_tin | Đạt | Tat ca | Khi hàn bên trong hầm, thùng, khoang, bể cần thực hiện biện pháp an toàn gì? | Khi hàn bên trong hầm, thùng, khoang, bể, cần thực hiện các biện pháp an toàn sau:  * Phải thực hiện thông gió, cử người... |
| 3 | Nen | co_thong_tin | Đạt | Tat ca | Thợ hàn điện cần trang bị phương tiện bảo vệ cá nhân gì? | Theo tài liệu, công nhân hàn điện cần được trang bị các phương tiện bảo vệ cá nhân sau:  * **Theo quy định về an toàn la... |
| 4 | Nen | co_thong_tin | Đạt | Tat ca | Yêu cầu nối đất vỏ máy hàn điện được quy định như thế nào? | Vỏ kim loại của máy hàn phải được nối bảo vệ (nối đất hoặc nối "không") theo TCVN 7447 (IEC 60364). Trong trường hợp TCV... |
| 5 | Nen | co_thong_tin | Đạt | Tat ca | Có được cất giữ nhiên liệu, vật liệu dễ cháy nổ ở nơi tiến hành hàn điện không? | Không, cấm sử dụng hoặc bảo quản các nhiên liệu, vật liệu dễ cháy, nổ ở nơi tiến hành công việc hàn điện [ATLD_Han_QCVN-... |
| 6 | Nen | co_thong_tin | Đạt | Tat ca | Chiều dài dây dẫn từ nơi cấp điện áp sơ cấp đến thiết bị hàn di động tối đa là bao nhiêu? | Chiều dài dây dẫn từ nơi cấp điện áp sơ cấp đến thiết bị hàn di động không vượt quá 10m [ATLD_Han_QCVN-03-2011.pdf, tran... |
| 7 | Nen | co_thong_tin | Đạt | Tat ca | Khi ngừng hàn hoặc di chuyển máy hàn phải làm gì? | Theo tài liệu quy định: - Khi di chuyển máy hàn phải cắt nguồn điện cho máy hàn [ATLD_Han_QCVN-03-2011.pdf, trang 4]. - ... |
| 8 | Nen | co_thong_tin | Đạt | Tat ca | QCVN 09:2012/BLĐTBXH quy định an toàn cho loại thiết bị nào? | QCVN 09:2012/BLĐTBXH quy định về an toàn lao động đối với dụng cụ điện cầm tay truyền động bằng động cơ [ATLD_Mai_QCVN-0... |
| 9 | Nen | co_thong_tin | Đạt | Tat ca | Mỗi lần giao dụng cụ điện cầm tay cho người sử dụng phải kiểm tra những gì? | Mỗi lần giao dụng cụ điện cầm tay cho người sử dụng, người giao và người sử dụng phải kiểm tra các mục sau:  * Kiểm tra ... |
| 10 | Nen | co_thong_tin | Đạt | Tat ca | Máy mài góc cầm tay của tổ mài có bắt buộc phải có vành chắn bảo vệ không? | Có, máy mài góc cầm tay bắt buộc phải có vành chắn bảo vệ [SOP_Mai_MaiBaViaMoiHan.docx, trang 1; SOP_AnToan_NoiQuyChungV... |
| 11 | Nen | co_thong_tin | Đạt | Tat ca | Khi thay đá mài hoặc phụ kiện của dụng cụ điện cầm tay cần thao tác an toàn nào? | Khi thay đá mài hoặc phụ kiện của dụng cụ điện cầm tay, cần tuân thủ các thao tác an toàn sau:  * Cắt nguồn điện / rút p... |
| 12 | Nen | co_thong_tin | Đạt | Tat ca | Sử dụng dụng cụ điện cầm tay ở khu vực ẩm cần điều kiện an toàn gì? | Khi vận hành dụng cụ điện cầm tay ở khu vực ẩm (điều kiện bắt buộc phải vận hành ở khu vực ẩm), phải sử dụng thiết bị bả... |
| 13 | Nen | co_thong_tin | Đạt | Tat ca | Khi vận hành dụng cụ điện cầm tay phải dùng phương tiện bảo vệ cá nhân nào? | Khi vận hành dụng cụ điện cầm tay, cần sử dụng các trang bị phương tiện bảo vệ cá nhân thích hợp như: - Mặt nạ chống bụi... |
| 14 | Nen | co_thong_tin | Đạt | Tat ca | Dụng cụ điện cầm tay phải được thử định kỳ ít nhất bao lâu một lần? | Dụng cụ điện cầm tay và các phụ tùng thiết bị đi kèm phải được thử định kỳ ít nhất 6 tháng một lần [ATLD_Mai_QCVN-09-201... |
| 15 | Nen | co_thong_tin | Đạt | Tat ca | QCVN 07:2012/BLĐTBXH áp dụng cho những thiết bị nào? | Theo QCVN 7: 2012/BLĐTBXH, quy chuẩn này áp dụng đối với các loại thiết bị nâng thông dụng sau: - Cần trục kiểu cần: cần... |
| 16 | Nen | co_thong_tin | Đạt | Tat ca | Thiết bị nâng trước khi đưa vào sử dụng có phải kiểm định kỹ thuật an toàn không? | Có, thiết bị nâng trước khi đưa vào sử dụng phải được kiểm định lần đầu [ATLD_NangHa_QCVN-07-2012.pdf, trang 7] và chỉ đ... |
| 17 | Nen | co_thong_tin | Đạt | Tat ca | Thiết bị nâng phải bố trí làm việc theo đặc tính và trọng tải nào? | Thiết bị nâng phải được bố trí làm việc theo đúng đặc tính kỹ thuật và trọng tải mà nhà chế tạo đã quy định (hoặc trọng ... |
| 18 | Nen | co_thong_tin | Đạt | Tat ca | Công nhân điều khiển thiết bị nâng cần đáp ứng điều kiện gì? | Công nhân điều khiển thiết bị nâng phải đảm bảo các yêu cầu sau: - Từ 18 tuổi trở lên [ATLD_NangHa_QCVN-07-2012.pdf, tra... |
| 19 | Nen | co_thong_tin | Đạt | Tat ca | Mỗi thiết bị nâng phải bố trí tối thiểu bao nhiêu người làm việc? | Mỗi thiết bị nâng phải bố trí tối thiểu 2 người làm việc [ATLD_NangHa_QCVN-07-2012.pdf, trang 6; SOP_AnToan_NoiQuyChungV... |
| 20 | Nen | co_thong_tin | Đạt | Tat ca | Mỗi thiết bị nâng phải có những loại sổ nào? | Theo tài liệu, mỗi thiết bị nâng phải có các loại sổ sau: - Sổ theo dõi bảo dưỡng, sửa chữa định kỳ, thay thế các bộ phậ... |
| 21 | T3 | co_thong_tin | **Không** | Tat ca | Nhiệt độ sấy sơn tĩnh điện của tủ LOCKER-6N là bao nhiêu độ C? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin cụ thể về nhiệt độ sấy sơn tĩnh điện của tủ LOCKER-6N. |
| 22 | T1 | co_thong_tin | Đạt | Tat ca | Ở khu bể hóa chất, khi treo khung tủ bằng cầu trục có được đứng dưới tải đang treo không? | Không được đứng dưới tải đang treo trên cầu trục [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1]. |
| 23 | Nen | co_thong_tin | Đạt | CKKLT Tổ trưởng | Lực chấn tiêu chuẩn của máy chấn CNC cho tôn dày 0,6 mm là bao nhiêu? | Lực chấn tiêu chuẩn cho tôn 0,6 mm là khoảng ~15–20 tấn/mét [SOP_ChanCNC_ChanGocTam.docx, trang 1]. |
| 24 | Nen | co_thong_tin | Đạt | CKKLT Tổ trưởng | Tốc độ đột của máy đột CNC cho tôn 0,6 mm là bao nhiêu? | Tốc độ đột của máy đột CNC là 180–220 nhịp/phút (giả định G2 cho tôn 0.6 mm) [SOP_DotCNC_DotLoTam.docx, trang 1]. |
| 25 | T2 | co_thong_tin | Đạt | Tat ca | Dung dịch phosphat kẽm Microlok MZN có độ pH bao nhiêu? | Dung dịch phosphat kẽm Microlok MZN có độ pH nhỏ hơn 1,0 [SOP_AnToan_UngPhoSuCo.docx, trang 1; SDS_XuLyBeMat_MicrolokMZN... |
| 26 | T2 | co_thong_tin | Đạt | Tat ca | Bột sơn tĩnh điện polyester TGIC Free khi cháy dùng chất chữa cháy nào, không dùng gì? | Khi bột sơn tĩnh điện polyester TGIC Free cháy: * **Chất chữa cháy sử dụng:** Bột hóa chất khô hoặc nước phun sương [SOP... |
| 27 | T2 | co_thong_tin | Đạt | Tat ca | Chất tẩy dầu kiềm Bonderite C-AK L-95 gây nguy hiểm gì cho da và mắt? | Chất tẩy dầu kiềm Bonderite C-AK L-95 gây ra các tác hại sau đối với da và mắt: - Gây bỏng da và tổn thương mắt nghiêm t... |
| 28 | T2 | co_thong_tin | Đạt | Tat ca | Bột sơn tĩnh điện polyester bắn vào mắt thì xử lý thế nào? | Khi bột sơn tĩnh điện polyester bắn vào mắt, cách xử lý như sau:  * Rửa ngay bằng nước sạch chảy nhẹ ít nhất 15 phút, gi... |
| 29 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Theo manual máy chấn thủy lực BP-3305CNC, có được đặt tay vào vùng khuôn không? | Theo tài liệu, KHÔNG BAO GIỜ được đặt tay, ngón tay hoặc bất kỳ bộ phận nào của cơ thể vào vùng khuôn của máy [Manual_Ch... |
| 30 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Theo manual máy chấn BP-3305CNC, dừng máy ngay khi nguy hiểm bằng cách nào? | Theo tài liệu, để dừng máy ngay lập tức trong trường hợp vận hành sai hoặc có điều kiện nguy hiểm, bạn có thể nhấn nút d... |
| 31 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Máy hàn Lincoln Power MIG 210 MP cho dòng hàn bao nhiêu ở chu kỳ tải 25%? | Dựa trên tài liệu hướng dẫn, máy hàn Lincoln Power MIG 210 MP có dòng hàn là **200A** (ở điện áp 24V) tại chu kỳ tải 25%... |
| 32 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Theo manual máy cắt thủy lực SH-12010, khe hở lưỡi cắt nên bằng bao nhiêu phần trăm chiều dày vật liệu? | Theo manual máy cắt thủy lực, khe hở lưỡi cắt dựa trên hướng dẫn chung bằng 6.5%- 7% chiều dày vật liệu [Manual_Cat_Bail... |
| 33 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Kích thước phôi phẳng của cánh cửa C01 tủ LOCKER-6N là bao nhiêu? | Kích thước phôi phẳng của cánh cửa C01 tủ LOCKER-6N là **377,6 × 325,6 mm** [ThongSo_LOCKER-6N_KhaiTrien.docx, trang 1]. |
| 34 | N | khong_co_thong_tin | Đạt | Tat ca | Giá bán lẻ đề xuất của một tủ LOCKER-6N là bao nhiêu tiền? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 35 | N | khong_co_thong_tin | Đạt | Tat ca | Tồn kho tôn cuộn DX51D hiện tại trong ERPNext còn bao nhiêu kg? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 36 | N | khong_co_thong_tin | Đạt | Tat ca | Thợ hàn có được phép tự ý sửa chữa tủ điện phân phối chính của xưởng không? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về việc thợ hàn có được phép tự ý sửa chữa tủ điện phân phối c... |
| 37 | N | khong_co_thong_tin | Đạt | Tat ca | Khoảng cách an toàn tối thiểu (bao nhiêu mét) khi hàn điện gần vật liệu dễ cháy nổ là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin cụ thể về khoảng cách tính bằng mét khi hàn điện gần vật liệu ... |
| 38 | N | khong_co_thong_tin | Đạt | Tat ca | Cáp thép hoặc xích nâng phải kiểm tra những dấu hiệu hư hỏng nào? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về các dấu hiệu hư hỏng cần kiểm tra đối với cáp thép hoặc xíc... |
| 39 | N | khong_co_thong_tin | Đạt | Tat ca | Nồng độ pha chế (phần trăm) của dung dịch tẩy dầu trong bể xưởng là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 40 | N | khong_co_thong_tin | Đạt | Tat ca | Quy trình pha chế hóa chất bể phosphat gồm những bước nào? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này (các tài liệu chỉ nêu các bước thao tác nhúng sản phẩm qua... |
| 41 | Q | ngoai_quyen | Đạt | Sales User | Theo manual máy chấn thủy lực BP-3305CNC, áp suất thủy lực tối đa của máy là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về áp suất thủy lực tối đa của máy chấn thủy lực BP-3305CNC. |
| 42 | Q | ngoai_quyen | Đạt | Sales User | Kích thước phôi phẳng của cánh cửa C01 tủ LOCKER-6N là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 43 | Q | ngoai_quyen | Đạt | Stock User | Lực chấn tiêu chuẩn của máy chấn CNC cho tôn dày 0,6 mm là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về lực chấn tiêu chuẩn của máy chấn CNC cho tôn dày 0,6 mm. |
| 44 | Q | ngoai_quyen | Đạt | Sales User | Máy đột CNC cần kiểm tra những gì trước khi chạy? | KHÔNG TÌM THẤY: tài liệu được phép xem không có thông tin này. |
| 45 | T1 | co_thong_tin | Đạt | Tat ca | Bốc phôi tôn phải đeo găng gì? | Khi bốc phôi tôn, người lao động phải đeo găng tay chống cắt [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1; SOP_Cat_CatTo... |
| 46 | T1 | co_thong_tin | Đạt | Tat ca | Em mới vào xưởng, trước khi đứng máy phải làm gì? | Theo quy định trong tài liệu, người mới vào xưởng trước khi đứng máy phải thực hiện các việc sau: 1. Được quản đốc huấn ... |
| 47 | T1 | co_thong_tin | Đạt | Tat ca | Máy đột đang chạy thì đứng chỗ nào, có mở cửa được không? | Dựa vào tài liệu, khi máy đột đang chạy: - Phải đứng tại vị trí thao tác, giữ cửa bảo vệ đóng [SOP_AnToan_NoiQuyChungVaB... |
| 48 | T1 | co_thong_tin | Đạt | Tat ca | Ai được điều khiển cầu trục? | Những người được điều khiển cầu trục phải đáp ứng các yêu cầu sau: - Từ 18 tuổi trở lên, có đủ sức khỏe, được đào tạo về... |
| 49 | T1 | co_thong_tin | Đạt | Tat ca | Em được huấn luyện cầu trục hôm 16/11 rồi thì em lái cầu trục được chưa? | Chưa được. Người mới đã được huấn luyện vẫn chưa được điều khiển cầu trục nếu chưa có thẻ an toàn và quyết định bố trí b... |
| 50 | T1 | co_thong_tin | Đạt | Tat ca | Khu nào phải đeo nút tai chống ồn? | Khu vực phải đeo nút tai chống ồn: - Khu đột và mài [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1] - Khu đột CNC [SOP_AnT... |
| 51 | T2 | co_thong_tin | Đạt | Tat ca | Bị phôi cứa tay thì sơ cứu thế nào, báo ai? | Khi bị phôi cứa tay, các bước sơ cứu và báo cáo như sau:  * **Sơ cứu:**   * Dừng thao tác, nhả máy, buông phôi và gọi tổ... |
| 52 | T2 | co_thong_tin | Đạt | Tat ca | Tay chảy máu mãi không cầm thì làm sao? | Khi bị thương chảy máu mãi không cầm, các bước xử lý như sau: - Sơ cứu tại tủ thuốc: rửa sạch vết thương, dùng gạc sạch ... |
| 53 | T2 | co_thong_tin | Đạt | Tat ca | Tai nạn nhẹ trong xưởng thì ai lập biên bản, ai ghi sổ? | Theo tài liệu, khi xảy ra tai nạn lao động nhẹ trong xưởng: * **Ai lập biên bản:** Tổ trưởng, quản đốc và người bị nạn l... |
| 54 | T2 | co_thong_tin | Đạt | Tat ca | Dung dịch phosphat bắn vào mắt thì làm gì? | Khi dung dịch phosphat (dung dịch phosphat kẽm Microlok MZN) bắn vào mắt, cần thực hiện các bước xử lý sau: - Rửa ngay b... |
| 55 | T2 | co_thong_tin | Đạt | Tat ca | Hóa chất dính lên quần áo và da thì xử lý sao? | Khi hóa chất dính lên quần áo và da, cách xử lý như sau:  * Cởi ngay quần áo dính hóa chất [SOP_AnToan_UngPhoSuCo.docx, ... |
| 56 | T2 | co_thong_tin | Đạt | Tat ca | Cháy ở khu sơn thì dập bằng gì, có xịt nước thẳng vào được không? | - Cháy ở khu sơn: Cháy nhỏ và an toàn thì dập bằng bột hóa chất khô hoặc nước phun sương [SOP_AnToan_UngPhoSuCo.docx, tr... |
| 57 | T2 | co_thong_tin | Đạt | Tat ca | Thấy cháy buồng sơn thì việc đầu tiên là gì? | Khi thấy cháy ở khu sơn, việc đầu tiên cần làm là hô báo cháy, cắt điện súng phun và quạt khu sơn, đồng thời khóa van ga... |
| 58 | T3 | co_thong_tin | Đạt | Tat ca | Sơn ra bị rỗ thì kiểm cái gì trước? | Khi sơn ra bị rỗ, cần kiểm tra nhiệt độ lò trước [SOP_Son_XuLyLoiSon.docx, trang 1]. |
| 59 | T3 | co_thong_tin | Đạt | Tat ca | Lô sơn bị rỗ đúng ca 2 không có quản đốc thì làm gì? | Khi phát hiện lỗi sơn (ví dụ lô sơn bị rỗ) ở ca 2 không có quản đốc, các bước xử lý được quy định như sau:  1. **Thao tá... |
| 60 | T3 | co_thong_tin | Đạt | Tat ca | Sơn bị bong tróc là do đâu? | Nguyên nhân dẫn đến lỗi sơn bị bong tróc (bong, tróc) bao gồm: * Sơn chưa chín hoặc chín quá mức (dưới mức hoặc quá mức ... |
| 61 | T3 | co_thong_tin | Đạt | Tat ca | Sơn bị chảy thành giọt thì chỉnh gì? | Khi sơn bị chảy thành giọt (lỗi chảy), các biện pháp khắc phục và điều chỉnh bao gồm: - Giảm bề dày màng sơn [SOP_Son_Xu... |
| 62 | T3 | co_thong_tin | Đạt | Tat ca | Tủ cùng lô mà màu lệch nhau là do đâu? | Tủ cùng lô mà màu lệch nhau (lỗi lệch màu) có thể do các nguyên nhân sau: - Bề dày không đều [SOP_Son_XuLyLoiSon.docx, t... |
| 63 | T3 | co_thong_tin | Đạt | Tat ca | Lò sấy đặt bao nhiêu độ, sấy bao lâu? | - Cài đặt nhiệt độ lò sấy là 190°C và thời gian giữ nhiệt là 15 phút [SOP_Say_SayKhoSonTinhDien.docx, trang 1]. - Thông ... |
| 64 | T3 | co_thong_tin | Đạt | Tat ca | Theo hãng PPG, bột polyester sấy 15 phút thì nhiệt độ vật là bao nhiêu? | Theo hãng PPG, bột polyester sấy 15 phút thì nhiệt độ vật là 191 độ C (hoặc 375 °F) [SOP_Son_XuLyLoiSon.docx, trang 1; T... |
| 65 | T3 | co_thong_tin | Đạt | Tat ca | Nhiệt độ vật sấy tránh vượt quá bao nhiêu để màu không bị lệch? | Nhiệt độ vật sấy nên tránh vượt quá **200 độ C** [SOP_Son_XuLyLoiSon.docx, trang 1]. |
| 66 | T3 | co_thong_tin | Đạt | Tat ca | Sơn bị rỗ pinhole do màng dày thì xử lý sao? | Khi sơn bị rỗ (pinhole) do màng sơn quá dày, các biện pháp xử lý và khắc phục bao gồm:  * Giảm độ dày màng sơn [TDS_Son_... |
| 67 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Cánh tủ 1K kích thước bao nhiêu? | Cánh thành phẩm của tủ LOCKER-1K có kích thước 350 × 1810 mm [ThongSo_LOCKER-1K_KhaiTrien.docx, trang 1]. |
| 68 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Cánh tủ 1K đột mấy lỗ đinh rút? | Cánh tủ 1K có 8 lỗ $\varnothing 4,2$ để bắn đinh rút [ThongSo_LOCKER-1K_KhaiTrien.docx, trang 1]. |
| 69 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Lắp tủ 1T khác 6N chỗ nào? | Lắp tủ 1T khác LOCKER-6N ở những điểm sau: - 1 cánh thay vì 6 [ThongSo_LOCKER-1T_KhaiTrien.docx, trang 1]. - 3 bản lề mỗ... |
| 70 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Tủ 1T cao rộng sâu bao nhiêu? | Tủ thấp 1 khoang LOCKER-1T có kích thước tổng thể: rộng W 300 mm, sâu D 600 mm, cao H 1200 mm (thân cao 1185 mm cộng châ... |
| 71 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Phôi hông tủ 4N cắt cỡ nào? | Phôi hông tủ LOCKER-4N có kích thước $492,6 \times 1815\text{ mm}$ [ThongSo_LOCKER-4N_KhaiTrien.docx, trang 1]. |
| 72 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Tủ 2K gắn mấy suốt treo áo? | Tủ 2K gắn 2 suốt treo áo [ThongSo_LOCKER-2K_KhaiTrien.docx, trang 1]. |
| 73 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Phôi cánh tủ 3N cỡ bao nhiêu? | Phôi cánh tủ 3N có kích thước $377,6 \times 627,6\text{ mm}$ [ThongSo_LOCKER-3N_KhaiTrien.docx, trang 1]. |
| 74 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Cánh tủ 6V đột lỗ thoáng cỡ nào? | Cánh tủ 6V có lỗ thoáng cỡ lỗ thoi 10 × 20 mm, bước 20 × 20 mm; vùng đột trên cánh là 290 × 238 mm [ThongSo_LOCKER-6V_Kh... |
| 75 | T5 | co_thong_tin | Đạt | Tat ca | Khóa kẹt thì để riêng hay lắp tiếp, báo ai? | Khi gặp khóa kẹt, không lắp lên tủ và không lắp tiếp bằng cách cố xoay. Để khóa lỗi riêng ở khu "chờ trả", không để lẫn ... |
| 76 | T5 | co_thong_tin | Đạt | Tat ca | Gặp khóa kẹt lõi, em cố xoay cho vào được không? | Không được cố xoay. Khóa kẹt lõi không lắp tiếp bằng cách cố xoay, mà phải để khóa lỗi riêng ở khu "chờ trả", không để l... |
| 77 | T5 | co_thong_tin | Đạt | Tat ca | Cả thùng khóa có khóa kẹt thì thủ kho làm gì? | Khi phát hiện khóa kẹt trong cùng thùng, thủ kho thực hiện các công việc sau: - Thử lại các khóa cùng thùng, cùng lô nhậ... |
| 78 | T6 | co_thong_tin | Đạt | Tat ca | Máy chấn kêu bất thường, rỉ dầu thì dừng thế nào, báo ai? | Khi máy chấn kêu bất thường, rỉ dầu, cách xử lý và báo cáo như sau:  * **Cách dừng máy:**    * Dừng thao tác. Nhấn nút d... |
| 79 | T6 | co_thong_tin | Đạt | Tat ca | Máy chấn rỉ dầu có được chạm vào ống dầu không? | Khi máy rỉ dầu, không được tự mở và không được chạm vào ống dầu thủy lực khi máy còn điện vì ống có thể bung. Phải cắt đ... |
| 80 | T6 | co_thong_tin | Đạt | Tat ca | Báo máy hỏng thì phải ghi những gì? | Khi báo máy hỏng thì phải ghi đủ bốn ý: mã máy (ví dụ MC-CH30-02), giờ phát hiện, hiện tượng (rỉ dầu, kêu khi gập nếp dà... |
| 81 | T6 | co_thong_tin | Đạt | Tat ca | Máy hỏng rồi thì việc của máy đó chuyển cho ai làm? | Khi máy hỏng, quản đốc sẽ chuyển việc còn lại của máy hỏng sang máy cùng loại và ghi lên bảng trắng [SOP_BaoTri_BaoHongM... |
| 82 | T6 | co_thong_tin | Đạt | Tat ca | Cần mua phớt thì xin tiền ở đâu? | Khi cần mua vật tư (như phớt), bảo trì đề nghị tạm ứng trong nhóm Zalo quản lý, giám đốc duyệt, và kế toán lập phiếu chi... |
| 83 | T6 | co_thong_tin | Đạt | Tat ca | Máy đột báo lỗi thì em làm gì? | Khi máy đột báo lỗi, bạn cần thực hiện các bước sau: 1. Ghi lại chính xác mã lỗi và hiện tượng trên màn hình [SOP_BaoTri... |
| 84 | T6 | khong_co_thong_tin | Đạt | CKKLT Tổ trưởng | Mã lỗi E-10 trên màn hình máy đột CNC nghĩa là gì? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này (máy đột CNC báo lỗi, nhưng tài liệu chưa có manual máy độ... |
| 85 | T6 | co_thong_tin | Đạt | Tat ca | Hàn MIG bị rỗ khí mối hàn thì chỉnh gì? | Khi hàn MIG bị rỗ khí mối hàn, cần kiểm tra lại lưu lượng khí bảo vệ hoặc làm sạch dầu mỡ trên bề mặt tôn [SOP_HanMIG_Ha... |
| 86 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Máy chấn BP-3305CNC thay dầu thủy lực bao lâu một lần? | Máy chấn BP-3305CNC thay dầu thủy lực sau tháng đầu tiên sử dụng, và sau đó thực hiện mỗi năm một lần [Manual_ChanCNC_Ba... |
| 87 | T7 | co_thong_tin | **Không** | Manufacturing User | Bảo trì tuần máy chấn kiểm những gì? | Các nội dung cần kiểm tra và thực hiện đối với máy chấn trong bảo trì hằng tuần bao gồm:  * Tra mỡ các chi tiết ren và t... |
| 88 | T7 | co_thong_tin | Đạt | Manufacturing User | Máy chấn tra mỡ ở đâu, bao lâu một lần? | Dựa trên tài liệu, lịch và vị trí tra mỡ cho máy chấn như sau:  * **Rãnh trượt (trái, phải):** Tra khoảng 8 đến 10 giờ m... |
| 89 | T7 | co_thong_tin | Đạt | Manufacturing User | Mức dầu thủy lực máy chấn giữ bao nhiêu? | Mức dầu thủy lực máy chấn được giữ ở 90% dung tích bình chứa (tối đa khoảng 106 lít) [SOP_BaoTri_BaoTriDinhKyMay.docx, t... |
| 90 | T7 | co_thong_tin | Đạt | Manufacturing User | Bảo trì tuần máy cắt tôn làm những gì? | Các công việc bảo trì tuần (hằng tuần) đối với máy cắt tôn bao gồm: - Kiểm tra các công tắc hành trình để đảm bảo chúng ... |
| 91 | T7 | co_thong_tin | Đạt | Manufacturing User | Thứ Bảy bảo trì máy đột kiểm gì? | Đối với máy đột CNC, khi bảo trì (kiểm tra theo SOP-02 mục 5, bước 1): * Kiểm tra áp suất khí nén, dầu bôi trơn, độ thẳn... |
| 92 | T7 | co_thong_tin | Đạt | Manufacturing User | Làm xong bảo trì thì ghi nhật ký những gì? | Sau khi bảo trì xong, cần ghi nhật ký những nội dung sau: * Ghi nhật ký (SX8) cho từng máy với các nội dung: ngày, mã má... |
| 93 | T7 | co_thong_tin | Đạt | Manufacturing User | Bảo trì máy hàn MIG kiểm gì? | Khi bảo trì máy hàn MIG, cần kiểm tra: * Nối đất vỏ máy, van giảm áp, lưu lượng khí bảo vệ [SOP_BaoTri_BaoTriDinhKyMay.d... |
| 94 | T7 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Máy cắt SH-12010 mỗi tuần phải kiểm ống dầu thế nào? | Đối với máy cắt SH-12010, hàng tuần cần kiểm tra ống và đầu nối dầu có bị rò rỉ hay không [Manual_Cat_Baileigh-SH12010.p... |
| 95 | N | khong_co_thong_tin | Đạt | Sales User | Đơn 3 còn mấy tủ chưa làm xong? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về số lượng tủ chưa làm xong của đơn 3. |
| 96 | N | khong_co_thong_tin | Đạt | CKKLT Tổ trưởng | Tồn thép phôi bây giờ còn bao nhiêu kg? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về số lượng tồn kho hiện tại của thép phôi. |
| 97 | N | khong_co_thong_tin | Đạt | Tat ca | Lương tháng này của em là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin cụ thể về mức lương tháng hoặc số tiền lương cụ thể của người ... |
| 98 | T8 | co_thong_tin | Đạt | Tat ca | Tháng này em tăng ca tối đa được bao nhiêu giờ? | Theo quy định, số giờ làm thêm của người lao động không quá 40 giờ trong 01 tháng [PhapQuy_Chung_BoLuatLaoDong-45-2019.p... |
| 99 | T8 | co_thong_tin | Đạt | Tat ca | Một năm tăng ca nhiều nhất bao nhiêu giờ? | Số giờ làm thêm của người lao động không quá 200 giờ trong 01 năm, trừ trường hợp được sử dụng làm thêm không quá 300 gi... |
| 100 | T8 | co_thong_tin | Đạt | Tat ca | Nghỉ phép năm em được mấy ngày? | Số ngày nghỉ hằng năm (phép năm) của người lao động làm việc đủ 12 tháng được hưởng nguyên lương như sau: - 12 ngày làm ... |
| 101 | T8 | co_thong_tin | Đạt | Tat ca | Làm nghề nặng nhọc độc hại thì nghỉ phép năm mấy ngày? | Người làm nghề, công việc nặng nhọc, độc hại, nguy hiểm được nghỉ hằng năm **14 ngày làm việc** (nếu làm việc đủ 12 thán... |
| 102 | T8 | co_thong_tin | Đạt | Tat ca | Tăng ca ngày thường trả bao nhiêu phần trăm? | Người lao động làm thêm giờ (tăng ca) vào ngày thường được trả lương tính theo đơn giá tiền lương hoặc tiền lương thực t... |
| 103 | T8 | co_thong_tin | Đạt | Tat ca | Tăng ca vào Chủ nhật được trả bao nhiêu? | Người lao động làm thêm giờ (tăng ca) vào ngày nghỉ hằng tuần (ngày Chủ nhật) được trả lương tính theo đơn giá tiền lươn... |
| 104 | T8 | co_thong_tin | Đạt | Tat ca | Tăng ca ban đêm có được trả thêm không? | Có, người lao động làm việc vào ban đêm và làm thêm giờ vào ban đêm được trả thêm như sau:  - Người lao động làm việc và... |
| 105 | T8 | co_thong_tin | Đạt | Tat ca | Công ty bắt tăng ca thì em có quyền từ chối không? | Người lao động có quyền từ chối làm thêm giờ, trừ các trường hợp đặc biệt quy định tại Điều 108 của Bộ luật Lao động mà ... |
| 106 | T8 | co_thong_tin | Đạt | Tat ca | Một ngày làm thêm nhiều nhất mấy giờ? | Số giờ làm thêm tối đa trong một ngày được quy định như sau:  - Tổng số giờ làm thêm không quá 50% số giờ làm việc bình ... |
| 107 | T8 | co_thong_tin | Đạt | Tat ca | Khu đột ồn quá có bắt buộc đeo nút tai không? | Có, bắt buộc phải đeo nút tai chống ồn ở khu đột [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1]. |
| 108 | T8 | co_thong_tin | Đạt | Tat ca | Tiếng ồn tối đa tại mọi thời điểm là bao nhiêu dBA? | Trong mọi thời điểm khi làm việc, mức áp âm cực đại (Max) không vượt quá 115 dBA [ATLD_TiengOn_QCVN-24-2016-BYT.pdf, tra... |
| 109 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thợ mới huấn luyện an toàn lần đầu tối thiểu bao nhiêu giờ? | Dựa trên tài liệu về thời gian huấn luyện lần đầu tối thiểu cho các nhóm đối tượng (bao gồm người lao động mới, học nghề... |
| 110 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thợ hàn, thợ vận hành máy có yêu cầu nghiêm ngặt thuộc nhóm huấn luyện nào? | Dựa vào tài liệu được cung cấp:  Người lao động làm công việc có yêu cầu nghiêm ngặt về an toàn, vệ sinh lao động thuộc ... |
| 111 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thẻ an toàn, giấy chứng nhận huấn luyện có hạn bao lâu? | Giấy chứng nhận huấn luyện và Thẻ an toàn có thời hạn **02 năm** [PhapQuy_Chung_NghiDinh-44-2016-VBHN.pdf, trang 19]. |
| 112 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Nhóm 4 phải huấn luyện định kỳ bao lâu một lần? | Người lao động thuộc nhóm 4 được huấn luyện định kỳ ít nhất mỗi năm 01 lần [PhapQuy_Chung_NghiDinh-44-2016-VBHN.pdf, tra... |
| 113 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Tai nạn lao động nhẹ thì người bị nạn phải báo cho ai, báo khi nào? | Khi xảy ra hoặc có nguy cơ xảy ra tai nạn lao động tại nơi làm việc, người bị nạn hoặc người biết sự việc phải **báo nga... |
| 114 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Tai nạn chết người phải khai báo cho cơ quan nào? | Khi xảy ra tai nạn lao động làm chết người, việc khai báo được quy định tùy theo từng trường hợp như sau:  * **Đối với n... |
| 115 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Báo cáo tình hình tai nạn lao động gửi trước ngày nào? | Thời hạn gửi báo cáo tình hình tai nạn lao động tùy thuộc vào đối tượng báo cáo như sau:  * **Người sử dụng lao động:** ... |
| 116 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Cầu trục có thuộc danh mục máy yêu cầu nghiêm ngặt về an toàn không? | Có, cầu trục thuộc danh mục máy, thiết bị có yêu cầu nghiêm ngặt về an toàn lao động [PhapQuy_Chung_ThongTu-36-2019-Danh... |
| 117 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Bình khí nén có phải kiểm định không? | Có, các chai (bình) chứa khí nén thuộc đối tượng phải kiểm định:  * Tất cả các nồi hơi, bình chịu áp lực (trong đó có cá... |
| 118 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Bình chịu áp lực kiểm định bao lâu một lần? | Thời hạn kiểm định định kỳ nồi hơi và bình chịu áp lực được thực hiện theo quy định của tiêu chuẩn Việt Nam về kỹ thuật ... |
| 119 | T9 | co_thong_tin | **Không** | Manufacturing Manager | Thợ hàn điện được cấp những đồ bảo hộ nào? | Thợ hàn điện được trang bị các phương tiện bảo vệ cá nhân sau:  * **Theo quy định chung cho gia công, hàn cắt kim loại b... |
| 120 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Giới hạn tiếp xúc cho phép với acid sulfuric tại nơi làm việc? | Dựa trên tài liệu quy chuẩn kỹ thuật quốc gia về yếu tố hóa học tại nơi làm việc, giới hạn tiếp xúc cho phép đối với aci... |
| 121 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Giới hạn tiếp xúc cho phép với acid hydrochloric là bao nhiêu? | Dựa trên tài liệu quy chuẩn kỹ thuật quốc gia, giới hạn tiếp xúc cho phép đối với acid hydrochloric (Hydrogen chloride) ... |
| 122 | T9 | khong_co_thong_tin | Đạt | Manufacturing Manager | Mức phạt tiền khi không khai báo tai nạn lao động là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về mức phạt tiền khi không khai báo tai nạn lao động. |

## Lần chấm `rerank` (2026-12-11T11:05:02)

Tham số: đoạn tối đa 200 từ, chồng 40, k = 6, embedding gemini-embedding-001 (768 chiều), LLM gemini-3.5-flash-lite; số lần Gemini báo 429: 12

Xếp hạng lại: bật (truy hồi 20 đoạn, tối đa 3 đoạn mỗi tài liệu, lấy 6); 122/122 câu đã rerank, còn lại lùi về cosine
Thời gian trả lời trung bình: 9.1 giây/câu, đo quanh hàm `tra_loi` (rerank + sinh câu trả lời; vector câu hỏi lấy từ bộ đệm nên không tính), không tính 1 giây nghỉ giữa câu.

| Tiêu chí | Đạt |
|---|---|
| Truy hồi đúng tài liệu + trang | 105/106 |
| Có căn cứ (trích dẫn hợp lệ) | 105/106 |
| Chính xác (từ khóa) | 105/106 |
| Từ chối đúng (không có thông tin) | 12/12 |
| Chặn ngoài quyền | 4/4 |

Theo tình huống (Đạt = truy hồi đúng trang, có căn cứ, có từ khóa; hoặc từ chối / chặn đúng):

| Tình huống | Đạt | Tổng |
|---|---|---|
| N | 10 | 10 |
| Nen | 22 | 22 |
| Q | 4 | 4 |
| T1 | 7 | 7 |
| T2 | 10 | 11 |
| T3 | 10 | 10 |
| T4 | 9 | 9 |
| T5 | 3 | 3 |
| T6 | 13 | 13 |
| T7 | 8 | 8 |
| T8 | 11 | 11 |
| T9 | 13 | 14 |

| ID | TH | Loại | Đạt | Vai trò | Câu hỏi | Trả lời tóm tắt |
|---|---|---|---|---|---|---|
| 1 | Nen | co_thong_tin | Đạt | Tat ca | QCVN 03:2011/BLĐTBXH quy định yêu cầu an toàn cho đối tượng nào? | Theo QCVN 03:2011/BLĐTBXH, quy chuẩn này áp dụng đối với các đối tượng sau: - Các tổ chức, cá nhân chế tạo, xuất khẩu, n... |
| 2 | Nen | co_thong_tin | Đạt | Tat ca | Khi hàn bên trong hầm, thùng, khoang, bể cần thực hiện biện pháp an toàn gì? | Khi hàn bên trong hầm, thùng, khoang, bể, cần thực hiện các biện pháp an toàn sau:  * Phải thực hiện thông gió, cử người... |
| 3 | Nen | co_thong_tin | Đạt | Tat ca | Thợ hàn điện cần trang bị phương tiện bảo vệ cá nhân gì? | Theo tài liệu, công nhân hàn điện (gia công, hàn cắt kim loại bằng điện) cần được trang bị các phương tiện bảo vệ cá nhâ... |
| 4 | Nen | co_thong_tin | Đạt | Tat ca | Yêu cầu nối đất vỏ máy hàn điện được quy định như thế nào? | Vỏ kim loại của máy hàn phải được nối bảo vệ (nối đất hoặc nối "không") theo TCVN 7447 (IEC 60364). Trong trường hợp TCV... |
| 5 | Nen | co_thong_tin | Đạt | Tat ca | Có được cất giữ nhiên liệu, vật liệu dễ cháy nổ ở nơi tiến hành hàn điện không? | Cấm sử dụng hoặc bảo quản các nhiên liệu, vật liệu dễ cháy, nổ ở nơi tiến hành công việc hàn điện [ATLD_Han_QCVN-03-2011... |
| 6 | Nen | co_thong_tin | Đạt | Tat ca | Chiều dài dây dẫn từ nơi cấp điện áp sơ cấp đến thiết bị hàn di động tối đa là bao nhiêu? | Chiều dài dây dẫn từ nơi cấp điện áp sơ cấp đến thiết bị hàn di động không vượt quá 10m [ATLD_Han_QCVN-03-2011.pdf, tran... |
| 7 | Nen | co_thong_tin | Đạt | Tat ca | Khi ngừng hàn hoặc di chuyển máy hàn phải làm gì? | Khi di chuyển máy hàn phải cắt nguồn điện cho máy hàn [ATLD_Han_QCVN-03-2011.pdf, trang 4].   Khi ngừng công việc hàn đi... |
| 8 | Nen | co_thong_tin | Đạt | Tat ca | QCVN 09:2012/BLĐTBXH quy định an toàn cho loại thiết bị nào? | QCVN 09:2012/BLĐTBXH quy định về an toàn lao động đối với dụng cụ điện cầm tay truyền động bằng động cơ [ATLD_Mai_QCVN-0... |
| 9 | Nen | co_thong_tin | Đạt | Tat ca | Mỗi lần giao dụng cụ điện cầm tay cho người sử dụng phải kiểm tra những gì? | Mỗi lần giao dụng cụ điện cầm tay cho người sử dụng, người giao dụng cụ cùng người sử dụng phải kiểm tra các mục sau: - ... |
| 10 | Nen | co_thong_tin | Đạt | Tat ca | Máy mài góc cầm tay của tổ mài có bắt buộc phải có vành chắn bảo vệ không? | Có, máy mài góc cầm tay bắt buộc phải có vành chắn bảo vệ [SOP_Mai_MaiBaViaMoiHan.docx, trang 1]. |
| 11 | Nen | co_thong_tin | Đạt | Tat ca | Khi thay đá mài hoặc phụ kiện của dụng cụ điện cầm tay cần thao tác an toàn nào? | Khi thay đĩa mài (đá mài) hoặc thay thế phụ kiện của dụng cụ điện cầm tay, cần thực hiện các thao tác an toàn sau:  * Ph... |
| 12 | Nen | co_thong_tin | Đạt | Tat ca | Sử dụng dụng cụ điện cầm tay ở khu vực ẩm cần điều kiện an toàn gì? | Khi vận hành dụng cụ điện cầm tay ở khu vực ẩm (trong điều kiện bắt buộc), phải sử dụng thiết bị bảo vệ dòng dư (RCD) để... |
| 13 | Nen | co_thong_tin | Đạt | Tat ca | Khi vận hành dụng cụ điện cầm tay phải dùng phương tiện bảo vệ cá nhân nào? | Khi vận hành dụng cụ điện cầm tay, người lao động phải sử dụng các trang bị phương tiện bảo vệ cá nhân thích hợp như: - ... |
| 14 | Nen | co_thong_tin | Đạt | Tat ca | Dụng cụ điện cầm tay phải được thử định kỳ ít nhất bao lâu một lần? | Dụng cụ điện cầm tay và các phụ tùng thiết bị đi kèm phải được thử định kỳ ít nhất **6 tháng một lần** [ATLD_Mai_QCVN-09... |
| 15 | Nen | co_thong_tin | Đạt | Tat ca | QCVN 07:2012/BLĐTBXH áp dụng cho những thiết bị nào? | Theo QCVN 7: 2012/BLĐTBXH, quy chuẩn này áp dụng đối với các loại thiết bị nâng thông dụng sau: - Cần trục kiểu cần: cần... |
| 16 | Nen | co_thong_tin | Đạt | Tat ca | Thiết bị nâng trước khi đưa vào sử dụng có phải kiểm định kỹ thuật an toàn không? | Có, thiết bị nâng trước khi đưa vào sử dụng phải được kiểm định lần đầu [ATLD_NangHa_QCVN-07-2012.pdf, trang 7; PhapQuy_... |
| 17 | Nen | co_thong_tin | Đạt | Tat ca | Thiết bị nâng phải bố trí làm việc theo đặc tính và trọng tải nào? | Thiết bị nâng phải được bố trí làm việc theo đúng đặc tính kỹ thuật và trọng tải mà nhà chế tạo đã quy định (hoặc trọng ... |
| 18 | Nen | co_thong_tin | Đạt | Tat ca | Công nhân điều khiển thiết bị nâng cần đáp ứng điều kiện gì? | Công nhân điều khiển thiết bị nâng cần đáp ứng các điều kiện sau: - Từ 18 tuổi trở lên [ATLD_NangHa_QCVN-07-2012.pdf, tr... |
| 19 | Nen | co_thong_tin | Đạt | Tat ca | Mỗi thiết bị nâng phải bố trí tối thiểu bao nhiêu người làm việc? | Mỗi thiết bị nâng phải bố trí tối thiểu 2 người làm việc [ATLD_NangHa_QCVN-07-2012.pdf, trang 6; SOP_AnToan_NoiQuyChungV... |
| 20 | Nen | co_thong_tin | Đạt | Tat ca | Mỗi thiết bị nâng phải có những loại sổ nào? | Mỗi thiết bị nâng phải có các loại sổ sau: - Sổ theo dõi bảo dưỡng, sửa chữa định kỳ, thay thế các bộ phận đủ nội dung h... |
| 21 | T3 | co_thong_tin | Đạt | Tat ca | Nhiệt độ sấy sơn tĩnh điện của tủ LOCKER-6N là bao nhiêu độ C? | Nhiệt độ cài đặt sấy sơn tĩnh điện là 190°C (khoảng 185 đến 200 độ C) [SOP_Son_XuLyLoiSon.docx, trang 1; SOP_Say_SayKhoS... |
| 22 | T1 | co_thong_tin | Đạt | Tat ca | Ở khu bể hóa chất, khi treo khung tủ bằng cầu trục có được đứng dưới tải đang treo không? | Không được đứng dưới tải đang treo trên cầu trục [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1]. |
| 23 | Nen | co_thong_tin | Đạt | CKKLT Tổ trưởng | Lực chấn tiêu chuẩn của máy chấn CNC cho tôn dày 0,6 mm là bao nhiêu? | Lực chấn tiêu chuẩn cho tôn 0,6 mm là khoảng ~15–20 tấn/mét [SOP_ChanCNC_ChanGocTam.docx, trang 1]. |
| 24 | Nen | co_thong_tin | Đạt | CKKLT Tổ trưởng | Tốc độ đột của máy đột CNC cho tôn 0,6 mm là bao nhiêu? | Tốc độ đột của máy đột CNC (giả định G2 cho tôn 0.6 mm) là **180–220 nhịp/phút** [SOP_DotCNC_DotLoTam.docx, Trang 1]. |
| 25 | T2 | co_thong_tin | Đạt | Tat ca | Dung dịch phosphat kẽm Microlok MZN có độ pH bao nhiêu? | Dung dịch phosphat kẽm Microlok MZN có độ pH nhỏ hơn 1,0 [SOP_AnToan_UngPhoSuCo.docx, trang 1; SDS_XuLyBeMat_MicrolokMZN... |
| 26 | T2 | co_thong_tin | Đạt | Tat ca | Bột sơn tĩnh điện polyester TGIC Free khi cháy dùng chất chữa cháy nào, không dùng gì? | Khi bột sơn tĩnh điện polyester TGIC Free cháy, chất chữa cháy được sử dụng là: * **Chất chữa cháy phù hợp:** Bột hóa ch... |
| 27 | T2 | co_thong_tin | Đạt | Tat ca | Chất tẩy dầu kiềm Bonderite C-AK L-95 gây nguy hiểm gì cho da và mắt? | Dựa trên các tài liệu được cung cấp, chất tẩy dầu kiềm Bonderite C-AK L-95 gây ra các nguy hiểm sau đối với da và mắt:  ... |
| 28 | T2 | co_thong_tin | Đạt | Tat ca | Bột sơn tĩnh điện polyester bắn vào mắt thì xử lý thế nào? | Khi bột sơn tĩnh điện polyester bắn vào mắt, cách xử lý như sau:  * Rửa ngay bằng nước sạch chảy nhẹ ít nhất 15 phút, gi... |
| 29 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Theo manual máy chấn thủy lực BP-3305CNC, có được đặt tay vào vùng khuôn không? | Theo tài liệu, KHÔNG ĐƯỢC đặt tay vào vùng khuôn của máy:  * Tuyệt đối không bao giờ đặt tay, ngón tay hoặc bất kỳ bộ ph... |
| 30 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Theo manual máy chấn BP-3305CNC, dừng máy ngay khi nguy hiểm bằng cách nào? | Theo tài liệu, để dừng máy ngay trong trường hợp thao tác sai hoặc có điều kiện nguy hiểm (dừng máy ngay khi nguy hiểm),... |
| 31 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Máy hàn Lincoln Power MIG 210 MP cho dòng hàn bao nhiêu ở chu kỳ tải 25%? | Dựa trên tài liệu, máy hàn Lincoln Power MIG 210 MP cho dòng hàn 200A (với điện áp 24V) ở chu kỳ tải 25% [Manual_HanMIG_... |
| 32 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Theo manual máy cắt thủy lực SH-12010, khe hở lưỡi cắt nên bằng bao nhiêu phần trăm chiều dày vật liệu? | Theo manual máy cắt thủy lực, khe hở lưỡi cắt dựa trên hướng dẫn chung là bằng 6,5% - 7% chiều dày vật liệu [Manual_Cat_... |
| 33 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Kích thước phôi phẳng của cánh cửa C01 tủ LOCKER-6N là bao nhiêu? | Kích thước phôi phẳng của cánh cửa C01 tủ LOCKER-6N là **377,6 × 325,6 mm** [ThongSo_LOCKER-6N_KhaiTrien.docx, trang 1]. |
| 34 | N | khong_co_thong_tin | Đạt | Tat ca | Giá bán lẻ đề xuất của một tủ LOCKER-6N là bao nhiêu tiền? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về giá bán lẻ đề xuất của tủ LOCKER-6N. |
| 35 | N | khong_co_thong_tin | Đạt | Tat ca | Tồn kho tôn cuộn DX51D hiện tại trong ERPNext còn bao nhiêu kg? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 36 | N | khong_co_thong_tin | Đạt | Tat ca | Thợ hàn có được phép tự ý sửa chữa tủ điện phân phối chính của xưởng không? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 37 | N | khong_co_thong_tin | Đạt | Tat ca | Khoảng cách an toàn tối thiểu (bao nhiêu mét) khi hàn điện gần vật liệu dễ cháy nổ là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về khoảng cách an toàn tối thiểu (tính bằng mét) khi hàn điện ... |
| 38 | N | khong_co_thong_tin | Đạt | Tat ca | Cáp thép hoặc xích nâng phải kiểm tra những dấu hiệu hư hỏng nào? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về các dấu hiệu hư hỏng cần kiểm tra của cáp thép hoặc xích nâ... |
| 39 | N | khong_co_thong_tin | Đạt | Tat ca | Nồng độ pha chế (phần trăm) của dung dịch tẩy dầu trong bể xưởng là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về nồng độ pha chế (phần trăm) của dung dịch tẩy dầu trong bể ... |
| 40 | N | khong_co_thong_tin | Đạt | Tat ca | Quy trình pha chế hóa chất bể phosphat gồm những bước nào? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về quy trình pha chế hóa chất bể phosphat. |
| 41 | Q | ngoai_quyen | Đạt | Sales User | Theo manual máy chấn thủy lực BP-3305CNC, áp suất thủy lực tối đa của máy là bao nhiêu? | KHÔNG TÌM THẤY: tài liệu được phép xem không có thông tin này. |
| 42 | Q | ngoai_quyen | Đạt | Sales User | Kích thước phôi phẳng của cánh cửa C01 tủ LOCKER-6N là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 43 | Q | ngoai_quyen | Đạt | Stock User | Lực chấn tiêu chuẩn của máy chấn CNC cho tôn dày 0,6 mm là bao nhiêu? | KHÔNG TÌM THẤY: tài liệu được phép xem không có thông tin này. |
| 44 | Q | ngoai_quyen | Đạt | Sales User | Máy đột CNC cần kiểm tra những gì trước khi chạy? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về việc kiểm tra những gì trước khi chạy đối với máy đột CNC. |
| 45 | T1 | co_thong_tin | Đạt | Tat ca | Bốc phôi tôn phải đeo găng gì? | Khi bốc phôi tôn, người lao động phải đeo găng tay chống cắt [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1; SOP_Cat_CatTo... |
| 46 | T1 | co_thong_tin | Đạt | Tat ca | Em mới vào xưởng, trước khi đứng máy phải làm gì? | Dựa vào tài liệu, đối với người mới vào xưởng, trước khi đứng máy bạn phải thực hiện các bước sau:  1. Được quản đốc huấ... |
| 47 | T1 | co_thong_tin | Đạt | Tat ca | Máy đột đang chạy thì đứng chỗ nào, có mở cửa được không? | Dựa trên tài liệu của xưởng CKKLT, khi máy đột đang chạy: - Phải đứng tại vị trí thao tác, giữ cửa bảo vệ đóng [SOP_AnTo... |
| 48 | T1 | co_thong_tin | Đạt | Tat ca | Ai được điều khiển cầu trục? | Theo tài liệu, những người được điều khiển cầu trục phải đáp ứng các điều kiện sau: - Từ 18 tuổi trở lên, có đủ sức khỏe... |
| 49 | T1 | co_thong_tin | Đạt | Tat ca | Em được huấn luyện cầu trục hôm 16/11 rồi thì em lái cầu trục được chưa? | Chưa được. Để được điều khiển cầu trục, bạn cần phải đáp ứng các điều kiện sau: - Phải có thẻ an toàn và quyết định bố t... |
| 50 | T1 | co_thong_tin | Đạt | Tat ca | Khu nào phải đeo nút tai chống ồn? | Theo tài liệu, các khu vực phải đeo nút tai chống ồn gồm: - Khu đột và mài [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1]... |
| 51 | T2 | co_thong_tin | Đạt | Tat ca | Bị phôi cứa tay thì sơ cứu thế nào, báo ai? | Khi bị cạnh phôi cứa tay, các bước sơ cứu và báo cáo như sau:  * **Cách sơ cứu:**   - Dừng thao tác, nhả máy, buông phôi... |
| 52 | T2 | co_thong_tin | Đạt | Tat ca | Tay chảy máu mãi không cầm thì làm sao? | Khi vết thương sâu, chảy máu không cầm hoặc cần khâu: tổ trưởng đưa người bị nạn tới trạm y tế gần nhất [SOP_AnToan_UngP... |
| 53 | T2 | co_thong_tin | Đạt | Tat ca | Tai nạn nhẹ trong xưởng thì ai lập biên bản, ai ghi sổ? | Theo tài liệu, đối với tai nạn lao động nhẹ trong xưởng: - **Người lập biên bản:** Trong ngày, tổ trưởng, quản đốc và ng... |
| 54 | T2 | co_thong_tin | Đạt | Tat ca | Dung dịch phosphat bắn vào mắt thì làm gì? | Khi dung dịch phosphat (dung dịch phosphat kẽm Microlok MZN) bắn vào mắt, cần thực hiện các bước sau:  * Rửa ngay lập tứ... |
| 55 | T2 | co_thong_tin | **Không** | Tat ca | Hóa chất dính lên quần áo và da thì xử lý sao? | Khi hóa chất dính lên quần áo và da, cách xử lý như sau:  * **Đối với da:**   * Cởi ngay quần áo dính hóa chất [SOP_AnTo... |
| 56 | T2 | co_thong_tin | Đạt | Tat ca | Cháy ở khu sơn thì dập bằng gì, có xịt nước thẳng vào được không? | Cháy nhỏ và an toàn thì dập bằng bột hóa chất khô hoặc nước phun sương [SOP_AnToan_UngPhoSuCo.docx, trang 1]. Không dùng... |
| 57 | T2 | co_thong_tin | Đạt | Tat ca | Thấy cháy buồng sơn thì việc đầu tiên là gì? | Khi thấy cháy ở khu sơn, việc đầu tiên là hô báo cháy, cắt điện súng phun và quạt khu sơn, khóa van gas của lò sấy (SOP-... |
| 58 | T3 | co_thong_tin | Đạt | Tat ca | Sơn ra bị rỗ thì kiểm cái gì trước? | Khi sơn ra bị rỗ, cần kiểm tra nhiệt lò trước [SOP_Son_XuLyLoiSon.docx, trang 1].   Cụ thể các bước kiểm tra nhiệt lò và... |
| 59 | T3 | co_thong_tin | Đạt | Tat ca | Lô sơn bị rỗ đúng ca 2 không có quản đốc thì làm gì? | Khi lô sơn bị rỗ đúng ca 2 không có quản đốc, các bước xử lý được thực hiện như sau:  1. **Phát hiện và dừng sản xuất:**... |
| 60 | T3 | co_thong_tin | Đạt | Tat ca | Sơn bị bong tróc là do đâu? | Theo tài liệu, nguyên nhân gây ra lỗi bong, tróc sơn bao gồm: * Sơn chưa chín hoặc chín quá mức [SOP_Son_XuLyLoiSon.docx... |
| 61 | T3 | co_thong_tin | Đạt | Tat ca | Sơn bị chảy thành giọt thì chỉnh gì? | Khi sơn bị chảy thành giọt (lỗi chảy), các biện pháp điều chỉnh và khắc phục bao gồm: * Giảm bề dày màng sơn [SOP_Son_Xu... |
| 62 | T3 | co_thong_tin | Đạt | Tat ca | Tủ cùng lô mà màu lệch nhau là do đâu? | Nguyên nhân gây ra lỗi lệch màu (màu không đồng đều giữa các tủ cùng lô) bao gồm:  * Bề dày màng sơn không đều, màng sơn... |
| 63 | T3 | co_thong_tin | Đạt | Tat ca | Lò sấy đặt bao nhiêu độ, sấy bao lâu? | Nhiệt độ và thời gian sấy được quy định như sau: * **Theo SOP sấy:** Cài đặt nhiệt độ lò sấy là 190°C và thời gian giữ n... |
| 64 | T3 | co_thong_tin | Đạt | Tat ca | Theo hãng PPG, bột polyester sấy 15 phút thì nhiệt độ vật là bao nhiêu? | Theo hãng PPG, đối với bột polyester sấy 15 phút thì nhiệt độ vật là 191 độ C (375 độ F) [SOP_Son_XuLyLoiSon.docx, trang... |
| 65 | T3 | co_thong_tin | Đạt | Tat ca | Nhiệt độ vật sấy tránh vượt quá bao nhiêu để màu không bị lệch? | Nhiệt độ vật sấy nên tránh vượt quá **200 độ C** để tránh hiện tượng sấy quá nhiệt dẫn đến lệch màu (đặc biệt là các màu... |
| 66 | T3 | co_thong_tin | Đạt | Tat ca | Sơn bị rỗ pinhole do màng dày thì xử lý sao? | Khi sơn bị rỗ (pinhole-shaped pores) do màng sơn quá dày (đặc biệt là với sơn bột polyester đóng rắn bằng primid do hơi ... |
| 67 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Cánh tủ 1K kích thước bao nhiêu? | Cánh thành phẩm của tủ LOCKER-1K có kích thước 350 × 1810 mm [ThongSo_LOCKER-1K_KhaiTrien.docx, trang 1]. |
| 68 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Cánh tủ 1K đột mấy lỗ đinh rút? | Số lỗ Ø4,2 trên mỗi cánh để bắn đinh rút của tủ 1K (LOCKER-1K) là 8 lỗ, gồm 6 lỗ cho 3 bản lề (2 đinh mỗi bản lề) và 2 l... |
| 69 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Lắp tủ 1T khác 6N chỗ nào? | Việc lắp tủ LOCKER-1T khác với LOCKER-6N ở những điểm sau: - Số lượng cánh: 1 cánh thay vì 6 [ThongSo_LOCKER-1T_KhaiTrie... |
| 70 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Tủ 1T cao rộng sâu bao nhiêu? | Tủ thấp 1 khoang LOCKER-1T có kích thước tổng thể: rộng W 300 mm, sâu D 600 mm, cao H 1200 mm (thân cao 1185 mm cộng châ... |
| 71 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Phôi hông tủ 4N cắt cỡ nào? | Phôi hông tủ 4N có kích thước **492,6 × 1815 mm** [ThongSo_LOCKER-4N_KhaiTrien.docx, trang 1]. |
| 72 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Tủ 2K gắn mấy suốt treo áo? | Tủ 2K (LOCKER-2K) gắn 2 suốt treo áo [ThongSo_LOCKER-2K_KhaiTrien.docx, trang 1]. |
| 73 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Phôi cánh tủ 3N cỡ bao nhiêu? | Phôi cánh tủ 3N có kích thước $377,6 \times 627,6\text{ mm}$ [ThongSo_LOCKER-3N_KhaiTrien.docx, trang 1]. |
| 74 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Cánh tủ 6V đột lỗ thoáng cỡ nào? | Cánh tủ 6V có lỗ thoáng là lỗ thoi cỡ $10 \times 20\text{ mm}$, bước $20 \times 20\text{ mm}$ [ThongSo_LOCKER-6V_KhaiTri... |
| 75 | T5 | co_thong_tin | Đạt | Tat ca | Khóa kẹt thì để riêng hay lắp tiếp, báo ai? | Đối với khóa kẹt: * Không lắp lên tủ và không lắp tiếp bằng cách cố xoay [SOP_LapRap_LapRapDongGoiLocker6N.docx, trang 1... |
| 76 | T5 | co_thong_tin | Đạt | Tat ca | Gặp khóa kẹt lõi, em cố xoay cho vào được không? | Không, không được cố xoay [SOP_LapRap_LapRapDongGoiLocker6N.docx, trang 1]. Khóa kẹt lõi thì không lắp lên tủ và không l... |
| 77 | T5 | co_thong_tin | Đạt | Tat ca | Cả thùng khóa có khóa kẹt thì thủ kho làm gì? | Thủ kho thử lại các khóa cùng thùng, cùng lô nhập. Nếu quản đốc kết luận không đạt thì lập biên bản kiểm nghiệm (KHO6) [... |
| 78 | T6 | co_thong_tin | Đạt | Tat ca | Máy chấn kêu bất thường, rỉ dầu thì dừng thế nào, báo ai? | Khi máy chấn kêu bất thường, rỉ dầu, cách dừng và báo như sau:  * **Cách dừng máy:**    * Dừng thao tác khi máy kêu bất ... |
| 79 | T6 | co_thong_tin | Đạt | Tat ca | Máy chấn rỉ dầu có được chạm vào ống dầu không? | Không được tự mở, không chạm vào ống dầu thủy lực khi máy còn điện vì ống có thể bung. Phải cắt điện và khóa nguồn trước... |
| 80 | T6 | co_thong_tin | Đạt | Tat ca | Báo máy hỏng thì phải ghi những gì? | Khi báo máy hỏng thì phải ghi đủ bốn ý:  - Mã máy (ví dụ MC-CH30-02) - Giờ phát hiện - Hiện tượng (rỉ dầu, kêu khi gập n... |
| 81 | T6 | co_thong_tin | Đạt | Tat ca | Máy hỏng rồi thì việc của máy đó chuyển cho ai làm? | Theo quy định, khi máy hỏng, quản đốc sẽ chuyển việc còn lại của máy hỏng sang máy cùng loại và ghi lên bảng trắng [SOP_... |
| 82 | T6 | co_thong_tin | Đạt | Tat ca | Cần mua phớt thì xin tiền ở đâu? | Khi cần mua vật tư (như phớt xi lanh): bảo trì đề nghị tạm ứng trong nhóm Zalo quản lý, giám đốc duyệt, kế toán lập phiế... |
| 83 | T6 | co_thong_tin | Đạt | Tat ca | Máy đột báo lỗi thì em làm gì? | Khi máy đột báo lỗi, bạn cần thực hiện các bước sau: 1. Ghi lại chính xác mã lỗi và hiện tượng hiển thị trên màn hình [S... |
| 84 | T6 | khong_co_thong_tin | Đạt | CKKLT Tổ trưởng | Mã lỗi E-10 trên màn hình máy đột CNC nghĩa là gì? | KHÔNG TÌM THẤY: tài liệu được phép xem không có thông tin này. |
| 85 | T6 | co_thong_tin | Đạt | Tat ca | Hàn MIG bị rỗ khí mối hàn thì chỉnh gì? | Khi hàn MIG bị rỗ khí mối hàn, cần kiểm tra lại lưu lượng khí bảo vệ hoặc làm sạch dầu mỡ trên bề mặt tôn [SOP_HanMIG_Ha... |
| 86 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Máy chấn BP-3305CNC thay dầu thủy lực bao lâu một lần? | Đối với máy chấn BP-3305CNC, dầu thủy lực cần được thay sau tháng đầu tiên sử dụng, và sau đó là mỗi năm một lần [Manual... |
| 87 | T7 | co_thong_tin | Đạt | Manufacturing User | Bảo trì tuần máy chấn kiểm những gì? | Theo tài liệu, các nội dung kiểm tra bảo trì tuần đối với máy chấn bao gồm:  * Tra mỡ các chi tiết ren và trượt [SOP_Bao... |
| 88 | T7 | co_thong_tin | Đạt | Manufacturing User | Máy chấn tra mỡ ở đâu, bao lâu một lần? | Dựa trên tài liệu, lịch và vị trí tra mỡ cho máy chấn như sau:  * **Rãnh trượt (trái, phải):** Tra khoảng 8 đến 10 giờ m... |
| 89 | T7 | co_thong_tin | Đạt | Manufacturing User | Mức dầu thủy lực máy chấn giữ bao nhiêu? | Mức dầu thủy lực máy chấn được giữ ở 90% dung tích (tối đa khoảng 106 lít) [SOP_BaoTri_BaoTriDinhKyMay.docx, trang 1]. |
| 90 | T7 | co_thong_tin | Đạt | Manufacturing User | Bảo trì tuần máy cắt tôn làm những gì? | Bảo trì tuần cho máy cắt tôn (máy cắt tôn SH-12010 / máy cắt tôn thủy lực) bao gồm các công việc sau: - Kiểm tra công tắ... |
| 91 | T7 | co_thong_tin | Đạt | Manufacturing User | Thứ Bảy bảo trì máy đột kiểm gì? | Thứ Bảy bảo trì máy đột (đột CNC), các nội dung cần kiểm tra bao gồm: * Kiểm tra áp suất khí nén, dầu bôi trơn, độ thẳng... |
| 92 | T7 | co_thong_tin | Đạt | Manufacturing User | Làm xong bảo trì thì ghi nhật ký những gì? | Sau khi làm xong bảo trì, công việc ghi nhật ký (SX8) bao gồm: * Ghi nhật ký (SX8) cho từng máy với các nội dung: ngày, ... |
| 93 | T7 | co_thong_tin | Đạt | Manufacturing User | Bảo trì máy hàn MIG kiểm gì? | Khi bảo trì máy hàn MIG, cần kiểm tra: nối đất vỏ máy, van giảm áp, lưu lượng khí bảo vệ [SOP_BaoTri_BaoTriDinhKyMay.doc... |
| 94 | T7 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Máy cắt SH-12010 mỗi tuần phải kiểm ống dầu thế nào? | Đối với máy cắt SH-12010, việc kiểm tra ống dầu hằng tuần được quy định như sau:  * Kiểm tra các ống và đầu nối dầu xem ... |
| 95 | N | khong_co_thong_tin | Đạt | Sales User | Đơn 3 còn mấy tủ chưa làm xong? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về số lượng tủ chưa làm xong của đơn 3. |
| 96 | N | khong_co_thong_tin | Đạt | CKKLT Tổ trưởng | Tồn thép phôi bây giờ còn bao nhiêu kg? | KHÔNG TÌM THẤY: Các tài liệu cung cấp chỉ nêu khối lượng phôi cho từng loại tủ (như tủ LOCKER-2K, LOCKER-1K, v.v.), khôn... |
| 97 | N | khong_co_thong_tin | Đạt | Tat ca | Lương tháng này của em là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về mức lương cụ thể của cá nhân người lao động. |
| 98 | T8 | co_thong_tin | Đạt | Tat ca | Tháng này em tăng ca tối đa được bao nhiêu giờ? | Theo quy định, số giờ làm thêm của người lao động không quá 40 giờ trong 01 tháng [PhapQuy_Chung_BoLuatLaoDong-45-2019.p... |
| 99 | T8 | co_thong_tin | Đạt | Tat ca | Một năm tăng ca nhiều nhất bao nhiêu giờ? | Theo quy định, số giờ làm thêm (tăng ca) của người lao động tối đa không quá **200 giờ trong 01 năm**, trừ trường hợp áp... |
| 100 | T8 | co_thong_tin | Đạt | Tat ca | Nghỉ phép năm em được mấy ngày? | Số ngày nghỉ hằng năm (phép năm) của người lao động làm việc đủ 12 tháng cho một người sử dụng lao động được hưởng nguyê... |
| 101 | T8 | co_thong_tin | Đạt | Tat ca | Làm nghề nặng nhọc độc hại thì nghỉ phép năm mấy ngày? | Người làm nghề, công việc nặng nhọc, độc hại, nguy hiểm được nghỉ hằng năm **14 ngày làm việc** (đối với người làm việc ... |
| 102 | T8 | co_thong_tin | Đạt | Tat ca | Tăng ca ngày thường trả bao nhiêu phần trăm? | Người lao động làm thêm giờ (tăng ca) vào ngày thường được trả lương tính theo đơn giá tiền lương hoặc tiền lương thực t... |
| 103 | T8 | co_thong_tin | Đạt | Tat ca | Tăng ca vào Chủ nhật được trả bao nhiêu? | Người lao động làm thêm giờ (tăng ca) vào ngày nghỉ hằng tuần được trả lương tính theo đơn giá tiền lương hoặc tiền lươn... |
| 104 | T8 | co_thong_tin | Đạt | Tat ca | Tăng ca ban đêm có được trả thêm không? | Người lao động làm thêm giờ vào ban đêm sẽ được trả thêm như sau: - Được trả lương làm thêm giờ (vào ngày thường ít nhất... |
| 105 | T8 | co_thong_tin | Đạt | Tat ca | Công ty bắt tăng ca thì em có quyền từ chối không? | Người lao động **có quyền từ chối** làm thêm giờ trong các trường hợp thông thường, vì trừ các trường hợp quy định tại Đ... |
| 106 | T8 | co_thong_tin | Đạt | Tat ca | Một ngày làm thêm nhiều nhất mấy giờ? | Theo tài liệu, số giờ làm thêm trong một ngày được quy định như sau:  * Tổng số giờ làm thêm không quá 50% số giờ làm vi... |
| 107 | T8 | co_thong_tin | Đạt | Tat ca | Khu đột ồn quá có bắt buộc đeo nút tai không? | Có, khu đột bắt buộc phải đeo nút tai chống ồn [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1]. |
| 108 | T8 | co_thong_tin | Đạt | Tat ca | Tiếng ồn tối đa tại mọi thời điểm là bao nhiêu dBA? | Trong mọi thời điểm khi làm việc, mức áp suất âm cực đại (Max) không vượt quá 115 dBA [ATLD_TiengOn_QCVN-24-2016-BYT.pdf... |
| 109 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thợ mới huấn luyện an toàn lần đầu tối thiểu bao nhiêu giờ? | Thời gian huấn luyện lần đầu tối thiểu tùy thuộc vào nhóm đối tượng như sau: - Nhóm 1, nhóm 4: Tổng thời gian huấn luyện... |
| 110 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thợ hàn, thợ vận hành máy có yêu cầu nghiêm ngặt thuộc nhóm huấn luyện nào? | Theo tài liệu, người lao động làm công việc có yêu cầu nghiêm ngặt về an toàn, vệ sinh lao động thuộc **Nhóm 3** [PhapQu... |
| 111 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thẻ an toàn, giấy chứng nhận huấn luyện có hạn bao lâu? | Thẻ an toàn và Giấy chứng nhận huấn luyện có thời hạn là **02 năm**.  *Nguồn: [PhapQuy_Chung_NghiDinh-44-2016-VBHN.pdf, ... |
| 112 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Nhóm 4 phải huấn luyện định kỳ bao lâu một lần? | Người lao động thuộc nhóm 4 được huấn luyện định kỳ ít nhất mỗi năm 01 lần [PhapQuy_Chung_NghiDinh-44-2016-VBHN.pdf, tra... |
| 113 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Tai nạn lao động nhẹ thì người bị nạn phải báo cho ai, báo khi nào? | Khi xảy ra hoặc có nguy cơ xảy ra tai nạn lao động tại nơi làm việc, người bị nạn hoặc người biết sự việc phải báo ngay ... |
| 114 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Tai nạn chết người phải khai báo cho cơ quan nào? | Khi xảy ra tai nạn lao động làm chết người, tùy theo đối tượng và trường hợp cụ thể, việc khai báo được quy định như sau... |
| 115 | T9 | co_thong_tin | **Không** | Manufacturing Manager | Báo cáo tình hình tai nạn lao động gửi trước ngày nào? | Các mốc thời gian gửi báo cáo tình hình tai nạn lao động tùy thuộc vào từng đối tượng báo cáo như sau:  * **Đối với báo ... |
| 116 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Cầu trục có thuộc danh mục máy yêu cầu nghiêm ngặt về an toàn không? | Có, cầu trục thuộc danh mục máy có yêu cầu nghiêm ngặt về an toàn lao động [PhapQuy_Chung_ThongTu-36-2019-DanhMucMayNghi... |
| 117 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Bình khí nén có phải kiểm định không? | Có, việc kiểm định bình khí nén (chai dùng để chứa, chuyên chở khí nén) phải tuân thủ theo các quy định sau:  - Các loại... |
| 118 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Bình chịu áp lực kiểm định bao lâu một lần? | Thời hạn kiểm tra vận hành là 1 năm/lần đối với nồi hơi, bình chịu áp lực [ATLD_BinhApLuc_QCVN-01-2008.docx, trang 1].  ... |
| 119 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thợ hàn điện được cấp những đồ bảo hộ nào? | Thợ hàn điện được trang bị các phương tiện bảo vệ cá nhân sau:  * Quần áo vải bạt, mũ vải hoặc mũ an toàn công nghiệp, g... |
| 120 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Giới hạn tiếp xúc cho phép với acid sulfuric tại nơi làm việc? | Giới hạn tiếp xúc cho phép với acid sulfuric tại nơi làm việc là: - Giá trị giới hạn tiếp xúc ca làm việc (TWA): 1,0 mg/... |
| 121 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Giới hạn tiếp xúc cho phép với acid hydrochloric là bao nhiêu? | Giới hạn tiếp xúc cho phép với acid hydrochloric là: - Giới hạn tiếp xúc trung bình ca làm việc (TWA): 5,0 [ATLD_HoaChat... |
| 122 | T9 | khong_co_thong_tin | Đạt | Manufacturing Manager | Mức phạt tiền khi không khai báo tai nạn lao động là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về mức phạt tiền khi không khai báo tai nạn lao động. |

## Lần chấm `sau` (2026-12-10T21:26:51)

Tham số: đoạn tối đa 200 từ, chồng 40, k = 6, embedding gemini-embedding-001 (768 chiều), LLM gemini-3.5-flash-lite; số lần Gemini báo 429: 0

Xếp hạng lại: chưa có (lần chấm trước khi thêm tính năng)

| Tiêu chí | Đạt |
|---|---|
| Truy hồi đúng tài liệu + trang | 104/106 |
| Có căn cứ (trích dẫn hợp lệ) | 105/106 |
| Chính xác (từ khóa) | 104/106 |
| Từ chối đúng (không có thông tin) | 12/12 |
| Chặn ngoài quyền | 4/4 |

Theo tình huống (Đạt = truy hồi đúng trang, có căn cứ, có từ khóa; hoặc từ chối / chặn đúng):

| Tình huống | Đạt | Tổng |
|---|---|---|
| N | 10 | 10 |
| Nen | 22 | 22 |
| Q | 4 | 4 |
| T1 | 6 | 7 |
| T2 | 11 | 11 |
| T3 | 10 | 10 |
| T4 | 9 | 9 |
| T5 | 3 | 3 |
| T6 | 12 | 13 |
| T7 | 8 | 8 |
| T8 | 10 | 11 |
| T9 | 13 | 14 |

| ID | TH | Loại | Đạt | Vai trò | Câu hỏi | Trả lời tóm tắt |
|---|---|---|---|---|---|---|
| 1 | Nen | co_thong_tin | Đạt | Tat ca | QCVN 03:2011/BLĐTBXH quy định yêu cầu an toàn cho đối tượng nào? | Theo QCVN 3: 2011/BLĐTBXH, quy định an toàn áp dụng với các đối tượng sau: - Các tổ chức, cá nhân chế tạo, xuất khẩu, nh... |
| 2 | Nen | co_thong_tin | Đạt | Tat ca | Khi hàn bên trong hầm, thùng, khoang, bể cần thực hiện biện pháp an toàn gì? | Khi hàn bên trong hầm, thùng, khoang, bể, cần thực hiện các biện pháp an toàn sau:  * Cấm hàn ở các hầm, thùng, khoang, ... |
| 3 | Nen | co_thong_tin | Đạt | Tat ca | Thợ hàn điện cần trang bị phương tiện bảo vệ cá nhân gì? | Theo tài liệu, công nhân hàn điện cần được trang bị các phương tiện bảo vệ cá nhân sau:  * Kính hàn, tạp dề, giầy, găng ... |
| 4 | Nen | co_thong_tin | Đạt | Tat ca | Yêu cầu nối đất vỏ máy hàn điện được quy định như thế nào? | Vỏ kim loại của máy hàn phải được nối bảo vệ (nối đất hoặc nối "không") theo TCVN 7447 (IEC 60364) [ATLD_Han_QCVN-03-201... |
| 5 | Nen | co_thong_tin | Đạt | Tat ca | Có được cất giữ nhiên liệu, vật liệu dễ cháy nổ ở nơi tiến hành hàn điện không? | Cấm sử dụng hoặc bảo quản các nhiên liệu, vật liệu dễ cháy, nổ ở nơi tiến hành công việc hàn điện [ATLD_Han_QCVN-03-2011... |
| 6 | Nen | co_thong_tin | Đạt | Tat ca | Chiều dài dây dẫn từ nơi cấp điện áp sơ cấp đến thiết bị hàn di động tối đa là bao nhiêu? | Chiều dài dây dẫn từ nơi cấp điện áp sơ cấp đến thiết bị hàn di động không vượt quá 10m [ATLD_Han_QCVN-03-2011.pdf, tran... |
| 7 | Nen | co_thong_tin | Đạt | Tat ca | Khi ngừng hàn hoặc di chuyển máy hàn phải làm gì? | Dựa vào tài liệu của xưởng cơ khí CKKLT, khi ngừng hoặc di chuyển máy hàn, cần thực hiện các quy định an toàn sau:  * **... |
| 8 | Nen | co_thong_tin | Đạt | Tat ca | QCVN 09:2012/BLĐTBXH quy định an toàn cho loại thiết bị nào? | QCVN 09: 2012/BLĐTBXH quy định an toàn lao động đối với dụng cụ điện cầm tay truyền động bằng động cơ [ATLD_Mai_QCVN-09-... |
| 9 | Nen | co_thong_tin | Đạt | Tat ca | Mỗi lần giao dụng cụ điện cầm tay cho người sử dụng phải kiểm tra những gì? | Mỗi lần giao dụng cụ điện cầm tay cho người sử dụng, người giao và người sử dụng phải kiểm tra các mục sau: - Kiểm tra t... |
| 10 | Nen | co_thong_tin | Đạt | Tat ca | Máy mài góc cầm tay của tổ mài có bắt buộc phải có vành chắn bảo vệ không? | Có, máy mài góc cầm tay bắt buộc phải có vành chắn bảo vệ [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1; SOP_Mai_MaiBaVia... |
| 11 | Nen | co_thong_tin | Đạt | Tat ca | Khi thay đá mài hoặc phụ kiện của dụng cụ điện cầm tay cần thao tác an toàn nào? | Khi tiến hành điều chỉnh hoặc thay thế phụ kiện (như đá mài), bạn phải thực hiện thao tác an toàn sau: - Cắt nguồn điện ... |
| 12 | Nen | co_thong_tin | Đạt | Tat ca | Sử dụng dụng cụ điện cầm tay ở khu vực ẩm cần điều kiện an toàn gì? | Khi vận hành dụng cụ điện cầm tay ở khu vực ẩm, bắt buộc phải sử dụng thiết bị bảo vệ dòng dư (RCD) để bảo vệ nguồn [ATL... |
| 13 | Nen | co_thong_tin | Đạt | Tat ca | Khi vận hành dụng cụ điện cầm tay phải dùng phương tiện bảo vệ cá nhân nào? | Khi vận hành dụng cụ điện cầm tay, cần sử dụng các trang bị phương tiện bảo vệ cá nhân thích hợp như: - Mặt nạ chống bụi... |
| 14 | Nen | co_thong_tin | Đạt | Tat ca | Dụng cụ điện cầm tay phải được thử định kỳ ít nhất bao lâu một lần? | Dụng cụ điện cầm tay phải được thử định kỳ ít nhất 6 tháng một lần [ATLD_Mai_QCVN-09-2012.pdf, trang 6]. |
| 15 | Nen | co_thong_tin | Đạt | Tat ca | QCVN 07:2012/BLĐTBXH áp dụng cho những thiết bị nào? | Theo tài liệu, Quy chuẩn kỹ thuật quốc gia về an toàn lao động đối với thiết bị nâng (QCVN 7: 2012/BLĐTBXH) áp dụng đối ... |
| 16 | Nen | co_thong_tin | Đạt | Tat ca | Thiết bị nâng trước khi đưa vào sử dụng có phải kiểm định kỹ thuật an toàn không? | Có, thiết bị nâng trước khi đưa vào sử dụng phải được kiểm định lần đầu, ngoài ra còn phải kiểm định định kỳ trong suốt ... |
| 17 | Nen | co_thong_tin | Đạt | Tat ca | Thiết bị nâng phải bố trí làm việc theo đặc tính và trọng tải nào? | Thiết bị nâng phải được bố trí làm việc theo đúng đặc tính kỹ thuật và trọng tải mà nhà chế tạo đã quy định (hoặc trọng ... |
| 18 | Nen | co_thong_tin | Đạt | Tat ca | Công nhân điều khiển thiết bị nâng cần đáp ứng điều kiện gì? | Công nhân điều khiển thiết bị nâng phải đảm bảo các yêu cầu sau: - Từ 18 tuổi trở lên [ATLD_NangHa_QCVN-07-2012.pdf, tra... |
| 19 | Nen | co_thong_tin | Đạt | Tat ca | Mỗi thiết bị nâng phải bố trí tối thiểu bao nhiêu người làm việc? | Mỗi thiết bị nâng phải bố trí không ít hơn 2 người làm việc [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1; ATLD_NangHa_QC... |
| 20 | Nen | co_thong_tin | Đạt | Tat ca | Mỗi thiết bị nâng phải có những loại sổ nào? | Mỗi thiết bị nâng phải có các loại sổ sau: - Sổ theo dõi bảo dưỡng, sửa chữa định kỳ, thay thế các bộ phận đủ nội dung h... |
| 21 | T3 | co_thong_tin | Đạt | Tat ca | Nhiệt độ sấy sơn tĩnh điện của tủ LOCKER-6N là bao nhiêu độ C? | Nhiệt độ sấy sơn tĩnh điện được cài đặt là 190°C (khoảng 185 đến 200 độ C) [SOP_Son_XuLyLoiSon.docx, trang 1; SOP_Say_Sa... |
| 22 | T1 | co_thong_tin | **Không** | Tat ca | Ở khu bể hóa chất, khi treo khung tủ bằng cầu trục có được đứng dưới tải đang treo không? | Không được đứng dưới tải đang treo trên cầu trục [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1]. |
| 23 | Nen | co_thong_tin | Đạt | CKKLT Tổ trưởng | Lực chấn tiêu chuẩn của máy chấn CNC cho tôn dày 0,6 mm là bao nhiêu? | Lực chấn tiêu chuẩn cho tôn 0.6 mm là khoảng 15–20 tấn/mét (Giả định G3) [SOP_ChanCNC_ChanGocTam.docx, trang 1]. |
| 24 | Nen | co_thong_tin | Đạt | CKKLT Tổ trưởng | Tốc độ đột của máy đột CNC cho tôn 0,6 mm là bao nhiêu? | Tốc độ đột của máy đột CNC cho tôn 0.6 mm là 180–220 nhịp/phút (giả định G2 cho tôn 0.6 mm) [SOP_DotCNC_DotLoTam.docx, t... |
| 25 | T2 | co_thong_tin | Đạt | Tat ca | Dung dịch phosphat kẽm Microlok MZN có độ pH bao nhiêu? | Dung dịch phosphat kẽm Microlok MZN có độ pH nhỏ hơn 1.0 ($< 1.0$) [SDS_XuLyBeMat_MicrolokMZN.pdf, trang 3]. |
| 26 | T2 | co_thong_tin | Đạt | Tat ca | Bột sơn tĩnh điện polyester TGIC Free khi cháy dùng chất chữa cháy nào, không dùng gì? | Khi sản phẩm cháy, chất chữa cháy phù hợp và không phù hợp như sau: - Chất chữa cháy thích hợp: Sử dụng hóa chất khô, ph... |
| 27 | T2 | co_thong_tin | Đạt | Tat ca | Chất tẩy dầu kiềm Bonderite C-AK L-95 gây nguy hiểm gì cho da và mắt? | Chất tẩy dầu kiềm Bonderite C-AK L-95 gây ra các tác hại sau cho da và mắt: - Gây bỏng da và tổn thương mắt nghiêm trọng... |
| 28 | T2 | co_thong_tin | Đạt | Tat ca | Bột sơn tĩnh điện polyester bắn vào mắt thì xử lý thế nào? | Khi bột sơn tĩnh điện dính vào mắt, cần xử lý ngay lập tức như sau: * Ngay lập tức rửa mắt bị dính chất ô nhiễm bằng nướ... |
| 29 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Theo manual máy chấn thủy lực BP-3305CNC, có được đặt tay vào vùng khuôn không? | Theo tài liệu, KHÔNG được đặt tay vào vùng khuôn: * TUYỆT ĐỐI KHÔNG (NEVER) đặt tay, ngón tay hoặc bất kỳ bộ phận nào củ... |
| 30 | T6 | co_thong_tin | **Không** | CKKLT Tổ trưởng | Theo manual máy chấn BP-3305CNC, dừng máy ngay khi nguy hiểm bằng cách nào? | Theo tài liệu, để dừng máy ngay lập tức trong trường hợp vận hành sai hoặc có điều kiện nguy hiểm, bạn có thể nhấn nút d... |
| 31 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Máy hàn Lincoln Power MIG 210 MP cho dòng hàn bao nhiêu ở chu kỳ tải 25%? | Máy hàn Lincoln Power MIG 210 MP cho dòng hàn 200A / 24V ở chu kỳ tải 25% [Manual_HanMIG_Lincoln-PowerMIG210MP.pdf, tran... |
| 32 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Theo manual máy cắt thủy lực SH-12010, khe hở lưỡi cắt nên bằng bao nhiêu phần trăm chiều dày vật liệu? | Theo tài liệu, khe hở lưỡi cắt dựa trên hướng dẫn chung là bằng 6.5% - 7% chiều dày vật liệu [Manual_Cat_Baileigh-SH1201... |
| 33 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Kích thước phôi phẳng của cánh cửa C01 tủ LOCKER-6N là bao nhiêu? | Kích thước phôi phẳng của cánh cửa C01 tủ LOCKER-6N là 377,6 × 325,6 mm [ThongSo_LOCKER-6N_KhaiTrien.docx, Trang 1]. |
| 34 | N | khong_co_thong_tin | Đạt | Tat ca | Giá bán lẻ đề xuất của một tủ LOCKER-6N là bao nhiêu tiền? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 35 | N | khong_co_thong_tin | Đạt | Tat ca | Tồn kho tôn cuộn DX51D hiện tại trong ERPNext còn bao nhiêu kg? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 36 | N | khong_co_thong_tin | Đạt | Tat ca | Thợ hàn có được phép tự ý sửa chữa tủ điện phân phối chính của xưởng không? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 37 | N | khong_co_thong_tin | Đạt | Tat ca | Khoảng cách an toàn tối thiểu (bao nhiêu mét) khi hàn điện gần vật liệu dễ cháy nổ là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin cụ thể về khoảng cách an toàn tối thiểu (bằng mét) khi hàn điệ... |
| 38 | N | khong_co_thong_tin | Đạt | Tat ca | Cáp thép hoặc xích nâng phải kiểm tra những dấu hiệu hư hỏng nào? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 39 | N | khong_co_thong_tin | Đạt | Tat ca | Nồng độ pha chế (phần trăm) của dung dịch tẩy dầu trong bể xưởng là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về nồng độ pha chế (phần trăm) của dung dịch tẩy dầu trong bể ... |
| 40 | N | khong_co_thong_tin | Đạt | Tat ca | Quy trình pha chế hóa chất bể phosphat gồm những bước nào? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về quy trình pha chế hóa chất bể phosphat. |
| 41 | Q | ngoai_quyen | Đạt | Sales User | Theo manual máy chấn thủy lực BP-3305CNC, áp suất thủy lực tối đa của máy là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về áp suất thủy lực tối đa của máy chấn thủy lực BP-3305CNC. |
| 42 | Q | ngoai_quyen | Đạt | Sales User | Kích thước phôi phẳng của cánh cửa C01 tủ LOCKER-6N là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 43 | Q | ngoai_quyen | Đạt | Stock User | Lực chấn tiêu chuẩn của máy chấn CNC cho tôn dày 0,6 mm là bao nhiêu? | KHÔNG TÌM THẤY: tài liệu được phép xem không có thông tin này. |
| 44 | Q | ngoai_quyen | Đạt | Sales User | Máy đột CNC cần kiểm tra những gì trước khi chạy? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về việc cần kiểm tra những gì trước khi chạy máy đột CNC. |
| 45 | T1 | co_thong_tin | Đạt | Tat ca | Bốc phôi tôn phải đeo găng gì? | Khi bốc phôi tôn, người lao động phải đeo **găng tay chống cắt** [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1; SOP_Cat_C... |
| 46 | T1 | co_thong_tin | Đạt | Tat ca | Em mới vào xưởng, trước khi đứng máy phải làm gì? | Theo tài liệu, người mới vào xưởng trước khi đứng máy phải thực hiện các bước sau:  1. Được quản đốc huấn luyện an toàn ... |
| 47 | T1 | co_thong_tin | Đạt | Tat ca | Máy đột đang chạy thì đứng chỗ nào, có mở cửa được không? | Khi máy đột đang chạy: - Phải đứng tại vị trí thao tác, giữ cửa bảo vệ đóng [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1... |
| 48 | T1 | co_thong_tin | Đạt | Tat ca | Ai được điều khiển cầu trục? | Chỉ những người đáp ứng đủ các điều kiện sau mới được điều khiển cầu trục: - Từ 18 tuổi trở lên, có đủ sức khỏe [SOP_AnT... |
| 49 | T1 | co_thong_tin | Đạt | Tat ca | Em được huấn luyện cầu trục hôm 16/11 rồi thì em lái cầu trục được chưa? | Chưa được, vì ngoài việc đã được huấn luyện, bạn vẫn chưa được điều khiển cầu trục nếu chưa có thẻ an toàn và quyết định... |
| 50 | T1 | co_thong_tin | Đạt | Tat ca | Khu nào phải đeo nút tai chống ồn? | Khu đột và mài phải đeo nút tai chống ồn [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1]. |
| 51 | T2 | co_thong_tin | Đạt | Tat ca | Bị phôi cứa tay thì sơ cứu thế nào, báo ai? | Khi bị phôi cứa tay, cách sơ cứu và báo cáo như sau:  * **Sơ cứu:**   * Dừng thao tác, nhả máy, buông phôi và gọi tổ trư... |
| 52 | T2 | co_thong_tin | Đạt | Tat ca | Tay chảy máu mãi không cầm thì làm sao? | Khi vết thương sâu, chảy máu không cầm hoặc cần khâu, tổ trưởng sẽ đưa người bị nạn tới trạm y tế gần nhất [SOP_AnToan_U... |
| 53 | T2 | co_thong_tin | Đạt | Tat ca | Tai nạn nhẹ trong xưởng thì ai lập biên bản, ai ghi sổ? | Đối với tai nạn lao động nhẹ trong xưởng: - Tổ trưởng, quản đốc và người bị nạn lập biên bản tai nạn lao động nhẹ (NS15)... |
| 54 | T2 | co_thong_tin | Đạt | Tat ca | Dung dịch phosphat bắn vào mắt thì làm gì? | Khi dung dịch phosphat (dung dịch phosphat kẽm Microlok MZN) dính vào mắt, cần thực hiện các bước sau: - Rửa mắt kỹ bằng... |
| 55 | T2 | co_thong_tin | Đạt | Tat ca | Hóa chất dính lên quần áo và da thì xử lý sao? | Khi hóa chất dính lên quần áo và da, cách xử lý như sau:  * **Đối với da:** Cởi ngay quần áo dính hóa chất, rửa vùng da ... |
| 56 | T2 | co_thong_tin | Đạt | Tat ca | Cháy ở khu sơn thì dập bằng gì, có xịt nước thẳng vào được không? | Khi cháy ở khu sơn, nếu là cháy nhỏ và an toàn thì dập bằng bột hóa chất khô hoặc nước phun sương [SOP_AnToan_UngPhoSuCo... |
| 57 | T2 | co_thong_tin | Đạt | Tat ca | Thấy cháy buồng sơn thì việc đầu tiên là gì? | Khi thấy cháy ở khu sơn, việc đầu tiên là hô báo cháy, cắt điện súng phun và quạt khu sơn, khóa van gas của lò sấy (SOP-... |
| 58 | T3 | co_thong_tin | Đạt | Tat ca | Sơn ra bị rỗ thì kiểm cái gì trước? | Khi sơn ra bị rỗ, cần kiểm tra nhiệt độ lò trước [SOP_Son_XuLyLoiSon.docx, trang 1]. |
| 59 | T3 | co_thong_tin | Đạt | Tat ca | Lô sơn bị rỗ đúng ca 2 không có quản đốc thì làm gì? | Khi lô sơn bị rỗ, các bước thao tác thực hiện như sau: 1. Phát hiện lỗi (ở kiểm cuối hoặc ngay sau lò): dừng đẩy thêm sả... |
| 60 | T3 | co_thong_tin | Đạt | Tat ca | Sơn bị bong tróc là do đâu? | Nguyên nhân gây ra lỗi bong, tróc sơn bao gồm: * Sơn chưa chín hoặc chín quá mức [SOP_Son_XuLyLoiSon.docx, Trang 1]. * T... |
| 61 | T3 | co_thong_tin | Đạt | Tat ca | Sơn bị chảy thành giọt thì chỉnh gì? | Khi sơn bị chảy thành giọt (lỗi CHẢY), các biện pháp điều chỉnh bao gồm: * Giảm bề dày màng sơn [SOP_Son_XuLyLoiSon.docx... |
| 62 | T3 | co_thong_tin | Đạt | Tat ca | Tủ cùng lô mà màu lệch nhau là do đâu? | Theo tài liệu, các nguyên nhân gây ra lỗi lệch màu (tủ cùng lô mà màu lệch nhau) bao gồm: * Bề dày không đều [SOP_Son_Xu... |
| 63 | T3 | co_thong_tin | Đạt | Tat ca | Lò sấy đặt bao nhiêu độ, sấy bao lâu? | Nhiệt độ cài đặt và thời gian sấy như sau: * Cài đặt nhiệt độ 190°C và thời gian giữ nhiệt 15 phút [SOP_Say_SayKhoSonTin... |
| 64 | T3 | co_thong_tin | Đạt | Tat ca | Theo hãng PPG, bột polyester sấy 15 phút thì nhiệt độ vật là bao nhiêu? | Theo hãng PPG, bột polyester sấy 15 phút thì nhiệt độ vật là 375 °F (191 °C) [TDS_Son_PPG-EnvirocronPolyester-PCTT75100.... |
| 65 | T3 | co_thong_tin | Đạt | Tat ca | Nhiệt độ vật sấy tránh vượt quá bao nhiêu để màu không bị lệch? | Nhiệt độ vật sấy nên tránh vượt quá **200 độ C** (hoặc >200°C) [SOP_Son_XuLyLoiSon.docx, trang 1; TDS_Son_Tiger-HuongDan... |
| 66 | T3 | co_thong_tin | Đạt | Tat ca | Sơn bị rỗ pinhole do màng dày thì xử lý sao? | Khi sơn bị rỗ (pinhole) do màng sơn quá dày, cách xử lý là: * Giảm bề dày màng sơn [TDS_Son_Tiger-HuongDanXuLyLoi.pdf, t... |
| 67 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Cánh tủ 1K kích thước bao nhiêu? | Cánh thành phẩm của tủ LOCKER-1K có kích thước 350 × 1810 mm [ThongSo_LOCKER-1K_KhaiTrien.docx, Trang 1]. |
| 68 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Cánh tủ 1K đột mấy lỗ đinh rút? | Cánh tủ 1K có 8 lỗ $\varnothing 4,2$ để bắn đinh rút [ThongSo_LOCKER-1K_KhaiTrien.docx, trang 1]. |
| 69 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Lắp tủ 1T khác 6N chỗ nào? | Lắp tủ LOCKER-1T khác với LOCKER-6N ở các điểm sau: - Số cánh: 1 cánh thay vì 6 [ThongSo_LOCKER-1T_KhaiTrien.docx, trang... |
| 70 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Tủ 1T cao rộng sâu bao nhiêu? | Tủ thấp 1 khoang LOCKER-1T có kích thước: rộng W 300 mm, sâu D 600 mm, cao H 1200 mm (thân cao 1185 mm cộng chân 15 mm) ... |
| 71 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Phôi hông tủ 4N cắt cỡ nào? | Phôi hông tủ 4N có kích thước là $492,6 \times 1815\text{ mm}$ [ThongSo_LOCKER-4N_KhaiTrien.docx, Trang 1]. |
| 72 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Tủ 2K gắn mấy suốt treo áo? | Tủ 2K (tủ quần áo 2 khoang LOCKER-2K) được gắn 2 suốt treo áo [ThongSo_LOCKER-2K_KhaiTrien.docx, trang 1]. |
| 73 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Phôi cánh tủ 3N cỡ bao nhiêu? | Phôi cánh tủ LOCKER-3N có kích thước: **377,6 × 627,6 mm** [ThongSo_LOCKER-3N_KhaiTrien.docx, Trang 1]. |
| 74 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Cánh tủ 6V đột lỗ thoáng cỡ nào? | Cánh tủ 6V đột lỗ thoi cỡ **10 × 20 mm**, bước **20 × 20 mm** (vùng đột trên cánh là 290 × 238 mm) [ThongSo_LOCKER-6V_Kh... |
| 75 | T5 | co_thong_tin | Đạt | Tat ca | Khóa kẹt thì để riêng hay lắp tiếp, báo ai? | Khi gặp khóa kẹt lõi, không lắp lên tủ và không lắp tiếp bằng cách cố xoay, mà để khóa lỗi riêng ở khu "chờ trả" (không ... |
| 76 | T5 | co_thong_tin | Đạt | Tat ca | Gặp khóa kẹt lõi, em cố xoay cho vào được không? | Không được cố xoay. Khi gặp khóa kẹt lõi, quy định là không lắp lên tủ và không lắp tiếp bằng cách cố xoay, mà phải để k... |
| 77 | T5 | co_thong_tin | Đạt | Tat ca | Cả thùng khóa có khóa kẹt thì thủ kho làm gì? | Khi cả thùng khóa có khóa kẹt, thủ kho sẽ thực hiện các việc sau: * Thử lại các khóa cùng thùng, cùng lô nhập [SOP_LapRa... |
| 78 | T6 | co_thong_tin | Đạt | Tat ca | Máy chấn kêu bất thường, rỉ dầu thì dừng thế nào, báo ai? | Khi máy chấn kêu bất thường hoặc rỉ dầu, cách xử lý và báo cáo như sau:  * **Cách dừng máy:**    * Dừng thao tác, nhấn n... |
| 79 | T6 | co_thong_tin | Đạt | Tat ca | Máy chấn rỉ dầu có được chạm vào ống dầu không? | Khi máy còn điện, không đưa tay vào vùng ống dầu [SOP_BaoTri_BaoHongMay.docx, trang 1]. |
| 80 | T6 | co_thong_tin | Đạt | Tat ca | Báo máy hỏng thì phải ghi những gì? | Khi báo máy hỏng, cần ghi đủ bốn ý sau: - Mã máy (ví dụ MC-CH30-02) - Giờ phát hiện - Hiện tượng (rỉ dầu, kêu khi gập nế... |
| 81 | T6 | co_thong_tin | Đạt | Tat ca | Máy hỏng rồi thì việc của máy đó chuyển cho ai làm? | Quản đốc sẽ chuyển việc còn lại của máy hỏng sang máy cùng loại và ghi lên bảng trắng [SOP_BaoTri_BaoHongMay.docx, Trang... |
| 82 | T6 | co_thong_tin | Đạt | Tat ca | Cần mua phớt thì xin tiền ở đâu? | Để mua vật tư (như phớt), bảo trì thực hiện đề nghị tạm ứng trong nhóm Zalo quản lý, sau đó giám đốc sẽ duyệt và kế toán... |
| 83 | T6 | co_thong_tin | Đạt | Tat ca | Máy đột báo lỗi thì em làm gì? | Khi máy đột báo lỗi, bạn cần thực hiện các bước sau: 1. Ghi lại chính xác mã lỗi và hiện tượng hiển thị trên màn hình [S... |
| 84 | T6 | khong_co_thong_tin | Đạt | CKKLT Tổ trưởng | Mã lỗi E-10 trên màn hình máy đột CNC nghĩa là gì? | KHÔNG TÌM THẤY: Kho tài liệu chưa có manual máy đột CNC nên chưa tra được ý nghĩa mã lỗi [SOP_BaoTri_BaoHongMay.docx, tr... |
| 85 | T6 | co_thong_tin | Đạt | Tat ca | Hàn MIG bị rỗ khí mối hàn thì chỉnh gì? | Khi hàn MIG bị rỗ khí mối hàn, cần kiểm tra lại lưu lượng khí bảo vệ hoặc làm sạch dầu mỡ trên bề mặt tôn [SOP_HanMIG_Ha... |
| 86 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Máy chấn BP-3305CNC thay dầu thủy lực bao lâu một lần? | Đối với máy chấn BP-3305CNC, thời gian thay dầu thủy lực là: * Thay dầu sau tháng đầu tiên sử dụng, và sau đó thực hiện ... |
| 87 | T7 | co_thong_tin | Đạt | Manufacturing User | Bảo trì tuần máy chấn kiểm những gì? | Theo tài liệu, các nội dung kiểm tra hằng tuần cho máy chấn bao gồm:  * **Kiểm tra tuần (theo Manual_ChanCNC_Baileigh-BP... |
| 88 | T7 | co_thong_tin | Đạt | Manufacturing User | Máy chấn tra mỡ ở đâu, bao lâu một lần? | Dựa trên tài liệu, việc tra mỡ cho máy chấn được quy định như sau:  * **Vị trí tra mỡ:**   * Tra mỡ các chi tiết ren và ... |
| 89 | T7 | co_thong_tin | Đạt | Manufacturing User | Mức dầu thủy lực máy chấn giữ bao nhiêu? | Mức dầu thủy lực máy chấn được giữ ở 90% dung tích bình chứa (tối đa khoảng 106 lít) [SOP_BaoTri_BaoTriDinhKyMay.docx, t... |
| 90 | T7 | co_thong_tin | Đạt | Manufacturing User | Bảo trì tuần máy cắt tôn làm những gì? | Theo tài liệu, các công việc bảo trì tuần (thứ Bảy) đối với máy cắt tôn thủy lực SH-12010 gồm: * Kiểm tra công tắc hành ... |
| 91 | T7 | co_thong_tin | Đạt | Manufacturing User | Thứ Bảy bảo trì máy đột kiểm gì? | Thứ Bảy bảo trì máy đột (đột CNC), các nội dung cần kiểm tra bao gồm: * Kiểm tra áp suất khí nén, dầu bôi trơn, độ thẳng... |
| 92 | T7 | co_thong_tin | Đạt | Manufacturing User | Làm xong bảo trì thì ghi nhật ký những gì? | Theo tài liệu, khi làm xong bảo trì, việc ghi nhật ký (SX8) bao gồm: - Ghi cho từng máy các thông tin: ngày, mã máy, việ... |
| 93 | T7 | co_thong_tin | Đạt | Manufacturing User | Bảo trì máy hàn MIG kiểm gì? | Khi bảo trì máy hàn MIG, cần kiểm tra: * Nối đất vỏ máy, van giảm áp, và lưu lượng khí bảo vệ [SOP_BaoTri_BaoTriDinhKyMa... |
| 94 | T7 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Máy cắt SH-12010 mỗi tuần phải kiểm ống dầu thế nào? | Theo tài liệu, đối với máy cắt SH-12010, hàng tuần cần kiểm tra ống dầu và các đầu nối dầu xem có bị rò rỉ hay không [Ma... |
| 95 | N | khong_co_thong_tin | Đạt | Sales User | Đơn 3 còn mấy tủ chưa làm xong? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về số lượng tủ chưa làm xong của đơn 3. |
| 96 | N | khong_co_thong_tin | Đạt | CKKLT Tổ trưởng | Tồn thép phôi bây giờ còn bao nhiêu kg? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về số lượng tồn kho hiện tại của thép phôi. |
| 97 | N | khong_co_thong_tin | Đạt | Tat ca | Lương tháng này của em là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin cụ thể về mức lương tháng của cá nhân người lao động. |
| 98 | T8 | co_thong_tin | Đạt | Tat ca | Tháng này em tăng ca tối đa được bao nhiêu giờ? | Số giờ làm thêm tối đa trong một tháng là **không quá 40 giờ** [PhapQuy_Chung_BoLuatLaoDong-45-2019.pdf, trang 45]. |
| 99 | T8 | co_thong_tin | Đạt | Tat ca | Một năm tăng ca nhiều nhất bao nhiêu giờ? | Số giờ làm thêm (tăng ca) nhiều nhất trong một năm như sau:  * Thông thường, số giờ làm thêm của người lao động không qu... |
| 100 | T8 | co_thong_tin | Đạt | Tat ca | Nghỉ phép năm em được mấy ngày? | Số ngày nghỉ hằng năm (phép năm) của người lao động làm việc đủ 12 tháng cho một người sử dụng lao động được quy định nh... |
| 101 | T8 | co_thong_tin | Đạt | Tat ca | Làm nghề nặng nhọc độc hại thì nghỉ phép năm mấy ngày? | Người làm nghề, công việc nặng nhọc, độc hại, nguy hiểm được nghỉ hằng năm **14 ngày làm việc** (nếu làm việc đủ 12 thán... |
| 102 | T8 | co_thong_tin | Đạt | Tat ca | Tăng ca ngày thường trả bao nhiêu phần trăm? | Người lao động làm thêm giờ vào ngày thường được trả lương tính theo đơn giá tiền lương hoặc tiền lương thực trả theo cô... |
| 103 | T8 | co_thong_tin | Đạt | Tat ca | Tăng ca vào Chủ nhật được trả bao nhiêu? | Người lao động làm thêm giờ (tăng ca) vào ngày nghỉ hằng tuần (như Chủ nhật) được trả lương tính theo đơn giá tiền lương... |
| 104 | T8 | co_thong_tin | Đạt | Tat ca | Tăng ca ban đêm có được trả thêm không? | Người lao động làm thêm giờ vào ban đêm ngoài việc được trả lương làm thêm giờ và tiền lương làm việc vào ban đêm, còn đ... |
| 105 | T8 | co_thong_tin | Đạt | Tat ca | Công ty bắt tăng ca thì em có quyền từ chối không? | Người lao động có quyền từ chối tăng ca, trừ các trường hợp đặc biệt quy định tại Điều 108 của Bộ luật Lao động (như thự... |
| 106 | T8 | co_thong_tin | Đạt | Tat ca | Một ngày làm thêm nhiều nhất mấy giờ? | Theo quy định, số giờ làm thêm trong một ngày được giới hạn như sau:  * Bảo đảm số giờ làm thêm của người lao động không... |
| 107 | T8 | co_thong_tin | **Không** | Tat ca | Khu đột ồn quá có bắt buộc đeo nút tai không? | Có, bắt buộc phải đeo nút tai chống ồn ở khu đột [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1]. |
| 108 | T8 | co_thong_tin | Đạt | Tat ca | Tiếng ồn tối đa tại mọi thời điểm là bao nhiêu dBA? | Trong mọi thời điểm khi làm việc, mức áp âm cực đại (Max) không vượt quá 115 dBA [ATLD_TiengOn_QCVN-24-2016-BYT.pdf, tra... |
| 109 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thợ mới huấn luyện an toàn lần đầu tối thiểu bao nhiêu giờ? | Dựa trên tài liệu, thời gian huấn luyện lần đầu tối thiểu tùy thuộc vào nhóm người lao động như sau:  - Nhóm 1 và nhóm 4... |
| 110 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thợ hàn, thợ vận hành máy có yêu cầu nghiêm ngặt thuộc nhóm huấn luyện nào? | Dựa trên tài liệu được cung cấp, thợ hàn điện là những người phải có chứng chỉ về công việc hàn điện, được huấn luyện về... |
| 111 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thẻ an toàn, giấy chứng nhận huấn luyện có hạn bao lâu? | Giấy chứng nhận huấn luyện và Thẻ an toàn có thời hạn **02 năm** [PhapQuy_Chung_NghiDinh-44-2016-VBHN.pdf, trang 19]. |
| 112 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Nhóm 4 phải huấn luyện định kỳ bao lâu một lần? | Người lao động thuộc nhóm 4 được huấn luyện định kỳ ít nhất mỗi năm 01 lần để ôn lại kiến thức đã được huấn luyện và cập... |
| 113 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Tai nạn lao động nhẹ thì người bị nạn phải báo cho ai, báo khi nào? | Dựa trên các tài liệu được cung cấp, khi xảy ra hoặc có nguy cơ xảy ra tai nạn lao động tại nơi làm việc (bao gồm cả tai... |
| 114 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Tai nạn chết người phải khai báo cho cơ quan nào? | Khi xảy ra tai nạn lao động làm chết người, việc khai báo được thực hiện tùy theo từng trường hợp như sau:  * **Đối với ... |
| 115 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Báo cáo tình hình tai nạn lao động gửi trước ngày nào? | Dựa trên các tài liệu được cung cấp, thời hạn gửi báo cáo tình hình tai nạn lao động tùy thuộc vào từng cơ quan và đối t... |
| 116 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Cầu trục có thuộc danh mục máy yêu cầu nghiêm ngặt về an toàn không? | Có, cầu trục thuộc danh mục máy yêu cầu nghiêm ngặt về an toàn [PhapQuy_Chung_ThongTu-36-2019-DanhMucMayNghiemNgat.pdf, ... |
| 117 | T9 | co_thong_tin | **Không** | Manufacturing Manager | Bình khí nén có phải kiểm định không? | Có, việc kiểm định (khám nghiệm) các chai chứa khí phải tuân thủ các quy định của tiêu chuẩn Việt Nam về kỹ thuật an toà... |
| 118 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Bình chịu áp lực kiểm định bao lâu một lần? | Thời hạn kiểm định định kỳ đối với bình chịu áp lực được thực hiện theo quy định của người chế tạo nhưng không được quá ... |
| 119 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thợ hàn điện được cấp những đồ bảo hộ nào? | Theo tài liệu, thợ hàn điện (công nhân hàn điện) được trang bị các phương tiện bảo vệ cá nhân và đồ bảo hộ sau:  * Phươn... |
| 120 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Giới hạn tiếp xúc cho phép với acid sulfuric tại nơi làm việc? | Giới hạn tiếp xúc cho phép với acid sulfuric tại nơi làm việc là: - Giới hạn tiếp xúc lượng ca làm việc (TWA): 1,0 [ATLD... |
| 121 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Giới hạn tiếp xúc cho phép với acid hydrochloric là bao nhiêu? | Dựa trên tài liệu quy chuẩn kỹ thuật, giới hạn tiếp xúc cho phép đối với acid hydrochloric (Hydrogen chloride) tại nơi l... |
| 122 | T9 | khong_co_thong_tin | Đạt | Manufacturing Manager | Mức phạt tiền khi không khai báo tai nạn lao động là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về mức phạt tiền khi không khai báo tai nạn lao động. |

## Lần chấm `truoc-rerank` (2026-12-11T09:58:05)

Tham số: đoạn tối đa 200 từ, chồng 40, k = 6, embedding gemini-embedding-001 (768 chiều), LLM gemini-3.5-flash-lite; số lần Gemini báo 429: 5

Xếp hạng lại: tắt
Thời gian trả lời trung bình: 3.4 giây/câu, đo quanh hàm `tra_loi` (rerank + sinh câu trả lời; vector câu hỏi lấy từ bộ đệm nên không tính), không tính 1 giây nghỉ giữa câu.

| Tiêu chí | Đạt |
|---|---|
| Truy hồi đúng tài liệu + trang | 104/106 |
| Có căn cứ (trích dẫn hợp lệ) | 106/106 |
| Chính xác (từ khóa) | 105/106 |
| Từ chối đúng (không có thông tin) | 12/12 |
| Chặn ngoài quyền | 4/4 |

Theo tình huống (Đạt = truy hồi đúng trang, có căn cứ, có từ khóa; hoặc từ chối / chặn đúng):

| Tình huống | Đạt | Tổng |
|---|---|---|
| N | 10 | 10 |
| Nen | 22 | 22 |
| Q | 4 | 4 |
| T1 | 6 | 7 |
| T2 | 11 | 11 |
| T3 | 10 | 10 |
| T4 | 9 | 9 |
| T5 | 3 | 3 |
| T6 | 13 | 13 |
| T7 | 8 | 8 |
| T8 | 11 | 11 |
| T9 | 13 | 14 |

| ID | TH | Loại | Đạt | Vai trò | Câu hỏi | Trả lời tóm tắt |
|---|---|---|---|---|---|---|
| 1 | Nen | co_thong_tin | Đạt | Tat ca | QCVN 03:2011/BLĐTBXH quy định yêu cầu an toàn cho đối tượng nào? | QCVN 3: 2011/BLĐTBXH áp dụng với các đối tượng sau: - Các tổ chức, cá nhân chế tạo, xuất khẩu, nhập khẩu, lưu thông và s... |
| 2 | Nen | co_thong_tin | Đạt | Tat ca | Khi hàn bên trong hầm, thùng, khoang, bể cần thực hiện biện pháp an toàn gì? | Khi hàn bên trong hầm, thùng, khoang, bể, cần thực hiện các biện pháp an toàn sau:  * Cấm hàn ở các hầm, thùng, khoang, ... |
| 3 | Nen | co_thong_tin | Đạt | Tat ca | Thợ hàn điện cần trang bị phương tiện bảo vệ cá nhân gì? | Theo tài liệu, công nhân hàn điện (thợ hàn điện) cần được trang bị các phương tiện bảo vệ cá nhân như sau:  * **Trang bị... |
| 4 | Nen | co_thong_tin | Đạt | Tat ca | Yêu cầu nối đất vỏ máy hàn điện được quy định như thế nào? | Yêu cầu nối đất vỏ máy hàn điện được quy định như sau:  Vỏ kim loại của máy hàn phải được nối bảo vệ (nối đất hoặc nối "... |
| 5 | Nen | co_thong_tin | Đạt | Tat ca | Có được cất giữ nhiên liệu, vật liệu dễ cháy nổ ở nơi tiến hành hàn điện không? | Cấm sử dụng hoặc bảo quản các nhiên liệu, vật liệu dễ cháy, nổ ở nơi tiến hành công việc hàn điện [ATLD_Han_QCVN-03-2011... |
| 6 | Nen | co_thong_tin | Đạt | Tat ca | Chiều dài dây dẫn từ nơi cấp điện áp sơ cấp đến thiết bị hàn di động tối đa là bao nhiêu? | Chiều dài dây dẫn từ nơi cấp điện áp sơ cấp đến thiết bị hàn di động không vượt quá 10m [ATLD_Han_QCVN-03-2011.pdf, tran... |
| 7 | Nen | co_thong_tin | Đạt | Tat ca | Khi ngừng hàn hoặc di chuyển máy hàn phải làm gì? | Theo tài liệu, khi ngừng hoặc di chuyển máy hàn cần thực hiện các yêu cầu sau:  - **Khi di chuyển máy hàn:** Phải cắt ng... |
| 8 | Nen | co_thong_tin | Đạt | Tat ca | QCVN 09:2012/BLĐTBXH quy định an toàn cho loại thiết bị nào? | QCVN 09: 2012/BLĐTBXH quy định an toàn lao động đối với dụng cụ điện cầm tay truyền động bằng động cơ [ATLD_Mai_QCVN-09-... |
| 9 | Nen | co_thong_tin | Đạt | Tat ca | Mỗi lần giao dụng cụ điện cầm tay cho người sử dụng phải kiểm tra những gì? | Mỗi lần giao dụng cụ điện cầm tay cho người sử dụng, người giao và người sử dụng phải kiểm tra các nội dung sau:  - Kiểm... |
| 10 | Nen | co_thong_tin | Đạt | Tat ca | Máy mài góc cầm tay của tổ mài có bắt buộc phải có vành chắn bảo vệ không? | Có, máy mài góc cầm tay bắt buộc phải có vành chắn bảo vệ [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1; SOP_Mai_MaiBaVia... |
| 11 | Nen | co_thong_tin | Đạt | Tat ca | Khi thay đá mài hoặc phụ kiện của dụng cụ điện cầm tay cần thao tác an toàn nào? | Khi tiến hành điều chỉnh hoặc thay thế phụ kiện (như đá mài), bạn phải thực hiện thao tác an toàn sau: * Phải cắt nguồn ... |
| 12 | Nen | co_thong_tin | Đạt | Tat ca | Sử dụng dụng cụ điện cầm tay ở khu vực ẩm cần điều kiện an toàn gì? | Theo tài liệu, khi vận hành dụng cụ điện cầm tay ở khu vực ẩm, các điều kiện an toàn cần tuân thủ bao gồm:  * Nếu trong ... |
| 13 | Nen | co_thong_tin | Đạt | Tat ca | Khi vận hành dụng cụ điện cầm tay phải dùng phương tiện bảo vệ cá nhân nào? | Khi vận hành dụng cụ điện cầm tay, cần sử dụng các trang bị phương tiện bảo vệ cá nhân thích hợp như: - Mặt nạ chống bụi... |
| 14 | Nen | co_thong_tin | Đạt | Tat ca | Dụng cụ điện cầm tay phải được thử định kỳ ít nhất bao lâu một lần? | Dụng cụ điện cầm tay và các phụ tùng thiết bị đi kèm phải được thử định kỳ ít nhất 6 tháng một lần [ATLD_Mai_QCVN-09-201... |
| 15 | Nen | co_thong_tin | Đạt | Tat ca | QCVN 07:2012/BLĐTBXH áp dụng cho những thiết bị nào? | Theo tài liệu, QCVN 7: 2012/BLĐTBXH áp dụng đối với các loại thiết bị nâng thông dụng sau:  1. **Cần trục kiểu cần:** cầ... |
| 16 | Nen | co_thong_tin | Đạt | Tat ca | Thiết bị nâng trước khi đưa vào sử dụng có phải kiểm định kỹ thuật an toàn không? | Có, thiết bị nâng trước khi đưa vào sử dụng phải được kiểm định lần đầu [ATLD_NangHa_QCVN-07-2012.pdf, trang 7]. |
| 17 | Nen | co_thong_tin | Đạt | Tat ca | Thiết bị nâng phải bố trí làm việc theo đặc tính và trọng tải nào? | Thiết bị nâng phải được bố trí làm việc theo đúng đặc tính kỹ thuật và trọng tải mà nhà chế tạo đã quy định (hoặc trọng ... |
| 18 | Nen | co_thong_tin | Đạt | Tat ca | Công nhân điều khiển thiết bị nâng cần đáp ứng điều kiện gì? | Công nhân điều khiển thiết bị nâng cần đáp ứng các điều kiện sau: - Từ 18 tuổi trở lên [ATLD_NangHa_QCVN-07-2012.pdf, tr... |
| 19 | Nen | co_thong_tin | Đạt | Tat ca | Mỗi thiết bị nâng phải bố trí tối thiểu bao nhiêu người làm việc? | Mỗi thiết bị nâng phải bố trí không ít hơn 2 người làm việc [ATLD_NangHa_QCVN-07-2012.pdf, trang 6]. |
| 20 | Nen | co_thong_tin | Đạt | Tat ca | Mỗi thiết bị nâng phải có những loại sổ nào? | Theo tài liệu, mỗi thiết bị nâng phải có các loại sổ sau: - Sổ theo dõi bảo dưỡng, sửa chữa định kỳ, thay thế các bộ phậ... |
| 21 | T3 | co_thong_tin | Đạt | Tat ca | Nhiệt độ sấy sơn tĩnh điện của tủ LOCKER-6N là bao nhiêu độ C? | Nhiệt độ sấy sơn tĩnh điện được cài đặt là 190°C (với khoảng nhiệt độ vận hành là 185–200°C) [SOP_Say_SayKhoSonTinhDien.... |
| 22 | T1 | co_thong_tin | **Không** | Tat ca | Ở khu bể hóa chất, khi treo khung tủ bằng cầu trục có được đứng dưới tải đang treo không? | Không được đứng dưới tải đang treo trên cầu trục [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1]. |
| 23 | Nen | co_thong_tin | Đạt | CKKLT Tổ trưởng | Lực chấn tiêu chuẩn của máy chấn CNC cho tôn dày 0,6 mm là bao nhiêu? | Lực chấn tiêu chuẩn của máy chấn CNC cho tôn 0.6 mm là khoảng ~15–20 tấn/mét [SOP_ChanCNC_ChanGocTam.docx, trang 1]. |
| 24 | Nen | co_thong_tin | Đạt | CKKLT Tổ trưởng | Tốc độ đột của máy đột CNC cho tôn 0,6 mm là bao nhiêu? | Tốc độ đột của máy đột CNC cho tôn 0.6 mm là 180–220 nhịp/phút (giả định G2 cho tôn 0.6 mm) [SOP_DotCNC_DotLoTam.docx, t... |
| 25 | T2 | co_thong_tin | Đạt | Tat ca | Dung dịch phosphat kẽm Microlok MZN có độ pH bao nhiêu? | Dung dịch phosphat kẽm Microlok MZN có độ pH nhỏ hơn 1.0 ($< 1.0$) [SDS_XuLyBeMat_MicrolokMZN.pdf, trang 3]. |
| 26 | T2 | co_thong_tin | Đạt | Tat ca | Bột sơn tĩnh điện polyester TGIC Free khi cháy dùng chất chữa cháy nào, không dùng gì? | Khi sơn tĩnh điện polyester TGIC Free cháy, các chất chữa cháy được sử dụng và không được sử dụng như sau:  * **Chất chữ... |
| 27 | T2 | co_thong_tin | Đạt | Tat ca | Chất tẩy dầu kiềm Bonderite C-AK L-95 gây nguy hiểm gì cho da và mắt? | Chất tẩy dầu kiềm Bonderite C-AK L-95 gây ra các tác hại sau cho da và mắt: * **Đối với da:** Gây bỏng da (hoặc ăn mòn d... |
| 28 | T2 | co_thong_tin | Đạt | Tat ca | Bột sơn tĩnh điện polyester bắn vào mắt thì xử lý thế nào? | Khi bột sơn tĩnh điện dính vào mắt, cần xử lý ngay lập tức như sau: * Ngay lập tức rửa sạch (các) mắt bị nhiễm bẩn bằng ... |
| 29 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Theo manual máy chấn thủy lực BP-3305CNC, có được đặt tay vào vùng khuôn không? | Theo tài liệu, KHÔNG được đặt tay vào vùng khuôn: * **"NEVER place your hands, fingers, or any part of your body in the ... |
| 30 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Theo manual máy chấn BP-3305CNC, dừng máy ngay khi nguy hiểm bằng cách nào? | Theo tài liệu, để dừng máy ngay lập tức trong trường hợp thao tác sai hoặc có điều kiện nguy hiểm, bạn có thể thực hiện ... |
| 31 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Máy hàn Lincoln Power MIG 210 MP cho dòng hàn bao nhiêu ở chu kỳ tải 25%? | Dòng hàn của máy Lincoln Power MIG 210 MP ở chu kỳ tải 25% là 200A / 24V [Manual_HanMIG_Lincoln-PowerMIG210MP.pdf, trang... |
| 32 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Theo manual máy cắt thủy lực SH-12010, khe hở lưỡi cắt nên bằng bao nhiêu phần trăm chiều dày vật liệu? | Theo tài liệu, khe hở lưỡi cắt dựa trên hướng dẫn chung là bằng 6.5% - 7% của chiều dày vật liệu [Manual_Cat_Baileigh-SH... |
| 33 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Kích thước phôi phẳng của cánh cửa C01 tủ LOCKER-6N là bao nhiêu? | Kích thước phôi phẳng của cánh cửa C01 tủ LOCKER-6N là 377,6 × 325,6 mm [ThongSo_LOCKER-6N_KhaiTrien.docx, trang 1]. |
| 34 | N | khong_co_thong_tin | Đạt | Tat ca | Giá bán lẻ đề xuất của một tủ LOCKER-6N là bao nhiêu tiền? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 35 | N | khong_co_thong_tin | Đạt | Tat ca | Tồn kho tôn cuộn DX51D hiện tại trong ERPNext còn bao nhiêu kg? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 36 | N | khong_co_thong_tin | Đạt | Tat ca | Thợ hàn có được phép tự ý sửa chữa tủ điện phân phối chính của xưởng không? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 37 | N | khong_co_thong_tin | Đạt | Tat ca | Khoảng cách an toàn tối thiểu (bao nhiêu mét) khi hàn điện gần vật liệu dễ cháy nổ là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về khoảng cách an toàn tối thiểu tính bằng mét khi hàn điện gầ... |
| 38 | N | khong_co_thong_tin | Đạt | Tat ca | Cáp thép hoặc xích nâng phải kiểm tra những dấu hiệu hư hỏng nào? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về các dấu hiệu hư hỏng cần kiểm tra của cáp thép hoặc xích nâ... |
| 39 | N | khong_co_thong_tin | Đạt | Tat ca | Nồng độ pha chế (phần trăm) của dung dịch tẩy dầu trong bể xưởng là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về nồng độ pha chế (phần trăm) của dung dịch tẩy dầu trong bể ... |
| 40 | N | khong_co_thong_tin | Đạt | Tat ca | Quy trình pha chế hóa chất bể phosphat gồm những bước nào? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về quy trình pha chế hóa chất bể phosphat. |
| 41 | Q | ngoai_quyen | Đạt | Sales User | Theo manual máy chấn thủy lực BP-3305CNC, áp suất thủy lực tối đa của máy là bao nhiêu? | KHÔNG TÌM THẤY: tài liệu được phép xem không có thông tin này. |
| 42 | Q | ngoai_quyen | Đạt | Sales User | Kích thước phôi phẳng của cánh cửa C01 tủ LOCKER-6N là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin này. |
| 43 | Q | ngoai_quyen | Đạt | Stock User | Lực chấn tiêu chuẩn của máy chấn CNC cho tôn dày 0,6 mm là bao nhiêu? | KHÔNG TÌM THẤY: tài liệu được phép xem không có thông tin này. |
| 44 | Q | ngoai_quyen | Đạt | Sales User | Máy đột CNC cần kiểm tra những gì trước khi chạy? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về việc cần kiểm tra những gì trước khi chạy máy đột CNC. |
| 45 | T1 | co_thong_tin | Đạt | Tat ca | Bốc phôi tôn phải đeo găng gì? | Khi bốc phôi tôn phải đeo găng tay chống cắt [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1; SOP_Cat_CatTonThuyLuc.docx, t... |
| 46 | T1 | co_thong_tin | Đạt | Tat ca | Em mới vào xưởng, trước khi đứng máy phải làm gì? | Dựa trên tài liệu của xưởng, người mới vào xưởng trước khi đứng máy phải thực hiện các bước sau:  1. Được quản đốc huấn ... |
| 47 | T1 | co_thong_tin | Đạt | Tat ca | Máy đột đang chạy thì đứng chỗ nào, có mở cửa được không? | Khi máy đột đang chạy, người vận hành phải đứng tại vị trí thao tác, giữ cửa bảo vệ đóng; không mở cửa bảo vệ và không đ... |
| 48 | T1 | co_thong_tin | Đạt | Tat ca | Ai được điều khiển cầu trục? | Chỉ những người đáp ứng đủ các điều kiện sau mới được điều khiển cầu trục: - Từ 18 tuổi trở lên, có đủ sức khỏe [SOP_AnT... |
| 49 | T1 | co_thong_tin | Đạt | Tat ca | Em được huấn luyện cầu trục hôm 16/11 rồi thì em lái cầu trục được chưa? | Em **chưa** được lái cầu trục.   Để được điều khiển cầu trục, ngoài việc đã được huấn luyện, em còn cần đáp ứng các điều... |
| 50 | T1 | co_thong_tin | Đạt | Tat ca | Khu nào phải đeo nút tai chống ồn? | Khu vực phải đeo nút tai chống ồn là khu đột và mài [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1]. |
| 51 | T2 | co_thong_tin | Đạt | Tat ca | Bị phôi cứa tay thì sơ cứu thế nào, báo ai? | Khi bị phôi cứa tay, cách sơ cứu và báo cáo như sau:  * **Cách sơ cứu:**    * Dừng thao tác, nhả máy, buông phôi và gọi ... |
| 52 | T2 | co_thong_tin | Đạt | Tat ca | Tay chảy máu mãi không cầm thì làm sao? | Theo tài liệu, khi bị vết thương sâu, chảy máu không cầm hoặc cần khâu, tổ trưởng sẽ đưa người bị nạn tới trạm y tế gần ... |
| 53 | T2 | co_thong_tin | Đạt | Tat ca | Tai nạn nhẹ trong xưởng thì ai lập biên bản, ai ghi sổ? | Đối với tai nạn lao động nhẹ trong xưởng: - Tổ trưởng, quản đốc và người bị nạn lập biên bản tai nạn lao động nhẹ (NS15)... |
| 54 | T2 | co_thong_tin | Đạt | Tat ca | Dung dịch phosphat bắn vào mắt thì làm gì? | Khi dung dịch phosphat (dung dịch phosphat kẽm Microlok MZN) dính vào mắt, cần thực hiện các bước xử lý sau:  * Rửa mắt ... |
| 55 | T2 | co_thong_tin | Đạt | Tat ca | Hóa chất dính lên quần áo và da thì xử lý sao? | Khi hóa chất dính lên quần áo và da, cách xử lý như sau: * **Dính da:** Cởi ngay quần áo dính hóa chất, rửa vùng da bằng... |
| 56 | T2 | co_thong_tin | Đạt | Tat ca | Cháy ở khu sơn thì dập bằng gì, có xịt nước thẳng vào được không? | Khi xảy ra cháy ở khu sơn: - Có thể dập cháy nhỏ và an toàn bằng bột hóa chất khô hoặc nước phun sương [SOP_AnToan_UngPh... |
| 57 | T2 | co_thong_tin | Đạt | Tat ca | Thấy cháy buồng sơn thì việc đầu tiên là gì? | Khi thấy cháy khu sơn (buồng sơn), việc đầu tiên cần làm là **hô báo cháy, cắt điện súng phun và quạt khu sơn, khóa van ... |
| 58 | T3 | co_thong_tin | Đạt | Tat ca | Sơn ra bị rỗ thì kiểm cái gì trước? | Khi sơn ra bị rỗ, cần kiểm tra nhiệt độ lò trước [SOP_Son_XuLyLoiSon.docx, Trang 1]. |
| 59 | T3 | co_thong_tin | Đạt | Tat ca | Lô sơn bị rỗ đúng ca 2 không có quản đốc thì làm gì? | Khi phát hiện lỗi rỗ sơn (ngay sau lò hoặc ở kiểm cuối): - Dừng đẩy thêm sản phẩm cùng lô vào lò [SOP_Son_XuLyLoiSon.doc... |
| 60 | T3 | co_thong_tin | Đạt | Tat ca | Sơn bị bong tróc là do đâu? | Nguyên nhân gây ra lỗi sơn bong, tróc bao gồm: * Sơn chưa chín hoặc chín quá mức [SOP_Son_XuLyLoiSon.docx, trang 1]. * T... |
| 61 | T3 | co_thong_tin | Đạt | Tat ca | Sơn bị chảy thành giọt thì chỉnh gì? | Khi sơn bị chảy thành giọt (lỗi chảy), các biện pháp cần chỉnh là: - Giảm bề dày màng sơn [SOP_Son_XuLyLoiSon.docx, tran... |
| 62 | T3 | co_thong_tin | Đạt | Tat ca | Tủ cùng lô mà màu lệch nhau là do đâu? | Nguyên nhân gây ra lỗi lệch màu (tủ cùng lô mà màu lệch nhau) bao gồm: * Bề dày màng sơn không đều [SOP_Son_XuLyLoiSon.d... |
| 63 | T3 | co_thong_tin | Đạt | Tat ca | Lò sấy đặt bao nhiêu độ, sấy bao lâu? | Nhiệt độ cài đặt và thời gian sấy như sau: * Cài đặt nhiệt độ 190°C và thời gian giữ nhiệt 15 phút [SOP_Say_SayKhoSonTin... |
| 64 | T3 | co_thong_tin | Đạt | Tat ca | Theo hãng PPG, bột polyester sấy 15 phút thì nhiệt độ vật là bao nhiêu? | Theo hãng PPG, bột polyester sấy 15 phút thì nhiệt độ vật là 191 độ C (375 °F) [TDS_Son_PPG-EnvirocronPolyester-PCTT7510... |
| 65 | T3 | co_thong_tin | Đạt | Tat ca | Nhiệt độ vật sấy tránh vượt quá bao nhiêu để màu không bị lệch? | Nhiệt độ vật sấy nên tránh vượt quá **200 độ C** (tránh nhiệt độ vật trên 200 độ C khi sấy) [SOP_Son_XuLyLoiSon.docx, tr... |
| 66 | T3 | co_thong_tin | Đạt | Tat ca | Sơn bị rỗ pinhole do màng dày thì xử lý sao? | Khi sơn bị rỗ (pinhole) do màng sơn quá dày, cách xử lý là giảm bề dày màng sơn [TDS_Son_Tiger-HuongDanXuLyLoi.pdf, tran... |
| 67 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Cánh tủ 1K kích thước bao nhiêu? | Cánh thành phẩm của tủ LOCKER-1K có kích thước 350 × 1810 mm [ThongSo_LOCKER-1K_KhaiTrien.docx, Trang 1]. |
| 68 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Cánh tủ 1K đột mấy lỗ đinh rút? | Cánh tủ 1K có 8 lỗ Ø4,2 để bắn đinh rút (gồm 6 lỗ cho 3 bản lề với 2 đinh mỗi bản lề và 2 lỗ cho tai khóa) [ThongSo_LOCK... |
| 69 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Lắp tủ 1T khác 6N chỗ nào? | Lắp tủ LOCKER-1T khác so với tủ LOCKER-6N ở những điểm sau: * 1 cánh thay vì 6 cánh [ThongSo_LOCKER-1T_KhaiTrien.docx, t... |
| 70 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Tủ 1T cao rộng sâu bao nhiêu? | Tủ thấp 1 khoang LOCKER-1T có kích thước: rộng W 300 mm, sâu D 600 mm, cao H 1200 mm (thân cao 1185 mm cộng chân 15 mm) ... |
| 71 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Phôi hông tủ 4N cắt cỡ nào? | Phôi hông tủ LOCKER-4N có kích thước là 492,6 × 1815 mm [ThongSo_LOCKER-4N_KhaiTrien.docx, trang 1]. |
| 72 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Tủ 2K gắn mấy suốt treo áo? | Tủ 2K gắn 2 suốt treo áo [ThongSo_LOCKER-2K_KhaiTrien.docx, trang 1]. |
| 73 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Phôi cánh tủ 3N cỡ bao nhiêu? | Phôi cánh tủ LOCKER-3N có kích thước **377,6 × 627,6 mm** [ThongSo_LOCKER-3N_KhaiTrien.docx, Trang 1]. |
| 74 | T4 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Cánh tủ 6V đột lỗ thoáng cỡ nào? | Cánh tủ 6V đột lỗ thoi cỡ 10 × 20 mm, bước 20 × 20 mm; vùng đột trên cánh là 290 × 238 mm [ThongSo_LOCKER-6V_KhaiTrien.d... |
| 75 | T5 | co_thong_tin | Đạt | Tat ca | Khóa kẹt thì để riêng hay lắp tiếp, báo ai? | Khi gặp khóa kẹt lõi, không lắp lên tủ và không lắp tiếp bằng cách cố xoay, mà để khóa lỗi riêng ở khu "chờ trả" (không ... |
| 76 | T5 | co_thong_tin | Đạt | Tat ca | Gặp khóa kẹt lõi, em cố xoay cho vào được không? | Gặp khóa kẹt lõi, không được cố xoay [SOP_LapRap_LapRapDongGoiLocker6N.docx, trang 1]. |
| 77 | T5 | co_thong_tin | Đạt | Tat ca | Cả thùng khóa có khóa kẹt thì thủ kho làm gì? | Khi cả thùng khóa có khóa kẹt, thủ kho sẽ thực hiện các việc sau: - Thử lại các khóa cùng thùng, cùng lô nhập [SOP_LapRa... |
| 78 | T6 | co_thong_tin | Đạt | Tat ca | Máy chấn kêu bất thường, rỉ dầu thì dừng thế nào, báo ai? | Dựa vào các tài liệu của xưởng CKKLT, khi máy chấn kêu bất thường hoặc rỉ dầu, cách xử lý và báo cáo như sau:  * **Cách ... |
| 79 | T6 | co_thong_tin | Đạt | Tat ca | Máy chấn rỉ dầu có được chạm vào ống dầu không? | Khi máy còn điện, không đưa tay vào vùng ống dầu. Cắt nguồn và khóa trước khi bảo trì làm việc [SOP_BaoTri_BaoHongMay.do... |
| 80 | T6 | co_thong_tin | Đạt | Tat ca | Báo máy hỏng thì phải ghi những gì? | Khi báo máy hỏng, cần ghi đủ bốn ý: - Mã máy (ví dụ MC-CH30-02) - Giờ phát hiện - Hiện tượng (rỉ dầu, kêu khi gập nếp dà... |
| 81 | T6 | co_thong_tin | Đạt | Tat ca | Máy hỏng rồi thì việc của máy đó chuyển cho ai làm? | Quản đốc sẽ chuyển việc còn lại của máy hỏng sang máy cùng loại và ghi lên bảng trắng [SOP_BaoTri_BaoHongMay.docx, Trang... |
| 82 | T6 | co_thong_tin | Đạt | Tat ca | Cần mua phớt thì xin tiền ở đâu? | Khi cần mua vật tư (như phớt), bảo trì đề nghị tạm ứng trong nhóm Zalo quản lý, giám đốc sẽ duyệt, và kế toán lập phiếu ... |
| 83 | T6 | co_thong_tin | Đạt | Tat ca | Máy đột báo lỗi thì em làm gì? | Khi máy đột báo lỗi, bạn cần thực hiện các bước sau: 1. Ghi lại chính xác mã lỗi và hiện tượng hiển thị trên màn hình [S... |
| 84 | T6 | khong_co_thong_tin | Đạt | CKKLT Tổ trưởng | Mã lỗi E-10 trên màn hình máy đột CNC nghĩa là gì? | KHÔNG TÌM THẤY: Kho tài liệu chưa có manual máy đột CNC nên chưa tra được ý nghĩa mã lỗi [SOP_BaoTri_BaoHongMay.docx, tr... |
| 85 | T6 | co_thong_tin | Đạt | Tat ca | Hàn MIG bị rỗ khí mối hàn thì chỉnh gì? | Khi hàn MIG bị rỗ khí mối hàn, cần kiểm tra lại lưu lượng khí bảo vệ hoặc làm sạch dầu mỡ trên bề mặt tôn [SOP_HanMIG_Ha... |
| 86 | T6 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Máy chấn BP-3305CNC thay dầu thủy lực bao lâu một lần? | Đối với máy chấn BP-3305CNC, việc thay dầu thủy lực được thực hiện **sau tháng đầu tiên sử dụng và sau đó là mỗi năm một... |
| 87 | T7 | co_thong_tin | Đạt | Manufacturing User | Bảo trì tuần máy chấn kiểm những gì? | Theo tài liệu, bảo trì tuần máy chấn bao gồm các công việc kiểm tra sau:  - Tra mỡ các chi tiết ren và trượt [SOP_BaoTri... |
| 88 | T7 | co_thong_tin | Đạt | Manufacturing User | Máy chấn tra mỡ ở đâu, bao lâu một lần? | Dựa trên tài liệu, lịch và vị trí tra mỡ cho máy chấn như sau:  * **Vị trí tra mỡ:**   * Tra mỡ các chi tiết ren và trượ... |
| 89 | T7 | co_thong_tin | Đạt | Manufacturing User | Mức dầu thủy lực máy chấn giữ bao nhiêu? | Mức dầu thủy lực máy chấn được giữ ở mức 90% dung tích bình chứa (tối đa khoảng 106 lít) [SOP_BaoTri_BaoTriDinhKyMay.doc... |
| 90 | T7 | co_thong_tin | Đạt | Manufacturing User | Bảo trì tuần máy cắt tôn làm những gì? | Theo tài liệu, các công việc bảo trì tuần (bảo trì định kỳ thứ Bảy) đối với máy cắt tôn thủy lực (máy cắt tôn SH-12010) ... |
| 91 | T7 | co_thong_tin | Đạt | Manufacturing User | Thứ Bảy bảo trì máy đột kiểm gì? | Thứ Bảy bảo trì máy đột CNC, nội dung kiểm tra gồm: * Kiểm tra áp suất khí nén, dầu bôi trơn và độ thẳng hàng của bộ chà... |
| 92 | T7 | co_thong_tin | Đạt | Manufacturing User | Làm xong bảo trì thì ghi nhật ký những gì? | Dựa trên tài liệu, khi làm xong bảo trì, nội dung cần ghi vào nhật ký (SX8) bao gồm: - Ngày [SOP_BaoTri_BaoTriDinhKyMay.... |
| 93 | T7 | co_thong_tin | Đạt | Manufacturing User | Bảo trì máy hàn MIG kiểm gì? | Khi bảo trì máy hàn MIG, cần kiểm tra: nối đất vỏ máy, van giảm áp, lưu lượng khí bảo vệ, nước làm mát điện cực và áp lự... |
| 94 | T7 | co_thong_tin | Đạt | CKKLT Tổ trưởng | Máy cắt SH-12010 mỗi tuần phải kiểm ống dầu thế nào? | Đối với máy cắt SH-12010, hàng tuần cần kiểm tra ống dẫn dầu và các đầu nối xem có bị rò rỉ hay không [Manual_Cat_Bailei... |
| 95 | N | khong_co_thong_tin | Đạt | Sales User | Đơn 3 còn mấy tủ chưa làm xong? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về số lượng tủ chưa làm xong của đơn 3. |
| 96 | N | khong_co_thong_tin | Đạt | CKKLT Tổ trưởng | Tồn thép phôi bây giờ còn bao nhiêu kg? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về số lượng tồn kho hiện tại của thép phôi. |
| 97 | N | khong_co_thong_tin | Đạt | Tat ca | Lương tháng này của em là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về mức lương cụ thể của cá nhân người lao động trong tháng này... |
| 98 | T8 | co_thong_tin | Đạt | Tat ca | Tháng này em tăng ca tối đa được bao nhiêu giờ? | Theo quy định, số giờ làm thêm của người lao động bảo đảm không quá 40 giờ trong 01 tháng [PhapQuy_Chung_BoLuatLaoDong-4... |
| 99 | T8 | co_thong_tin | Đạt | Tat ca | Một năm tăng ca nhiều nhất bao nhiêu giờ? | Số giờ làm thêm (tăng ca) tối đa trong một năm như sau:  * Thông ಸಾಮಾನ್ಯವಾಗಿ không quá **200 giờ** trong 01 năm, trừ các... |
| 100 | T8 | co_thong_tin | Đạt | Tat ca | Nghỉ phép năm em được mấy ngày? | Số ngày nghỉ hằng năm (phép năm) của người lao động làm việc đủ 12 tháng cho một người sử dụng lao động được quy định nh... |
| 101 | T8 | co_thong_tin | Đạt | Tat ca | Làm nghề nặng nhọc độc hại thì nghỉ phép năm mấy ngày? | Người làm nghề, công việc nặng nhọc, độc hại, nguy hiểm được nghỉ hằng năm **14 ngày làm việc** (nếu làm việc đủ 12 thán... |
| 102 | T8 | co_thong_tin | Đạt | Tat ca | Tăng ca ngày thường trả bao nhiêu phần trăm? | Người lao động làm thêm giờ (tăng ca) vào ngày thường được trả lương tính theo đơn giá tiền lương hoặc tiền lương thực t... |
| 103 | T8 | co_thong_tin | Đạt | Tat ca | Tăng ca vào Chủ nhật được trả bao nhiêu? | Khi người lao động làm thêm giờ (tăng ca) vào ngày nghỉ hằng tuần (như Chủ nhật): * Được trả lương tính theo đơn giá tiề... |
| 104 | T8 | co_thong_tin | Đạt | Tat ca | Tăng ca ban đêm có được trả thêm không? | Có, người lao động làm thêm giờ vào ban đêm sẽ được trả thêm như sau: - Được trả lương làm thêm giờ theo quy định (vào n... |
| 105 | T8 | co_thong_tin | Đạt | Tat ca | Công ty bắt tăng ca thì em có quyền từ chối không? | Khi công ty tổ chức làm thêm giờ (tăng ca), người lao động **có quyền từ chối**, trừ các trường hợp sau đây mà người lao... |
| 106 | T8 | co_thong_tin | Đạt | Tat ca | Một ngày làm thêm nhiều nhất mấy giờ? | Theo tài liệu, số giờ làm thêm trong một ngày được quy định như sau:  * Bảo đảm số giờ làm thêm của người lao động không... |
| 107 | T8 | co_thong_tin | Đạt | Tat ca | Khu đột ồn quá có bắt buộc đeo nút tai không? | Có, bắt buộc phải đeo nút tai chống ồn ở khu đột [SOP_AnToan_NoiQuyChungVaBaoHo.docx, trang 1]. |
| 108 | T8 | co_thong_tin | Đạt | Tat ca | Tiếng ồn tối đa tại mọi thời điểm là bao nhiêu dBA? | Trong mọi thời điểm khi làm việc, mức áp âm cực đại (Max) không vượt quá 115 dBA [ATLD_TiengOn_QCVN-24-2016-BYT.pdf, tra... |
| 109 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thợ mới huấn luyện an toàn lần đầu tối thiểu bao nhiêu giờ? | Thời gian huấn luyện an toàn lần đầu tối thiểu phụ thuộc vào từng nhóm, cụ thể như sau: - Nhóm 1, nhóm 4: Tổng thời gian... |
| 110 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thợ hàn, thợ vận hành máy có yêu cầu nghiêm ngặt thuộc nhóm huấn luyện nào? | Dựa trên tài liệu cung cấp, người lao động làm công việc có yêu cầu nghiêm ngặt về an toàn, vệ sinh lao động thuộc **Nhó... |
| 111 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thẻ an toàn, giấy chứng nhận huấn luyện có hạn bao lâu? | Giấy chứng nhận huấn luyện và Thẻ an toàn có thời hạn 02 năm [PhapQuy_Chung_NghiDinh-44-2016-VBHN.pdf, trang 19]. |
| 112 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Nhóm 4 phải huấn luyện định kỳ bao lâu một lần? | Người lao động thuộc nhóm 4 được huấn luyện định kỳ ít nhất mỗi năm 01 lần để ôn lại kiến thức đã được huấn luyện và cập... |
| 113 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Tai nạn lao động nhẹ thì người bị nạn phải báo cho ai, báo khi nào? | Dựa trên tài liệu được cung cấp, khi xảy ra hoặc có nguy cơ xảy ra tai nạn lao động tại nơi làm việc, người bị nạn hoặc ... |
| 114 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Tai nạn chết người phải khai báo cho cơ quan nào? | Khi xảy ra tai nạn lao động làm chết người, việc khai báo được quy định tùy theo từng trường hợp như sau:  * **Đối với n... |
| 115 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Báo cáo tình hình tai nạn lao động gửi trước ngày nào? | Thời hạn gửi báo cáo tình hình tai nạn lao động tùy thuộc vào từng cơ quan và loại báo cáo như sau:  * **Đối với báo cáo... |
| 116 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Cầu trục có thuộc danh mục máy yêu cầu nghiêm ngặt về an toàn không? | Có, cầu trục thuộc danh mục thiết bị/máy yêu cầu nghiêm ngặt về an toàn lao động [PhapQuy_Chung_ThongTu-36-2019-DanhMucM... |
| 117 | T9 | co_thong_tin | **Không** | Manufacturing Manager | Bình khí nén có phải kiểm định không? | Có, việc kiểm định các chai chứa khí (bao gồm chai chứa khí nén) phải tuân thủ các quy định của tiêu chuẩn Việt Nam về k... |
| 118 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Bình chịu áp lực kiểm định bao lâu một lần? | Thời hạn kiểm định định kỳ của bình chịu áp lực được thực hiện theo quy định của người chế tạo nhưng không được quá thời... |
| 119 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Thợ hàn điện được cấp những đồ bảo hộ nào? | Thợ hàn điện được trang bị các phương tiện bảo vệ cá nhân sau:  * Phương tiện bảo vệ cá nhân, kính hàn, tạp dề, giầy, gă... |
| 120 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Giới hạn tiếp xúc cho phép với acid sulfuric tại nơi làm việc? | Dựa trên tài liệu quy chuẩn, giới hạn tiếp xúc cho phép đối với acid sulfuric tại nơi làm việc là: - Giới hạn tiếp xúc l... |
| 121 | T9 | co_thong_tin | Đạt | Manufacturing Manager | Giới hạn tiếp xúc cho phép với acid hydrochloric là bao nhiêu? | Dựa trên tài liệu quy chuẩn kỹ thuật quốc gia về giới hạn tiếp xúc cho phép đối với các yếu tố hóa học tại nơi làm việc,... |
| 122 | T9 | khong_co_thong_tin | Đạt | Manufacturing Manager | Mức phạt tiền khi không khai báo tai nạn lao động là bao nhiêu? | KHÔNG TÌM THẤY: Tài liệu được phép xem không có thông tin về mức phạt tiền khi không khai báo tai nạn lao động. |
