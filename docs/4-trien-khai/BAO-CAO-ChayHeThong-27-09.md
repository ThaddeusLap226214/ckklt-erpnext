# Báo cáo: dựng ERPNext và chạy trọn vòng đời MRP cho xưởng tủ locker

**Ngày:** 27/09/2026 · **Người thực hiện:** Claude · **Người theo dõi:** nhóm trưởng
**Phạm vi:** Giai đoạn A → D của kế hoạch đã duyệt (dựng hệ thống · dữ liệu thật · nạp dữ liệu nền · chạy vòng đời MRP)

---

## 1. Kết quả cuối cùng phải bàn giao

### 1.1. Hệ thống đang chạy

| Mục | Giá trị |
|---|---|
| Địa chỉ | **http://localhost:8080** |
| Tài khoản | `Administrator` / `admin` |
| Phiên bản | ERPNext **v16.35.0** + Frappe 16.35.0 |
| Công ty | Cơ khí Kim loại tấm (viết tắt **CKKLT**), tiền tệ VND, năm tài chính 2026 |
| Cách bật lại sau khi tắt máy | Mở **Docker Desktop**, đợi báo "Engine running", rồi chạy:<br>`docker compose -f "D:\N4-HK1\Cơ sở Hệ thống thông tin\Project\repo\frappe_docker\pwd.yml" up -d` |
| Cách tắt (giữ nguyên dữ liệu) | `docker compose -f "...\pwd.yml" stop` — **không dùng `down -v`**, cờ `-v` xóa sạch dữ liệu |

### 1.2. Dữ liệu đang có trong hệ thống

| Loại chứng từ | Số lượng | Loại dữ liệu nền | Số lượng |
|---|---|---|---|
| Sales Order (đơn bán hàng) | 1 | Item (vật tư) | 10 |
| Production Plan (kế hoạch sản xuất) | 3 (1 hiệu lực, 2 đã hủy) | BOM (định mức) | 3 |
| Material Request (yêu cầu mua) | 1 | Workstation (trạm máy) | 7 |
| Purchase Order (đơn đặt NCC) | 4 | Operation (công đoạn) | 7 |
| Purchase Receipt (phiếu nhập mua) | 4 | Warehouse (kho) | 10 |
| Work Order (lệnh sản xuất) | 3 | Supplier / Customer | 4 / 1 |
| Job Card (phiếu công đoạn) | 9 | Stock Ledger Entry (sổ cái kho) | 41 |
| Stock Entry (phiếu kho) | 6 | | |

**Tồn kho cuối:** 100 tủ `LOCKER-6N` trong Kho thành phẩm, giá trị **133.771.666 đ**.

### 1.3. Đường dẫn để tự kiểm chứng

| Xem gì | Đường dẫn |
|---|---|
| Cây định mức 3 cấp | http://localhost:8080/app/bom/BOM-LOCKER-6N-001 |
| Kế hoạch sản xuất (bảng thiếu hụt) | http://localhost:8080/app/production-plan/MFG-PP-2026-00003 |
| Lệnh sản xuất | http://localhost:8080/app/work-order |
| Phiếu công đoạn và lịch máy | http://localhost:8080/app/job-card |
| Sổ cái kho | http://localhost:8080/app/stock-ledger |
| Báo cáo tồn kho | http://localhost:8080/app/query-report/Stock Balance |
| Báo cáo sản xuất | http://localhost:8080/app/query-report/Production Planning Report |

### 1.4. Việc cần người dùng tự làm

Không có bước nào phải bấm nút cuối. Hệ thống chạy được ngay; chỉ cần mở trình duyệt.

---

## 2. Các bước đã thực hiện

### Bước 1 — Dựng môi trường chạy

- **Ngữ cảnh ban đầu:** máy đã có WSL2 (bật từ 21/09), chưa có Docker. Lần trước mạng chậm 0,2 MB/giây nên phải dừng.
- **Thực hiện:** cài Docker Desktop 4.91.0 bằng `winget`; khởi động động cơ Docker 29.8.0; chạy `docker compose -f pwd.yml up -d` để kéo 3 image (`frappe/erpnext:v16.35.0` 4,1 GB, `mariadb:11.8`, `redis:6.2-alpine`) và dựng 11 container.
- **Luồng:** Windows → WSL2 → Docker → 11 container (web `frontend`, máy chủ Python `backend`, CSDL `db`, bộ nhớ đệm và hàng đợi `redis-*`, tiến trình chạy nền `queue-*`, `scheduler`, `websocket`, và `create-site` chạy một lần để tạo site).
- **Kết quả:** site `frontend` chạy tại cổng 8080, đã cài Frappe + ERPNext.
- **Vướng mắc đã xử lý:** Git Bash thiếu thư mục `resources\bin` của Docker trong biến PATH nên báo lỗi `docker-credential-desktop not found`; thêm PATH là xong.
- **Tự kiểm chứng:** mở http://localhost:8080 đăng nhập được; `docker compose -f pwd.yml ps` thấy 10 container **Up**.

