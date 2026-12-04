import sys
from frappe_ve import Ve

sys.stdout.reconfigure(encoding='utf-8')
v = Ve('Frappe_3_DocType', 1600, 810, 'Sơ đồ 3 — DocType: các khối tạo nên một DocType và dữ liệu đi qua chúng (ví dụ: đơn mua)')
D = 10

# Hàng trên — định nghĩa (khối con = các tab của định nghĩa DocType, theo doctype.json v16)
v.box(30, 115, 190, 90, [('Customize Form', 'b'), ('Custom Field', 'b'), ('tùy biến DocType có sẵn', 's'), ('không sửa mã gốc', 's')], 'app')
v.frame(290, 70, 710, 180, 'Định nghĩa DocType "Purchase Order"', 'các khối con = các tab của định nghĩa', dashed=False, stroke='#7c4dff')
PARTS = [('Fields', ['trường: kiểu dữ liệu,', 'Link, Table (bảng con)']),
         ('Permissions', ['vai trò nào được', 'đọc, ghi, duyệt']),
         ('Naming', ['cách đặt mã', 'cho bản ghi']),
         ('Settings', ['loại DocType, Track', 'Changes, biểu mẫu']),
         ('Actions', ['nút hành động', 'thêm trên biểu mẫu']),
         ('Links', ['chứng từ liên quan', 'hiện trên biểu mẫu']),
         ('States', ['nhãn, màu', 'của trạng thái']),
         ('Web View', ['xem bản ghi', 'như trang web'])]
for k, (a, bs) in enumerate(PARTS):
    v.box(305 + (k % 4) * 170, 102 + (k // 4) * 72, 160, 62, [(a, 'b')] + [(b, 's') for b in bs], 'meta')
v.frame(1060, 70, 510, 660, 'CSDL của site', '', dashed=False, stroke='#475569', fill='#f8fafc')
v.box(1090, 105, 450, 110, [('Bảng định nghĩa', 'b'), ('tabDocType · tabDocField · tabDocPerm', 'm'),
                           ('tabDocType Action · Link · State', 'm'), ('tabCustom Field', 'm')], 'data')

# Hàng giữa — Meta
v.box(290, 290, 710, 70, [('Meta — bản mô tả DocType hoàn chỉnh', 'b'),
                          ('định nghĩa gốc + phần tùy biến, đệm trong bộ nhớ; mọi khối bên dưới đều dựa vào nó', 's')], 'meta')

# Hàng dưới — người dùng, lối vào, xử lý, dữ liệu
v.box(30, 420 + D, 200, 80, [('Người dùng', 'h'), ('trình duyệt', 's')], 'ext')
v.box(30, 560 + D, 200, 80, [('Phần mềm khác', 'b'), ('ví dụ: đồng bộ kế toán', 's')], 'ext')
v.box(290, 420 + D, 270, 80, [('Biểu mẫu & danh sách', 'b'), ('/app/purchase-order', 'm')], 'gen')
v.box(290, 560 + D, 270, 80, [('REST API', 'b'), ('/api/resource/Purchase Order', 'm')], 'gen')
v.box(290, 680 + D, 270, 60, [('Báo cáo · in', 'b'), ('Report view · Print Format', 's')], 'gen')
v.box(640, 420 + D, 360, 170, [('Document / ORM', 'h'), ('đọc và ghi bản ghi theo Meta:', 's'),
                               ('kiểm quyền · đặt mã · kiểm dữ liệu', 's'), ('ghi bảng chính và bảng con', 's')], 'app', 2.2)
v.box(640, 640 + D, 360, 80, [('Logic nghiệp vụ', 'b'), ('Controller · Server Script (máy chủ)', 's'),
                              ('Client Script (chạy ở biểu mẫu)', 's')], 'app')
v.box(1090, 420 + D, 450, 100, [('Bảng dữ liệu', 'b'), ('tabPurchase Order', 'm'), ('tabPurchase Order Item (bảng con)', 'm')], 'data')
v.box(1090, 590 + D, 450, 80, [('Nhật ký thay đổi', 'b'), ('bản ghi Version: ai sửa gì, lúc nào', 's')], 'data')

# Mũi tên — dữ liệu truyền đi / việc làm
v.arrow([(220, 160), (290, 160)], 'sửa trường', (255, 145), 'aux')
v.arrow([(1000, 160), (1090, 160)], 'lưu thành bản ghi', (1045, 145), 'main')
v.arrow([(1315, 215), (1315, 325), (1000, 325)], 'đọc, ghép, đệm', (1160, 310), 'main')
v.arrow([(425, 360), (425, 430)], 'bố cục trường, nhãn', (425, 395), 'aux')
v.arrow([(820, 360), (820, 430)], 'cấu trúc · quyền · cách đặt mã', (820, 395), 'aux')
v.arrow([(230, 470), (290, 470)], 'nhập / xem', (260, 456), 'http', both=True)
v.arrow([(230, 610), (290, 610)], 'JSON', (260, 596), 'http', both=True)
v.arrow([(560, 470), (640, 470)], 'bản ghi', (600, 456), 'main', both=True)
v.arrow([(560, 590), (640, 590)], 'bản ghi', (600, 576), 'main', both=True)
v.arrow([(640, 570), (610, 570), (610, 720), (560, 720)], 'dữ liệu', (610, 670), 'aux')
v.arrow([(820, 600), (820, 650)], 'gọi kiểm, tính, việc kéo theo', (820, 625), 'aux', both=True)
v.arrow([(1000, 480), (1090, 480)], 'ghi / đọc dòng', (1045, 466), 'main', both=True)
v.arrow([(1000, 570), (1045, 570), (1045, 640), (1090, 640)], 'ai sửa gì', (1045, 610), 'aux')

v.legend = [('box', 'meta', 'Định nghĩa · Meta'), ('box', 'gen', 'Sinh ra từ Meta'), ('box', 'app', 'Xử lý · tùy biến (có lựa chọn)'),
            ('box', 'data', 'Dữ liệu'), ('box', 'ext', 'Bên ngoài'), ('line', 'main', 'Dữ liệu chính'), ('line', 'http', 'Người / phần mềm ↔ hệ thống')]
v.render()
