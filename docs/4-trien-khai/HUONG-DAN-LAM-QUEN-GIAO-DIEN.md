# Hướng dẫn làm quen giao diện ERPNext — lần lượt 7 vai trò, chỉ dùng chuột

Viết 12/12/2026 cho Lập. Mục đích: **đi lại bằng chuột** trong hệ thống, xem và bấm thử thao tác tạo / xem / sửa / xóa
trên các chứng từ mà mỗi vai trò được chạm tới, **không lưu, không thực thi**. Chỗ nào cần bấm nút làm thay đổi dữ liệu,
file ghi "**Không bấm.** Nếu bấm thì: …" để bạn hình dung chuyện xảy ra tiếp theo.

**Không dùng ô Search** (ô tìm kiếm trên cùng, `Ctrl + K`). Mọi đường đi đều là bấm ô, bấm menu.
Vài màn hình **chưa có nút nào dẫn tới** — những chỗ đó ghi rõ, và tạm gõ địa chỉ vào **thanh địa chỉ của trình duyệt**
(không phải ô Search của ERPNext). Danh sách ở mục 9.

**Đã kiểm 12/12 lúc 21:00–21:40** trên site đang chạy: màn hình đầu và menu trái của từng user (đọc từ hệ thống và chụp
màn hình thật), quyền xem / tạo / sửa / nộp / hủy / xóa của 7 user trên 32 loại chứng từ, các luồng duyệt (Workflow) và
luật tự chạy (script) trong app `ckklt`. Ảnh chụp: `_luu-tru/lam-quen-2026-12-12/anh/`. Chi tiết cách kiểm ở mục 11.

Thứ tự vai trò đi theo đường đi của **một đơn hàng**: kinh doanh nhận đơn → giám đốc duyệt → quản đốc lên kế hoạch →
tổ trưởng làm → thủ kho nhập xuất → kế toán thu tiền, ghi sổ → hành chính chấm công, tăng ca.

---

## 0. Chuẩn bị (5 phút)

| Bước | Làm gì | Xong khi |
|---|---|---|
| 1 | Bấm đúp `Project\dev\BAT-DEMO.cmd` (tự mở Docker, bật hệ thống, mở trình duyệt) | Trình duyệt hiện trang đăng nhập `localhost:8100` |
| 2 | Mật khẩu: mở `Project\dev\.env`, dòng `USER_MAU_PASSWORD` (mọi user mẫu dùng chung) | Đăng nhập được `kinhdoanh@ckklt.local` |
| 3 | Đổi người: bấm **ô tròn chữ viết tắt** ở góc phải trên (vd "Kd") → **Logout** (đăng xuất) → đăng nhập user khác | Góc trái dưới của menu trái hiện đúng tên người, vd "Giám đốc (mẫu)" |

Mẹo: mở **cửa sổ ẩn danh** (`Ctrl + Shift + N` trong Chrome) cho người thứ hai thì không phải đăng xuất qua lại.

Bảng 7 user:

| User | Vai trò trong xưởng | Phần lớn công việc nằm ở |
|---|---|---|
| `kinhdoanh@ckklt.local` | Kinh doanh | Selling (bán hàng) |
| `giamdoc@ckklt.local` | Giám đốc | Duyệt ở nhiều nơi + báo cáo |
| `quandoc@ckklt.local` | Quản đốc | Manufacturing (sản xuất), Assets (tài sản – máy) |
| `totruong@ckklt.local` | Tổ trưởng | Manufacturing — chỉ lệnh sản xuất, phiếu công đoạn |
| `kho@ckklt.local` | Thủ kho | Stock (kho) |
| `ketoan@ckklt.local` | Kế toán (kiêm mua hàng) | Accounting (kế toán), Buying (mua hàng) |
| `hanhchinh@ckklt.local` | Hành chính – nhân sự | Frappe HR (nhân sự) |

---

## 1. Bản đồ giao diện — đọc một lần trước khi vào vai

### 1.1. Bốn tầng màn hình

Mọi thao tác đều đi theo một chuỗi:

```
Desktop (màn hình đầu: các ô)  →  Workspace (khu làm việc: menu trái)  →  List (trang danh sách)  →  Form (trang một chứng từ)
```

| Tầng | Nhận ra bằng | Ví dụ |
|---|---|---|
| **Desktop** (màn hình đầu) | Lưới ô vuông màu xanh, ngay sau khi đăng nhập | Ô **Selling**, **Stock**, **Manufacturing** |
| **Folder** (thư mục ô) | Ô có 4 ô nhỏ bên trong; bấm vào **bật ra một hộp** chứa các ô con | **Accounting** (chứa Invoicing, Payments…), **Frappe HR** (chứa HR Setup, Payroll…) |
| **Workspace** (khu làm việc) | Bên trái có **menu dọc**; giữa là biểu đồ, thẻ số, các nhóm liên kết | Khu Selling: menu trái có Quotation, Sales Order… |
| **List** (trang danh sách) | Bảng nhiều dòng, trên cùng có nút đen **+ Add …** | Danh sách Quotation (báo giá) |
| **Form** (trang chứng từ) | Một chứng từ, có các tab ngang (Details, More Info…) | Báo giá `SAL-QTN-2026-00011` |

Đường quay lại: dòng chữ nhỏ trên cùng bên trái kiểu `🏠 / Selling / Quotation` gọi là **breadcrumb** (dấu vết đường đi).
Bấm vào chữ nào thì về tầng đó; bấm 🏠 là về màn hình đầu.

### 1.2. Menu trái của một khu

- Bấm **tên khu ở góc trái trên** (vd "Selling ERPNext ⌄") → bật ra menu: **Desktop** (về màn hình đầu) · **Workspaces ›**
  (rê chuột vào thì hiện danh sách khu khác để **chuyển khu không cần về màn hình đầu**) · Website · Edit Sidebar (sửa menu — **không bấm**) ·
  Display · Session Defaults · Reload (tải lại) · Help · **Logout** (đăng xuất).
- Mục có dấu **›** (vd **Setup ›**, **Reports ›**, **Items & Pricing ›**) là **nhóm thu gọn**: bấm vào thì mở ra các mục con.
- **Notification** (thông báo) có con số = số thông báo chưa đọc.
- Hộp **Getting Started** (hướng dẫn bắt đầu) hay bật ra ở góc phải dưới: bấm dấu **×** để đóng. Đừng bấm **Skip All**
  (bỏ qua hết — ghi vào hệ thống, vô hại nhưng không cần).

### 1.3. Trang danh sách (List)

Ảnh mẫu: `_luu-tru/lam-quen-2026-12-12/anh/gd-3-quotation-list.png`.

