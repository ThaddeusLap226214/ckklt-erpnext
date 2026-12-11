"""Tạo 10 file SOP chuẩn (.docx) cho 10 khâu sản xuất trong TaiLieu_MRP_Locker/06_SOP/."""

from pathlib import Path
from docx import Document

THU_MUC_SOP = Path(__file__).resolve().parents[1] / "TaiLieu_MRP_Locker" / "06_SOP"

DANH_SACH_SOP = [
    {
        "ten_file": "SOP_Cat_CatTonThuyLuc.docx",
        "tieu_de": "QUY TRÌNH THAO TÁC CHUẨN: CẮT TÔN THỦY LỰC",
        "khau": "Cat",
        "vai_tro": "Tat ca",
        "muc_dich": "Hướng dẫn vận hành máy cắt tôn thủy lực an toàn, đúng kích thước phôi cho tủ LOCKER-6N.",
        "pham_vi": "Áp dụng tại tổ Cắt, xưởng cơ khí CKKLT.",
        "nguoi_thuc_hien": "Thợ cắt tôn đã được đào tạo an toàn vận hành máy cắt.",
        "thiet_bi": "Máy cắt tôn thủy lực, thước cặp/thước dây, găng tay chống cắt, kính bảo hộ, giày bảo hộ.",
        "cac_buoc": [
            "1. Kiểm tra nguồn điện, mức dầu thủy lực và hệ thống chắn an toàn trước khi bật máy.",
            "2. Đeo đầy đủ bảo hộ (kính, găng tay chống cắt, giày bảo hộ).",
            "3. Cài đặt cử chặn sau theo kích thước phôi trên phiếu công đoạn (ví dụ tấm thân hoặc tấm cánh).",
            "4. Đưa tôn cuộn/tôn tấm DX51D dày 0.6mm vào bàn cắt, ép sát cử chặn.",
            "5. Đạp bàn đạp cắt, lấy phôi ra và xếp gọn lên pallet theo mã chi tiết.",
        ],
        "thong_so": "Chiều dày tôn tiêu chuẩn: 0.6 mm (Giả định G1 theo định mức LOCKER-6N); khe hở lưỡi dao: 0.05 mm.",
        "an_toan": "Tuyệt đối không đưa tay qua vạch an toàn dưới lưỡi dao; luôn sử dụng găng tay chống cắt khi bốc xếp tôn.",
        "kiem_tra": "Dung sai kích thước dài/rộng ±0.5 mm; mép cắt thẳng, không ba via lớn.",
        "su_co": "Nếu lưỡi dao kẹt hoặc có tiếng kêu lạ: nhấn nút dừng khẩn cấp (E-Stop), ngắt nguồn và báo Quản đốc.",
        "tham_chieu": "Tài liệu nội bộ do nhóm soạn (v1.0, 04/12/2026). Tham chiếu: Định mức LOCKER-6N.",
    },
    {
        "ten_file": "SOP_DotCNC_DotLoTam.docx",
        "tieu_de": "QUY TRÌNH THAO TÁC CHUẨN: ĐỘT CNC TẤM KIM LOẠI",
        "khau": "Dot",
        "vai_tro": "Ky thuat;Quan doc;Tho Dot",
        "muc_dich": "Đảm bảo đột lỗ thông gió, lỗ khóa và lỗ bản lề chính xác trên phôi tủ locker.",
        "pham_vi": "Áp dụng tại trạm máy đột CNC, xưởng CKKLT.",
        "nguoi_thuc_hien": "Thợ vận hành máy đột CNC.",
        "thiet_bi": "Máy đột CNC, chương trình G-code đã duyệt, chày cối đột, kính bảo hộ, nút tai chống ồn.",
        "cac_buoc": [
            "1. Kiểm tra áp suất khí nén, dầu bôi trơn và sự thẳng hàng của bộ chày cối.",
            "2. Nạp đúng chương trình CNC theo mã sản phẩm (ví dụ THAN-01 hoặc CANH-01).",
            "3. Kẹp chặt phôi tôn vào kẹp phôi bàn máy, kiểm tra gốc tọa độ (Origin).",
            "4. Chạy thử 1 tấm đầu tiên (First Article), đo kiểm vị trí lỗ.",
            "5. Chạy hàng loạt và thu gom phế liệu đột vào thùng phế phẩm.",
        ],
        "thong_so": "Tốc độ đột: 180–220 nhịp/phút (Giả định G2 cho tôn 0.6 mm).",
        "an_toan": "Đeo nút tai chống ồn và kính bảo hộ; không mở cửa bảo vệ khi đầu đột đang chạy.",
        "kiem_tra": "Đúng số lượng lỗ, không biến dạng mép lỗ, vị trí lỗ lệch không quá ±0.2 mm.",
        "su_co": "Gãy chày hoặc kẹt phôi: dừng chu trình ngay, nhấn E-Stop và báo Kỹ thuật thay chày.",
        "tham_chieu": "Tài liệu nội bộ do nhóm soạn (v1.0, 04/12/2026).",
    },
    {
        "ten_file": "SOP_ChanCNC_ChanGocTam.docx",
        "tieu_de": "QUY TRÌNH THAO TÁC CHUẨN: CHẤN GÓC CNC",
        "khau": "Chan",
        "vai_tro": "Ky thuat;Quan doc;Tho Chan",
        "muc_dich": "Chấn định hình các cạnh gấp của thân tủ và cánh tủ đạt đúng góc 90 độ.",
        "pham_vi": "Áp dụng tại trạm máy chấn CNC, xưởng CKKLT.",
        "nguoi_thuc_hien": "Thợ chấn CNC.",
        "thiet_bi": "Máy chấn CNC, dao chấn và cối V phù hợp tôn 0.6 mm, thước đo góc.",
        "cac_buoc": [
            "1. Kiểm tra dao chấn và cối V sạch sẽ, không mẻ.",
            "2. Chọn chương trình chấn tương ứng với chi tiết trên bộ điều khiển CNC.",
            "3. Đặt phôi sát cử sau, giữ cân bằng hai tay ở mép ngoài phôi.",
            "4. Đạp bàn đạp chấn theo đúng thứ tự cạnh quy định trong bản vẽ.",
            "5. Kiểm tra góc chấn bằng thước đo góc trên sản phẩm đầu tiên.",
        ],
        "thong_so": "Lực chấn: ~15–20 tấn/mét cho tôn 0.6 mm (Giả định G3); góc chấn chuẩn: 90° ± 0.5°.",
        "an_toan": "Không đặt ngón tay vào khe giữa dao và cối; giữ khoảng cách an toàn khi tôn gập lên.",
        "kiem_tra": "Góc 90° đều suốt chiều dài cạnh, không nứt gãy lớp kẽm tại đường chấn.",
        "su_co": "Sai góc chấn: hiệu chỉnh độ sâu hành trình (trục Y) trên bộ điều khiển CNC.",
        "tham_chieu": "Tài liệu nội bộ do nhóm soạn (v1.0, 04/12/2026).",
    },
    {
        "ten_file": "SOP_HanDiem_HanDiemGhepKhung.docx",
        "tieu_de": "QUY TRÌNH THAO TÁC CHUẨN: HÀN ĐIỂM GHÉP KHUNG",
        "khau": "Han",
        "vai_tro": "Tat ca",
        "muc_dich": "Ghép cố định các tấm vách, nóc, đáy và vách ngăn tủ LOCKER-6N bằng hàn điểm.",
        "pham_vi": "Áp dụng tại tổ Hàn điểm, xưởng CKKLT.",
        "nguoi_thuc_hien": "Thợ hàn điểm.",
        "thiet_bi": "Máy hàn điểm, đồ gá (jig) khung tủ 6N, kính bảo hộ, găng tay da.",
        "cac_buoc": [
            "1. Kiểm tra nước làm mát điện cực và áp lực khí nén ép mỏ hàn.",
            "2. Gá các tấm thân tủ vào đồ gá (jig) chuẩn.",
            "3. Thực hiện hàn điểm tại các vị trí đánh dấu, khoảng cách giữa các điểm 80–100 mm.",
            "4. Tháo khung khỏi đồ gá và kiểm tra độ vuông góc.",
        ],
        "thong_so": "Thời gian xung hàn: 0.2–0.3 giây; lực ép điện cực: 2.5 bar (Giả định G4).",
        "an_toan": "Tuân thủ QCVN 03:2011/BLĐTBXH về an toàn máy hàn điện; đeo kính chống tia lửa và găng tay cách điện.",
        "kiem_tra": "Mối hàn điểm ngấu chắc, không thủng tôn, khung tủ vuông góc.",
        "su_co": "Mối hàn bị cháy thủng: giảm dòng hàn hoặc tăng thời gian làm nguội điện cực.",
        "tham_chieu": "Tài liệu nội bộ do nhóm soạn (v1.0, 04/12/2026). Tham chiếu: ATLD_Han_QCVN-03-2011.pdf.",
    },
    {
        "ten_file": "SOP_HanMIG_HanMIGKhungTu.docx",
        "tieu_de": "QUY TRÌNH THAO TÁC CHUẨN: HÀN MIG KHUNG TỦ",
        "khau": "Han",
        "vai_tro": "Tat ca",
        "muc_dich": "Hàn liên kết chịu lực các góc khung tủ và bản lề cửa bằng phương pháp hàn MIG.",
        "pham_vi": "Áp dụng tại tổ Hàn MIG, xưởng CKKLT.",
        "nguoi_thuc_hien": "Thợ hàn MIG có chứng chỉ an toàn hàn điện.",
        "thiet_bi": "Máy hàn MIG, bình khí CO2/Ar, dây hàn 0.8 mm, mặt nạ hàn tự động, găng tay da, tạp dề da.",
        "cac_buoc": [
            "1. Kiểm tra nối đất vỏ máy hàn, van giảm áp bình khí và lưu lượng khí bảo vệ.",
            "2. Đeo mặt nạ hàn, găng tay da và quần áo bảo hộ kín.",
            "3. Kẹp mass chắc chắn vào khung tủ.",
            "4. Hàn đính cố định các góc, sau đó hàn đường ngắn đều tay.",
            "5. Đóng van bình khí và tắt máy sau khi kết thúc ca.",
        ],
        "thong_so": "Dòng hàn: 70–90 A; lưu lượng khí CO2: 10–12 lít/phút (Giả định G5 cho tôn mỏng 0.6–0.8 mm).",
        "an_toan": "Bắt buộc nối đất vỏ máy, đeo mặt nạ hàn chống tia UV/IR và đảm bảo thông gió khu vực hàn (QCVN 03:2011/BLĐTBXH).",
        "kiem_tra": "Đường hàn đều, không rỗ khí, không cháy thủng tôn.",
        "su_co": "Rỗ khí mối hàn: kiểm tra lại lưu lượng khí bảo vệ hoặc làm sạch dầu mỡ trên bề mặt tôn.",
        "tham_chieu": "Tài liệu nội bộ do nhóm soạn (v1.0, 04/12/2026). Tham chiếu: ATLD_Han_QCVN-03-2011.pdf.",
    },
    {
        "ten_file": "SOP_Mai_MaiBaViaMoiHan.docx",
        "tieu_de": "QUY TRÌNH THAO TÁC CHUẨN: MÀI BA VIA VÀ MỐI HÀN",
        "khau": "Mai",
        "vai_tro": "Tat ca",
        "muc_dich": "Làm phẳng mối hàn MIG và loại bỏ ba via sắc nhọn trước khi xử lý bề mặt sơn.",
        "pham_vi": "Áp dụng tại tổ Mài hoàn thiện, xưởng CKKLT.",
        "nguoi_thuc_hien": "Thợ mài.",
        "thiet_bi": "Máy mài góc cầm tay, đĩa mài/đĩa nhám xếp, vành chắn bảo vệ, kính bảo hộ, khẩu trang, nút tai.",
        "cac_buoc": [
            "1. Kiểm tra dây điện, công tắc và vành chắn bảo vệ của máy mài (bắt buộc phải có vành chắn).",
            "2. Cố định khung tủ chắc chắn trên bàn thao tác.",
            "3. Mài phẳng các mối hàn góc và mép sắc bằng góc nghiêng đĩa 15–30 độ.",
            "4. Rút phích cắm điện trước khi thay đĩa mài hoặc vệ sinh máy.",
        ],
        "thong_so": "Tốc độ đĩa mài phù hợp nhãn máy (tối đa 11.000 vòng/phút cho đĩa 100 mm).",
        "an_toan": "Tuân thủ QCVN 09:2012/BLĐTBXH về dụng cụ điện cầm tay: luôn lắp vành chắn, đeo kính chống mảnh văng và khẩu trang.",
        "kiem_tra": "Bề mặt mối hàn phẳng mịn, không còn cạnh sắc gây đứt tay.",
        "su_co": "Đĩa mài rung lắc hoặc nứt: ngắt điện ngay và thay đĩa mới đúng quy cách.",
        "tham_chieu": "Tài liệu nội bộ do nhóm soạn (v1.0, 04/12/2026). Tham chiếu: ATLD_Mai_QCVN-09-2012.pdf.",
    },
    {
        "ten_file": "SOP_TayDauPhosphat_XuLyBeMat.docx",
        "tieu_de": "QUY TRÌNH THAO TÁC CHUẨN: TẨY DẦU VÀ PHOSPHAT HÓA",
        "khau": "XuLyBeMat",
        "vai_tro": "Tat ca",
        "muc_dich": "Làm sạch dầu mỡ, gỉ sét và tạo lớp màng phosphat tăng độ bám dính sơn tĩnh điện.",
        "pham_vi": "Áp dụng tại khu vực bể xử lý hóa chất, xưởng CKKLT.",
        "nguoi_thuc_hien": "Công nhân xử lý bề mặt.",
        "thiet_bi": "Hệ thống bể tẩy dầu – rửa nước – phosphat – thụ động, cầu trục nâng hạ, găng tay cao su dài, kính chống hóa chất, ủng.",
        "cac_buoc": [
            "1. Đeo đầy đủ bảo hộ chống hóa chất (găng tay cao su, kính kín, tạp dề chống axit/kiềm, ủng).",
            "2. Treo khung tủ và cánh tủ lên giá treo bằng cầu trục (tuân thủ QCVN 07:2012/BLĐTBXH).",
            "3. Nhúng lần lượt qua: Bể tẩy dầu (10 phút) → Bể rửa nước 1 → Bể phosphat (10 phút) → Bể rửa nước 2.",
            "4. Để ráo nước và chuyển sang khu vực sấy khô trước khi sơn.",
        ],
        "thong_so": "Thời gian ngâm tẩy dầu: 8–12 phút; thời gian phosphat: 8–12 phút ở nhiệt độ thường (Giả định G6).",
        "an_toan": "Không đứng dưới tải đang treo trên cầu trục; rửa ngay bằng nước sạch ít nhất 15 phút nếu hóa chất bắn vào da/mắt.",
        "kiem_tra": "Bề mặt tôn sạch dầu (nước thấm đều không đọng giọt), có lớp màng phosphat xám mịn.",
        "su_co": "Bề mặt còn dầu hoặc gỉ: kiểm tra bổ sung hóa chất bể tẩy dầu hoặc ngâm lại.",
        "tham_chieu": "Tài liệu nội bộ do nhóm soạn (v1.0, 04/12/2026). Tham chiếu: ATLD_NangHa_QCVN-07-2012.pdf.",
    },
    {
        "ten_file": "SOP_SonTinhDien_PhunSonBot.docx",
        "tieu_de": "QUY TRÌNH THAO TÁC CHUẨN: PHUN SƠN TĨNH ĐIỆN",
        "khau": "Son",
        "vai_tro": "Tat ca",
        "muc_dich": "Phun phủ đều bột sơn tĩnh điện lên bề mặt tủ LOCKER-6N.",
        "pham_vi": "Áp dụng tại buồng phun sơn tĩnh điện, xưởng CKKLT.",
        "nguoi_thuc_hien": "Thợ sơn tĩnh điện.",
        "thiet_bi": "Súng phun sơn tĩnh điện, buồng thu hồi bột sơn, hệ thống nối đất giá treo, mặt nạ lọc bụi mịn, đồ bảo hộ chống tĩnh điện.",
        "cac_buoc": [
            "1. Kiểm tra dây nối đất của giá treo sản phẩm và bật quạt hút buồng sơn.",
            "2. Kiểm tra bột sơn trong thùng cấp, đảm bảo khô tơi không vón cục.",
            "3. Phun các góc khuất, hốc tủ trước, sau đó phun đều các mặt phẳng bên ngoài.",
            "4. Kiểm tra bằng mắt thường độ phủ đều trước khi đẩy vào lò sấy.",
        ],
        "thong_so": "Điện áp súng phun: 60–80 kV; khoảng cách đầu súng tới bề mặt: 150–200 mm (Giả định G7).",
        "an_toan": "Đeo mặt nạ lọc bụi sơn; cấm tuyệt đối nguồn lửa, tia lửa điện trong khu vực buồng phun vì nguy cơ cháy nổ bụi sơn.",
        "kiem_tra": "Bột sơn phủ kín đều, không bị rớt bột hay lộ nền kim loại.",
        "su_co": "Bột sơn không bám: kiểm tra lại tiếp địa (nối đất) của móc treo sản phẩm.",
        "tham_chieu": "Tài liệu nội bộ do nhóm soạn (v1.0, 04/12/2026).",
    },
    {
        "ten_file": "SOP_Say_SayKhoSonTinhDien.docx",
        "tieu_de": "QUY TRÌNH THAO TÁC CHUẨN: SẤY KHÔ SƠN TĨNH ĐIỆN",
        "khau": "Say",
        "vai_tro": "Tat ca",
        "muc_dich": "Gia nhiệt làm nóng chảy và đóng rắn màng sơn tĩnh điện đạt độ bền cơ học và thẩm mỹ.",
        "pham_vi": "Áp dụng tại lò sấy sơn dùng gas, xưởng CKKLT.",
        "nguoi_thuc_hien": "Thợ vận hành lò sấy.",
        "thiet_bi": "Lò sấy sơn tĩnh điện, đồng hồ điều khiển nhiệt độ, găng tay chịu nhiệt.",
        "cac_buoc": [
            "1. Kiểm tra hệ thống cấp gas, quạt tuần hoàn khí nóng trước khi đánh lửa.",
            "2. Đẩy giá treo sản phẩm vào lò, đóng kín cửa lò sấy.",
            "3. Cài đặt nhiệt độ 190°C và thời gian giữ nhiệt 15 phút.",
            "4. Hết thời gian sấy, tắt đầu đốt, mở hé cửa cho nguội bớt rồi mới đẩy ra.",
        ],
        "thong_so": "Nhiệt độ sấy: 185–200°C; thời gian giữ nhiệt: 15–20 phút (Giả định G8).",
        "an_toan": "Đeo găng tay chịu nhiệt khi chạm vào giá treo; nếu ngửi thấy mùi gas rò rỉ phải khóa van tổng và thông gió ngay.",
        "kiem_tra": "Màng sơn bóng/mịn đều, không bong tróc, không ngả màu cháy vàng.",
        "su_co": "Sơn chưa chín (dễ trầy): kiểm tra cảm biến nhiệt và tăng thêm 5 phút sấy.",
        "tham_chieu": "Tài liệu nội bộ do nhóm soạn (v1.0, 04/12/2026).",
    },
    {
        "ten_file": "SOP_LapRap_LapRapDongGoiLocker6N.docx",
        "tieu_de": "QUY TRÌNH THAO TÁC CHUẨN: LẮP RÁP VÀ ĐÓNG GÓI LOCKER-6N",
        "khau": "LapRap",
        "vai_tro": "Tat ca",
        "phien_ban": "v1.1",
        "ngay_soan": "10/12/2026 (v1.0 ngày 04/12/2026; v1.1 thêm mục kiểm phụ kiện)",
        "muc_dich": "Lắp hoàn chỉnh cánh cửa, khóa, phụ kiện cho tủ LOCKER-6N và đóng gói giao hàng.",
        "pham_vi": "Áp dụng tại tổ Lắp ráp – Đóng gói, xưởng CKKLT.",
        "nguoi_thuc_hien": "Công nhân lắp ráp; tổ trưởng và thủ kho nhận báo khi phụ kiện lỗi.",
        "thiet_bi": "Súng bắn đinh rút (rivet), tua vít, ổ khóa locker (6 bộ/tủ), tay nắm, màng PE, bìa carton góc, khu \"chờ trả\" cho phụ kiện lỗi.",
        "cac_buoc": [
            "1. Kiểm tra đủ 1 thân tủ (THAN-01) và 6 cánh cửa (CANH-01) không trầy xước sơn.",
            "2. Kiểm phụ kiện trước khi lắp: với mỗi ổ khóa, cắm chìa vào xoay thử một vòng; lõi khóa phải xoay trơn, không kẹt, lưỡi cam thò thụt đúng.",
            "3. Khóa kẹt lõi: không lắp lên tủ và không lắp tiếp bằng cách cố xoay. Để khóa lỗi riêng ở khu \"chờ trả\", không để lẫn với khóa tốt. Báo tổ trưởng và thủ kho ngay; thợ lấy tạm khóa tốt từ tồn trong tháng để lắp tiếp.",
            "4. Thủ kho thử lại các khóa cùng thùng, cùng lô nhập (sự việc 23/11/2026: thử 40 khóa cùng thùng, lô PN-26/1110-02, 5 khóa kẹt). Quản đốc kết luận không đạt thì lập biên bản kiểm nghiệm (KHO6); kế toán báo nhà cung cấp phụ kiện kèm ảnh để đổi.",
            "5. Nhà cung cấp giao khóa đổi, thủ kho nhận lại khóa lỗi từ khu chờ trả và ghi \"đổi hàng\" (tồn không đổi).",
            "6. Lắp chốt bản lề cho 6 cánh cửa vào khung tủ.",
            "7. Lắp ổ khóa và chìa khóa tương ứng cho từng ngăn (mỗi ngăn 2 chìa).",
            "8. Kiểm tra đóng mở nhẹ nhàng cả 6 cánh, khóa ăn khớp.",
            "9. Bọc góc carton, quấn màng PE và dán tem mã hàng LOCKER-6N.",
        ],
        "thong_so": "1 tủ LOCKER-6N gồm: 1 thân + 6 cánh + 6 ổ khóa + 12 chìa khóa. Khóa kiểm 100% bằng cách xoay thử bằng chìa trước khi lắp.",
        "an_toan": "Đeo găng tay vải sạch để tránh làm xước hoặc bẩn bề mặt sơn thành phẩm.",
        "kiem_tra": "6 cánh đóng mở êm, khe hở đều, đủ 12 chìa khóa, bao bì nguyên vẹn; không còn khóa lỗi lẫn trong khu lắp.",
        "su_co": "Cánh cửa bị kẹt khóa: kiểm lẫy khóa và bản lề; nếu chính lõi khóa kẹt thì làm theo bước 3 (để khu chờ trả, báo tổ trưởng và thủ kho). Khóa kẹt phát hiện sau khi bán thì xử lý như bảo hành (BH10): lĩnh khóa thay, ghi xuất \"bảo hành\".",
        "tham_chieu": "Tài liệu nội bộ do nhóm soạn (v1.1, 10/12/2026). Tham chiếu: BOM LOCKER-6N; KichBan_Thang11.md ngày ⑩ (23/11/2026: 5 khóa kẹt lõi, KHO6; 26/11/2026: bảo hành, BH10).",
    },
]


