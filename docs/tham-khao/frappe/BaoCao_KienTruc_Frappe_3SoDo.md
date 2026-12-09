# Kiến trúc nền tảng Frappe

Phiên bản đối chiếu: Frappe Framework / ERPNext v16 (`frappe/erpnext:v16.35.0`) · Ngày lập: 10/11/2026

---

## 1. Phạm vi và quy ước

ERPNext là một ứng dụng xây dựng trên Frappe Framework: Frappe cung cấp khung (lưu trữ, giao diện, phân quyền, tiến trình),
ERPNext bổ sung nghiệp vụ. Vì vậy kiến trúc ERPNext được trình bày sau khi đã mô tả nền tảng Frappe qua ba sơ đồ, mức chi tiết tăng dần:

| Sơ đồ | Nội dung | Câu hỏi trả lời |
|---|---|---|
| 1. Tổng thể | Bộ cài bench, mô hình nhiều khách thuê, dịch vụ nền | Hệ thống gồm những khối lớn nào, sắp xếp ra sao |
| 2. Frappe Framework khi vận hành | Tiến trình, máy chủ ứng dụng, nơi lưu dữ liệu | Một yêu cầu đi qua những khối nào |
| 3. DocType | Định nghĩa dữ liệu và những gì được sinh ra từ đó | Vì sao nghiệp vụ thay đổi chỉ cần sửa cấu hình |

Ba sơ đồ được trình bày ở các tệp riêng: `Frappe_1_TongThe`, `Frappe_2_Framework`, `Frappe_3_DocType`. Mỗi sơ đồ gồm hai phần: **thành phần** (khối và vai trò) và **điểm quyết định triển khai** (các lựa chọn phải đưa ra,
áp dụng cho hệ thống CKKLT).

Quy ước ký hiệu chung:

- Khung nét liền: khối có thật trong hệ thống (tên thật viết `đơn cách`). Khung nét đứt: khối gom để dễ hình dung, hệ thống không có thành phần mang tên đó.
- Mũi tên nét liền: luồng dữ liệu khi vận hành. Mũi tên nét đứt: lệnh quản trị hoặc luồng phụ trợ.

---

## 2. Sơ đồ 1 — Tổng thể Frappe

### 2.1. Thành phần

Trung tâm là mô hình **nhiều khách thuê (multi-tenant)**: một bộ cài phục vụ nhiều đơn vị dùng (site), mã nguồn dùng chung, dữ liệu tách riêng.

| Khối | Vai trò |
|---|---|
| bench-instance (`frappe-bench/`) | Một bộ cài. Gồm `apps/` (mã nguồn các app, dùng chung) và `sites/` (dữ liệu từng site, tách riêng) |
| Site | Một đơn vị dùng: CSDL riêng, tệp riêng, cấu hình riêng, có tên miền riêng; ghi nhận các app đã cài |
| App | Gói mã nguồn: `frappe` (khung, bắt buộc), `erpnext` (nghiệp vụ), app tự viết (mở rộng). Cài vào từng site |
| Cấu hình & môi trường | `common_site_config.json` (chung), `site_config.json` (riêng từng site), `config/` (Redis, nginx, giám sát tiến trình), `env/` (môi trường Python riêng của bench) |
| Lập lịch & việc nền | `scheduler` đặt việc định kỳ vào hàng đợi; `worker` lấy việc ra chạy; mỗi việc gắn với một site |
| Giao diện người dùng | Desk (giao diện làm việc nội bộ), Website, API. Yêu cầu qua nginx; Frappe xác định site theo tên miền |
| bench (công cụ dòng lệnh) | Điều phối: tạo site, cài app, `migrate`, sao lưu, bật lịch, khởi động tiến trình. Không nằm trên đường phục vụ người dùng |
| Dịch vụ nền | MariaDB (lưu bền), Redis (bộ đệm, hàng đợi), nginx (cổng vào), wkhtmltopdf / Chrome (tạo PDF), fail2ban (chặn dò mật khẩu, tùy chọn). Bench viết cấu hình, không cài các dịch vụ này |
| Nền máy chủ | Chạy suốt khi vận hành: hệ điều hành, Python, Node.js. Chỉ dùng khi cài đặt, cập nhật: Git, uv/pip, Yarn |