| Thấy trên màn hình | Nghĩa | Bấm thử được không |
|---|---|---|
| Hàng ô xám trên đầu bảng (ID, Party, Customer Name, Date…) | **Ô lọc nhanh** — gõ vào là danh sách lọc theo | ✅ Được. Xóa chữ là hết lọc |
| Nút **Filter** (bộ lọc) | Thêm điều kiện lọc theo trường bất kỳ (vd trạng thái = "CKKLT Nháp") | ✅ Được. Nút **×** bên cạnh để bỏ lọc |
| Nút **Created On ⌄** (sắp xếp theo ngày tạo) | Đổi cách sắp xếp | ✅ Được |
| Nút **List View ⌄** | Đổi kiểu xem: Report View (bảng tính), Dashboard View (biểu đồ), Kanban View (thẻ) | ✅ Xem được; **không lưu** kiểu xem mới |
| Nút **Saved Filters ⌄** | Bộ lọc đã lưu | Xem được; không lưu bộ lọc mới |
| Cột Status, nhãn màu | Trạng thái. Nhãn bắt đầu bằng **CKKLT** là trạng thái của **luồng duyệt nhóm tự cấu hình** (Workflow) | — |
| Số `13 of 13` | Đang hiện 13 trên tổng 13 dòng | — |
| Nút **20 · 100 · 500** dưới cùng | Số dòng hiện mỗi trang | ✅ Được |
| Ô vuông ☐ đầu mỗi dòng | Chọn nhiều dòng để làm hàng loạt | ⚠ Tick thử được, nhưng **không bấm nút Actions / Delete hiện ra sau khi tick** |
| Nút đen **+ Add Quotation** | Mở một form trống để tạo mới | ✅ Bấm được — form mới **chưa lưu** thì chưa có gì trong hệ thống |

### 1.4. Trang chứng từ (Form)

Ảnh mẫu: `_luu-tru/kiem-giao-dien/anh/1-hang.png` (báo giá mới, chưa lưu).

- **Tab ngang** dưới tiêu đề (Details, Address & Contact, Terms, More Info, Connections…): bấm để xem từng phần.
- Nhãn cạnh tiêu đề cho biết tình trạng:

| Nhãn | Nghĩa | Sửa được không |
|---|---|---|
| **Not Saved** (chưa lưu, màu cam) | Có thay đổi chưa lưu, **chỉ nằm trên trình duyệt** | — |
| **Draft** (nháp) hoặc trạng thái "… nháp" | Đã lưu nhưng chưa chốt | Sửa được |
| **Submitted** / trạng thái đã chốt (vd "CKKLT Đã duyệt", Completed, Paid) | Đã **nộp** — hệ thống đã ghi sổ, khóa lại | Không sửa được (ô xám) |
| **Cancelled** (đã hủy) | Đã hủy, giữ lại để tra | Không |

- **Connections** (liên kết): tab hoặc mục cuối form, liệt kê **chứng từ trước và sau** nối với chứng từ này kèm con số
  (vd "Shift Assignment 2" = có 2 phiếu phân ca). Bấm **tên loại** → mở danh sách đã lọc sẵn. Bấm dấu **+** cạnh tên → mở form tạo mới (chưa lưu).
- Thoát form chưa lưu: bấm chữ trên breadcrumb hoặc mục ở menu trái. Muốn **bỏ thay đổi đang dở**: bấm `F5` (tải lại trang)
  — form quay về đúng bản đang lưu trong hệ thống.

### 1.5. Các nút làm thay đổi dữ liệu — **không bấm trong bài làm quen**

ERPNext có 6 thao tác chính. CRUD (Create – Read – Update – Delete: tạo, xem, sửa, xóa) là 4 thao tác chung của mọi phần mềm;
ERPNext thêm **Submit** (nộp) và **Cancel** (hủy) vì chứng từ kế toán, kho phải **khóa** sau khi ghi sổ.

| Nút / phím | Làm gì | Nếu lỡ bấm |
|---|---|---|
| **Save** (lưu) / `Ctrl + S` | Lưu form vào hệ thống, ở trạng thái nháp. Hệ thống chạy các phép tính và luật kiểm (vd tính lãi báo giá, chặn tăng ca > 4 giờ) | Có thêm một bản nháp có mã. Chưa ảnh hưởng kho, sổ sách. Báo Claude để xóa |
| **Submit** (nộp) | Chốt chứng từ: **ghi sổ kho, sổ kế toán**, khóa lại, mở đường cho chứng từ sau | Tồn kho / công nợ thay đổi thật; số trên báo cáo đổi. Muốn gỡ phải Cancel |
| **Actions ⌄** (hành động, chỉ có ở chứng từ có luồng duyệt) | Chuyển sang bước duyệt tiếp theo, vd "CKKLT Gửi giám đốc duyệt". Bước cuối của luồng **tự Submit** | Chứng từ chuyển trạng thái, người khác thấy việc chờ mình |
| **Cancel** (hủy) | Hủy chứng từ đã nộp, đảo ngược phần đã ghi sổ | Kho / công nợ đảo lại. Nếu có chứng từ sau đã nối vào, hệ thống không cho hủy |
| **Amend** (sửa bản đã hủy) | Tạo bản sao mới từ bản đã hủy để sửa và nộp lại | Có thêm một bản nháp |
| **Delete** (xóa — trong nút **⋯** của form, hoặc sau khi tick ô ở danh sách) | Xóa hẳn. Chỉ xóa được bản nháp hoặc bản đã hủy | Mất bản ghi; mã số không được dùng lại |
| **Update** (cập nhật — hiện khi sửa ô "được phép sửa sau khi nộp" trên chứng từ đã nộp) | Lưu ô đó dù chứng từ đã khóa | Vd ô **Số hóa đơn MISA**: báo cáo xuất MISA đổi ngay |
| Nút **Create ⌄** / **Make …** trên chứng từ đã nộp | Tạo chứng từ tiếp theo (vd từ đơn bán tạo hóa đơn) | Phần lớn chỉ mở form mới chưa lưu, nhưng **vài nút tạo luôn bản ghi** (vd ở kế hoạch sản xuất) → coi như không bấm |

Lỡ tay lưu hoặc nộp: **dừng lại, ghi mã chứng từ, báo Claude** — đừng tự hủy / xóa, vì hủy sai thứ tự làm lệch số của đơn demo `PROJ-0016`.

**Tuyệt đối không bấm** (dù ở vai nào): Cancel bất kỳ chứng từ nào gắn `PROJ-0016` · **Update Cost** (cập nhật giá thành)
ở BOM / BOM Update Tool · **Edit Sidebar** · xóa Item, Customer, Supplier, Employee.

---

## 2. Vai Kinh doanh — `kinhdoanh@ckklt.local`

**Quyền trong hệ thống (đo 12/12):** role (vai quyền) `Sales User`.

| Đối tượng | Xem | Tạo | Sửa | Nộp | Hủy | Xóa |
|---|---|---|---|---|---|---|
| Quotation (báo giá) | ✅ | ✅ | ✅ | ✅ (qua Actions) | ✅ | ✅ |
| Sales Order (đơn bán) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Customer (khách hàng) | ✅ | ✅ | ✅ | — | — | ❌ |
| Delivery Note (phiếu giao hàng) | ✅ | ✅ | ✅ | ❌ (kho mới ghi xuất) | ✅ | ✅ |
| Item (mặt hàng) | ✅ | ❌ | ❌ | — | — | ❌ |
| Sales Invoice (hóa đơn bán), báo cáo Lãi đơn | ❌ | | | | | |

