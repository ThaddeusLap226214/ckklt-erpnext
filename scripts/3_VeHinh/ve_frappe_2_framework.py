import sys
from frappe_ve import Ve

sys.stdout.reconfigure(encoding='utf-8')
v = Ve('Frappe_2_Framework', 1600, 870, 'Sơ đồ 2 — Frappe Framework khi chạy: một yêu cầu đi qua những khối nào (10/11/2026)')

v.box(40, 380, 200, 110, [('Trình duyệt', 'h'), ('Desk · Website · API', 's'), ('nhân viên, khách, phần mềm khác', 's')], 'ext')
v.box(290, 380, 180, 110, [('nginx', 'mb'), ('cổng vào', 's'), ('file tĩnh trả luôn', 's')], 'ext')

v.frame(510, 70, 1060, 740, 'bench — môi trường điều phối', 'apps/ · sites/ · env/ · config/ · các tiến trình', stroke='#ea580c', fill='#fffaf6')
v.frame(530, 110, 560, 680, 'Tiến trình ứng dụng', '', stroke='#94a3b8', fill='#f8fafc')
v.frame(1110, 110, 440, 680, 'Dữ liệu & bộ nhớ', '', stroke='#94a3b8', fill='#f8fafc')

v.box(560, 150, 500, 70, [('socketio (Node)', 'mb'), ('đẩy thông báo tức thời tới trình duyệt', 's')])
v.box(560, 255, 500, 390, [], 'app', 2.2)
v.boxes.append((560, 258, 500, 34, [('Máy chủ ứng dụng — Gunicorn chạy mã Python của các app', 'b')], 'none', 0))
v.box(575, 298, 470, 40, [('Lối vào: REST API · trang Desk · website', 'n')])
v.box(575, 348, 230, 62, [('Đăng nhập & phân quyền', 'b'), ('User · Role · Permission', 's')])
v.box(815, 348, 230, 62, [('Workflow', 'b'), ('trạng thái · ai được duyệt', 's')])
v.box(575, 420, 470, 62, [('Bộ máy DocType — ORM + metadata', 'b'), ('đọc định nghĩa → kiểm tra → ghi CSDL (sơ đồ 3)', 's')], 'meta')
v.box(575, 492, 230, 62, [('Báo cáo · in ấn', 'b'), ('Report · Print Format → PDF', 's')])
v.box(815, 492, 230, 62, [('Email · thông báo', 'b'), ('gửi / nhận thư · nhắc việc', 's')])
for k, (nm, ds, c) in enumerate([('frappe', 'khung · bắt buộc', 'plain'), ('erpnext', 'nghiệp vụ', 'plain'),
                                 ('hrms', 'nhân sự · lương', 'plain'), ('app tự viết', 'mở rộng', 'plain')]):
    v.box(575 + k * 119, 568, 110, 62, [(nm, 'mb' if k < 3 else 'b'), (ds, 's')], c)
v.box(560, 690, 500, 80, [('worker + scheduler', 'mb'), ('lấy việc từ hàng đợi RQ: việc nặng, việc định kỳ', 's')])

v.box(1140, 150, 380, 95, [('Redis', 'mb'), ('cache: phiên đăng nhập, định nghĩa DocType', 's'),
                          ('queue: hàng đợi việc · kênh realtime', 's')], 'data')
v.box(1140, 395, 380, 110, [('MariaDB', 'mb'), ('mỗi site một CSDL', 's'),
                           ('bảng dữ liệu tabXxx + bảng định nghĩa DocType', 's')], 'data')
v.box(1140, 660, 380, 90, [('Kho tệp', 'b'), ('sites/<site>/public|private/files', 'm'), ('bản vẽ, giấy tờ đính kèm', 's')], 'data')

v.arrow([(240, 435), (290, 435)], 'HTTPS', (265, 420), 'http')
v.arrow([(470, 450), (560, 450)], 'HTTP + tên miền', (515, 435), 'main')
v.arrow([(380, 380), (380, 185), (560, 185)], 'WebSocket', (450, 185), 'aux', dashed=True, both=True)
v.arrow([(810, 255), (810, 220)], 'realtime', (860, 238), 'aux')
v.arrow([(810, 645), (810, 690)], 'đẩy việc (qua Redis queue)', (900, 667), 'aux')
v.arrow([(1060, 310), (1100, 310), (1100, 197), (1140, 197)], 'cache', (1100, 255), 'aux')
v.arrow([(1060, 450), (1140, 450)], 'SQL', (1100, 438), 'main')
v.arrow([(1060, 610), (1100, 610), (1100, 705), (1140, 705)], 'tệp', (1100, 660), 'aux')
v.arrow([(1060, 745), (1125, 745), (1125, 490), (1140, 490)], 'đọc / ghi', (1125, 560), 'aux')

v.legend = [('box', 'app', 'Máy chủ ứng dụng (tiêu điểm)'), ('box', 'meta', 'Bộ máy DocType'), ('box', 'data', 'Dữ liệu / bộ nhớ'),
            ('box', 'ext', 'Ngoài bench'), ('line', 'main', 'Luồng chính'), ('line', 'http', 'Yêu cầu người dùng'),
            ('dash', 'aux', 'Phụ trợ / đẩy về')]
v.render()