### 2.2. Điểm quyết định triển khai

| Khối | Quyết định | Lựa chọn | Dùng khi nào | Áp dụng cho CKKLT |
|---|---|---|---|---|
| Hệ điều hành | Hệ điều hành | Debian/Ubuntu · macOS · Windows | Debian/Ubuntu: máy chủ vận hành · macOS: máy lập trình · Windows: máy cá nhân, chạy qua Docker / WSL | Hỗ trợ chính thức: Debian/Ubuntu, macOS [2]. Windows chỉ chạy qua Docker hoặc WSL; môi trường vận hành dùng Linux |
| `frappe-bench/` (bench-instance) | Hình thức vận hành | Frappe Cloud (thuê nền tảng kèm quản trị) · tự dựng trên máy chủ thuê (VPS) · máy chủ đặt tại doanh nghiệp | Frappe Cloud: không có người quản trị máy chủ · VPS tự dựng: có người quản trị Linux, cần tùy biến máy chủ · tại chỗ: dữ liệu bắt buộc nằm trong doanh nghiệp, có người CNTT | **Frappe Cloud**: doanh nghiệp không có nhân sự CNTT; sao lưu, cập nhật, HTTPS do nhà cung cấp lo (theo kiến trúc tổng thể CKKLT) |
| `frappe-bench/` (bench-instance) | Cách cài khi tự dựng | Cài trực tiếp bench (Easy Install) · Docker `compose.yml` + overrides · Docker `pwd.yml` · Devcontainer | Easy Install: một máy chủ, cài nhanh bản vận hành · `compose.yml`: vận hành bằng Docker, dễ dựng lại và nâng cấp · `pwd.yml`: chạy thử, trình diễn · Devcontainer: lập trình app | `pwd.yml` chỉ dùng để thử, **không dùng cho vận hành** [6]; Devcontainer cho lập trình app tự viết. Nếu tự dựng: `compose.yml` hoặc Easy Install |
| MariaDB | Hệ quản trị CSDL | MariaDB · PostgreSQL · SQLite (mã nguồn v16 có cả ba bộ kết nối) | MariaDB: có cài ERPNext · PostgreSQL: chỉ dùng app Frappe tự viết, hoặc hạ tầng bắt buộc PostgreSQL · SQLite: thử nghiệm cục bộ (chưa kiểm) | **MariaDB**: mặc định, được hỗ trợ cho ERPNext; PostgreSQL dùng được với Frappe nhưng chưa được hỗ trợ chính thức cho ERPNext [3]. SQLite chưa kiểm mức hỗ trợ ERPNext. MySQL không có bộ kết nối riêng |
| wkhtmltopdf / Chrome | Tạo PDF | wkhtmltopdf (mặc định) · Chrome · Typst | wkhtmltopdf: mẫu in thông thường · Chrome: mẫu dùng định dạng web hiện đại · Typst: mẫu viết bằng Typst, cần dàn trang chính xác | Giữ mặc định; đổi sang Chrome khi mẫu in dùng định dạng mà wkhtmltopdf hiển thị sai |
| nginx | Tên miền, HTTPS | Tên miền riêng + chứng chỉ HTTPS · tên miền con của nhà cung cấp | Tên miền riêng: vận hành thật, truy cập từ ngoài · tên miền con của nhà cung cấp: giai đoạn thử | Tên miền riêng của doanh nghiệp, bắt buộc HTTPS (truy cập từ điện thoại, máy tính bảng ngoài văn phòng) |
| Site | Một site hay nhiều site | Một site nhiều công ty (ERPNext có DocType `Company`) · mỗi công ty một site | Một site nhiều Company: các công ty cùng chủ, dùng chung danh mục, cần báo cáo hợp nhất · mỗi công ty một site: dữ liệu phải tách hẳn, khác chủ | Một doanh nghiệp → **một site, một Company** |
| Site | Site thử nghiệm | Có · không | Có: thường xuyên đổi cấu hình, nâng cấp · không: hệ thống ổn định, ít thay đổi | Có: một site thử nghiệm trên cùng bench để thử cấu hình trước khi áp vào site vận hành |
| `frappe-bench/` (bench-instance) | Số bench | Một bench · nhiều bench | Một bench: các site cùng phiên bản app · nhiều bench: site cần phiên bản khác nhau hoặc tách tài nguyên | Một bench; bench riêng chỉ cần khi phải chạy hai phiên bản app khác nhau |
| `apps/` | Cài app nào | `frappe` (bắt buộc) · `erpnext` · `hrms` · app tự viết · app khác từ Marketplace | `erpnext`: cần nghiệp vụ ERP · `hrms`: quản lý nhân sự – lương trong hệ thống · app tự viết: có nghiệp vụ riêng không có sẵn · Marketplace: có app đúng nhu cầu, được duy trì | `frappe` + `erpnext` + `hrms` + **một app tự viết** chứa phần mở rộng riêng. Mỗi app thêm là thêm việc cập nhật, nên chỉ cài khi cần |
| `apps/` | Phiên bản | Bản ổn định (v15, v16) · bản phát triển (develop) | Bản ổn định: vận hành · develop: lập trình, thử tính năng mới | Bản ổn định **v16**; chỉ cập nhật bản vá trong cùng phiên bản chính, thử trên site thử nghiệm trước |
| `bench` (công cụ) | Sao lưu | `bench backup` theo lịch · sao lưu tự động của Frappe Cloud · đẩy ra nơi lưu ngoài | `bench backup`: tự dựng máy chủ · sao lưu Frappe Cloud: dùng Frappe Cloud · nơi lưu ngoài: luôn cần một bản nằm ngoài nơi vận hành | Dùng sao lưu tự động của Frappe Cloud + định kỳ tải bản sao về máy văn phòng. Lõi v16 không còn sẵn tích hợp S3 / Dropbox |