**Màn hình đầu: 10 ô** — Organization · Accounting · Assets · Buying · Manufacturing · Quality · **Selling** · Stock · Subcontracting · ERPNext Settings.
Không có Projects, Frappe HR.

### Bài 2.1 — Vào khu bán hàng, đọc menu (R)

1. Bấm ô **Selling**. Thấy: biểu đồ Sales Order Trends (xu hướng đơn bán), thẻ số Sales Orders (số đơn bán).
2. Menu trái của kinh doanh có: Home · Dashboard · **Quotation** · **Sales Order** · POS › · Items & Pricing › · Setup › · Reports ›.
   So với giám đốc: **thiếu Sales Invoice** — vì kinh doanh không có quyền xem hóa đơn.
3. Bấm **Setup ›** → thấy Customer, Customer Group (nhóm khách), Territory (khu vực), Sales Person (nhân viên bán)… Bấm lại để thu gọn.

**Xong khi:** nói được "menu trái là danh sách các loại chứng từ mà người này được xem".

### Bài 2.2 — Xem danh sách báo giá, lọc (R)

1. Menu trái → **Quotation**. Bảng có 13 dòng.
2. Ô lọc **Customer Name** → gõ `Bệnh viện` → còn các dòng của Bệnh viện D. Xóa chữ.
3. Nhìn cột **Status**: `CKKLT Nháp` (đã lưu, chưa gửi) · `CKKLT Chờ GĐ duyệt` (đang chờ giám đốc) · `CKKLT Đã duyệt` (đã chốt).
4. Bấm **Filter** → **+ Add a filter** → chọn trường "Workflow State" (trạng thái luồng duyệt) → chọn `CKKLT Nháp` → còn 4 dòng. Bấm **×** cạnh Filter để bỏ.

### Bài 2.3 — Mở một báo giá đã duyệt (R)

1. Bấm dòng **Bệnh viện D · CKKLT Đã duyệt · 07-12-2026** (mã `SAL-QTN-2026-00011`, cột ID ở bên phải).
2. Tab **Details**: Customer = Bệnh viện D; bảng **Items** (hàng): `LOCKER-6N` × 100, Rate (đơn giá) 2.007.000.
3. Kéo xuống mục **Đơn lớn/gấp CKKLT (K1, K7)**: tick Đơn lớn/gấp, Tăng ca dự kiến 3.040.000, Xe thuê dự kiến 6.000.000,
   **Lãi không phụ phí −2.293.049,50**, **Phụ phí hòa vốn 1,14%**, Phụ phí chọn 12, **Lãi dự kiến cuối 21.790.950,50**.
4. Thử bấm vào một ô → không gõ được (đã nộp, khóa).
5. Tìm **Connections** → thấy Sales Order `SAL-ORD-2026-00027` sinh ra từ báo giá này.

### Bài 2.4 — Tạo thử một báo giá, **không lưu** (C)

1. Về danh sách Quotation (bấm "Quotation" trên breadcrumb) → nút **+ Add Quotation**. Tiêu đề "New Quotation · **Not Saved**".
2. Ô **Customer** → gõ `Bệnh` → chọn **Bệnh viện D** trong danh sách gợi ý. (Đây là ô chọn, không phải ô Search.)
3. Bấm **Currency and Price List ›** (tiền tệ và bảng giá) → ô Price List (bảng giá) đã tự thành **Niêm yết**.
   Chọn khách **trước** khi thêm hàng — làm ngược thì bảng giá sai, giá bị giảm hai lần.
4. Bảng **Items** → bấm vào ô Item Code dòng 1 → chọn `LOCKER-6N`; ô **Quantity** (số lượng) = 100.
   Rate hiện **2.230.000** (giá niêm yết, chưa giảm).
5. Kéo xuống, tick **Đơn lớn/gấp** → hiện thêm các ô Ngày giao hứa, Tăng ca dự kiến…
   Các ô lãi **đang trống** — chúng chỉ được tính khi lưu.
6. **Không bấm Save.**

**Nếu bấm Save thì:** hệ thống tạo báo giá mã mới (kiểu `SAL-QTN-2026-00013`), trạng thái **CKKLT Nháp**. Ngay lúc lưu:
quy tắc giá (Pricing Rule) giảm 10% cho khách nhóm Dự án → Rate thành **2.007.000**; hàm tính lãi của app `ckklt` điền
Giá thành đầy đủ, Lãi theo bảng, Lãi không phụ phí, Phụ phí hòa vốn. Nút **Actions** xuất hiện ở góc phải trên.

**Nếu tiếp tục bấm Actions thì:**
- Đơn có tick gấp → chỉ có **CKKLT Gửi giám đốc duyệt** → trạng thái "CKKLT Chờ GĐ duyệt", **kinh doanh hết quyền sửa**;
  giám đốc nhập phụ phí và bấm duyệt (mục 3).
- Đơn thường (không tick) → chỉ có **CKKLT Gửi khách** → nhảy thẳng "CKKLT Đã duyệt", báo giá được **nộp** và khóa.

7. Rời form: bấm "Quotation" trên breadcrumb. Bản chưa lưu bị bỏ, danh sách vẫn 13 dòng.

### Bài 2.5 — Sửa thử một báo giá nháp, **không lưu** (U)

1. Danh sách Quotation → dòng **Bệnh viện D · CKKLT Nháp · 10-12-2026 · 220.770.000** (`SAL-QTN-2026-00012`, bản bạn đã tập 10/12).
2. Đổi Quantity 100 → 90. Cạnh tiêu đề hiện **Not Saved**.
3. **Không lưu.** Bấm `F5` → số quay về 100.

**Nếu bấm Save thì:** báo giá giữ mã cũ, tổng tiền và các ô lãi tính lại theo 90 tủ. Vẫn là nháp, chưa ai khác bị ảnh hưởng.

### Bài 2.6 — Xóa: chỉ nhìn (D)

Trong form báo giá nháp, bấm nút **⋯** (góc phải trên, cạnh nút Save/Actions) → nhìn thấy mục **Delete**. **Không bấm.**

**Nếu bấm Delete thì:** hệ thống hỏi xác nhận → xóa hẳn bản nháp; mã `…00012` không được cấp lại.
Báo giá **đã duyệt** thì không có Delete — phải Cancel trước, mà Cancel bị chặn nếu đã có đơn bán nối vào.

### Bài 2.7 — Đơn bán (R, C)

1. Menu trái → **Sales Order** → mở `SAL-ORD-2026-00027` (Bệnh viện D, trạng thái Completed — đã hoàn tất).
   Góc phải trên có các nút **Stock Reservation ⌄** (giữ hàng trong kho cho đơn), **Create ⌄** (tạo chứng từ tiếp theo), **⋯**, **Cancel**.
   **Không bấm Cancel** — kinh doanh có quyền hủy đơn bán; nếu bấm, hệ thống từ chối vì đơn đã có phiếu giao, hóa đơn nối vào,
   còn với đơn chưa có gì nối vào thì đơn bị hủy thật.
