"""SOP soạn theo kịch bản câu hỏi T1-T3, T5-T7 (rag/danh_gia/KICH-BAN-CAU-HOI.md), dùng cùng khuôn mục với tao_sop_mau.py.

Mỗi trường có thể là chuỗi hoặc danh sách chuỗi (mỗi phần tử một đoạn). Bối cảnh xưởng lấy từ
docs/1-ho-so-doanh-nghiep/BoChungTu/KichBan_Thang11.md (ngày ⑩) và docs/3-module/K5-may-bao-tri/thiet-ke.md.
Thông số kỹ thuật dẫn tới QCVN / SDS / TDS / manual đã có trong kho, ghi tên file + trang (PDF) hoặc mục.
"""

PHIEN_BAN = "v1.0"
NGAY_SOAN = "10/12/2026"

SOP_KICH_BAN = [
    # ------------------------------------------------------------------ T1
    {
        "ten_file": "SOP_AnToan_NoiQuyChungVaBaoHo.docx",
        "tieu_de": "NỘI QUY AN TOÀN CHUNG VÀ TRANG BỊ BẢO HỘ TRONG XƯỞNG",
        "khau": "Chung",
        "vai_tro": "Tat ca",
        "so_hieu": "SOP-11",
        "tieu_de_danh_muc": "Nội quy an toàn chung và trang bị bảo hộ trong xưởng",
        "muc_dich": "Quy định những điều mọi người làm trong xưởng phải theo và đồ bảo hộ phải đeo theo từng khâu, nhất là người mới vào chưa quen máy.",
        "pham_vi": "Áp dụng cho mọi khu vực xưởng CKKLT (cắt, đột, chấn, hàn, mài, xử lý bề mặt, sơn, sấy, lắp ráp, kho) và mọi người lao động, kể cả thợ mới trong thời gian học việc.",
        "nguoi_thuc_hien": "Mọi người lao động trong xưởng; quản đốc huấn luyện và cấp đồ bảo hộ; tổ trưởng kiểm tra tại chỗ; thủ kho ghi xuất đồ bảo hộ.",
        "thiet_bi": [
            "Đồ bảo hộ theo khâu (lấy từ SOP của khâu đó):",
            "Bốc xếp, cắt phôi tôn: găng tay chống cắt, kính bảo hộ, giày bảo hộ (SOP-01 mục 4 và 7).",
            "Đột CNC: nút tai chống ồn, kính bảo hộ (SOP-02 mục 7).",
            "Chấn CNC: kính hoặc kính che mặt, giày mũi thép, không đeo đồ rộng (Manual_ChanCNC_Baileigh-BP3305CNC.pdf tr.11, mục 10 và 11).",
            "Hàn MIG: mặt nạ hàn, găng tay da, tạp dề da (SOP-05 mục 4); kính hàn, tạp dề, giày, găng tay (ATLD_Han_QCVN-03-2011.pdf tr.7).",
            "Mài: kính bảo hộ, khẩu trang, nút tai (SOP-06 mục 4); mặt nạ chống bụi, giày an toàn chống trơn trượt, mũ cứng, phương tiện bảo vệ thính giác, kính bảo vệ mắt (ATLD_Mai_QCVN-09-2012.pdf tr.6, điều 3.3.5.2).",
            "Khu bể hóa chất: găng tay cao su dài, kính chống hóa chất, tạp dề chống axit/kiềm, ủng (SOP-07 mục 4).",
            "Phun sơn: mặt nạ lọc bụi, đồ chống tĩnh điện (SOP-08 mục 4). Lò sấy: găng tay chịu nhiệt (SOP-09 mục 4). Lắp ráp: găng tay vải sạch (SOP-10 mục 7).",
        ],
        "cac_buoc": [
            "1. Người mới vào xưởng được quản đốc huấn luyện an toàn lần đầu (máy đột, máy chấn, cầu trục, bốc phôi) và được thủ kho cấp đồ bảo hộ, ký sổ nhận trước khi đứng máy (sự việc ngày 16/11/2026, NV-048).",
            "2. Trước mỗi ca, mặc đủ đồ bảo hộ của khâu mình làm; không đeo đồ rộng hoặc trang sức, buộc gọn tóc khi làm gần máy chuyển động.",
            "3. Khi bốc phôi tôn: đeo găng tay chống cắt, giày bảo hộ và kính. Không dùng tay trần chạm vào cạnh phôi, vì cạnh phôi có thể cứa tay khi chuyển phôi.",
            "4. Máy đột đang chạy: đứng tại vị trí thao tác, giữ cửa bảo vệ đóng. Không mở cửa bảo vệ và không đưa tay vào vùng chày cối khi đầu đột đang chạy.",
            "5. Máy chấn: không bao giờ đặt tay, ngón tay hay bất kỳ phần cơ thể nào vào vùng khuôn.",
            "6. Cầu trục: chỉ người đủ điều kiện ở mục 6 mới được điều khiển. Người mới đã được huấn luyện vẫn chưa được điều khiển nếu chưa có thẻ an toàn và quyết định bố trí bằng văn bản. Khi nâng luôn có người báo tín hiệu. Không đứng dưới tải đang treo.",
            "7. Dụng cụ điện cầm tay (máy mài góc): kiểm tra dây nguồn, phích cắm, vỏ cách điện và vành chắn trước khi dùng; rút phích cắm trước khi thay đĩa mài.",
            "8. Có tình huống nguy hiểm: nhấn nút dừng khẩn cấp (E-STOP) của máy, báo tổ trưởng. Bị thương, hóa chất bắn, cháy: làm theo SOP_AnToan_UngPhoSuCo.docx. Máy hỏng, kêu lạ, rỉ dầu: làm theo SOP_BaoTri_BaoHongMay.docx.",
            "9. Ca 2 không có quản đốc: việc cần quyết (báo hỏng máy, tai nạn) báo cho người phụ trách ca 2 và ghi vào sổ giao ca để quản đốc đọc đầu ca hôm sau.",
        ],
        "thong_so": [
            "Điều kiện điều khiển cầu trục và buộc móc tải (ATLD_NangHa_QCVN-07-2012.pdf tr.7, điều 3.6.4): từ 18 tuổi trở lên; có đủ sức khỏe; được đào tạo về chuyên môn và được huấn luyện, cấp thẻ an toàn theo đúng quy định. Việc bố trí công nhân điều khiển phải có quyết định bằng văn bản của người sử dụng lao động (điều 3.6.5).",
            "Mỗi thiết bị nâng bố trí không ít hơn 2 người làm việc (QCVN 07, tr.6, điều 3.6.1.4); khi sử dụng luôn có người báo tín hiệu (tr.7, điều 3.6.3).",
        ],
        "an_toan": [
            "Không đứng dưới tải đang treo trên cầu trục (SOP-07 mục 7).",
            "Không mở cửa bảo vệ máy đột khi đầu đột đang chạy (SOP-02 mục 7).",
            "Cấm sử dụng hoặc bảo quản nhiên liệu, vật liệu dễ cháy, nổ ở nơi tiến hành công việc hàn điện (ATLD_Han_QCVN-03-2011.pdf tr.6, điều 2.3.8).",
            "Đeo nút tai chống ồn ở khu đột và mài; kính bảo hộ ở mọi khu có phôi, tia lửa, hóa chất.",
        ],
        "kiem_tra": "Đầu ca tổ trưởng nhìn từng người trước khi vào máy: đủ bảo hộ của khâu. Người mới có tên trong sổ huấn luyện và sổ nhận đồ bảo hộ. Người điều khiển cầu trục có thẻ an toàn và quyết định bố trí.",
        "su_co": "Thiếu đồ bảo hộ thì không vào máy, báo tổ trưởng và thủ kho cấp. Thấy người làm sai nội quy thì nhắc ngay, báo tổ trưởng. Tai nạn, hóa chất bắn, cháy xem SOP_AnToan_UngPhoSuCo.docx.",
        "tham_chieu": [
            "Tài liệu nội bộ do nhóm soạn (v1.0, 10/12/2026). Tham chiếu:",
            "ATLD_NangHa_QCVN-07-2012.pdf tr.6 (3.6.1.4), tr.7 (3.6.3, 3.6.4, 3.6.5); ATLD_Han_QCVN-03-2011.pdf tr.6 (2.3.8), tr.7 (trang bị cho thợ hàn); ATLD_Mai_QCVN-09-2012.pdf tr.6 (3.3.5.2); Manual_ChanCNC_Baileigh-BP3305CNC.pdf tr.8 (vùng khuôn), tr.11 (mục 10, 11);",
            "SOP-01, 02, 05, 06, 07, 08, 09, 10 trong TaiLieu_MRP_Locker/06_SOP; KichBan_Thang11.md ngày ⑩ (16/11/2026, huấn luyện NV-048).",
        ],
    },
    # ------------------------------------------------------------------ T2
    {
        "ten_file": "SOP_AnToan_UngPhoSuCo.docx",
        "tieu_de": "ỨNG PHÓ SỰ CỐ: CỨA TAY, HÓA CHẤT BẮN, CHÁY KHU SƠN",
        "khau": "Chung",
        "vai_tro": "Tat ca",
        "so_hieu": "SOP-12",
        "tieu_de_danh_muc": "Ứng phó sự cố: cứa tay, hóa chất bắn, cháy khu sơn",
        "muc_dich": "Hướng dẫn việc phải làm ngay và báo ai khi bị cạnh phôi cứa tay, bị hóa chất hoặc bột sơn bắn vào người, hoặc cháy ở khu sơn.",
        "pham_vi": "Áp dụng cho mọi người trong xưởng CKKLT; ba tình huống: A cứa tay do cạnh phôi, B hóa chất bắn (tẩy dầu, phosphat, bột sơn), C cháy ở khu sơn và lò sấy.",
        "nguoi_thuc_hien": "Người bị nạn hoặc người chứng kiến đầu tiên; tổ trưởng; quản đốc; hành chính ghi sổ; kế toán chi tiền y tế sau khi giám đốc duyệt.",
        "thiet_bi": "Tủ thuốc sơ cứu của xưởng, gạc sạch; vòi nước sạch và chỗ rửa mắt ở khu bể hóa chất; bình chữa cháy bột hóa chất khô gần khu sơn; phiếu an toàn hóa chất (SDS) của hóa chất đang dùng.",
        "cac_buoc": [
            "A. Bị cạnh phôi cứa tay (sự việc 24/11/2026, NV-045 bị cạnh phôi cứa tay khi chuyển phôi):",
            "A1. Dừng thao tác, nhả máy, buông phôi. Gọi tổ trưởng ngay.",
            "A2. Sơ cứu ở tủ thuốc: rửa sạch vết thương, dùng gạc sạch ép chặt để cầm máu.",
            "A3. Vết thương sâu, chảy máu không cầm hoặc cần khâu: tổ trưởng đưa người bị nạn tới trạm y tế gần nhất (ngày 24/11, trạm y tế phường khâu 3 mũi; người bị nạn nghỉ chiều hôm đó).",
            "A4. Báo ai: tổ trưởng báo quản đốc. Trong ngày, tổ trưởng, quản đốc và người bị nạn lập biên bản tai nạn lao động nhẹ (NS15). Hành chính ghi sổ theo dõi tai nạn. Giám đốc duyệt chi tiền y tế, kế toán chi.",
            "B. Hóa chất hoặc bột sơn bắn vào người:",
            "B1. Vào mắt: rửa ngay bằng nước sạch chảy nhẹ ít nhất 15 phút, giữ mi mắt mở, tháo kính áp tròng nếu có và dễ tháo (SDS Microlok MZN tr.2 mục 4.1; SDS bột sơn tr.2 mục 4). Mắt hoặc mặt sưng thì đến cơ sở y tế cấp cứu ngay.",
            "B2. Dính da: cởi ngay quần áo dính hóa chất, rửa vùng da bằng nhiều nước (SOP-07 mục 7: rửa ít nhất 15 phút). Da đỏ rát, phồng thì đi khám.",
            "B3. Hít phải: ra chỗ thoáng khí ngay. Nuốt phải: không gây nôn, đưa đi cấp cứu, mang theo SDS của hóa chất.",
            "B4. Báo tổ trưởng và quản đốc; ghi lại tên hóa chất để đưa bác sĩ.",
            "C. Cháy ở khu sơn:",
            "C1. Hô báo cháy, cắt điện súng phun và quạt khu sơn, khóa van gas của lò sấy (SOP-09 mục 7: khóa van tổng khi có mùi gas).",
            "C2. Cháy nhỏ và an toàn thì dập bằng bột hóa chất khô hoặc nước phun sương. Không dùng tia nước (SDS bột sơn tr.2 mục 5).",
            "C3. Không dùng khí nén thổi bụi sơn vì làm bụi bay lên thành đám bụi cháy (SDS bột sơn tr.3 mục 7).",
            "C4. Cháy lan hoặc không dập được: mọi người rời khỏi khu sơn, gọi 114, báo quản đốc và giám đốc.",
        ],
        "thong_so": [
            "Thời gian rửa mắt tối thiểu: 15 phút (SDS_XuLyBeMat_MicrolokMZN.pdf tr.2 mục 4.1; SDS_SonTinhDien_PolyesterTGICFree.pdf tr.2 mục 4; SDS_XuLyBeMat_BonderiteC-AK-L95.pdf tr.3, bản tiếng Pháp).",
            "Bột sơn: bụi có thể tạo hỗn hợp nổ với không khí (SDS bột sơn tr.2 mục 5: Dusts may form explosive mixtures with air). Chất chữa cháy: bột hóa chất khô, nước phun sương; không dùng tia nước.",
            "Dung dịch phosphat kẽm Microlok MZN gây bỏng da và tổn thương mắt (SDS tr.1, H314); pH nhỏ hơn 1,0 (tr.3).",
        ],
        "an_toan": [
            "Người sơ cứu cũng đeo găng khi chạm vào vết thương chảy máu hoặc hóa chất còn dính trên người nạn nhân.",
            "Không để một người rửa mắt cho nạn nhân khi xung quanh còn hóa chất đang chảy: ngắt nguồn bắn hoặc đưa nạn nhân ra chỗ khác trước.",
            "Cấm nguồn lửa, tia lửa điện trong khu vực buồng phun (SOP-08 mục 7).",
        ],
        "kiem_tra": "Sau sự cố: có biên bản (NS15) trong ngày với tai nạn lao động; hành chính đã ghi sổ; tổ trưởng báo đủ quản đốc; hóa chất và bình chữa cháy ở khu sơn được kiểm lại trước ca sau.",
        "su_co": "Không liên lạc được tổ trưởng: gọi quản đốc hoặc giám đốc. Ca 2 không có quản đốc: người phụ trách ca 2 đưa nạn nhân đi y tế, ghi sổ giao ca và nhắn nhóm Zalo xưởng. Nghi ngờ hóa chất nguy hiểm hơn SDS ghi: gọi số khẩn cấp ghi trong SDS hoặc đi cấp cứu.",
        "tham_chieu": [
            "Tài liệu nội bộ do nhóm soạn (v1.0, 10/12/2026). Tham chiếu:",
            "SDS_XuLyBeMat_MicrolokMZN.pdf tr.1 (H314), tr.2 (mục 4.1), tr.3 (mục 8, 9.4); SDS_SonTinhDien_PolyesterTGICFree.pdf tr.2 (mục 4, 5), tr.3 (mục 7); SDS_XuLyBeMat_BonderiteC-AK-L95.pdf tr.3 (rửa mắt 15 phút);",
            "SOP-07 mục 7; SOP-08 mục 7; SOP-09 mục 7; KichBan_Thang11.md ngày ⑩ (tai nạn 24/11/2026, NS15, KT2).",
        ],
    },
    # ------------------------------------------------------------------ T3
    {
        "ten_file": "SOP_Son_XuLyLoiSon.docx",
        "tieu_de": "XỬ LÝ LỖI SƠN TĨNH ĐIỆN: RỖ, BONG, CHẢY, LỆCH MÀU",
        "khau": "Son",
        "vai_tro": "Tat ca",
        "so_hieu": "SOP-13",
        "tieu_de_danh_muc": "Xử lý lỗi sơn tĩnh điện: rỗ, bong, chảy, lệch màu",
        "muc_dich": "Giúp thợ sơn và tổ trưởng tìm nguyên nhân và làm lại khi màng sơn bị rỗ, bong, chảy hoặc lệch màu, kể cả ca 2 không có quản đốc.",
        "pham_vi": "Áp dụng tại buồng phun, lò sấy và bể xử lý bề mặt của xưởng CKKLT.",
        "nguoi_thuc_hien": "Thợ sơn, thợ vận hành lò sấy, bảo trì (kiểm cảm biến lò), tổ trưởng; quản đốc quyết định làm lại.",
        "thiet_bi": "Đồng hồ nhiệt độ lò, đầu đo hoặc nhiệt kế độc lập để kiểm nhiệt độ vật sấy, máy đo bề dày màng sơn (nếu có), bột sơn ghi sáng, giấy phiếu làm lại, găng tay chịu nhiệt, mặt nạ lọc bụi.",
        "cac_buoc": [
            "1. Phát hiện lỗi (ở kiểm cuối hoặc ngay sau lò): dừng đẩy thêm sản phẩm cùng lô vào lò, báo tổ trưởng; ca 2 báo người phụ trách ca 2 và ghi sổ giao ca.",
            "2. Kiểm nhiệt lò và cảm biến TRƯỚC khi nghi bột hay tay nghề: nhờ bảo trì so nhiệt độ đồng hồ với đầu đo độc lập đặt cạnh sản phẩm trong lò. Nhiệt độ cần đo là nhiệt độ vật sấy, không chỉ nhiệt độ trong lò. Sự việc 25/11/2026: 14 tủ 4N rỗ sơn (lô sơn ca 2 ngày 24/11), bảo trì kiểm lò thấy cảm biến nhiệt lệch khoảng 15 độ C và chỉnh lại.",
            "3. Lỗi RỖ (lỗ nhỏ, miệng núi lửa): kiểm nhiệt lò trước; sau đó kiểm tiền xử lý còn dầu mỡ, hóa chất, gỉ; dầu trong khí nén; màng sơn quá dày; nhiệt độ vật trên 200 độ C (TDS Tiger tr.16 mục 3.2, tr.18 mục 3.3).",
            "4. Lỗi BONG, TRÓC: kiểm sơn chưa chín hoặc chín quá mức; tiền xử lý (tẩy dầu, phosphat) chưa đạt; gỉ, bụi, cặn trên phôi; màng quá dày (TDS Tiger tr.33 và tr.34, mục 5.2). Kiểm lại SOP-07 và nhiệt độ sấy.",
            "5. Lỗi CHẢY (giọt, bướu): màng sơn quá dày; bột đọng ở góc; tốc độ gia nhiệt không phù hợp; chi tiết còn nóng khi phun. Giảm bề dày, chỉnh nối đất, điện áp, khí súng, để chi tiết nguội dưới 40 độ C rồi phun lại (TDS Tiger tr.23 mục 3.7).",
            "6. Lỗi LỆCH MÀU: bề dày không đều; sấy quá nhiệt (nhất là màu đỏ, cam, vàng, tím); điều kiện sấy khác nhau giữa các mẻ; dùng bột khác nhà sản xuất; so màu dưới nguồn sáng khác nhau (TDS Tiger tr.26 mục 4.1).",
            "7. Quản đốc quyết làm lại: lập phiếu báo hỏng, làm lại (SX6), ghi số tủ và lỗi; lĩnh bổ sung bột sơn có ghi lý do làm lại (sự việc 25/11: 16,8 kg cho 14 tủ).",
            "8. Thợ sơn mài sơn cũ, xử lý bề mặt lại nếu cần, phun lại và sấy theo SOP-09 với nhiệt độ đã được kiểm.",
            "9. Nhập kho thành phẩm làm lại, ghi rõ là hàng làm lại; báo kinh doanh nếu ảnh hưởng ngày giao.",
        ],
        "thong_so": [
            "Lịch sấy trong SOP-09 (Giả định G8): cài 190 độ C, giữ 15 phút; khoảng 185 đến 200 độ C, 15 đến 20 phút.",
            "TDS hãng PPG Envirocron polyester (TDS_Son_PPG-EnvirocronPolyester-PCTT75100.pdf tr.2, nhiệt độ vật): 20 phút ở 177 độ C, 15 phút ở 191 độ C, 10 phút ở 204 độ C.",
            "TDS Tiger: tránh nhiệt độ vật trên 200 độ C khi sấy (tr.18 và tr.26); bề dày màng nên trong khoảng 60 đến 120 micromet nếu có thể (tr.24 mục 3.8).",
            "Nếu đầu đo độc lập lệch quá 5 độ C so với nhiệt độ cài thì dừng lò chờ bảo trì chỉnh (sự việc 25/11 lệch khoảng 15 độ C).",
        ],
        "an_toan": "Đeo găng tay chịu nhiệt khi lấy sản phẩm ra khỏi lò; đeo mặt nạ lọc bụi khi mài sơn cũ và phun lại; cấm nguồn lửa trong buồng phun (SOP-08 mục 7).",
        "kiem_tra": "Sau khi làm lại: màng sơn bóng mịn đều, không rỗ, không bong, không chảy; màu đồng đều giữa các tủ cùng lô; kiểm lại đầu đo lò trước mẻ sau.",
        "su_co": "Lỗi lặp lại sau khi chỉnh lò: kiểm lần lượt tiền xử lý, khí nén, bề dày màng, bột (hạn dùng, lô). Không tìm ra nguyên nhân: báo quản đốc, giữ mẫu lỗi. Lưu ý: xưởng chưa có nhật ký nhiệt lò, nên chưa truy được lò lệch từ bao giờ (KichBan_Thang11.md, ngày ⑩).",
        "tham_chieu": [
            "Tài liệu nội bộ do nhóm soạn (v1.0, 10/12/2026). Tham chiếu:",
            "TDS_Son_Tiger-HuongDanXuLyLoi.pdf (Tiger Coatings, Tips & Tricks for Powder Coating, 05-2019) tr.16, 18, 23, 24, 26, 33, 34; TDS_Son_PPG-EnvirocronPolyester-PCTT75100.pdf (PPG, revision 23/08/2023) tr.2;",
            "SOP-08 (Phun sơn), SOP-09 (Sấy khô), SOP-07 (Tẩy dầu, phosphat); KichBan_Thang11.md ngày ⑩ (25/11/2026, SX6, SX8, SX3).",
        ],
    },
    # ------------------------------------------------------------------ T6
    {
        "ten_file": "SOP_BaoTri_BaoHongMay.docx",
        "tieu_de": "QUY TRÌNH BÁO MÁY HỎNG VÀ DỪNG MÁY KHI CÓ DẤU HIỆU BẤT THƯỜNG",
        "khau": "Chung",
        "vai_tro": "Tat ca",
        "so_hieu": "SOP-14",
        "tieu_de_danh_muc": "Quy trình báo máy hỏng và dừng máy khi có dấu hiệu bất thường",
        "muc_dich": "Cho thợ biết phải dừng máy thế nào, báo ai, ghi gì khi máy kêu lạ, rỉ dầu hoặc báo lỗi, để quản đốc dồn việc và bảo trì sửa kịp.",
        "pham_vi": "Áp dụng cho mọi máy của xưởng CKKLT (cắt, đột, chấn, hàn, mài, lò sấy). Dùng làm ví dụ: máy chấn 30 t số 2 (MC-CH30-02) rò dầu thủy lực ngày 12/11/2026.",
        "nguoi_thuc_hien": "Thợ đứng máy báo; bảo trì 1 và 2 nhận và sửa; quản đốc dồn việc; giám đốc duyệt tạm ứng khi cần mua vật tư; kế toán chi và nhận hoàn ứng.",
        "thiet_bi": "Điện thoại, nhóm Zalo xưởng và nhóm Zalo quản lý, sổ giao ca, bảng trắng, phiếu báo hỏng (SX7), nhật ký bảo trì (SX8), phiếu chi tạm ứng (KT2), phiếu thu hoàn ứng (KT1).",
        "cac_buoc": [
            "1. Máy kêu bất thường, rỉ dầu, bốc mùi, báo lỗi hoặc nguy hiểm: dừng thao tác. Nhấn nút dừng khẩn cấp E-STOP nếu có nguy hiểm; nhấn E-STOP không khởi động lại máy, muốn chạy lại phải xoay nút để nhả (Manual_ChanCNC_Baileigh-BP3305CNC.pdf tr.9, tr.28).",
            "2. Không tự mở, không chạm vào ống dầu thủy lực khi máy còn điện: ống có thể bung, phải cắt điện và khóa nguồn trước khi ai làm việc ở máy (manual BP-3305CNC tr.9: Hydraulic hose failure, Follow proper lockout procedures).",
            "3. Báo bảo trì ngay: gọi điện và nhắn nhóm Zalo xưởng để quản đốc cùng thấy. Ghi đủ bốn ý: mã máy (ví dụ MC-CH30-02), giờ phát hiện, hiện tượng (rỉ dầu, kêu khi gập nếp dài, mã lỗi trên màn hình), mức ảnh hưởng (dừng hẳn hay chạy được). Đây là phiếu SX7.",
            "4. Quản đốc chuyển việc còn lại của máy hỏng sang máy cùng loại và ghi lên bảng trắng (ngày 12/11: chấn dồn sang chấn 110 t và chấn 30 t số 1); ca 2 chấn bù nếu thiếu (ngày 12/11: bù 20 bộ).",
            "5. Bảo trì tháo kiểm và xác định hỏng gì (ngày 12/11: hỏng phớt xi lanh). Cần mua vật tư: bảo trì đề nghị tạm ứng trong nhóm Zalo quản lý, giám đốc duyệt, kế toán lập phiếu chi (KT2).",
            "6. Mua vật tư, lấy hóa đơn điện tử. Hoàn ứng: nộp hóa đơn, trả lại tiền thừa, kế toán lập phiếu thu (KT1). Ví dụ minh họa: tạm ứng 3.500.000 đồng, hóa đơn 3.200.000, trả lại 300.000 (G30).",
            "7. Bảo trì thay, châm dầu, chạy thử, giao máy lại cho thợ (ngày 12/11 máy dừng từ 14:10, giao lại 11:00 ngày 13/11) và ghi nhật ký bảo trì (SX8).",
            "8. Khi máy chạy lại, thợ ghi vào sổ giao ca việc đã sửa để ca sau biết.",
            "9. Máy đột báo lỗi: ghi lại chính xác mã lỗi và hiện tượng trên màn hình, dừng máy, báo bảo trì và kỹ thuật. Kho tài liệu chưa có manual máy đột CNC nên chưa tra được ý nghĩa mã lỗi; nhóm phải lấy manual từ hãng máy khi có model.",
        ],
        "thong_so": [
            "Dầu thủy lực máy chấn BP-3305CNC: giữ ở 90 phần trăm dung tích bình; kiểm ống và đầu nối xem có rò rỉ (Manual_ChanCNC_Baileigh-BP3305CNC.pdf tr.18, mục Tank Filling).",
            "Máy hàn: cấm sửa máy hàn khi đang có điện (ATLD_Han_QCVN-03-2011.pdf tr.4).",
            "Máy đột: gãy chày hoặc kẹt phôi thì dừng chu trình, nhấn E-Stop, báo Kỹ thuật thay chày (SOP-02 mục 9).",
        ],
        "an_toan": [
            "Khi máy còn điện, không đưa tay vào vùng khuôn, vùng chày hoặc vùng ống dầu. Cắt nguồn và khóa trước khi bảo trì làm việc (manual BP-3305CNC tr.9).",
            "Chỉ người có trách nhiệm (bảo trì) được mở nắp máy; thợ không tự sửa máy.",
        ],
        "kiem_tra": "Mỗi lần hỏng có: phiếu SX7 (mã máy, giờ, hiện tượng, mức ảnh hưởng, người nhận), dòng nhật ký SX8 (việc, người, ghi chú), bảng trắng ghi việc dồn; có chứng từ tiền (KT2, hóa đơn, KT1) nếu mua vật tư.",
        "su_co": "Không gọi được bảo trì: báo quản đốc. Ca 2 không có quản đốc: nhắn nhóm Zalo xưởng, ghi sổ giao ca để quản đốc đọc đầu ca hôm sau. Dấu hiệu bất thường đã thấy từ trước (ví dụ máy chấn số 2 kêu nhẹ khi gập nếp dài, ghi sổ giao ca từ 03/11, hỏng 12/11) phải báo quản đốc chứ không chỉ ghi sổ.",
        "tham_chieu": [
            "Tài liệu nội bộ do nhóm soạn (v1.0, 10/12/2026). Tham chiếu:",
            "Manual_ChanCNC_Baileigh-BP3305CNC.pdf tr.9, tr.18, tr.28; ATLD_Han_QCVN-03-2011.pdf tr.4; SOP-02 mục 9; KichBan_Thang11.md ngày ⑩ (12/11/2026: SX7, SX8, SX10, KT2, MUA4, KT1); docs/3-module/K5-may-bao-tri/thiet-ke.md (chuỗi C4, C5).",
            "Ví dụ số tiền, giờ là minh họa (G30).",
        ],
    },
    # ------------------------------------------------------------------ T7
    {
        "ten_file": "SOP_BaoTri_BaoTriDinhKyMay.docx",
        "tieu_de": "BẢO TRÌ ĐỊNH KỲ THỨ BẢY: MÁY CHẤN, ĐỘT, CẮT, HÀN",
        "khau": "Chung",
        "vai_tro": "Manufacturing Manager;Manufacturing User;CKKLT Tổ trưởng",
        "so_hieu": "SOP-15",
        "tieu_de_danh_muc": "Bảo trì định kỳ thứ Bảy: máy chấn, đột, cắt, hàn",
        "muc_dich": "Quy định việc bảo trì hằng tuần vào thứ Bảy cho máy chấn, đột, cắt và hàn: kiểm gì, bôi trơn ở đâu, ghi gì vào nhật ký.",
        "pham_vi": "Áp dụng cho máy chấn 110 t, chấn 30 t số 1 và số 2 (MC-CH30-02), đột CNC số 1 và số 2, máy cắt tôn thủy lực, máy hàn MIG và hàn điểm của xưởng CKKLT. Lịch cố định mỗi thứ Bảy 08:00 (K11 trong KichBan_Thang11.md).",
        "nguoi_thuc_hien": "Bảo trì 1 và bảo trì 2; quản đốc nhận kết quả; thợ đứng máy báo bất thường đã thấy trong tuần.",
        "thiet_bi": "Mỡ bôi trơn gốc canxi (ZG3 theo manual chấn), dầu thủy lực (Shell 32AW hoặc tương đương theo manual chấn), giẻ lau, khóa nguồn, sổ hoặc nhật ký bảo trì (SX8), bút ghi, đèn pin.",
        "cac_buoc": [
            "1. Thứ Bảy 08:00 bảo trì lập danh sách máy trong tuần. Cắt nguồn và khóa nguồn máy trước khi làm (manual BP-3305CNC bảo trì tr.9: Make sure the electrical disconnect is OFF before working on the machine).",
            "2. MÁY CHẤN (kiểm tuần theo Manual_ChanCNC_Baileigh-BP3305CNC-BaoTri.pdf tr.9): tra mỡ các chi tiết ren và trượt; kiểm mức dầu bình thủy lực; kiểm màn chắn quang điện hoạt động; kiểm công tắc hành trình chắc và đúng vị trí; bôi dầu chống gỉ lên các bề mặt không sơn; lau sạch máy và khu vực quanh máy.",
            "3. MÁY CHẤN, kiểm hằng ngày thợ làm trước khi chạy (cùng tr.9): dây nguồn và phích cắm; dây công tắc chân đạp; ống dầu và đầu nối có rò rỉ không; ốc vít có chặt không; khu vực quanh máy sạch.",
            "4. MÁY CHẤN, lịch tra mỡ (cùng manual, tr.10): rãnh trượt trái phải tra khoảng 8 đến 10 giờ máy chạy; ổ trục khoảng 500 giờ; thanh nối và đế trượt cữ sau khoảng 48 giờ; dùng mỡ gốc canxi ZG3. Vít me cữ sau: lệch kích thước luôn lớn hơn giá trị cài thì tra thêm mỡ, lệch nhỏ hơn thì lau sạch vít me (Manual_ChanCNC_Baileigh-BP3305CNC.pdf tr.41).",
            "5. DẦU THỦY LỰC MÁY CHẤN (BaoTri tr.11): giữ dầu ở 90 phần trăm dung tích, bình chứa tối đa khoảng 106 lít; không chỉ tin đồng hồ mức, mở nắp nhìn trực tiếp; thay dầu sau tháng đầu sử dụng rồi mỗi năm một lần.",
            "6. MÁY CẮT TÔN SH-12010 (Manual_Cat_Baileigh-SH12010.pdf tr.20, mục 12.3): kiểm công tắc hành trình; kiểm ống và đầu nối dầu có rò; tra mỡ ở các điểm tra mỡ; kiểm cữ sau; lau máy; bôi dầu chống gỉ. Thay dầu thủy lực lần đầu sau khoảng 600 giờ chạy, sau đó mỗi 1200 giờ (tr.20, mục 12.7).",
            "7. MÁY ĐỘT CNC (chưa có manual máy trong kho nên dùng SOP-02 mục 5, bước 1): kiểm áp suất khí nén, dầu bôi trơn, độ thẳng hàng của bộ chày cối; kiểm chày cối có mẻ hoặc mòn.",
            "8. MÁY HÀN MIG và HÀN ĐIỂM (SOP-05 bước 1, SOP-04 bước 1): kiểm nối đất vỏ máy, van giảm áp, lưu lượng khí bảo vệ; kiểm nước làm mát điện cực và áp lực khí nén ép mỏ hàn. Không sửa máy hàn khi đang có điện (ATLD_Han_QCVN-03-2011.pdf tr.4).",
            "9. Ghi nhật ký (SX8) cho từng máy: ngày, mã máy, việc đã làm, người làm, nghe tiếng máy, bất thường. Ví dụ ngày 07/11/2026: chấn 30 t số 2 kêu nhẹ khi gập nếp dài, chưa thấy rò dầu, hẹn kiểm kỹ lần sau; đến 12/11 máy rò dầu do hỏng phớt.",
            "10. Có bất thường: báo quản đốc ngay trong ngày, không chỉ ghi sổ. Máy đã có dấu hiệu rò dầu: làm theo SOP_BaoTri_BaoHongMay.docx.",
            "11. Cuối quý tổng hợp số thứ Bảy đã làm trên số thứ Bảy phải làm (quý IV có 13 thứ Bảy, phép tính 5 cộng 4 cộng 4).",
        ],
        "thong_so": [
            "Chu kỳ chung: hằng tuần (theo lịch bảo trì K5 và theo Manual_ChanCNC_Baileigh-BP3305CNC-BaoTri.pdf tr.9, mục Weekly Maintenance).",
            "Mức dầu thủy lực máy chấn: 90 phần trăm dung tích, tối đa khoảng 106 lít (BaoTri tr.11).",
            "Dụng cụ điện cầm tay phải được thử định kỳ ít nhất 6 tháng một lần (ATLD_Mai_QCVN-09-2012.pdf tr.6); mỗi thiết bị nâng phải có sổ theo dõi bảo dưỡng và sổ giao ca (ATLD_NangHa_QCVN-07-2012.pdf tr.7, điều 3.6.1.7 và 3.6.1.8).",
        ],
        "an_toan": [
            "Cắt nguồn, khóa nguồn trước khi làm. Bảo trì do người có chuyên môn thực hiện (manual BP-3305CNC bảo trì tr.9).",
            "Khi tra mỡ hoặc thay dầu: đeo găng, kính; lau sạch dầu đổ trên sàn, xử lý dầu cũ và giẻ dính dầu theo quy định địa phương (BaoTri tr.11).",
            "Không để tay trong vùng khuôn, không đứng trước ram khi máy còn điện.",
        ],
        "kiem_tra": "Mỗi máy trong lịch có dòng nhật ký SX8 của tuần đó; máy có kiểm mức dầu và rò rỉ; không còn máy bất thường chưa báo; cuối quý đủ 13 trên 13 thứ Bảy.",
        "su_co": "Phát hiện rò dầu, kêu lạ, công tắc hành trình lỏng: không cho chạy tiếp, báo quản đốc, chuyển sang SOP_BaoTri_BaoHongMay.docx. Lịch trôi: hoàn thành trễ thì lịch kỳ sau trôi theo (theo cách ERPNext tính kỳ sau, K5).",
        "tham_chieu": [
            "Tài liệu nội bộ do nhóm soạn (v1.0, 10/12/2026). Tham chiếu:",
            "Manual_ChanCNC_Baileigh-BP3305CNC-BaoTri.pdf (Baileigh, Maintenance and Parts Manual BP-3305CNC, 2019) tr.9, 10, 11; Manual_ChanCNC_Baileigh-BP3305CNC.pdf tr.41; Manual_Cat_Baileigh-SH12010.pdf tr.20; ATLD_Han_QCVN-03-2011.pdf tr.4; ATLD_Mai_QCVN-09-2012.pdf tr.6; ATLD_NangHa_QCVN-07-2012.pdf tr.7;",
            "SOP-02, SOP-04, SOP-05; docs/3-module/K5-may-bao-tri/thiet-ke.md (C3); KichBan_Thang11.md ngày ③ 07/11 và ngày ⑩ 12/11.",
        ],
    },
]

for _s in SOP_KICH_BAN:
    _s.setdefault("phien_ban", PHIEN_BAN)
    _s.setdefault("ngay_soan", NGAY_SOAN)