---

## 3. Sơ đồ 2 — Frappe Framework khi vận hành

### 3.1. Thành phần

Sơ đồ bố trí theo luồng một yêu cầu, từ trái sang phải: trình duyệt → nginx → máy chủ ứng dụng → dữ liệu. Toàn bộ tiến trình và dữ liệu nằm trong một bench.

| Khối | Vai trò |
|---|---|
| nginx | Cổng vào: trả trực tiếp tệp tĩnh; chuyển kết nối WebSocket cho socketio; chuyển các yêu cầu còn lại cho Gunicorn kèm tên miền |
| Máy chủ ứng dụng (Gunicorn) | Chạy mã Python của mọi app đã cài (frappe, erpnext, hrms, app tự viết). Chứa các khối Frappe có sẵn: lối vào (REST API, Desk, website), đăng nhập & phân quyền (User, Role, Permission), workflow, báo cáo & in ấn, email |
| Bộ máy DocType | Lõi của máy chủ ứng dụng: ORM + metadata — đọc định nghĩa DocType, kiểm tra, ghi CSDL (chi tiết ở sơ đồ 3) |
| socketio (Node.js) | Đẩy thông báo tức thời về trình duyệt |
| worker + scheduler | Chạy việc nặng và việc định kỳ, lấy việc từ hàng đợi RQ trong Redis |
| Redis | Bộ đệm (phiên đăng nhập, định nghĩa DocType) và hàng đợi; dữ liệu tạm, mất không ảnh hưởng dữ liệu nghiệp vụ |
| MariaDB | Mỗi site một CSDL, chứa dữ liệu nghiệp vụ và định nghĩa DocType |
| Kho tệp | `sites/<site>/public/files` và `sites/<site>/private/files`: bản vẽ, giấy tờ đính kèm |

Ở v16, nhân sự – lương là app riêng `hrms`, không thuộc ERPNext.

### 3.2. Điểm quyết định triển khai