### Bước 2 — Thiết lập ban đầu (Setup Wizard) bằng API

- **Ngữ cảnh:** site trắng, chưa có công ty nào.
- **Thực hiện:** gọi `frappe.desk.page.setup_wizard.setup_wizard.setup_complete` với tham số công ty, quốc gia Việt Nam, tiền tệ VND, năm tài chính 2026, hệ thống tài khoản kế toán chuẩn. Đây chính là thứ 5 màn hình của trình hướng dẫn làm.
- **Kết quả:** có công ty CKKLT, năm tài chính, hệ thống tài khoản, bảng giá mặc định.
- **Tự kiểm chứng:** http://localhost:8080/app/company

### Bước 3 — Dữ liệu thật của xưởng

- **Ngữ cảnh:** kế hoạch cũ ghi độ dày thép 0,7 và 0,8 mm nhưng chưa có căn cứ.
- **Thực hiện:** tra cứu và chốt số liệu, ghi nguồn trong `docs/tham-khao/NguonDuLieu_MasterData.md`. Sản phẩm tham chiếu là **Hòa Phát TU986**: 378 × 450 × 1830 mm, thép **0,6 mm**, giá bán 2.280.000 đ.
- **Kiến thức đứng sau:** nguyên tắc "không bịa số liệu" — số nào tự ước (thời gian công đoạn, chi phí giờ máy, giá bản lề/chân đế/bao bì) đều được đánh dấu **GIA_DINH** trong `scripts/1_ERPNext/du_lieu_xuong.py` để đưa vào báo cáo kèm giả định.
- **Kết quả:** định mức thép tính từ diện tích phôi phẳng × 4,71 kg/m² + 10% hao hụt → cụm thân 20,7 kg, mỗi cánh 0,61 kg.

### Bước 4 — Nạp dữ liệu nền (master data)

- **Thực hiện:** script `scripts/1_ERPNext/nap_du_lieu.py` gọi REST API tạo theo đúng thứ tự phụ thuộc: đơn vị tính → nhóm vật tư → cây kho → 10 vật tư → lịch nghỉ 2026 → 7 trạm máy → 7 công đoạn → 3 BOM (làm từ dưới lên) → nhà cung cấp, khách hàng → giá bán.
- **Luồng:** mỗi lệnh `POST /api/resource/<DocType>` → Frappe kiểm tra hợp lệ → ghi vào bảng `tab<DocType>` trong MariaDB.
- **Kết quả kiểm chứng được:** nổ định mức 1 tủ ra **24,36 kg thép, 12 bản lề, 6 khóa** — khớp phép tính tay (20,7 + 6 × 0,61 = 24,36).

### Bước 5 — Chạy vòng đời MRP

Đơn hàng: **100 tủ, giao sau 45 ngày**.

| # | Chứng từ | Kết quả thật |
|---|---|---|
| ① | Sales Order `SAL-ORD-2026-00001` | 100 tủ × 2.280.000 đ |
| ② | Production Plan `MFG-PP-2026-00003` | Nổ BOM ra **100 cụm thân + 600 cánh cửa**; bảng thiếu hụt 8 dòng vật tư |
| ③ | Material Request `MAT-MR-2026-00001` | 1.200 bản lề · 600 khóa · 400 chân đế · 120 kg sơn · 15 kg dây hàn · 100 bộ bao bì · **173,76 tấm thép** |
| ④ | Purchase Order × 4 | Tách theo nhà cung cấp: thép 54,8 tr · phụ kiện 46,2 tr · sơn và vật tư hàn 11,97 tr · bao bì 3,5 tr |
| ⑤ | Purchase Receipt × 4 | Tồn kho thép **2.436 kg** — khớp 173,76 tấm × 14,02 kg |
| ⑥ | Work Order × 3 | 600 cánh · 100 thân · 100 tủ |
| ⑦⑧ | Job Card × 9 | Tự sinh theo công đoạn, tự xếp lịch máy |
| ⑨ | Stock Entry × 6 | Xuất vật tư, nhập thành phẩm từng cấp |

**Giá thành tự tính, khớp nhau ở cả hai đường:**

```
  600 cánh cửa  = vật tư 53.235.000 + giờ máy 5.450.000 =  58.685.000 đ
  100 cụm thân  = vật tư 47.745.000 + giờ máy 6.508.333 =  54.253.333 đ
  100 tủ locker = 58.685.000 + 54.253.333 + phụ kiện 15.500.000
                  + giờ máy 5.333.333                    = 133.771.666 đ
                                                    → 1.337.717 đ/tủ
```