2. Tab **Details**: bảng Items có 2 dòng — `LOCKER-6N` × 100 giá 2.007.000 và `PHU-PHI-DON-GAP` (phụ phí đơn gấp) 24.084.000; Total 224.784.000.
3. Tab **Terms** (điều khoản) → mục Payment Terms: **Payment Terms Template** (mẫu điều khoản thanh toán) = Cọc 30% – 70%.
4. Tab **More Info** (thông tin thêm) → bấm mục **Additional Info ›** để mở → ô **Customer's Purchase Order** (số đơn đặt hàng của khách) = số hợp đồng `HĐ-26/140/BVD`.
5. **Ô Project không hiện trên form này** (với mọi user): ô nằm trong mục "Accounting Dimensions" (chiều kế toán), mục này bị ẩn trên đơn đã nộp.
   Hồ sơ lãi đơn chỉ thấy qua tab **Connections** — và **kinh doanh không có quyền xem Project**, nên phải đăng nhập giám đốc hoặc kế toán (bài 3.5).
6. Tab **Connections** của kinh doanh chỉ có: **Delivery Note 4** (4 phiếu giao) · **Quotation 1** (báo giá gốc) · **Stock Reservation Entry 2** (2 phiếu giữ hàng).
   Đăng nhập giám đốc thì cùng tab này hiện thêm Sales Invoice 1, **Project 1**, Work Order 3, BOM 1 — mỗi người chỉ thấy liên kết tới loại chứng từ mình được xem.
7. Về danh sách → **+ Add Sales Order** → nhìn form trống. **Không lưu.**

**Nếu lưu rồi Submit một đơn bán của khách nhóm Dự án (hoặc đơn từ báo giá gấp) thì:** app `ckklt` **tự mở một Project mới**
(góc màn hình báo "Đã mở hồ sơ lãi đơn PROJ-…") và gắn vào đơn — mọi chi phí sau này của đơn (vật tư, tăng ca, xe) gom vào đó.
Đơn chờ quản đốc lập kế hoạch sản xuất.

### Bài 2.8 — Khách hàng (R, C, U)

Menu trái → **Setup ›** → **Customer** → mở **Bệnh viện D**: Customer Group = **Dự án** (vì thế được giảm 10%).
**+ Add Customer** → nhìn các ô → không lưu. Kinh doanh **không có Delete** với khách hàng.

### Bài 2.9 — Phiếu giao hàng (R)

1. Bấm tên khu ở góc trái trên → **Workspaces ›** → **Stock**. Menu trái của kinh doanh trong khu Stock chỉ có **Delivery Note**.
2. Mở `MAT-DN-2026-00014` (60 tủ + dòng phụ phí), trạng thái **CKKLT Đã ghi xuất**.

Luồng xuất hàng 3 người (Workflow "CKKLT Xuất hàng"):
`Phiếu nháp` —kinh doanh: **Gửi yêu cầu xuất**→ `Chờ kế toán xác nhận` —kế toán: **Xác nhận đủ điều kiện xuất**→ `Đã xác nhận xuất` —kho: **Ghi xuất kho**→ `Đã ghi xuất` (nộp, trừ tồn).
**Nếu kinh doanh bấm Gửi yêu cầu xuất thì:** kế toán và kho nhận thông báo (chuông) "yêu cầu xuất chờ kế toán xác nhận".

### Chỗ kinh doanh không vào được (đúng thiết kế)

- Hóa đơn bán, báo cáo **Lãi đơn**: không có trong menu; mở bằng địa chỉ thì báo không có quyền — chỉ giám đốc, kế toán xem lãi.
- Thông báo "Kế hoạch sản xuất … đã nộp" ở chuông: bấm vào báo **Not permitted** (không được phép) — lỗi đã biết, chưa sửa (`KICH-BAN-DEMO.md` mục 5).

**Xong vai kinh doanh khi:** tự đi được Desktop → Selling → Quotation → mở báo giá → Connections → đơn bán, không cần đọc lại.

---

## 3. Vai Giám đốc — `giamdoc@ckklt.local`

**Quyền:** role `Sales Manager`, `Purchase Manager`, `Stock Manager`, `HR Manager`, `Projects Manager`, `Accounts User`,
`Manufacturing User` và vài role báo cáo. Xem được gần hết; **việc riêng là duyệt** ở 5 luồng.

| Luồng duyệt (Workflow) | Giám đốc bấm gì (trong nút Actions) |
|---|---|
| Báo giá đơn gấp | CKKLT Giám đốc duyệt · CKKLT Trả lại kinh doanh |
| Đơn mua | CKKLT Duyệt đơn mua · CKKLT Trả lại đơn mua · CKKLT Hủy đơn mua |
| Nhà cung cấp mới | CKKLT Duyệt NCC mới · CKKLT Trả lại NCC |
| Tăng ca | CKKLT Duyệt tăng ca · CKKLT Trả lại phiếu tăng ca |
| Kiểm kê kho | CKKLT Điều chỉnh tồn theo số đếm · CKKLT Trả lại kiểm kê |
| Xuất hàng (ngoại lệ) | CKKLT Giám đốc duyệt xuất ngoại lệ (khi khách chưa đủ cọc mà vẫn cho xuất) |

**Màn hình đầu: 12 ô** — thêm **Projects** (dự án) và **Frappe HR** so với kinh doanh.

### Bài 3.1 — Xem báo giá đã duyệt dưới mắt giám đốc (R)

1. Ô **Selling** → **Quotation** → mở `SAL-QTN-2026-00011` (Đã duyệt, 07-12-2026).
2. Ô **Phụ phí chọn (%) — giám đốc nhập** = 12; dòng hàng thứ hai **Phụ phí đơn gấp 24.084.000**; Lãi dự kiến cuối 21.790.950,50.

**Hình dung bước duyệt** (đã chạy thật trong kịch bản demo, không làm lại ở đây): báo giá ở "CKKLT Chờ GĐ duyệt" →
giám đốc nhập phụ phí → **Save** → **Actions → CKKLT Giám đốc duyệt**.
- Phụ phí **thấp hơn** mức hòa vốn và chưa ghi lý do → **bị chặn**: "Phụ phí 0.5% thấp hơn mức hòa vốn 1.14%. Nhập 'Lý do duyệt dưới hòa vốn' nếu vẫn muốn duyệt."
- Phụ phí đủ → trạng thái "CKKLT Đã duyệt", báo giá được **nộp** → kinh doanh tạo đơn bán từ đây.
- **Trả lại kinh doanh** → về "CKKLT Nháp", kinh doanh sửa lại.

### Bài 3.2 — Lọc việc đang chờ mình (R)

Ở danh sách Quotation: **Filter** → trường "Workflow State" = `CKKLT Chờ GĐ duyệt`. Hiện **0 dòng** (không có báo giá nào đang chờ).
Làm tương tự ở danh sách Purchase Order (bài 3.3) với `CKKLT Đơn mua chờ giám đốc duyệt`.
Đây là cách giám đốc "nhìn hàng đợi" khi chưa có trang tổng hợp việc chờ duyệt.

### Bài 3.3 — Đơn mua (R)