| Khối | Quyết định | Lựa chọn | Dùng khi nào | Áp dụng cho CKKLT |
|---|---|---|---|---|
| Lối vào (Desk, Website) | Ai dùng giao diện nào | Desk (nhân viên) · Website / cổng tự phục vụ cho khách, nhà cung cấp · chỉ Desk | Desk: người làm việc thường xuyên trong hệ thống · Website / cổng tự phục vụ: khách, nhà cung cấp tự xem đơn, báo giá khi giao dịch nhiều · chỉ Desk: đối tác ít, trao đổi qua kênh khác | **Chỉ Desk**: khách và nhà cung cấp trao đổi qua kênh ngoài (Zalo, điện thoại), nhân viên ghi vào hệ thống (theo kiến trúc tổng thể) |
| Lối vào (REST API, `Webhook`, `Data Import`) | Trao đổi với phần mềm khác | REST API · Webhook (tự gửi dữ liệu khi có sự kiện) · nhập / xuất tệp (Data Import, Data Export) | REST API: phần mềm kia chủ động lấy / ghi dữ liệu · Webhook: cần báo ngay khi có sự kiện · tệp: phần mềm kia không có API, đồng bộ theo đợt | Đồng bộ kế toán MISA bằng **xuất / nhập tệp Excel**; API, Webhook để dành khi có phần mềm hỗ trợ kết nối |
| Đăng nhập & phân quyền (`User`, `System Settings`) | Cách đăng nhập | Mật khẩu · thêm xác thực hai lớp (ứng dụng OTP, SMS, email) · đăng nhập qua Google / Microsoft (Social Login) · LDAP | Mật khẩu: mức tối thiểu · hai lớp: tài khoản có quyền về tiền, dữ liệu nhạy cảm · Google / Microsoft: doanh nghiệp đã dùng Google Workspace / Microsoft 365 · LDAP: có máy chủ danh bạ (Active Directory) | Mật khẩu + **xác thực hai lớp qua ứng dụng OTP** cho vai trò kế toán, quản lý; LDAP không cần (không có máy chủ danh bạ) |
| Đăng nhập & phân quyền (`System Settings`) | Cài đặt hệ thống | Ngôn ngữ, múi giờ, định dạng số, tiền tệ (System Settings) | Thiết lập một lần khi dựng site, theo quốc gia và đơn vị tiền của doanh nghiệp | Tiếng Việt · Asia/Ho_Chi_Minh · VND |
| Workflow | Duyệt chứng từ | Submit một bước · Workflow nhiều bước có trạng thái và vai trò duyệt | Submit một bước: người lập tự duyệt, rủi ro thấp · Workflow: nhiều cấp duyệt, cần trạng thái chờ duyệt / trả lại | Chứng từ vượt hạn mức (đơn mua lớn, báo giá giảm giá sâu) dùng **Workflow**; còn lại Submit một bước |
| Email · thông báo (`Email Account`) | Hộp thư gửi | Frappe Mail · GMail · Outlook.com · Sendgrid · SparkPost · Yahoo · Yandex · máy chủ SMTP riêng | GMail / Outlook.com: theo hộp thư doanh nghiệp đang dùng · Sendgrid / SparkPost: gửi số lượng lớn · SMTP riêng: có máy chủ thư riêng · Frappe Mail: dùng dịch vụ thư của Frappe | Cần xác định hộp thư doanh nghiệp; gửi báo giá, nhắc hạn, thông báo duyệt |
| Email · thông báo (`Notification`) | Kênh nhắc việc | Thông báo trong hệ thống · email · SMS | Trong hệ thống: người dùng mở hệ thống thường xuyên · email: người ít mở hệ thống, cần lưu vết · SMS: việc gấp, người không dùng máy tính | Thông báo trong hệ thống + email; SMS phát sinh chi phí, chưa cần |
| Báo cáo · in ấn (`Report`) | Cách làm báo cáo | Report Builder (kéo thả) · Query Report (SQL) · Script Report (Python) | Report Builder: lọc, nhóm, cộng trên một DocType, người dùng tự làm · Query Report: nối nhiều bảng, viết SQL · Script Report: có tính toán, logic phức tạp, viết Python | Report Builder cho báo cáo danh sách; Script Report cho báo cáo tính toán (giá thành, lãi) |
| worker + scheduler (`scheduler`) | Lịch chạy định kỳ | Bật / tắt scheduler theo site | Bật: site vận hành · tắt: site thử nghiệm, site đang khôi phục dữ liệu | Bật trên site vận hành; tắt trên site thử nghiệm để không gửi thư, nhắc việc thật |
| worker + scheduler (`worker`) | Số worker | Một bộ worker · tách riêng hàng short / long / default | Một bộ: quy mô nhỏ · tách hàng: có việc dài (báo cáo nặng, nhập dữ liệu lớn) làm chậm việc ngắn | Một bộ worker (ước tính theo quy mô ~11 máy văn phòng, chưa đo tải) |
| Kho tệp (`File`) | Nơi lưu và mức truy cập | Tệp công khai (public) · tệp riêng (private, cần đăng nhập) · lưu ngoài máy chủ | Public: ai có đường dẫn cũng xem được · private: tài liệu nội bộ · lưu ngoài: dung lượng lớn, cần lưu trữ rẻ | Bản vẽ, giấy tờ đã ký: **private**; ảnh sản phẩm dùng cho báo giá: public |
| App `hrms` | Nhân sự – lương | Cài app `hrms` · không cài | Cài: chấm công, nghỉ phép, lương quản lý trong hệ thống · không cài: lương làm ở phần mềm khác | Cài `hrms`, tương ứng khối nhân sự – lương trong kiến trúc tổng thể |