Con số **1.337.717 đ** trùng đúng với giá thành mà BOM tính ra trước khi sản xuất, và so với giá bán 2.280.000 đ thì lãi gộp khoảng 41%.

- **Tự kiểm chứng:** mở http://localhost:8080/app/stock-balance — thấy 100 `LOCKER-6N` trị giá 133.771.666 đ.

---

## 3. Ba phát hiện khi đọc mã nguồn

### 3.1. Nút bấm trên giao diện chỉ sửa dữ liệu trong bộ nhớ

`get_sub_assembly_items` (nổ BOM ra bán thành phẩm) **không tự lưu**: nó trả tài liệu về ở khóa `docs` của phản hồi, giao diện gán vào form rồi người dùng phải bấm Save. Script phải tự lưu lại, nếu không kế hoạch sẽ trống phần bán thành phẩm — đúng lỗi đã gặp ở lần chạy đầu.

### 3.2. ERPNext chặn hai phiếu công đoạn chồng giờ trên cùng một máy

Khi ghi giờ chạy thực tế, hệ thống báo `OverlapError` vì phiếu đột lỗ của cụm thân và của cánh cửa trùng giờ trên **Máy đột CNC**. Đây chính là ràng buộc năng lực sản xuất thể hiện ở mức dữ liệu, và là bằng chứng sống cho phần "hoạch định năng lực" của báo cáo giữa kỳ.

### 3.3. Lỗi nhân đôi chi phí giờ máy khi có phiếu công đoạn

Trong `erpnext/manufacturing/doctype/bom/bom.py` (hàm `get_additional_costs`), dòng chi phí giờ máy được tính:

```python
"amount": flt(remaining_operating_cost * stock_entry.fg_completed_qty, ...)
```

Mà `get_remaining_operating_cost` (trong `stock/doctype/stock_entry/stock_entry.py`) lại trả về **tổng** chi phí thực tế của cả lệnh sản xuất khi phiếu công đoạn đã xác nhận (dòng 4514), trong khi nhánh dùng chi phí kế hoạch thì **chia cho số lượng** (dòng 4516). Hệ quả: chi phí giờ máy bị nhân thêm `qty` lần — trong lần chạy đầu ra **10,3 tỷ đồng** thay vì 5,45 triệu.

**Cách xử lý đã dùng:** đặt lại dòng chi phí đó về `chi phí kế hoạch một đơn vị × số lượng làm ra` và điền tài khoản `Expenses Included In Valuation` — đúng thao tác mà người dùng làm trên form. Chỗ sửa nằm ở `scripts/1_ERPNext/hoan_thanh_san_xuat.py`, hàm `phieu_kho`.

---

## 4. Việc chưa làm

| Việc | Lý do |
|---|---|
| Delivery Note, Sales Invoice (⑩⑪) | Thuộc phân hệ bán hàng và kế toán, không giúp hiểu thêm phân hệ sản xuất |
| Kịch bản quá tải năng lực (Bước 1.7) | Để lượt sau, khi đã xem xong vòng đời thuận lợi |
| Số liệu còn thiếu nguồn | Giá bản lề, chân đế, bao bì; thông số máy đột, máy hàn, buồng sơn; thời gian chuẩn từng công đoạn — xem mục 7 của `NguonDuLieu_MasterData.md` |
| Mở rộng lên đủ 30 vật tư | Hiện dùng 10 vật tư, đủ cho BOM 3 cấp |

---

## 5. File đã tạo

| File | Nội dung |
|---|---|
| `scripts/1_ERPNext/erp_client.py` | Lớp gọi REST API, dùng thư viện chuẩn, không phải cài thêm gì |
| `scripts/1_ERPNext/du_lieu_xuong.py` | Toàn bộ số liệu nền, số tự ước đánh dấu `GIA_DINH` |
| `scripts/1_ERPNext/chay_setup_wizard.py` | Thiết lập ban đầu |
| `scripts/1_ERPNext/nap_du_lieu.py` | Nạp dữ liệu nền, chạy lại nhiều lần được |
| `scripts/1_ERPNext/chay_mrp.py` | Đơn hàng → kế hoạch → yêu cầu mua → lệnh sản xuất |
| `scripts/1_ERPNext/mua_hang.py` | Yêu cầu mua → đơn đặt hàng → nhập kho |
| `scripts/1_ERPNext/hoan_thanh_san_xuat.py` | Xuất vật tư → hoàn thành công đoạn → nhập thành phẩm |

**Cài lại hệ thống từ đầu** chỉ cần chạy lần lượt 5 script cuối — đó là lý do mọi thứ được viết thành script thay vì bấm tay trên giao diện.