1. Tên khu góc trái → **Workspaces ›** → **Buying** (mua hàng) → menu trái **Purchase Order** (đơn mua) → mở `DH-26-1210-01`.
2. Trạng thái "CKKLT Đơn mua đã duyệt", tổng 34.533.088, 12 dòng phụ kiện, bao bì, bột sơn.
3. Bấm **Actions** để **nhìn** danh sách nút (có "CKKLT Hủy đơn mua") → bấm ra ngoài để đóng. **Không chọn.**

**Nếu bấm Hủy đơn mua thì:** đơn này đã có phiếu nhập kho và hóa đơn mua nối vào nên hệ thống **không cho hủy**, báo lỗi
liệt kê chứng từ liên quan. Với đơn mua chưa có gì nối vào: đơn bị hủy, muốn dùng lại phải **Amend**.

### Bài 3.4 — Nhà cung cấp mới (R)

Buying → menu trái **Setup ›** → **Supplier** (nhà cung cấp). Danh sách có "NCC thử K4 ép duyệt (xóa được)" ở trạng thái **CKKLT NCC nháp**
và các NCC "CKKLT NCC đã duyệt". Mở một NCC đã duyệt để xem. Giám đốc chỉ được **sửa**, không tạo mới (kế toán tạo, giám đốc duyệt).

### Bài 3.5 — Hồ sơ lãi đơn (R)

Cách 1 — đi từ đơn bán: ô **Selling** → **Sales Order** → mở `SAL-ORD-2026-00027` → tab **Connections** → nhóm **Projects** → bấm **Project 1** → mở `PROJ-0016`.
Cách 2 — đi thẳng:

1. Về Desktop (bấm 🏠) → ô **Projects** → menu trái **Project** → mở `PROJ-0016`.
2. Thấy Sales Order gắn kèm; các ô chi phí: giá vốn, chi phí giờ công (tăng ca 3.040.000).
3. Connections: Timesheet (bảng giờ công tăng ca), Stock Entry, Sales Invoice, Purchase Invoice…

### Bài 3.6 — Báo cáo giám đốc (R — chạy báo cáo không đổi dữ liệu)

Khu **CKKLT Tổng kết quý**, **CKKLT Họp tuần**, **CKKLT Họp tháng** **không có ô trên màn hình đầu** và không nằm trong menu
Workspaces (chỗ hở, mục 9). Tạm gõ thanh địa chỉ:

```
localhost:8100/desk/ckklt-tổng-kết-quý
```

Trong khu này mọi thứ lại bấm chuột được: 4 thẻ số trên cùng (Doanh thu bán trong quý **913,88 triệu**, Số đơn bán **15**…),
menu trái có **Lãi đơn (K7)**, Giá thành 7 mẫu, Phần năng lực còn trống, Bảo trì định kỳ, Công nợ khách tóm tắt…

1. Bấm **Lãi đơn (K7)** → ô lọc **Dự án** chọn `PROJ-0016` → Lãi thực **21.791.003,99**, lãi dự kiến 21.790.950,50 (cột Lãi thực khuất bên phải, **cuộn ngang**).
2. Đổi bộ lọc, bấm chạy lại thoải mái — báo cáo chỉ **đọc**.

### Bài 3.7 — Phiếu tăng ca chờ duyệt (R)

Ô **Frappe HR** (thư mục) → **HR Setup** → menu trái **Employee** (nhân viên) → mở `NV-014` (Thợ CNC 014) → tab **Connections**
→ dòng **Shift Assignment** (phân ca — phiếu tăng ca nằm ở đây) → danh sách phiếu của người này.
Mở một phiếu "CKKLT Tăng ca đã duyệt": ô Giờ tăng ca dự kiến, ô **Đơn (dự án) tăng ca**.
(Đường này dài vì phân ca không có trong menu Shift & Attendance — xem mục 8.)

**Xong vai giám đốc khi:** chỉ ra được 3 nơi giám đốc bấm duyệt và mở được Lãi đơn của `PROJ-0016`.

---

## 4. Vai Quản đốc — `quandoc@ckklt.local`

**Quyền:** role `Manufacturing Manager`, `Manufacturing User`, `Stock User`, `Quality Manager`, `Leave Approver` (duyệt nghỉ phép).

| Đối tượng | Quản đốc được |
|---|---|
| BOM (định mức nguyên vật liệu), Production Plan, Work Order, Job Card | Xem, tạo, sửa, nộp, hủy, xóa |
| Stock Entry (phiếu kho), Material Request (đề nghị mua / lĩnh vật tư), Purchase Receipt (phiếu nhập mua), Delivery Note | Xem, tạo, sửa, nộp, hủy, xóa |
| Workstation (trạm máy), Asset Maintenance (bảo trì tài sản) | Xem, tạo, sửa, xóa |
| Asset (tài sản – máy), Asset Repair (phiếu sửa máy) | Xem, tạo, sửa, nộp, hủy, xóa |
| Sales Order, Purchase Order, Item | Chỉ xem |

**Màn hình đầu: 11 ô** (không có Frappe HR).

### Bài 4.1 — Menu sản xuất (R)

Ô **Manufacturing**. Menu trái: Home · Dashboard · **BOM** · **Work Order** · **Job Card** · **Stock Entry** ·
**Material Planning ›** (Production Plan, Forecasting – dự báo…) · **Tools ›** (BOM Creator, **BOM Update Tool**, Downtime Entry – ghi dừng máy) ·
Reports › · **Setup ›** (Item, Warehouse – kho, Operation – công đoạn, **Workstation**, Routing – quy trình công đoạn).

### Bài 4.2 — Định mức 3 cấp (R, C)

1. Menu trái → **BOM** → lọc ô **Item** = `LOCKER-6N` → mở BOM đang dùng (Is Default — mặc định).
2. Bảng Items: 1 thân `THAN-01` + 6 cánh `CANH-01` + phụ kiện. Bấm vào mã `THAN-01` trong bảng → thấy BOM của thân (cấp 2) → thép tấm (cấp 3).
3. **+ Add BOM** → nhìn form → không lưu.

**Nếu Submit một BOM mới thì:** app `ckklt` cập nhật **giá thành** của mặt hàng → báo giá lưu sau đó tính lãi theo giá thành mới;
quản đốc, kho, kinh doanh, kế toán giá thành nhận thông báo "Định mức mới có hiệu lực".
**Không bấm Update Cost** ở BOM hay BOM Update Tool: đổi giá thành cả loạt, lệch số của đơn demo.

### Bài 4.3 — Kế hoạch sản xuất (R)

1. **Material Planning ›** → **Production Plan** → mở `MFG-PP-2026-00047` (gắn đơn `SAL-ORD-2026-00027`): 1 dòng tủ + 2 dòng bán thành phẩm (thân, cánh).
2. Có một bản **nháp** `MFG-PP-2026-00037` — mở xem được; **không bấm các nút Get … (lấy đơn bán / lấy hàng)** và không lưu.

**Nếu Submit kế hoạch thì:** kinh doanh, kho, kế toán nhận thông báo "Kế hoạch sản xuất đã nộp"; trên kế hoạch hiện nút tạo
**Work Order** và **Material Request** — bấm là hệ thống **tạo luôn** các lệnh sản xuất / đề nghị mua.