---

## 4. Sơ đồ 3 — DocType

### 4.1. Thành phần

DocType là đơn vị mô hình dữ liệu của Frappe. Ví dụ minh họa: DocType **Purchase Order** (đơn mua) của ERPNext.

| Khối | Vai trò |
|---|---|
| Định nghĩa DocType | Gồm 8 khối con, ứng với 8 tab của màn hình định nghĩa DocType: **Fields** (trường, kể cả kiểu Link và Table; bảng `DocField`), **Permissions** (vai trò nào được đọc, ghi, duyệt; bảng `DocPerm`), **Naming** (cách đặt mã), **Settings** (loại DocType: Submittable, Child, Single, Tree, Virtual; Track Changes; cài đặt biểu mẫu, danh sách, email), **Actions** (nút hành động thêm trên biểu mẫu), **Links** (chứng từ liên quan hiện trên biểu mẫu), **States** (nhãn, màu trạng thái), **Web View** (xem bản ghi như trang web). Được lưu thành bản ghi trong bảng định nghĩa |
| Customize Form · Custom Field | Sửa, thêm trường cho DocType có sẵn mà không sửa mã gốc |
| Bảng định nghĩa | `tabDocType`, `tabDocField`, `tabDocPerm`, `tabDocType Action`, `tabDocType Link`, `tabDocType State`, `tabCustom Field` trong CSDL của site: định nghĩa là dữ liệu; bản thân "DocType" cũng là một DocType |
| Meta | Bản mô tả DocType hoàn chỉnh (định nghĩa gốc + tùy biến), đọc từ bảng định nghĩa và đệm trong bộ nhớ. Cung cấp bố cục trường cho giao diện; cấu trúc, quyền, cách đặt mã cho Document / ORM |
| Biểu mẫu & danh sách · REST API · Báo cáo, in | Lối vào sinh ra từ Meta: người dùng nhập, xem qua biểu mẫu (`/app/purchase-order`); phần mềm khác trao đổi JSON qua `/api/resource/Purchase Order`; báo cáo và mẫu in đọc dữ liệu qua ORM |
| Document / ORM | Khối xử lý trung tâm: nhận bản ghi từ lối vào, kiểm quyền, đặt mã, kiểm dữ liệu, ghi / đọc bảng chính và bảng con, ghi nhật ký thay đổi |
| Logic nghiệp vụ | Controller, Server Script (chạy ở máy chủ, được ORM gọi khi kiểm, tính, xử lý kéo theo); Client Script (chạy ở biểu mẫu) |
| Bảng dữ liệu · Nhật ký thay đổi | `tabPurchase Order` + `tabPurchase Order Item` (bảng con) chứa đơn mua; bản ghi `Version` lưu ai sửa gì, lúc nào |
| Vòng đời chứng từ | Với DocType Submittable: 0 Nháp → 1 Đã duyệt (khóa sửa) → 2 Đã hủy; Amend tạo bản sửa mới, giữ bản cũ |

Hệ quả: khi nghiệp vụ thay đổi, chỉ cần sửa định nghĩa DocType; bảng, biểu mẫu, API được cập nhật theo mà không phải viết SQL hay HTML.

### 4.2. Điểm quyết định triển khai