def _viet(doc, nhom, noi_dung):
    doc.add_heading(nhom, level=2)
    if isinstance(noi_dung, str):
        noi_dung = [noi_dung]
    for doan in noi_dung:
        doc.add_paragraph(doan)


def ghi_mot_sop(sop: dict) -> Path:
    doc = Document()
    doc.add_heading(sop["tieu_de"], level=1)
    phien_ban = sop.get("phien_ban", "v1.0")
    ngay = sop.get("ngay_soan", "04/12/2026")
    doc.add_paragraph(f"Tài liệu nội bộ do nhóm soạn | Phiên bản: {phien_ban} | Ngày soạn: {ngay}")
    _viet(doc, "1. Mục đích", sop["muc_dich"])
    _viet(doc, "2. Phạm vi áp dụng", sop["pham_vi"])
    _viet(doc, "3. Người thực hiện", sop["nguoi_thuc_hien"])
    _viet(doc, "4. Thiết bị, vật tư", sop["thiet_bi"])
    _viet(doc, "5. Các bước thao tác", sop["cac_buoc"])
    _viet(doc, "6. Thông số vận hành", sop["thong_so"])
    _viet(doc, "7. An toàn và trang bị bảo hộ", sop["an_toan"])
    _viet(doc, "8. Kiểm tra chất lượng đầu ra", sop["kiem_tra"])
    _viet(doc, "9. Xử lý sự cố thường gặp", sop["su_co"])
    _viet(doc, "10. Tài liệu tham chiếu", sop["tham_chieu"])
    duong_dan = THU_MUC_SOP / sop["ten_file"]
    doc.save(str(duong_dan))
    return duong_dan


def tao_tat_ca_sop(chi: list[str] | None = None) -> None:
    """chi=None: tạo lại cả 10 SOP gốc (ghi đè); chi=[tên file,...]: chỉ tạo các file đó (kể cả SOP theo kịch bản)."""
    from sop_kich_ban import SOP_KICH_BAN

    THU_MUC_SOP.mkdir(parents=True, exist_ok=True)
    tat_ca = DANH_SACH_SOP + SOP_KICH_BAN
    chon = tat_ca if chi is None else [s for s in tat_ca if s["ten_file"] in chi]
    if chi is None:
        chon = DANH_SACH_SOP
    for sop in chon:
        print(f"Đã tạo: {ghi_mot_sop(sop).name}")


if __name__ == "__main__":
    import sys

    tao_tat_ca_sop(sys.argv[1:] or None)