### Bài 4.4 — Lệnh sản xuất (R)

1. Menu trái → **Work Order** → mở `MFG-WO-2026-00047`: hàng `CANH-01`, số lượng **600** (100 tủ × 6 cánh), Completed.
2. Mở `MFG-WO-2026-00046` (thân) → Connections → **Job Card** → 36 phiếu công đoạn.

**Nếu Submit một lệnh sản xuất thì:** hệ thống sinh **phiếu công đoạn** (Job Card) cho từng công đoạn, app `ckklt` chia lô theo ngày;
lệnh hiện nút **Start** (bắt đầu → tạo phiếu lĩnh vật tư) và sau đó **Finish** (xong → tạo phiếu nhập thành phẩm).

### Bài 4.5 — Máy móc (R)

1. Về Desktop → ô **Assets** → menu trái **Maintenance ›** → **Asset Repair** → mở `ACC-ASR-2026-00001`: máy chấn CNC `MC-CH30-02` hỏng 12/11,
   dừng 20,83 giờ, phụ tùng 3.200.000.
2. **Asset Maintenance** (kế hoạch bảo trì định kỳ) — 5 bản ghi.
3. Manufacturing → **Setup ›** → **Workstation** → mở trạm Chấn CNC: giờ làm, chi phí giờ máy.

**Xong vai quản đốc khi:** đi được Sales Order → Production Plan → Work Order → Job Card bằng Connections.

---

## 5. Vai Tổ trưởng — `totruong@ckklt.local`

**Quyền:** chỉ role `CKKLT Tổ trưởng` (nhóm tự tạo). Work Order và Job Card: **xem, sửa, nộp** — không tạo, không xóa. Workstation: chỉ xem.

**Màn hình đầu: 6 ô** — Organization · Accounting · Buying · **Manufacturing** · Quality · Selling. Các ô khác gần như trống vì không có quyền.

### Bài 5.1 — Menu ít nhất (R)

Ô **Manufacturing** → menu trái chỉ còn: Home · Dashboard · **Work Order** · **Job Card** · Tools › (Downtime Entry) · Setup › (Workstation).
Đây là ví dụ rõ nhất của "**menu theo vai trò**": cùng một khu nhưng mỗi người thấy khác nhau.

### Bài 5.2 — Phiếu công đoạn (R, U)

1. Menu trái → **Job Card** → có **887** phiếu, trong đó **753 nháp** = lịch công đoạn đã xếp cho các lệnh đang chạy.
2. Mở một phiếu nháp: ô Work Order, **Operation** (công đoạn: cắt, đột, chấn, hàn, sơn…), **Workstation** (máy), For Quantity (số cần làm),
   bảng **Time Logs** (giờ bắt đầu – kết thúc).
3. **Không sửa, không lưu** — đây là lịch thật của các đơn khác.

**Nếu điền giờ làm + số đã làm rồi Submit thì:** công đoạn đó được ghi là xong cho lô này; Work Order cập nhật số lượng đã làm qua công đoạn;
giờ máy ghi vào trạm → báo cáo năng lực còn trống thay đổi.

**Xong vai tổ trưởng khi:** giải thích được vì sao tổ trưởng chỉ có 2 mục.

---

## 6. Vai Thủ kho — `kho@ckklt.local`

**Quyền:** role `Stock User`, `Item Manager`, `Delivery User`.

| Đối tượng | Thủ kho được |
|---|---|
| Stock Entry, Material Request, Purchase Receipt, Delivery Note | Xem, tạo, sửa, nộp, hủy, xóa |
| Item | Xem, tạo, sửa, xóa (⚠ không đụng) |
| Work Order, Sales Order, Purchase Order, Customer, Supplier | Chỉ xem |

**Màn hình đầu: 10 ô** (giống kinh doanh). Dùng chính ô **Stock**.

### Bài 6.1 — Menu kho (R)

Ô **Stock**. Menu trái: **Stock Entry** · **Purchase Receipt** · **Delivery Note** · **Material Request** · Pick List (phiếu soạn hàng) ·
**Tools ›** (Stock Reconciliation – kiểm kê) · **Setup ›** (Item, Warehouse…) · **Reports ›** (Stock Balance – tồn kho, Stock Ledger – sổ kho…).

### Bài 6.2 — Xem tồn kho (R)

**Reports ›** → **Stock Balance** → đặt khoảng ngày → thấy tồn từng mặt hàng từng kho (vd thép tấm). Chạy báo cáo không đổi dữ liệu.

### Bài 6.3 — Đề nghị mua (R, C)

1. Menu trái → **Material Request** → mở `MAT-MR-2026-00005`: **12 dòng** phụ kiện, bao bì, bột sơn — **không có thép** vì tồn 13.027 kg đủ cần 2.257 kg.
2. **+ Add Material Request** → ô Purpose (mục đích): Purchase (mua) / Material Transfer (chuyển kho)… → không lưu.

**Nếu Submit thì:** kế toán (kiêm mua hàng) thấy đề nghị và tạo **Purchase Order** từ nó.

### Bài 6.4 — Nhập kho hàng mua (R)

Menu trái → **Purchase Receipt** → mở `MAT-PRE-2026-00015`: nhận đủ theo đơn mua, 34.533.088.
**Nếu Submit một phiếu nhập thì:** tồn kho tăng, sổ kế toán ghi tăng hàng tồn kho và công nợ phải trả tạm.

### Bài 6.5 — Phiếu kho (R)

1. Menu trái → **Stock Entry**. Cột **Stock Entry Type** (loại phiếu): Material Transfer for Manufacture (lĩnh cho sản xuất) ·
   Manufacture (nhập thành phẩm) · Material Receipt / Issue (nhập / xuất khác).
2. Mở `MAT-STE-2026-00061`: nhập **100 tủ** thành phẩm, mang `PROJ-0016`, giá 1 tủ 1.487.544,50.
3. Có một phiếu **nháp** `MAT-STE-2026-00019` — mở xem, không lưu.

**Nếu Submit phiếu kho thì:** tồn kho đổi ngay, giá vốn tính theo giá bình quân; phiếu lĩnh gắn đơn thì giá vốn vào lãi đơn.

### Bài 6.6 — Ghi xuất kho giao khách (R)

Mở Delivery Note `MAT-DN-2026-00015` (40 tủ, "CKKLT Đã ghi xuất"). Kho là người bấm bước cuối **Actions → CKKLT Ghi xuất kho**
khi phiếu đã ở "CKKLT Đã xác nhận xuất".
**Nếu bấm thì:** phiếu được nộp, tồn thành phẩm giảm, giá vốn hàng bán ghi vào sổ và vào hồ sơ lãi đơn.

**Xong vai thủ kho khi:** phân biệt được 4 loại phiếu ở menu Stock dùng cho việc gì.

---

## 7. Vai Kế toán (kiêm mua hàng) — `ketoan@ckklt.local`

**Quyền:** role `Accounts Manager`, `Accounts User`, `Purchase User`, `Sales User`, `Projects User`, `CKKLT Kế toán giá thành`, `Report Manager`.