Cột Khối ghi đúng tên khối trên sơ đồ 3; tên thành phần thật trong Frappe ghi trong ngoặc.

| Khối | Quyết định | Lựa chọn | Dùng khi nào | Nguyên tắc áp dụng cho CKKLT |
|---|---|---|---|---|
| Customize Form · Custom Field | Lưu thông tin nghiệp vụ mới | DocType có sẵn · Custom Field (Customize Form) · DocType mới trong app tự viết | DocType có sẵn: nghiệp vụ chuẩn đã có · Custom Field: chỉ thiếu vài trường · DocType mới: đối tượng nghiệp vụ hoàn toàn mới | Có sẵn thì dùng; thiếu trường thì thêm Custom Field; thiếu hẳn (ví dụ trần tăng ca) thì tạo DocType mới trong app riêng. Không sửa mã gốc vì bản cập nhật ERPNext sẽ ghi đè |
| Customize Form · Custom Field (đóng gói bằng fixtures trong `hooks.py`) | Giữ cấu hình làm trên giao diện | Chỉ nằm trong CSDL site · đóng gói vào app tự viết (fixtures) | Chỉ trong CSDL: thử nhanh trên một site · fixtures: cấu hình cần giữ lâu, dùng ở nhiều site, quản lý phiên bản | Đóng gói vào app để chuyển được từ site thử nghiệm sang site vận hành và không mất khi dựng lại |
| Settings (loại DocType) | Chọn loại | Thường · Submittable · Single (một bản ghi, dùng cho cài đặt) · Child (bảng con) · Tree (danh mục phân cấp) · Virtual (dữ liệu nằm ngoài CSDL) | Thường: bản ghi sửa tự do · Submittable: chứng từ phải khóa sau duyệt · Single: thông số chỉ có một bản · Child: dòng thuộc một chứng từ · Tree: danh mục cha – con · Virtual: dữ liệu ở hệ thống khác | Chứng từ (đơn mua, phiếu nhập, phiếu xuất): Submittable. Danh mục phẳng (nhà cung cấp): thường. Nhóm vật tư: Tree. Dòng hàng: Child. Tham số chung (đơn giá giờ công): Single |
| Fields (`DocField`) | Kiểu trường | Data · Select · Link · Dynamic Link · Table · Int / Float / Currency · Date · Attach… | Select: danh sách cố định · Link: trỏ tới danh mục có thể thêm · Dynamic Link: trỏ tới nhiều loại DocType · Table: nhiều dòng con · Currency: tiền · Float: số có lẻ · Int: đếm · Attach: tệp | Danh sách cố định, ít đổi (ca làm việc): Select. Danh mục có thể thêm (vật tư, khách): Link. Tiền: Currency, không dùng Float |
| Naming (Naming Rule) | Cách đặt mã | Người dùng nhập · tự tăng · theo một trường · Naming Series · biểu thức · ngẫu nhiên / UUID · bằng script | Người nhập: mã có ý nghĩa do người đặt · tự tăng: mã nội bộ · theo trường: đã có mã duy nhất · Naming Series: chứng từ đánh số theo năm, loại · biểu thức: mã ghép nhiều trường · ngẫu nhiên / UUID: bản ghi hệ thống · script: quy tắc đặc biệt | Chứng từ: **Naming Series** có năm (dễ tra, đúng thói quen sổ sách). Danh mục: theo trường mã (mã vật tư, mã khách) |
| Logic nghiệp vụ (Controller, `Server Script`, `Client Script`, `hooks.py`) | Vị trí đặt logic | Client Script · Server Script · controller trong app · `doc_events` trong `hooks.py` của app tự viết (gắn vào DocType của ERPNext mà không sửa mã gốc) | Client Script: kiểm, tính ngay trên biểu mẫu · Server Script: quy tắc nhỏ phía máy chủ, không viết app · controller: DocType do app tự viết tạo ra · `doc_events`: thêm logic vào DocType của app khác | Kiểm nhỏ trên biểu mẫu: Client Script. Logic quan trọng (giá thành, trần tăng ca): controller / `doc_events` trong app, quản lý bằng Git |
| Logic nghiệp vụ, dạng không cần mã (`Notification`, `Assignment Rule`, `Auto Repeat`) | Tự động hóa không cần mã | Notification (gửi nhắc theo điều kiện) · Assignment Rule (tự giao việc) · Auto Repeat (tạo chứng từ định kỳ) | Notification: báo, nhắc khi thỏa điều kiện hoặc đến hạn · Assignment Rule: chia việc theo quy tắc · Auto Repeat: chứng từ lặp lại định kỳ | Notification cho nhắc hạn giao, hạn trả NCC; Assignment Rule giao đơn mới cho người phụ trách |
| Settings (Submittable → docstatus) · `Workflow` | Quy trình duyệt | docstatus (Nháp → Đã duyệt → Đã hủy) · Workflow nhiều trạng thái | docstatus: một bước duyệt · Workflow: nhiều cấp, nhiều trạng thái | docstatus cho chứng từ thường; Workflow cho chứng từ cần nhiều cấp duyệt |
| Permissions (`DocPerm`, `User Permission`) | Mức phân quyền | Theo vai trò (Role) · giới hạn theo bản ghi (User Permission, ví dụ chỉ thấy kho của mình) · theo mức trường (perm level, ẩn trường giá vốn) | Role: luôn dùng, làm nền · User Permission: người chỉ được thấy một phần bản ghi (theo kho, chi nhánh) · perm level: có trường nhạy cảm cần ẩn | Theo vai trò làm nền; User Permission cho thủ kho theo kho; perm level ẩn giá vốn, lãi với người không phải quản lý |
| Settings (Track Changes) → Nhật ký thay đổi (`Version`) | Nhật ký thay đổi | Bật / tắt Track Changes | Bật: dữ liệu cần truy vết ai sửa · tắt: dữ liệu ghi nhiều, ít giá trị truy vết | Bật cho chứng từ và danh mục giá (đơn mua của ERPNext đã bật sẵn) |
| Báo cáo · in (`Print Format`) | Biểu mẫu in | Mẫu chuẩn · Print Format kéo thả · Print Format viết HTML (Jinja) | Mẫu chuẩn: chứng từ nội bộ · kéo thả: chỉnh bố cục đơn giản · HTML (Jinja): mẫu gửi khách, cần bố cục riêng | Mẫu chuẩn cho chứng từ nội bộ; mẫu HTML riêng cho báo giá, phiếu giao gửi khách |

---

## 5. Tài liệu tham khảo

1. Frappe Framework Documentation — Architecture; DocTypes. https://docs.frappe.io/framework/user/en/basics/architecture · https://docs.frappe.io/framework/user/en/basics/doctypes
2. Frappe Framework Documentation — Installation. https://docs.frappe.io/framework/user/en/installation
3. Frappe Forum — "Is ERPNext officially supported with PostgreSQL?" (nguồn cộng đồng). https://discuss.frappe.io/t/is-erpnext-officially-supported-with-postgresql/163329
4. Mã nguồn Frappe / ERPNext v16 và `frappe_docker`: `frappe/app.py` (xác định site theo tên miền), `frappe/utils/scheduler.py`, `frappe/utils/background_jobs.py` (hàng đợi RQ), `frappe/commands/site.py` (new-site, install-app, migrate, backup), `erpnext/buying/doctype/purchase_order/purchase_order.json`, `frappe_docker/pwd.yml`.
5. Tài liệu môn học: sơ đồ kiến trúc bench; sơ đồ luồng yêu cầu Frappe + ERPNext; sáu khái niệm cốt lõi (Bench, Frappe, DocType, Site, App, ERPNext).
6. `frappe_docker` — Choosing a Deployment or Development Method (`docs/.../01-choosing-a-deployment-method.md`): `pwd.yml` chỉ để thử, không dùng cho vận hành.
7. Các lựa chọn cấu hình đối chiếu trong định nghĩa DocType của Frappe v16: `DocType` (Naming Rule, Is Tree), `System Settings` (xác thực hai lớp: OTP App, SMS, Email), `Email Account` (danh sách dịch vụ thư), `Print Format` (wkhtmltopdf, chrome, Typst); các DocType `Workflow`, `User Permission`, `Notification`, `Assignment Rule`, `Auto Repeat`, `Webhook`, `Social Login Key`, `LDAP Settings`; `frappe/utils/fixtures.py`.