| Đối tượng | Kế toán được |
|---|---|
| Sales Invoice, Payment Entry, Purchase Invoice, Material Request, Purchase Receipt, Timesheet | Xem, tạo, sửa, nộp, hủy, xóa |
| Purchase Order | Xem, tạo, sửa, hủy, xóa — **không tự nộp** (phải gửi giám đốc duyệt) |
| Supplier | Xem, tạo, sửa |
| Quotation, Sales Order, Delivery Note | như kinh doanh |
| Salary Slip (phiếu lương), Payroll Entry (bảng lương) | Xem, tạo, sửa, nộp |

**Màn hình đầu: 12 ô** (giống giám đốc). Dùng chính thư mục **Accounting** và ô **Buying**.

### Bài 7.1 — Thư mục kế toán (R)

Bấm ô **Accounting** → hộp bật ra 9 ô con: **Invoicing** (hóa đơn) · **Payments** (thanh toán) · Financial Reports (báo cáo tài chính) ·
Accounts Setup · Taxes (thuế) · Banking (ngân hàng) · Budget (ngân sách) · Share Management · Subscription.
Bấm **Invoicing**. Menu trái chia nhóm: **Receivables** (phải thu: Customer, Sales Invoice, Accounts Receivable) ·
**Payables** (phải trả: Supplier, Purchase Invoice, Accounts Payable) · **Payments** · Reports (General Ledger – sổ cái…).

### Bài 7.2 — Hóa đơn bán (R)

1. Menu trái → **Sales Invoice** → mở `ACC-SINV-2026-00008`: 247.262.400 có VAT, trạng thái **Paid** (đã thu đủ).
2. Tìm bảng **Advances** (tiền ứng trước): cọc 74.178.720 đã tự trừ.
3. Tìm ô **Số hóa đơn MISA**, **Ngày hóa đơn MISA** — ô trống. **Không gõ vào.**

**Nếu điền Số hóa đơn MISA rồi bấm Update thì:** hóa đơn được đánh dấu "đã chuyển sang MISA" → báo cáo xuất Excel cho MISA
**không còn dòng của hóa đơn này** (chống xuất trùng). Đây là bước 4 kịch bản demo; điền rồi phải xóa lại.

### Bài 7.3 — Phiếu thu (R)

Menu trái → **Payment Entry** → mở `ACC-PAY-2026-00007` (cọc 74.178.720) và `ACC-PAY-2026-00008` (thu 70% = 173.083.680).
**Nếu Submit một phiếu thu thì:** công nợ khách giảm; hóa đơn đã nối chuyển "Paid" / "Partly Paid".

### Bài 7.4 — Đơn mua và luồng duyệt (R, C)

1. Về Desktop → ô **Buying** → **Purchase Order** → **+ Add Purchase Order** → ô Supplier, bảng Items → không lưu.
2. Để ý: form mới chỉ có nút **Save**. Sau khi lưu, chỗ nút **Submit** thường thấy sẽ là **Actions → CKKLT Gửi giám đốc duyệt đơn mua**
   — kế toán không tự nộp được đơn mua.

**Nếu lưu rồi gửi duyệt thì:** trạng thái "CKKLT Đơn mua chờ giám đốc duyệt", giám đốc nhận thông báo; duyệt xong đơn mới được nộp và gửi NCC.

### Bài 7.5 — Hóa đơn mua (R)

**Purchase Invoice** → `ACC-PINV-2026-00011`: bằng phiếu nhập; ô Project **để trống** có chủ ý (vật tư đã vào lãi đơn qua giá vốn xuất kho; gắn thêm là tính hai lần).

### Bài 7.6 — Xác nhận xuất hàng (R)

Stock → **Delivery Note** → mở một phiếu. Ở bước "Chờ kế toán xác nhận", kế toán có 2 nút: **Xác nhận đủ điều kiện xuất** / **Chưa đủ điều kiện, trả kinh doanh**.
Kế toán kiểm tiền cọc trước khi cho kho xuất.

### Bài 7.7 — Báo cáo (R)

- Invoicing → **Accounts Receivable** (công nợ phải thu): ai đang nợ bao nhiêu.
- Báo cáo **CKKLT Xuất Excel cho MISA - Hóa đơn bán** và khu **CKKLT Họp tuần**: **chưa có nút** dẫn tới (mục 9). Gõ thanh địa chỉ:
  `localhost:8100/desk/query-report/CKKLT Xuất Excel cho MISA - Hóa đơn bán` → Từ ngày 07/12/2026, Đến ngày 10/12/2026 → **2 dòng**.
  Nút **⋯ → Export** (xuất file) chỉ tải file về máy, không đổi dữ liệu.

**Xong vai kế toán khi:** đi được Sales Invoice → Payment Entry, và nói được vì sao đơn mua không có nút Submit.

---

## 8. Vai Hành chính – nhân sự — `hanhchinh@ckklt.local`

**Quyền:** role `HR User`.

| Đối tượng | Hành chính được |
|---|---|
| Employee (nhân viên), Employee Checkin (lượt chấm công từ máy) | Xem, tạo, sửa, xóa |
| Attendance (bảng chấm công ngày), Leave Application (đơn nghỉ phép), Overtime Slip (phiếu tăng ca thực) | Xem, tạo, sửa, nộp, hủy, xóa |
| Shift Assignment (phân ca — dùng làm **phiếu tăng ca** có luồng duyệt) | Xem, tạo, sửa, gửi duyệt |
| Salary Slip (phiếu lương) | Xem, tạo, sửa, nộp |
| Project, Timesheet | Xem, tạo, sửa (Timesheet: cả nộp) |

**Màn hình đầu: 7 ô** — Organization · Accounting · Buying · Projects · Quality · Selling · **Frappe HR** (thư mục).

### Bài 8.1 — Thư mục nhân sự (R)

Bấm ô **Frappe HR** → hộp bật ra 9 ô: Expenses (chi phí) · **HR Setup** (hồ sơ nhân viên) · **Leaves** (nghỉ phép) · **Payroll** (lương) ·
Performance (đánh giá) · Recruitment (tuyển dụng) · **Shift & Attendance** (ca và chấm công) · Tax & Benefits (thuế, phúc lợi) · Tenure (vòng đời nhân viên).

### Bài 8.2 — Hồ sơ nhân viên (R, C)

1. **HR Setup** → menu trái **Employee** → 12 nhân viên → mở `NV-014` (Thợ CNC 014).
2. Các tab: Overview · Address & Contacts · **Attendance & Leaves** · **Salary** · Personal Details · Profile · Joining · Exit · **Connections**.
3. **+ Add Employee** → nhìn ô bắt buộc (dấu * đỏ) → không lưu.

### Bài 8.3 — Phiếu tăng ca (R, C) — đường đi qua Connections

Phân ca **không có** trong menu Shift & Attendance của hành chính, nên đi qua hồ sơ nhân viên:

1. Đang ở `NV-014` → tab **Connections** → nhóm **Shift** → **Shift Assignment** (có số bên cạnh) → bấm chữ → danh sách phiếu của NV-014.
2. Mở một phiếu "CKKLT Tăng ca đã duyệt": Shift Type (loại ca) = Ca 1 tăng ca, ngày, **Giờ tăng ca dự kiến**, **Đơn (dự án) tăng ca** = `PROJ-0016`.
3. Quay lại tab Connections → bấm dấu **+** cạnh Shift Assignment → form mới đã điền sẵn nhân viên.
   Chọn Shift Type **Ca 1 tăng ca**, ngày làm việc kế tiếp, **Giờ tăng ca dự kiến = 5**.

**Không bấm Save.** **Nếu bấm Save thì:** luật "CKKLT Trần tăng ca" chặn ngay: *"Không lưu được phiếu tăng ca của Thợ CNC 014 (mẫu)
ngày …: giờ tăng ca 5 vượt trần 4 giờ/ngày. Bớt giờ hoặc bỏ dòng này rồi lưu lại."* — **không có bản ghi nào được tạo**.
(Đây là bước kịch bản 5 của Tuấn Anh; lưu thử cũng an toàn vì bị chặn.)
Nếu nhập **4 giờ** rồi lưu → phiếu "CKKLT Tăng ca nháp" → **Actions → CKKLT Gửi giám đốc duyệt tăng ca** → giám đốc duyệt → phiếu được nộp.

### Bài 8.4 — Từ chấm công tới chi phí của đơn (R)

1. Frappe HR → **Shift & Attendance** → menu trái **Employee Checkin** → các lượt quẹt thẻ (vào / ra) từ máy chấm công.
2. Hồ sơ `NV-014` → Connections → **Attendance** → bảng chấm công từng ngày.

**Nếu nộp một Attendance có giờ tăng ca, của người có phiếu tăng ca gắn đơn, thì:** luật "CKKLT Tăng ca vào đơn" **tự tạo và nộp một Timesheet**
(bảng giờ công) gắn Project của đơn → chi phí tăng ca cộng vào **Lãi đơn**. Chuỗi: máy chấm công → Attendance → Timesheet → Project → báo cáo Lãi đơn.

### Bài 8.5 — Nghỉ phép, lương (R)

- **Leaves** → **Leave Application** → 1 đơn nghỉ.
- **Payroll** → **Salary Slip** → 3 phiếu lương; ô "ngày có mặt" do luật "CKKLT Đếm ngày có mặt" tự đếm từ Attendance khi lưu.

**Xong vai hành chính khi:** tự đi tới danh sách phiếu tăng ca của một nhân viên và kể được chuỗi chấm công → lãi đơn.

---

## 9. Chỗ chưa có nút bấm dẫn tới (chỗ hở)

Kiểm 12/12: các mục dưới **không nằm trong menu trái của khu nào** mà user có, và không có ô trên màn hình đầu.

| Màn hình | Ai cần | Tạm mở bằng thanh địa chỉ trình duyệt |
|---|---|---|
| Khu **CKKLT Tổng kết quý** (có Lãi đơn) | giám đốc, kế toán, quản đốc | `localhost:8100/desk/ckklt-tổng-kết-quý` |
| Khu **CKKLT Họp tuần** / **CKKLT Họp tháng** | giám đốc, kế toán | `localhost:8100/desk/ckklt-họp-tuần` · `…/ckklt-họp-tháng` |
| 3 báo cáo **Xuất Excel cho MISA** (hóa đơn bán, hóa đơn mua, vật tư tháng) | kế toán | `localhost:8100/desk/query-report/<tên báo cáo>` |
| Danh sách **Shift Assignment** (phiếu tăng ca) | hành chính, giám đốc | Không cần gõ: đi qua hồ sơ nhân viên → Connections (bài 8.3) |

Cách vá (chưa làm — để sau khi nộp, cần Lập quyết): thêm ô cho 3 khu CKKLT lên màn hình đầu và thêm 3 báo cáo MISA vào menu khu
CKKLT Tổng kết quý / Invoicing. Đường dẫn `ckklt-họp-tuần`, `ckklt-họp-tháng` suy theo cùng quy tắc đặt tên với khu Tổng kết quý (đã mở thử được); hai khu này **chưa mở thử**.

---

## 10. Gợi ý thứ tự tập

| Buổi | Làm | Thời gian (giả định) |
|---|---|---|
| 1 | Mục 0, 1 + vai kinh doanh (mục 2) | ~30 phút |
| 2 | Giám đốc + quản đốc + tổ trưởng (mục 3–5) | ~35 phút |
| 3 | Thủ kho + kế toán + hành chính (mục 6–8) | ~35 phút |
| 4 | Bấm thật Phần A `KICH-BAN-DEMO.md` (lúc đó mới bấm Save / Actions) | ~15 phút |

Thấy màn hình khác tài liệu → ghi vào bảng mục 5 của `KICH-BAN-DEMO.md` hoặc báo Claude.

---

## 11. Nguồn và cách kiểm

| Nội dung trong file | Kiểm bằng | Lưu ở |
|---|---|---|
| Ô màn hình đầu, menu trái từng user | Gọi đúng hàm dựng màn hình của Frappe (`get_bootinfo`) cho từng user + chụp màn hình đăng nhập thật (Playwright) | `_luu-tru/lam-quen-2026-12-12/ket-qua-menu-quyen.json`, `anh/*-0-home.png` |
| Bảng quyền xem / tạo / sửa / nộp / hủy / xóa | `frappe.has_permission` cho 7 user × 32 loại chứng từ | `ket-qua-quyen.json` (script `quyen.py`) |
| Tên nút luồng duyệt, ai bấm | `apps/ckklt/ckklt/fixtures/workflow.json` | — |
| "Nếu bấm thì" của báo giá, đơn bán, tăng ca, chấm công, lương, BOM | `bao_gia.py`, `du_an.py`, `gia_thanh.py`, `fixtures/server_script.json`, `fixtures/notification.json` | — |
| Mã chứng từ và con số mẫu | Đọc từ site 12/12 (`ket-qua-banghi.json`) và `KICH-BAN-DEMO.md` (kiểm REST 10/12) | — |
| Menu Workspaces, nút List View, form Employee có tab Connections | Chụp màn hình thật | `anh/gd-2-*.png`, `gd-6-*.png`, `hc-3-*.png` |

**Lệch đã sửa (12/12 tối, Lập bấm thật):** bài 2.7 bản đầu ghi "ô Project = PROJ-0016" trên đơn bán và Connections có Production Plan, Payment Entry —
sai: ô Project bị ẩn trên form, Connections của kinh doanh chỉ có 3 loại. Đã kiểm lại bằng `chup7.py` (kinh doanh và giám đốc) rồi viết lại bài 2.7, 3.5.

**Chưa kiểm bằng chuột:** nút ⋯ trong form có mục Delete · bộ lọc trường "Workflow State" trong nút Filter · hành vi nút Get … của Production Plan ·
nhóm Material Planning, Maintenance mở ra đúng mục như liệt kê (mới đọc từ dữ liệu menu, chưa bấm).
Phần "Nếu bấm Submit thì" của Job Card, Work Order, Purchase Receipt, Stock Entry, Payment Entry là **hành vi chuẩn của ERPNext**, không phải đo trên site này.
