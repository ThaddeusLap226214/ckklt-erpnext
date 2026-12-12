# Nhật ký thực hiện — Claude thao tác, người dùng theo dõi

Mỗi mục ghi theo đúng thứ tự thời gian: **làm gì → lệnh / API nào → thay đổi gì → dữ liệu nằm ở đâu**.
Đọc từ trên xuống là thấy toàn bộ trình tự dựng hệ thống và luồng dữ liệu.

Ký hiệu nơi thao tác:
- `[Windows]` — chạy trên máy Windows (PowerShell)
- `[Docker]` — lệnh điều khiển container
- `[Container]` — lệnh chạy **bên trong** một container (qua `docker compose exec`)
- `[API]` — gọi giao diện lập trình REST của ERPNext tại `http://localhost:8080`
- `[Git]` — thao tác trên bản clone chỉ-để-đọc trong `repo/`

---

## GIAI ĐOẠN A — Dựng hệ thống

### Buổi 1 — 22/09/2026

| # | Nơi | Làm gì | Lệnh / thao tác | Kết quả / dữ liệu nằm ở đâu |
|---|---|---|---|---|
| 1 | `[Windows]` | Kiểm tra Docker có chưa | `Get-Command docker`, kiểm tra `C:\Program Files\Docker` | Chưa có Docker. Có `winget` (trình cài phần mềm dòng lệnh của Windows) |
| 2 | `[Windows]` | Cài Docker Desktop | `winget install -e --id Docker.DockerDesktop --accept-package-agreements --accept-source-agreements` | winget tìm ra bản **4.91.0**, bắt đầu tải bộ cài 628 MB qua Delivery Optimization (dịch vụ tải của Windows) |
| 3 | `[Git]` | Clone bộ cấu hình Docker của Frappe | `git clone --depth 1 https://github.com/frappe/frappe_docker.git` (trong `repo/`) | Thư mục mới `repo/frappe_docker`, commit `c74f28d` (17/09/2026). File `pwd.yml` dùng 3 image: `frappe/erpnext:v16.35.0`, `mariadb:11.8`, `redis:6.2-alpine` |
| 4 | `[Git]` | Chuyển mã nguồn ERPNext về đúng phiên bản sẽ cài | `git fetch --depth 1 origin tag v16.35.0` → `git switch --detach v16.35.0` (trong `repo/erpnext`) | `git describe --tags` = `v16.35.0`. **Phát hiện:** bản này **không có** thư mục `services/` và `scheduling/` như nhánh `develop` |
| 5 | — | Tra lại vị trí hàm lõi trên v16.35.0 | `grep` trong `erpnext/manufacturing/doctype/` | Toàn bộ logic nằm ở file `.py` chính của DocType (ví dụ `get_items_for_material_requests()` ở `production_plan.py` dòng 1745). Hàm kiểm tra năng lực ở `work_order.py` → `prepare_data_for_job_card()` — **cùng logic** với `develop` |
| 6 | — | Cập nhật bài trình bày | Sửa mục 4.5 và 5 của `docs/TrinhBay_DeTai3.md` | Bảng ánh xạ ghi theo v16.35.0, có số dòng |
| 7 | `[Internet]` | Tìm dữ liệu thật cho xưởng | Tra cứu web | Sản phẩm tham chiếu **Hòa Phát TU986**, giá thép, khóa, dây hàn, sơn, điện, lương, lịch nghỉ lễ 2026 → ghi vào `docs/tham-khao/NguonDuLieu_MasterData.md` |
| 8 | `[Windows]` | Kiểm tra tiến độ tải Docker | `Get-DeliveryOptimizationStatus` | Sau 6 phút mới tải 70 / 628 MB (~0,2 MB/giây) |
| 9 | `[Windows]` | Đo tốc độ mạng bằng cách tải thẳng | `curl` tải thử 20 giây | Chỉ 1,4 MB / 20 giây → **mạng chậm là nguyên nhân**, không phải do winget |
| 10 | `[Windows]` | **Dừng** tiến trình cài theo yêu cầu người dùng | Dừng tác vụ `winget` | Docker **chưa cài**. Dừng để hộp thoại quyền quản trị (UAC) không bật lên khi không có người ở máy |

**Dừng tại:** bước ① Giai đoạn A (cài Docker). Lần sau: cần mạng nhanh hơn, hoặc chọn phương án khác (xem `CLAUDE.md` mục 9).

### Buổi 2 — 27/09/2026

| # | Nơi | Làm gì | Lệnh / thao tác | Kết quả / dữ liệu nằm ở đâu |
|---|---|---|---|---|
| 11 | `[Windows]` | Cài lại Docker Desktop (mạng đã nhanh hơn) | `winget install -e --id Docker.DockerDesktop` | Cài xong bản **4.91.0**. Tài khoản Windows đã nằm sẵn trong nhóm `docker-users` nên không phải đăng xuất |
| 12 | `[Windows]` | Khởi động Docker Desktop | `Start-Process "...\Docker Desktop.exe"` | Lần gọi đầu không lên; gọi lại thì chạy (PID 2056). Động cơ Docker (Docker Engine) sẵn sàng, bản **29.8.0** |
| 13 | `[Docker]` | Dựng ERPNext lần 1 | `docker compose -f pwd.yml up -d` | **Lỗi**: `docker-credential-desktop not found` — Git Bash chưa có thư mục `resources\bin` của Docker trong biến PATH |
| 14 | `[Docker]` | Dựng lại sau khi bổ sung PATH | `export PATH=$PATH:"/c/Program Files/Docker/Docker/resources/bin"` rồi chạy lại | Kéo về 3 image: `frappe/erpnext:v16.35.0` (4,1 GB), `mariadb:11.8` (458 MB), `redis:6.2-alpine` (41,7 MB) |
| 15 | `[Docker]` | Kiểm tra container | `docker compose -f pwd.yml ps` | 10 container **Up** + `create-site` đang tạo site. `db` đã `healthy` |
| 16 | — | Viết script nạp dữ liệu | Tạo `scripts/` | `erp_client.py` (gọi REST API), `du_lieu_xuong.py` (số liệu nền), `chay_setup_wizard.py`, `nap_du_lieu.py`, `chay_mrp.py` |
| 17 | — | Đối chiếu tên trường với mã nguồn v16.35.0 | Đọc các file `.json` của DocType | Workstation dùng `hour_rate` + bảng con `working_hours`; BOM Item bắt buộc `item_code`, `qty`, `uom`, `rate`; BOM Operation bắt buộc `operation`, `time_in_mins` |
| 18 | — | Tra tên hàm các nút bấm của Production Plan | Đọc `production_plan.js` | Nút gọi hàm của chính tài liệu: `get_items`, `get_sub_assembly_items`, `make_material_request`, `make_work_order` → script gọi lại đúng các hàm này qua `run_doc_method` |

### Buổi 2 (tiếp) — 27/09/2026: nạp dữ liệu và chạy MRP

| # | Nơi | Làm gì | Lệnh / API | Kết quả / dữ liệu nằm ở đâu |
|---|---|---|---|---|
| 19 | `[Docker]` | Tạo site và cài app | container `create-site` | Site `frontend`, cài `frappe` rồi `erpnext` 16.35.0. Dữ liệu nằm trong volume Docker (MariaDB) |
| 20 | `[API]` | Thiết lập ban đầu | `frappe.desk.page.setup_wizard.setup_wizard.setup_complete` | Công ty CKKLT, năm tài chính 2026, hệ thống tài khoản → bảng `tabCompany`, `tabFiscal Year`, `tabAccount` |
| 21 | `[API]` | Nạp dữ liệu nền | `scripts/1_ERPNext/nap_du_lieu.py` | 4 UOM, 3 nhóm vật tư, 5 kho, 10 Item, lịch nghỉ 2026, 7 Workstation, 7 Operation, 3 BOM, 4 NCC, 1 khách → các bảng `tabItem`, `tabWarehouse`, `tabBOM`… |
| 22 | `[API]` | Kiểm tra nổ định mức | đọc `BOM-LOCKER-6N-001` | 1 tủ = 24,36 kg thép + 12 bản lề + 6 khóa (bảng `tabBOM Explosion Item`) — khớp tính tay |
| 23 | `[API]` | Đơn bán hàng 100 tủ | `POST /api/resource/Sales Order` | `SAL-ORD-2026-00001` |
| 24 | `[API]` | Kế hoạch sản xuất | `run_doc_method` → `get_sub_assembly_items`, `get_items_for_material_requests` | `MFG-PP-2026-00003`: 100 thân + 600 cánh; 8 dòng vật tư cần mua |
| 25 | — | **Phát hiện 1** | — | Hàm của nút bấm chỉ sửa tài liệu trong bộ nhớ, trả về ở khóa `docs`; phải tự lưu lại như khi bấm Save |
| 26 | `[API]` | Mua hàng | `scripts/1_ERPNext/mua_hang.py` | 1 Material Request → 4 Purchase Order (theo NCC) → 4 Purchase Receipt → tồn kho thép **2.436 kg** (bảng `tabBin`, `tabStock Ledger Entry`) |
| 27 | `[API]` | Lệnh sản xuất | `make_work_order` + đặt kho WIP | 3 Work Order; 9 Job Card **tự sinh kèm lịch máy** (bảng `tabJob Card`) |
| 28 | — | **Phát hiện 2** | lỗi `OverlapError` | Không cho hai phiếu công đoạn chồng giờ trên cùng trạm máy → ràng buộc năng lực ở mức dữ liệu |
| 29 | — | **Phát hiện 3** | lỗi chi phí 10,3 tỷ | `bom.py get_additional_costs` nhân tổng chi phí thực tế với số lượng → thổi gấp `qty` lần. Đã sửa về chi phí kế hoạch/đơn vị × số lượng |
| 30 | `[API]` | Hoàn thành sản xuất | `scripts/1_ERPNext/hoan_thanh_san_xuat.py` | 6 Stock Entry: 600 cánh (58,685 tr) → 100 thân (54,253 tr) → **100 tủ trong kho thành phẩm, 133.771.666 đ** = 1.337.717 đ/tủ |

**Đã xong Giai đoạn A → D của kế hoạch.** Báo cáo đầy đủ: `docs/4-trien-khai/BAO-CAO-ChayHeThong-27-09.md`.


---

## GIAI ĐOẠN KIẾN TRÚC — thao tác trên file và script (không chạm ERPNext, không chạm DB)

### 27/10/2026 — chạy lại mô hình, gom bản cũ

| # | Nơi | Làm gì | Lệnh | Thay đổi gì → nằm ở đâu |
|---|---|---|---|---|
| 1 | `[Windows]` | Sao lưu trước khi sửa | `cp mo_hinh_quy_mo.py ketqua/kq_*.md` | Bản cũ ở `scripts/2_MoHinh_DoanhNghiep/_cu/truoc_bo_IT_27-10/` (khôi phục: chép ngược lại) |
| 2 | `[Windows]` | Bỏ IT thuê ngoài, thêm chữ ký số | sửa hằng `QUAN_LY` trong `mo_hinh_quy_mo.py` | Chi quản lý 7,06 → 4,24 tr/tháng |
| 3 | `[Windows]` | Chạy lại 4 script mô hình | `python -X utf8 <script>.py > ketqua/<kq>.md` (chạy trong `scripts/2_MoHinh_DoanhNghiep/`) | Thoát mã 0; lãi sau thuế 70,7 → **73,0**, tiền dư 95,0 → **97,4** tr/tháng; chi phí chuyển đổi 885.910 → 883.740 đ/tủ |
| 4 | `[Windows]` | Thay số cũ trong file hiện hành | script tạm thay chuỗi, in `MISS` nếu không khớp (0 MISS), xóa sau khi chạy | Bức tranh, SanPham_ChiTiet, NguonThamKhao, NguonLuc, kịch bản tháng 11 (báo cáo tháng), BAO-CAO-1b |
| 5 | `[Windows]` | Gom bản cũ về một chỗ | `mv` | `docs/KienTrucHeThong/_cu/` gồm `1_HienTrang_truoc-26-10/`, `2_YeuCau_06-20-10/`, `3_KienTruc_06-20-10/`, `9_BaoCao_06-20-10/` (không xóa file nào) |
| 6 | `[Windows]` | Sửa đường dẫn tới file đã chuyển | script tạm thay chuỗi, rồi kiểm mọi liên kết `.md` | 0 liên kết hỏng trong file hiện hành; `scripts/3_VeHinh`, `scripts/4_Slide` còn trỏ đường dẫn cũ (ghi ở `scripts/README.md`) |
| 7 | `[Windows]` | Viết lại ghi chú cá nhân | sao lưu rồi viết lại `CLAUDE.local.md` (270 → ~110 dòng) | Bản đầy đủ cũ: `docs/_cu/CLAUDE-local_lich-su_den-27-10.md` |

### 27/10/2026 — Bước 3 kiến trúc tổng thể: kiểm chứng + vẽ sơ đồ bản 1

| # | Nơi | Thao tác | Lệnh | Kết quả |
|---|---|---|---|---|
| 1 | `[Windows]` | Tải mã nguồn Frappe HR **chỉ để đọc** (như `repo/erpnext`, `repo/frappe`) | `git clone --depth 1 --branch version-16 https://github.com/frappe/hrms.git repo/hrms` | Commit 5c72c06 (22/10/2026). Không sửa gì; xóa thư mục là gỡ |
| 2 | `[Windows]` | Kiểm ERPNext, Frappe HR, Frappe (đọc file) | `ls`, `grep`, đọc `.json` DocType | Kết quả: `docs/2-kien-truc-tong-the/KienTruc_TongThe.md` mục 5.2 |
| 3 | `[Windows]` | Vẽ sơ đồ tổng thể bản 1 | `python -X utf8 ve_sodo_tongthe.py` (trong `scripts/3_VeHinh/`; ảnh PNG chụp bằng Edge chạy ẩn) | `docs/2-kien-truc-tong-the/hinh/SoDo_TongThe.{svg,drawio,png}` |

## 13/11/2026 — Kiểm repo và ERPNext đang chạy có bị tùy biến không (chỉ đọc, không ghi DB)

| # | Nơi | Thao tác | Lệnh | Kết quả |
|---|---|---|---|---|
| 1 | `[Git]` | Kiểm 4 repo có bị sửa | `git status --short --ignored`, `git ls-files -v` (cờ skip/assume), `git describe` | `erpnext` v16.35.0, `hrms` v16.52.0, `frappe`, `frappe_docker`: **0 file sửa**, 0 cờ ẩn |
| 2 | `[Docker]` | Bật lại ERPNext | Mở Docker Desktop → `docker compose -f pwd.yml up -d` | Site `frontend` chạy; app cài: `frappe 16.35.0`, `erpnext 16.35.0` (**chưa cài Frappe HR**) |
| 3 | `[Docker]` | Đếm tùy biến trong CSDL (chỉ `SELECT`) | `bench --site frontend mariadb` | Custom Field 12 · Property Setter 181 · DocType tự tạo 0 · Server/Client Script 0 · Workflow 0 · Custom DocPerm 0 · báo cáo tự tạo 0 |
| 4 | `[Docker]` | Xem nguồn gốc 12 Custom Field + 181 Property Setter | `SELECT … creation, owner, is_system_generated` | Tất cả tạo **27/09 15:08–15:09** (lúc cài app) và **16:40** (lúc Setup Wizard tạo Company); Property Setter đều `is_system_generated = 1` → **do hệ thống sinh, không ai cấu hình tay** |
| 5 | `[Docker]` | So mã `apps/erpnext` trong container với `repo/erpnext` | `md5sum` trong container → `scripts/1_ERPNext/so_ma_container_voi_repo.py` | 4.407 file trùng tên: **0 file khác nội dung**; 40 file chỉ có trong container = JS đã đóng gói (`public/dist`, `public/banking/assets`) — sinh khi build image |

## 16/11/2026 — Sao lưu và xóa site `frontend` (dựng 27/09) để tự tay dựng lại từ đầu (Lập quyết)

| # | Nơi | Thao tác | Lệnh | Kết quả / cách khôi phục |
|---|---|---|---|---|
| 1 | `[Docker]` | Sao lưu site `frontend` kèm tệp | `bench --site frontend backup --with-files` → `docker cp` | `Project/saoluu/2026-11-16_site-frontend/`: CSDL `.sql.gz` (976 KiB, `gzip -t` OK), 2 file `.tar` tệp, `site_config_backup.json` (**có mật khẩu CSDL — không chép ra ngoài**) |
| 2 | `[Docker]` | Xóa toàn bộ container + volume | `docker compose -f pwd.yml down -v` | Mất site `frontend` (dữ liệu 27/09: 10 Item, 3 BOM, đơn 100 tủ). Image giữ nguyên. **Khôi phục:** tạo site mới rồi `bench --site <site> restore <file .sql.gz> --with-public-files … --with-private-files …` |
| 3 | `[Docker]` | Bật lại, **không** chạy dịch vụ `create-site` | `docker compose -f pwd.yml up -d backend configurator db frontend queue-long queue-short redis-queue redis-cache scheduler websocket` | Bench `/home/frappe/frappe-bench`: `apps/` = `erpnext`, `frappe`; `sites/` **chưa có site nào** |

## 04/12/2026 — Môi trường dev + dữ liệu nền

| # | Nơi | Thao tác | Lệnh / API | Thay đổi gì → dữ liệu ở đâu |
|---|---|---|---|---|
| 1 | `[Git]` | Tạo nhánh | `git switch -c feat/mvp-moi-truong` (từ `main`) | Nhánh mới; không đụng `main` |
| 2 | `[Docker]` | Bật Docker Desktop, kéo image | `docker pull frappe/bench:latest mariadb:11.8 redis:alpine` | Python 3.14.10, Node 24.23, bench 5.31.1 trong image. Bộ `pwd.yml` cũ (cổng 8080) **không đụng** (người điều phối đã `stop`) |
| 3 | `[Docker]` | Dựng stack dev | `docker compose up -d` (trong `dev/`) | 4 container `ckklt-dev-*`; volume `ckklt-dev_bench-data`, `ckklt-dev_mariadb-data`; cổng 8100 / 9100; giới hạn RAM: bench 4 GB, MariaDB 1 GB, Redis 128 MB x2 |
| 4 | `[Container]` | Dựng bench | `bench init --frappe-branch v16.35.0`, `bench get-app --branch v16.35.0 erpnext` | `/home/frappe/bench-vol/frappe-bench` (trong volume): Frappe và ERPNext cùng 16.35.0 |
| 5 | `[Container]` | Tạo app | `bench new-app ckklt --no-git` → chép vào bind mount, thay bằng symlink, `pip install -e` | Mã ở `Project/apps/ckklt/` (không `.git` lồng); lần đầu `cp -a` lỗi quyền trên bind mount Windows → sửa script dùng `cp -r` (không giữ thời gian), chuyển tay lần này |
| 6 | `[Container]` | Tạo site, cài app | `bench new-site ckklt.localhost`, `install-app erpnext`, `install-app ckklt`, `set-config developer_mode 1`, `bench use` | Site `ckklt.localhost` trong volume bench-data; CSDL trong volume mariadb-data |
| 7 | `[API]` | Setup Wizard | `chay_setup_wizard.py` → `setup_complete` | Company "Cơ khí Kim loại tấm" (CKKLT, VND, Vietnam, năm tài chính 2026) |
| 8 | `[API]` | Nạp dữ liệu nền lần 1 | `nap_du_lieu.py` | Dừng ở Workstation đầu tiên có ca 2: `OverlapError` (khung 16:30 liền kề) → đã tạo UOM, Item Group, Warehouse, Item, Holiday List, Workstation Operating Component, Workstation "Cắt thủy lực" |
| 9 | `[API]` | Sửa khung giờ và chạy lại | `nap_du_lieu.py` (idempotent) | Đủ: 22 Item, 10 Workstation (có Workstation Cost), 11 Operation, 3 BOM (đã Submit), 7 Item Price (Price List "Niêm yết"), 3 Customer Group lẻ/đại lý/dự án, 3 Customer, 4 Supplier |
| 10 | `[API]` | Kiểm BOM (chỉ đọc) | `kiem_tra_bom.py` | 100 tủ 6N → 600 CANH-01; thép 22,573 kg/tủ; total_cost 6N = 1.487.544 đ |
| 11 | `[Container]` | Thử xuất fixtures | `bench --site ckklt.localhost export-fixtures --app ckklt` | Tạo 9 file trống trong `apps/ckklt/ckklt/fixtures/` (chưa có cấu hình nghiệp vụ để xuất) |

Khôi phục: dữ liệu chỉ nằm trong 2 volume Docker; chưa có bản sao lưu (site mới, nạp lại được bằng `setup.ps1` / `nap_du_lieu.py`). Không dùng `down -v`.

## 04/12/2026 (buổi chiều; yêu cầu ghi mục 05/12 nhưng ngày máy là 04/12) — Cấu hình và chạy luồng MVP "đơn gấp 100 tủ 6N"

Nhánh `feat/mvp-luong-don-gap`. Mọi lệnh API chạy từ `scripts/1_ERPNext/` với `ERP_URL=http://localhost:8100`, `ERP_PASSWORD` (Administrator), `CKKLT_USER_PASSWORD` (user mẫu) lấy từ `dev/.env`.

| # | Nơi | Thao tác | Lệnh / API | Thay đổi gì → dữ liệu ở đâu |
|---|---|---|---|---|
| 1 | `[Docker]` | Bật container | `dev\bat.ps1` | 4 container `ckklt-dev-*` chạy; ping `200` |
| 2 | `[Git]` | Tạo nhánh | `git checkout -b feat/mvp-luong-don-gap` (từ `main`) | Nhánh mới |
| 3 | `[Windows]` | Thêm mật khẩu user mẫu | Thêm dòng `USER_MAU_PASSWORD` (ngẫu nhiên) vào `dev/.env` | Chỉ ở `dev/.env` (không commit) |
| 4 | `[Windows]` | Viết mã app | Tạo `apps/ckklt/ckklt/{gia_thanh,bao_gia,kho,san_xuat}.py`, `public/js/quotation.js`, sửa `hooks.py` | `doc_events` Quotation/Item/BOM/Stock Entry/Work Order, `doctype_js`, `scheduler_events`; bind mount nên container thấy ngay; kiểm `bench console` → `frappe.get_hooks('doc_events')` |
| 5 | `[API]` | Cấu hình | `python -X utf8 cau_hinh_ckklt.py` | 22 Custom Field (Item 6, Quotation 14, Sales Invoice 2) · Role `CKKLT Kế toán giá thành` · 3 Pricing Rule (PRLE-0001…0003) + `default_price_list` 3 Customer Group · mẫu thuế `CKKLT VAT 10% - CKKLT` · Item `PHU-PHI-DON-GAP`, `DV-XE-THUE`, `DV-CUOC-THEP` · Supplier "Hãng xe thuê (mẫu)" · Activity Type "Tăng ca xưởng" (100.000 đ/giờ, Giả định) · Workflow `CKKLT Duyệt báo giá đơn gấp` (3 trạng thái, 4 hành động) · 5 User mẫu · 2 Report (Xuất Excel cho MISA, Lãi đơn). Lần chạy sau thêm: kho mặc định trên Company; tài khoản `Expenses Included In Valuation` cho 6 Workstation Operating Component |
| 6 | `[API]` | Giá thành đầy đủ | `python -X utf8 cap_nhat_gia_thanh.py` | `Item LOCKER-6N`: `ckklt_phu_phi_ngoai_sx` = 248.357, `ckklt_phu_phi_cong_suat` = 203.629 → `ckklt_gia_thanh_day_du` = 1.939.530 (BOM 1.487.544) |
| 7 | `[API]` | Thử tạo Quotation bằng REST | `POST /api/resource/Quotation` | Rate = 0 (REST không điền giá) → xóa nháp `SAL-QTN-2026-00001` (thử), đổi script gọi `get_item_details` trước. Số báo giá `…00001` được dùng lại cho báo giá thật ở bước 9 |
| 8 | `[API]` | Chạy luồng lần 1 | `python -X utf8 chay_luong_mvp.py` | Lỗi lần lượt: thiếu kho dở dang trên Company; Production Plan chưa có `mr_items` (cần gọi `get_items_for_material_requests`); PO phải mang `project`; ánh xạ nhà cung cấp theo nhóm vật tư; lần chạy đầu của bước sản xuất ra giá trị tủ 7,5 triệu vì script cũ kéo dài giờ Job Card theo giờ đồng hồ và ghi chi phí máy sai (xem BAO-CAO-LuongMVP.md mục "Lỗi gặp") |
| 9 | `[API]` | Hủy chứng từ của lần chạy lỗi | `python -X utf8 don_dep_mvp.py` | Hủy (docstatus 2) và xóa được Job Card; **không xóa được** Stock Entry, Work Order, Purchase Receipt/Order, Material Request, Production Plan, Sales Order, Sales Invoice, Delivery Note, Payment Entry, Purchase Invoice vì còn liên kết với GL Entry / Stock Ledger Entry → vẫn nằm trong danh sách ở trạng thái **Cancelled** (SAL-ORD-…00001, MFG-PP-…00001, MFG-WO-…00003–00005, MAT-STE-…00001–00006, MAT-DN-…00001, ACC-SINV-…00001, ACC-PAY-…00001, ACC-PINV-…00001, PUR-ORD-…00001–00004, MAT-PRE-…00001–00004, MAT-MR-…00001). Tồn kho về 0 (kiểm `Bin`) |
| 10 | `[API]` | Chạy luồng lần 2 (đúng) | `python -X utf8 chay_luong_mvp.py` | Báo giá `SAL-QTN-2026-00001` (đơn gấp, đã duyệt) và `SAL-QTN-2026-00002` (đơn thường, đối chứng) · `PROJ-0001` · `SAL-ORD-2026-00002` · `MFG-PP-2026-00002` · `MAT-MR-2026-00002` · `PUR-ORD-2026-00005…00008` · `MAT-PRE-2026-00005…00008` · `MFG-WO-2026-00006` (6N), `…00007` (THAN-01), `…00008` (CANH-01) · 13 Job Card · `MAT-DN-2026-00002` · `ACC-SINV-2026-00002` · `ACC-PAY-2026-00002` · `ACC-PINV-2026-00002` (xe thuê 6,5 tr) · `TS-2026-00001` (tăng ca 41 giờ). Chạy lại lần 3 với cùng `_trang_thai_mvp.json`: mọi bước báo "đã có", không tạo thêm (kiểm idempotent) |
| 11 | `[API]` | Kiểm báo cáo bằng user thật | `frappe.desk.query_report.run` với `ketoan@` và `giamdoc@` | Cả hai chạy được `Lãi đơn`; `ketoan@` chạy được báo cáo MISA (2 dòng) |
| 12 | `[Container]` | Xuất fixtures | `bench --site ckklt.localhost export-fixtures --app ckklt` | `custom_field.json` 22, `workflow.json` 1, `workflow_state.json` 3, `workflow_action_master.json` 4, `role.json` 1, `report.json` 2 (báo cáo chuẩn trong app: không có) |
| 13 | `[Git]` | Commit | 6 commit trên nhánh (xem `git log`) | Đẩy lên `origin/feat/mvp-luong-don-gap` |

Khôi phục: dữ liệu nằm trong 2 volume Docker (chưa sao lưu). Muốn làm lại đơn: `don_dep_mvp.py` hủy chứng từ (giữ báo giá + `PROJ-0001`) rồi `chay_luong_mvp.py`; muốn đơn mới hoàn toàn: `chay_luong_mvp.py --moi`. Không dùng `down -v`.

## 09/12/2026 — Triển khai K1 (Bán hàng và công nợ khách)

Nhánh `feat/trien-khai-k1-k2`. Chạy từ `scripts/1_ERPNext/trien_khai/` (mật khẩu đọc từ `dev/.env` trong script, không ghi ra). Đã sao lưu site trước khi bắt đầu (do Claude chính). Chi tiết kết quả: `docs/3-module/K1-ban-hang/trien-khai.md`.

| # | Nơi | Thao tác | Lệnh / API | Thay đổi gì → dữ liệu ở đâu |
|---|---|---|---|---|
| 1 | `[API]` | Cấu hình đi vào fixtures | `python -X utf8 scripts/1_ERPNext/trien_khai/k1_cau_hinh.py` | 6 Custom Field (Sales Order 4, Warranty Claim 2) · Workflow "CKKLT Xuất hàng" + 4 Workflow State + 5 Workflow Action Master · 9 Custom DocPerm (Delivery Note 7 gồm bản chép quyền chuẩn, Warranty Claim 2) · 3 Notification · Property Setter `Sales Invoice-allocate_advances_automatically-default` · Workflow báo giá: hành động "Duyệt (đơn thường)" → "Gửi khách". Chỉ nằm trên site, chờ `export-fixtures` |
| 2 | `[API]` | Dọn cấu hình thừa | `DELETE /api/resource/Workflow Action Master/CKKLT Duyệt (đơn thường)`; `PUT Custom Field Delivery Note-workflow_state` và `Quotation-workflow_state` | Xóa 1 hành động không còn dùng; gán `module` = CKKLT cho 2 trường `workflow_state` (để fixtures xuất) |
| 3 | `[Windows]` | Viết mã app | Tạo `apps/ckklt/ckklt/du_an.py`; thêm 1 dòng `"Sales Order": {"on_submit": ...}` vào `doc_events` của `hooks.py` | Hook tự mở `Project` khi Submit đơn dự án / đơn gấp |
| 4 | `[API]` | Dữ liệu không vào fixtures | `python -X utf8 scripts/1_ERPNext/trien_khai/k1_du_lieu.py` | `Accounts Settings.credit_controller` = Sales Master Manager · `Stock Settings` giữ hàng (3 cờ) · 3 Payment Term, 2 Payment Terms Template · Pricing Rule lẻ `min_qty` 5 · `valid_from` của 8 Item Price Niêm yết và 3 Pricing Rule lùi về 01/10/2026 · Customer "Đại lý E" (hạn mức 100.000.000), "Trường THPT B" · hóa đơn nền `ACC-SINV-2026-00004` (42.710.976) |
| 5 | `[API]` | Sai sót: hóa đơn nền lần 1 thiếu thuế | `POST frappe.client.cancel` `ACC-SINV-2026-00003` | Hủy (docstatus 2) hóa đơn tổng 38.828.160; làm lại thành `…00004` có VAT. Khôi phục: không cần |
| 6 | `[API]` | Nghiệm thu 3 kịch bản bằng user thật | `python -X utf8 scripts/1_ERPNext/trien_khai/k1_nghiem_thu.py` | Nhập tồn thử `MAT-STE-2026-00013` (300 `LOCKER-6N`) · Kịch bản A: `SAL-QTN-2026-00004`, `SAL-ORD-2026-00003`, `ACC-PAY-2026-00003`, `PROJ-0002` · B: `SAL-QTN-2026-00005`, `SAL-ORD-2026-00004`, `MAT-DN-2026-00003`, `ACC-SINV-2026-00005`; đơn thử `SAL-ORD-2026-00005` (Submit rồi hủy) · C: `SAL-ORD-2026-00006`, `ACC-PAY-2026-00004`, `MAT-DN-2026-00004/5`, `ACC-SINV-2026-00006`, `ACC-PAY-2026-00005`, `PROJ-0003` · bảo hành `SER-WRN-2026-00001` · khách "Bệnh viện D". Kết quả 40/40 khớp → `k1_nghiem_thu_ket_qua.json` |
| 7 | `[API]` | Sai sót: báo giá giá 0 | `POST frappe.client.cancel` `SAL-QTN-2026-00003` | Lần chạy đầu `Item Price` còn hiệu lực từ 04/12 nên báo giá tháng 11 ra giá 0 và đã được duyệt; hủy, sửa `valid_from` (bước 4), chạy lại ra `SAL-QTN-2026-00004`. Chứng từ hủy vẫn nằm trong hệ thống |
| 8 | `[API]` | Sửa kịch bản cũ theo tên hành động mới | Sửa `cau_hinh_ckklt.py`, `chay_luong_mvp.py` | "CKKLT Duyệt (đơn thường)" → "CKKLT Gửi khách" |

Khôi phục: dữ liệu nằm trong volume Docker; trạng thái chạy nghiệm thu ở `scripts/1_ERPNext/trien_khai/k1_nghiem_thu_trang_thai.json` (đã đưa vào `.gitignore`). Dựng lại từ site sạch: `cau_hinh_ckklt.py` → `k1_cau_hinh.py` → `k1_du_lieu.py` → `k1_nghiem_thu.py`. Không dùng `down -v`.

## 09/12/2026 — Triển khai K2 (Kế hoạch và sản xuất)

Nhánh `feat/trien-khai-k1-k2`. Chạy từ `scripts/1_ERPNext/trien_khai/` (mật khẩu đọc từ `dev/.env` trong script, không ghi ra). Chi tiết kết quả: `docs/3-module/K2-ke-hoach-san-xuat/trien-khai.md`.

| # | Nơi | Thao tác | Lệnh / API | Thay đổi gì → dữ liệu ở đâu |
|---|---|---|---|---|
| 1 | `[Windows]` | Bỏ hai hook gắn dự án cho lệnh | Sửa `apps/ckklt/ckklt/hooks.py` (gỡ `Stock Entry.validate`, `Work Order.validate`), `git rm` `kho.py` | Lệnh cụm và phiếu lĩnh không còn tự gắn `project` (K7: lãi thực lấy vật tư qua giá vốn xuất kho) |
| 2 | `[API]` | Giờ làm việc trạm theo giờ hiệu dụng | `python -X utf8 scripts/1_ERPNext/trien_khai/k2_du_lieu.py` | 10 `Workstation`: một khung 07:30 → 14:01 (391 phút), trạm có ca 2 đến 18:24:30 (654,5 phút) |
| 3 | `[API]` | Chia lô theo ngày, công đoạn sửa, thiết lập sản xuất | cùng script | 10 `Operation` bật `create_job_card_based_on_batch_size` · mới `Operation` "Mài và sơn lại" · `Manufacturing Settings` (30 ngày, không tăng ca tự xếp, không bắt giờ) · `Company.default_operating_cost_account` · `Property Setter` `Work Order.update_consumed_material_cost_in_project` = 0 |
| 4 | `[API]` | Vật tư và BOM cho K2 | cùng script | Item `NVL-SUOTTREO`, `THAN-02…06`, `CANH-02…06` · BOM mới: 4N, 3N, 6V, 1T, 2K (3 cấp, phút nhân lô) · BOM 6N bản `BOM-*-002` có lô (giá thành 1.487.544, không đổi) |
| 5 | `[API]` | Vai trò, quyền, user | cùng script | Role "CKKLT Tổ trưởng" · Custom DocPerm Job Card / Work Order / Workstation / Downtime Entry (hàm Permission Manager chép cả quyền chuẩn) · user `totruong@ckklt.local` |
| 6 | `[API]` | Báo cáo lưu sẵn và thông báo | cùng script | Report Builder "CKKLT Việc ngày theo trạm", "CKKLT Giao ca - việc dở" · Notification "CKKLT Kế hoạch sản xuất đã nộp" |
| 7 | `[Windows]` | Viết mã app | Tạo `apps/ckklt/ckklt/ckklt/report/ckklt_tủ_thiếu_cho_đơn/`, `.../ckklt_năng_lực_còn_trống_theo_tuần/`, `apps/ckklt/ckklt/san_xuat.py` (mixin), thêm `extend_doctype_class` vào `hooks.py` | 2 Script Report chuẩn; mixin xếp lịch Job Card theo giờ của lô |
| 8 | `[Container]` | Đồng bộ báo cáo chuẩn vào site | `bench --site ckklt.localhost reload-doc ckklt report <tên thư mục>` | 2 `Report` `is_standard` = Yes, module CKKLT |
| 9 | `[API]` | Sai sót: ERPNext xếp lịch mỗi Job Card theo giờ cả lệnh | Quan sát `Job Card` của `MFG-WO-2026-00010` (thân 2K 63 tủ, 6 lô) | `time_required` mỗi thẻ bằng cả lệnh (1.008 thay 176 phút), MIG xếp tới 04/12. Hủy 3 lệnh thử `MFG-WO-2026-00009…11`, thêm mixin (bước 7), tạo lại |
| 10 | `[API]` | Sai sót: tổ trưởng Submit Job Card báo 403 | `PUT Job Card` docstatus 1 bằng `totruong@` | `wo.save()` cần quyền Work Order write + submit: thêm hai quyền (script bước 5) |
| 11 | `[API]` | Sai sót: nhập kho Manufacture báo "Account is required" | Submit `Stock Entry` Manufacture thân 6N | Thẻ không ghi giờ → dòng chi phí định mức cần tài khoản: đặt `Company.default_operating_cost_account` (script bước 3) |
| 12 | `[API]` | Nghiệm thu 3 kịch bản + kiểm phụ bằng user thật | `K2_KHO_THU="Kho thử K2 lần 4"; python -X utf8 scripts/1_ERPNext/trien_khai/k2_nghiem_thu.py` | 52 mục, 51 khớp, 1 lệch có chủ ý (phôi 22,2 kg vs 22,573 kg). Kho `Kho thử K2 lần 4`; tồn đầu `MAT-STE-2026-00038`; đơn `SAL-ORD-2026-00019…21`; kế hoạch `MFG-PP-2026-00037…44`; lệnh `MFG-WO-2026-00036…42`; phiếu `MAT-STE-2026-00039…46`; `DT-00001/2`; nhân viên thử "Thợ máy chấn (K2 thử)" |
| 13 | `[API]` | Dọn chứng từ thử các đợt trước | `frappe.client.cancel` các kế hoạch, lệnh, đơn của đợt 1–3 không có phiếu kho; xóa 3 kế hoạch nháp | Hủy (docstatus 2). **Không hủy được** phiếu kho, lệnh có phiếu kho và vật tư thử của đợt 1–3 (`NegativeStockError` do phiếu MVP sau đó dùng chung kho dở dang): còn lại ở kho "Kho thử K2", "Kho thử K2 lần 2", "Kho thử K2 lần 3", không ảnh hưởng "Kho thành phẩm" của K1 |
| 14 | `[API]` | Dựng kho demo cho màn hình chụp | `python -X utf8 scripts/1_ERPNext/trien_khai/k2_nghiem_thu.py demo` | Kho "Kho thử K2 demo": tồn đầu `MAT-STE-2026-00047`, `SAL-ORD-2026-00022/23`; kế hoạch demo đã hủy sau khi thử (lệnh `demo` lập lại khi cần) |

Khôi phục: dữ liệu ở volume Docker (đã sao lưu site trước khi làm, do Claude chính). Dựng lại từ site sạch: `nap_du_lieu.py` → `cau_hinh_ckklt.py` → `k2_du_lieu.py` → `k2_nghiem_thu.py`; sau khi Claude chính xuất fixtures thì `bench migrate` đưa phần cấu hình vào. Trạng thái nghiệm thu: `k2_nghiem_thu_trang_thai.json` (đã đưa vào `.gitignore`).

## 09/12/2026 — Triển khai K4 (Mua hàng và công nợ nhà cung cấp)

Nhánh `feat/trien-khai-k4-k3-k7`. Chạy từ `scripts/1_ERPNext/trien_khai/` (mật khẩu đọc từ `dev/.env` trong script, không ghi ra). Đã sao lưu site trước khi bắt đầu (do Claude chính). Chi tiết kết quả: `docs/3-module/K4-mua-hang/trien-khai.md`.

| # | Nơi | Thao tác | Lệnh / API | Thay đổi gì → dữ liệu ở đâu |
|---|---|---|---|---|
| 1 | `[API]` | Cấu hình đi vào fixtures | `python -X utf8 scripts/1_ERPNext/trien_khai/k4_cau_hinh.py` | Workflow "CKKLT Duyệt NCC mới" (Supplier) và "CKKLT Duyệt đơn mua" (Purchase Order) + 7 Workflow State + 7 Workflow Action Master · 2 Custom Field `workflow_state` (gán module CKKLT) · 2 Notification · 4 Property Setter (số đơn mua, `Supplier.disabled` mặc định 1 và permlevel 1) · Custom DocPerm: Supplier (Purchase User create, write; Purchase Manager mức 1), Purchase Order (Purchase User tắt submit), Account, Cost Center, Purchase Taxes and Charges Template (Stock User read) · Print Format "CKKLT 05-TT Đề nghị thanh toán". Chỉ nằm trên site, chờ `export-fixtures` |
| 2 | `[API]` | Dữ liệu và cài đặt không vào fixtures | `python -X utf8 scripts/1_ERPNext/trien_khai/k4_du_lieu.py` | Buying Settings (`po_required`, `pr_required` = Yes) · Stock Settings (`over_delivery_receipt_allowance` 1) · Accounts Settings (`check_supplier_invoice_uniqueness` 1, `over_billing_allowance` 1) · Payment Term / Template "Nợ 11 ngày" · NCC "NCC Thép tấm A", "NCC Phụ kiện B" · cờ không cần đơn mua cho "Hãng xe thuê (mẫu)" · Purchase Taxes and Charges Template "CKKLT VAT 10% mua - CKKLT" mặc định · 14 Item Price "Standard Buying" `valid_from` về 01/10/2026 · vai trò user mẫu: `ketoan@` + Purchase User; `giamdoc@` + Purchase Manager, Stock Manager; `kho@` bỏ Purchase User, Stock Manager, thêm Item Manager, Delivery User |
| 3 | `[Windows]` | Sửa kịch bản MVP theo "Phải đổi so với MVP" | Sửa `scripts/1_ERPNext/chay_luong_mvp.py` | Bỏ `project` ở dòng đơn mua và phiếu nhập; xe thuê thực 6.500.000 → 6.000.000 (bỏ dòng cước 500.000). Dữ liệu MVP trên site không đổi |
| 4 | `[API]` | Nghiệm thu 2 kịch bản + kiểm phụ bằng user thật | `python -X utf8 scripts/1_ERPNext/trien_khai/k4_nghiem_thu.py` | Kết quả 59/59 khớp → `k4_nghiem_thu_ket_qua.json`. Thay K3: `MAT-STE-2026-00048` (nhập 6.000 kg thép 25/10), `…49`, `…50` (xuất 2.489 và 3.206 kg 28/10, 30/10). A: `MAT-MR-2026-00003`, `DH-26-1209-02`, `MAT-PRE-2026-00009`, `ACC-PINV-2026-00003` (`HD-A-0441`), `ACC-PAY-2026-00006`. B: `MAT-MR-2026-00004`, `DH-26-1209-03`, `MAT-PRE-2026-00010`, `ACC-PINV-2026-00004` (`HD-A-0460`), `ACC-PINV-2026-00005` (xe thuê `HD-X-0231`, `PROJ-0002`). NCC thử "NCC thử K4 (xóa được)", "NCC thử K4 ép duyệt (xóa được)" |
| 5 | `[API]` | Sai sót: đơn thử đầu thiếu VAT | `POST frappe.client.cancel` `DH-26-1209-01` | Tạo đơn qua REST không có mẫu thuế (form tự điền, REST không); hủy (docstatus 2), script điền mẫu thuế như form. Khôi phục: không cần |
| 6 | `[API]` | Sai sót: Purchase User Submit được đơn qua REST | `cancel` rồi `delete` đơn thử `DH-26-1209-02` (lần 1) | Workflow không chặn Submit qua REST; thêm Custom DocPerm tắt submit (bước 1), chạy lại. Đơn xóa là đơn thử, không có phiếu nhập |
| 7 | `[API]` | Sai sót: thủ kho lập phiếu nhập báo PermissionError | `POST Purchase Receipt` bằng `kho@` | Stock User không đọc `Account`; thêm 3 Custom DocPerm read (bước 1) |
| 8 | `[API]` | Dọn NCC thử để chạy lại đủ mục kiểm phụ | `frappe.client.delete` 2 NCC thử | Tạo lại cùng tên trong lần chạy sau |

Khôi phục: dữ liệu nằm trong volume Docker; trạng thái chạy nghiệm thu ở `scripts/1_ERPNext/trien_khai/k4_nghiem_thu_trang_thai.json` (đã đưa vào `.gitignore`). Dựng lại từ site sạch: `k1_cau_hinh.py` → `k4_cau_hinh.py` → `k4_du_lieu.py` → `k4_nghiem_thu.py` (cần `PROJ-0002` do `k1_nghiem_thu.py` tạo). Không dùng `down -v`.

## 09/12/2026 — Triển khai K7 (Sản phẩm, giá thành và lãi đơn)

Nhánh `feat/trien-khai-k4-k3-k7`. Chạy từ `scripts/1_ERPNext/trien_khai/` (mật khẩu đọc từ `dev/.env` trong script, không ghi ra). Chi tiết kết quả: `docs/3-module/K7-san-pham-gia-thanh-lai/trien-khai.md`.

| # | Nơi | Thao tác | Lệnh / API | Thay đổi gì → dữ liệu ở đâu |
|---|---|---|---|---|
| 1 | `[API]` | Cấu hình đi vào fixtures | `python -X utf8 scripts/1_ERPNext/trien_khai/k7_cau_hinh.py` | 4 Custom Field trên `Item` (quy cách) · Custom DocPerm `BOM` (3 dòng; `Manufacturing User` bỏ Gửi, Hủy), `BOM Update Tool` (2), `BOM Update Log` (3) · Notification "CKKLT Định mức mới có hiệu lực" · Query Report "CKKLT Giá thành 7 mẫu", "CKKLT Giá và lãi theo kênh" (module CKKLT) |
| 2 | `[API]` | Dữ liệu không vào fixtures | `python -X utf8 scripts/1_ERPNext/trien_khai/k7_du_lieu.py` | `Item` `THAN-07`, `CANH-07`; BOM `BOM-CANH-07-001`, `BOM-THAN-07-001`, `BOM-LOCKER-1K-001` (1K mặc định) · quy cách và 2 phụ phí của 7 mẫu (giá thành đầy đủ 6N 1.939.530, 4N 1.631.950, 3N 1.477.207, 6V 2.018.896, 1T 1.125.947, 2K 1.511.180, 1K 1.336.780) |
| 3 | `[Windows]` | Viết mã app, sửa script cũ | Tạo `apps/ckklt/ckklt/ckklt/report/lãi_đơn/` (`__init__.py`, `.js`, `.json`, `.py`); sửa `scripts/1_ERPNext/cau_hinh_ckklt.py` (bỏ `SQL_LAI_DON`), `apps/ckklt/ckklt/fixtures/report.json` (gỡ mục "Lãi đơn" Query) | Script Report "Lãi đơn" thay Query Report cũ; hai chỗ cũ không còn tạo báo cáo cùng tên |
| 4 | `[Container]` | Đồng bộ báo cáo chuẩn vào site | `bench --site ckklt.localhost reload-doc ckklt report 'lãi_đơn'` | `Report` "Lãi đơn" thành Script Report, `is_standard` Yes (cùng tên, không tạo bản ghi mới) |
| 5 | `[API]` | Nghiệm thu bằng user thật | `python -X utf8 scripts/1_ERPNext/trien_khai/k7_nghiem_thu.py` | Kết quả → `k7_nghiem_thu_ket_qua.json` (số khớp ở `trien-khai.md` mục 3). Chứng từ: báo giá `SAL-QTN-2026-00008…00010` · phiếu giao `MAT-DN-2026-00007` · hóa đơn bán `ACC-SINV-2026-00007` · hóa đơn mua xe `ACC-PINV-2026-00009` · chấm giờ `TS-2026-00002`, `TS-2026-00004` (`Activity Type` "Tăng ca xưởng 76k (K7 thử)") · phiếu xuất `MAT-STE-2026-00051` · BOM thử `BOM-CANH-07-002`, `…003` (đã hủy) · `BOM-UPDT-LOG-00001` |
| 6 | `[API]` | Sai sót: phiếu giao giao thừa dòng phụ phí | `frappe.client.cancel` `MAT-DN-2026-00006` rồi lập lại `MAT-DN-2026-00007` | Script đặt số lượng 80 cho mọi dòng (có cả dòng dịch vụ `PHU-PHI-DON-GAP`); sửa script lọc dòng tủ. Khôi phục: không cần (phiếu thử, đã hủy) |
| 7 | `[API]` | Sai sót: xe thuê tính hai lần | `frappe.client.cancel` `ACC-PINV-2026-00006`, `…00007` | K4 đã tạo `ACC-PINV-2026-00005` (2 × 3.000.000) cho Đơn 3; sửa script dùng chứng từ K4, chỉ bù khi thiếu |
| 8 | `[API]` | Sai sót: minh họa B2 chạy trước khi đo B | `frappe.client.cancel` `ACC-PINV-2026-00008`, `TS-2026-00003`, rồi chạy lại | Đo B sạch (lãi thực 15.624.800) rồi mới thêm B2 (`ACC-PINV-2026-00009`, `TS-2026-00004`); sửa script lưu kết quả B và D1 vào trạng thái để chạy lại không lệch |
| 9 | `[API]` | Cập nhật giá thành hàng loạt bằng `ketoan@` | `erpnext.manufacturing.doctype.bom_update_tool.bom_update_tool.enqueue_update_cost` | `BOM-UPDT-LOG-00001` (Update Cost) chạy nền 2 tầng × cron 15 phút (20:26 → 20:48). **Sai sót:** giá thành 7 mẫu tụt 31–40% (6N 1.487.544 → 1.022.243) vì `get_valuation_rate` lấy trung bình `Bin` mọi kho, lúc đó Bin thép lệch và Repost Item Valuation đang chờ; `Item.ckklt_gia_thanh_*` tụt theo sau `cap_nhat_tat_ca` |
| 10 | `[Container]` | Dựng lại giá thành BOM về đúng số | Module tạm `ckklt.tmp_sua_gia_bom.chay` (đặt `get_valuation_rate` = `Item.valuation_rate`, `update_cost` từng BOM từ lá lên; đã xóa file) rồi `ckklt.gia_thanh.cap_nhat_tat_ca` | 7 mẫu về 1.487.544,5 · 1.254.617,7 · 1.137.820,3 · 1.532.811,3 · 845.491,0 · 1.156.518,6 · 1.022.260,5 (khớp trước khi bấm, ±0,01). Khôi phục từ sao lưu không cần |

Khôi phục: dữ liệu nằm trong volume Docker (đã sao lưu site trước khi làm, do Claude chính). Dựng lại từ site sạch: `k1_cau_hinh.py` → `k2_du_lieu.py` → `k7_cau_hinh.py` → `k7_du_lieu.py` → `k1_nghiem_thu.py` → `k4_nghiem_thu.py` → `k7_nghiem_thu.py` (cần Đơn 3 và `PROJ-0002` của K1, xe thuê của K4); báo cáo "Lãi đơn" đưa vào site bằng `bench migrate` hoặc `reload-doc`. Trạng thái chạy nghiệm thu ở `k7_nghiem_thu_trang_thai.json` (đã đưa vào `.gitignore`). Không dùng `down -v`.

## 09/12/2026 — Triển khai K3 (Kho và giao hàng)

Nhánh `feat/trien-khai-k4-k3-k7`. Chạy từ `scripts/1_ERPNext/trien_khai/` (mật khẩu đọc từ `dev/.env` trong script, không ghi ra). Chi tiết kết quả: `docs/3-module/K3-kho-giao-hang/trien-khai.md`.

| # | Nơi | Thao tác | Lệnh / API | Thay đổi gì → dữ liệu ở đâu |
|---|---|---|---|---|
| 1 | `[API]` | Cấu hình đi vào fixtures | `python -X utf8 scripts/1_ERPNext/trien_khai/k3_cau_hinh.py` | 8 Custom Field (`Item.ckklt_ma_misa`; `Vehicle` công suất ×3 + 1 Section Break; `Delivery Trip.ckklt_phi_chuyen`, `ckklt_hoa_don_xe`; `Delivery Stop.ckklt_so_luong`) · Workflow "CKKLT Kiểm kê" (Stock Reconciliation) + 4 Workflow State + 4 Workflow Action Master + Custom Field `workflow_state` (module CKKLT) · Custom DocPerm: Stock Reconciliation (Stock User create, write), Delivery Note (Sales User tắt submit), Address (Stock User read), Delivery Trip (Sales User, Accounts User read + report) · Notification "CKKLT Kiểm nghiệm không đạt" · 3 Print Format (01-VT, 02-VT, 05-VT) · 2 Query Report "CKKLT Xe còn trống", "CKKLT Chuyến xe theo đơn". Chỉ nằm trên site, chờ `export-fixtures` |
| 2 | `[API]` | Dữ liệu và cài đặt không vào fixtures | `python -X utf8 scripts/1_ERPNext/trien_khai/k3_du_lieu.py` | Stock Settings (cho lập kiểm nghiệm sau khi nhập; tắt xuất âm) · `NVL-BOTSON` 1 Thùng = 25 kg · Vehicle `XE-CONG-TY-01`, `XE-THUE-CHUNG` · 2 Driver (`HR-DRI-2026-00001`, `…00002`) · User `quandoc@` + Quality Manager; `kinhdoanh@` bỏ Stock User |
| 3 | `[API]` | Nghiệm thu 3 kịch bản bằng user thật | `python -X utf8 scripts/1_ERPNext/trien_khai/k3_nghiem_thu.py` | 50/50 khớp → `k3_nghiem_thu_ket_qua.json`. Kho thử "Kho thử K3 giao hàng - CKKLT", "Kho thử K3 kiểm kê - CKKLT"; khách thử "Khách thử K3 Đơn 1", "Khách thử K3 Đơn 3" (+ Address). KB-1: `MAT-STE-2026-00052…54` (tồn 6N thay K2), `SAL-ORD-2026-00024`, `…25`, `MAT-DN-2026-00008`, `…10`, `…11`, `MAT-DT-2026-00001…00003`, `…05`, `…06`, `…07`, `…08`. KB-2: `DH-26-1209-04`, `…05` (đơn thay K4), `MAT-PRE-2026-00011…14`, `MAT-QA-2026-00001`, `…02`. KB-3: `MAT-STE-2026-00055`, `MAT-RECO-2026-00001` |
| 4 | `[API]` | Sai sót: kinh doanh Submit được phiếu giao | `PUT docstatus = 1` bằng `kinhdoanh@` trên `MAT-DN-2026-00009` | Workflow không chặn Submit qua REST; `kinhdoanh@` còn mang Stock User. `frappe.client.cancel` chuyến `MAT-DT-2026-00004` rồi phiếu `MAT-DN-2026-00009` (docstatus 2); tắt Submit Sales User, bỏ Stock User (bước 1, 2); lập lại `MAT-DN-2026-00010`, chuyến `MAT-DT-2026-00006` |
| 5 | `[API]` | Sai sót: thủ kho lập chuyến báo PermissionError | `POST Delivery Trip` bằng `kho@` | Phiếu giao nháp không cho thủ kho sửa (Workflow K1) và Stock User không đọc Address; đổi thứ tự (xác nhận phiếu trước khi lập chuyến), thêm Custom DocPerm Address read (bước 1) |
| 6 | `[API]` | Dọn chứng từ thử | `frappe.client.delete` chuyến và phiếu giao nháp `MAT-DT-2026-00009`, `MAT-DN-2026-00012`; `cancel` đơn thử `SAL-ORD-2026-00026` | Chứng từ thử kiểm "Submit chuyến khi phiếu còn nháp bị chặn"; đơn hủy (docstatus 2) |
| 7 | `[API]` | Sửa mẫu in 05-VT | `PUT Print Format` "CKKLT 05-VT Biên bản kiểm kê" | Cột chênh lệch là chuỗi (Data), bỏ định dạng số trong mẫu (script đã sửa) |

Khôi phục: dữ liệu nằm trong volume Docker; trạng thái chạy nghiệm thu ở `scripts/1_ERPNext/trien_khai/k3_nghiem_thu_trang_thai.json` (đã đưa vào `.gitignore`). Dựng lại từ site sạch: `k1_*` → `k4_cau_hinh.py` → `k4_du_lieu.py` → `k3_cau_hinh.py` → `k3_du_lieu.py` → `k4_nghiem_thu.py` → `k3_nghiem_thu.py`. Không dùng `down -v`.

## 09/12/2026 — Sửa giá thành tụt khi cập nhật BOM

Nhánh `feat/trien-khai-k4-k3-k7`. Nguyên nhân và số đo: `docs/3-module/K7-san-pham-gia-thanh-lai/trien-khai.md` L13.

| # | Nơi | Thao tác | Lệnh / API | Thay đổi gì → dữ liệu ở đâu |
|---|---|---|---|---|
| 1 | `[Container]` | Đọc chứng cứ (chỉ đọc) | `bench console`: `Repost Item Valuation`, `Bin`, `Stock Ledger Entry`, `Scheduled Job Type`; tính thử `calculate_cost(save_updates=False)` | 12 Repost Queued (phiếu lùi ngày của K3); `Bin` thép / khóa ở "Kho nguyên vật liệu" `stock_value` 0; `repost_entries` chạy mỗi giờ; Valuation Rate làm THAN-01 vật tư 439.982 → 193.867 |
| 2 | `[API]` | Đặt giá thành chuẩn | `k7_du_lieu.py` hàm `gia_thanh_chuan` | `Item Price` `NVL-SUOTTREO` 12.000 (Standard Buying) · 2 Property Setter `BOM-rm_cost_as_per-default`, `BOM-buying_price_list-default` · 24 BOM Đã gửi: `rm_cost_as_per` = Price List, `buying_price_list` = Standard Buying. Giá thành không đổi |
| 3 | `[API]` | Bấm `BOM Update Tool` 2 lần | `enqueue_update_cost` (Administrator), đẩy tầng bằng `resume_bom_cost_update_jobs` | `BOM-UPDT-LOG-00002`, `…00003` Completed; 24 BOM không đổi; 7 mẫu giữ 6N 1.487.544,5 / 1.939.530,5 |
| 4 | `[API]` | Nghiệm thu lại | `k7_nghiem_thu.py`, `k1_nghiem_thu.py` | 71/71 và 40/40 khớp |

Khôi phục: chuyển 24 BOM về `Valuation Rate` bằng PUT `rm_cost_as_per`; xóa 2 Property Setter và Item Price `NVL-SUOTTREO`. Cần xuất fixtures `property_setter.json` (2 dòng mới) — chưa làm.

## 09/12/2026 — Triển khai K5 (Máy và bảo trì)

Nhánh `feat/trien-khai-k4-k3-k7`. Chạy từ `scripts/1_ERPNext/trien_khai/` (mật khẩu đọc từ `dev/.env` trong script, không ghi ra). Chi tiết kết quả: `docs/3-module/K5-may-bao-tri/trien-khai.md`.

| # | Nơi | Thao tác | Lệnh / API | Thay đổi gì → dữ liệu ở đâu |
|---|---|---|---|---|
| 1 | `[API]` | Cấu hình đi vào fixtures | `python -X utf8 scripts/1_ERPNext/trien_khai/k5_cau_hinh.py` | Custom Field `Asset.ckklt_tram` · Custom DocPerm `Workstation` (Accounts Manager), `Asset Repair` (Manufacturing User, Accounts User), `Asset` (Manufacturing User đọc) · 2 Query Report "CKKLT Sửa chữa theo máy", "CKKLT Bảo trì định kỳ theo máy" |
| 2 | `[API]` | Dữ liệu không vào fixtures | `python -X utf8 scripts/1_ERPNext/trien_khai/k5_du_lieu.py` | `Location`, `Item Group`, `Asset Category` "Máy sản xuất" (không khấu hao) · 10 `Item` · 15 `Asset` `ACC-ASS-2026-00001..15` (Submit) · 2 `User` `baotri1@`, `baotri2@` · `Asset Maintenance Team` · 5 `Asset Maintenance` · `Supplier` "Cửa hàng thủy lực (mẫu)" (qua Workflow K4, cờ không cần đơn mua) |
| 3 | `[API]` | Nghiệm thu 3 kịch bản bằng user thật | `python -X utf8 scripts/1_ERPNext/trien_khai/k5_nghiem_thu.py` | 56/56 khớp → `k5_nghiem_thu_ket_qua.json`. Chứng từ thử: 10 `Asset Maintenance Log` `ACC-AML-2026-00001..10`, `Asset Repair` `ACC-ASR-2026-00001`, hóa đơn mua `ACC-PINV-2026-00010`; `DT-00001/2` của K2 được sửa `remarks` |
| 4 | `[API]` | Sai sót: bảo trì không chọn được hóa đơn vào yêu cầu sửa | `PUT Asset Repair` bằng `baotri1@` kèm `invoices` → 403 | `get_unallocated_repair_cost` đòi quyền đọc `Purchase Invoice`; thêm Custom DocPerm `Asset Repair` cho Accounts User (đọc, sửa, nộp), kế toán chọn hóa đơn và nộp (lệch thiết kế L2) |
| 5 | `[API]` | Sai sót: báo cáo chuẩn "Asset Maintenance" chỉ System Manager | `query_report.run` bằng `quandoc@` | Dựng Query Report "CKKLT Bảo trì định kỳ theo máy" (lệch L6) |
| 6 | `[API]` | Kiểm không phá K2 / K7 | đọc 10 `Workstation` (giờ hiệu dụng, chi phí giờ, số máy) trước / sau; báo cáo K2 tuần 46; `k2_nghiem_thu.py` | Không đổi; báo cáo K2 vẫn đọc 680 phút; `k2_nghiem_thu.py` chạy lại chỉ phát lại kết quả đã lưu (không tính lại) |

Khôi phục: dữ liệu trong volume Docker; trạng thái chạy ở `k5_nghiem_thu_trang_thai.json` (trong `.gitignore`). Dựng lại từ site sạch: `k5_cau_hinh.py` → `k5_du_lieu.py` (sau K2, K4) → `k5_nghiem_thu.py`. Gỡ chứng từ thử: hủy `ACC-ASR-2026-00001` và hóa đơn `ACC-PINV-2026-00010` (không xóa hàng loạt). Cần xuất fixtures (Custom Field, Custom DocPerm, Report).

## 09/12/2026 — Triển khai K9 (Đồng bộ kế toán MISA)

Nhánh `feat/trien-khai-k4-k3-k7`. Chạy từ `scripts/1_ERPNext/trien_khai/`. Chi tiết: `docs/3-module/K9-dong-bo-misa/trien-khai.md`.

| # | Nơi | Thao tác | Lệnh / API | Thay đổi gì → dữ liệu ở đâu |
|---|---|---|---|---|
| 1 | `[API]` | Cấu hình đi vào fixtures | `python -X utf8 scripts/1_ERPNext/trien_khai/k9_cau_hinh.py` | 2 Custom Field `ckklt_da_xuat_misa` (`Stock Entry`, `Purchase Invoice`) · Custom DocPerm: `Stock Entry` (Accounts User đọc, ghi, Gửi, báo cáo, xuất), `Sales Invoice`, `Purchase Invoice` (bật xuất cho Accounts User, Accounts Manager) · Query Report mới "CKKLT Xuất vật tư tháng cho MISA", "CKKLT Xuất Excel cho MISA - Hóa đơn mua" · sửa "…Hóa đơn bán" (thêm bộ lọc kỳ, chống trùng) |
| 2 | `[API]` | Mã MISA thử | `python -X utf8 scripts/1_ERPNext/trien_khai/k9_du_lieu.py` | `Item.ckklt_ma_misa` = `MS-<mã vật tư>` cho 23 mặt hàng có trong chứng từ (Giả định G-K9-3); chạy lại tự bù mặt hàng mới (K5 thêm `DV-PHU-TUNG-MAY`) |
| 3 | `[API]` | Nghiệm thu bằng user thật, tải Excel thật | `python -X utf8 scripts/1_ERPNext/trien_khai/k9_nghiem_thu.py` | 46/46 khớp → `k9_nghiem_thu_ket_qua.json`; 3 file xlsx mẫu trong `docs/3-module/K9-dong-bo-misa/mau/`. Điền rồi **xóa** `ckklt_da_xuat_misa` trên 12 `Stock Entry` + 3 `Purchase Invoice` và số hóa đơn thử `K9-THU-0001` trên `ACC-SINV-2026-00007` (không để lại dấu) |
| 4 | `[API]` | Sai sót: kế toán điền ô sau Submit bị 403 | `PUT ckklt_da_xuat_misa` bằng `ketoan@` trên `Stock Entry` đã Submit | Frappe đòi quyền Gửi khi sửa ô cho phép sửa sau Submit; thêm `submit` cho Accounts User trên `Stock Entry` (xin Claude chính quyết có giữ không) |
| 5 | `[API]` | Sai sót: kỳ vọng "mọi dòng hóa đơn có phiếu giao" | Báo cáo hóa đơn bán | `ACC-SINV-2026-00006` (K1) và `…00007` (K7) lập từ Đơn bán nên không gắn phiếu giao; sửa kiểm: cột phiếu giao khớp với chứng từ |

Khôi phục: dữ liệu trong volume Docker; trạng thái chạy dở ở `k9_nghiem_thu_trang_thai.json` (trong `.gitignore`; script tự xóa ô thử còn sót ở lần chạy sau). Dựng lại từ site sạch: `k3_cau_hinh.py` (có `ckklt_ma_misa`) → `k9_cau_hinh.py` → `k9_du_lieu.py` → `k9_nghiem_thu.py`. Cần xuất fixtures (Custom Field, Custom DocPerm, Report).

## 09/12/2026 — Triển khai K8 (Báo cáo)

Nhánh `feat/trien-khai-k4-k3-k7`. Chạy từ `scripts/1_ERPNext/trien_khai/`. Chi tiết: `docs/3-module/K8-bao-cao/trien-khai.md`. K8 chỉ đọc, không ghi chứng từ.

| # | Nơi | Thao tác | Lệnh / API | Thay đổi gì → dữ liệu ở đâu |
|---|---|---|---|---|
| 1 | `[API]` | Cấu hình đi vào fixtures | `python -X utf8 scripts/1_ERPNext/trien_khai/k8_cau_hinh.py` | 10 Custom Report (bộ lọc lưu sẵn cho báo cáo có sẵn) · Query Report "CKKLT NCC giao trễ" · Report Builder "CKKLT Bảo hành" · 10 Number Card · 2 Dashboard Chart · 2 Dashboard · 3 Workspace (Họp tuần, Họp tháng, Tổng kết quý) · Custom DocPerm `Warranty Claim` / `Sales Manager` |
| 2 | `[API]` | Nghiệm thu bằng user thật | `python -X utf8 scripts/1_ERPNext/trien_khai/k8_nghiem_thu.py` | 65/65 khớp → `k8_nghiem_thu_ket_qua.json`. Chỉ đọc, không tạo chứng từ |
| 3 | `[API]` | Sai sót: Workspace gắn module CKKLT bị 403 | `get_desktop_page` bằng 4 user mẫu | Frappe chỉ cho workspace của module mà user có DocType đọc được; đặt `module` trống trên 3 Workspace |
| 4 | `[API]` | Sai sót: tuổi nợ tính từ hôm nay | `query_report.run` công nợ ngày 23/11 | Bộ lọc `age_as_on` thiếu → mặc định Today; thêm `age_as_on = Report Date` vào bộ lọc lưu sẵn; kiểm lại 23/11 khớp sổ cái |
| 5 | `[API]` | Sai sót: nhóm theo tài khoản + lọc tài khoản bị chặn; thiếu quyền đọc bảo hành | `general_ledger`; `k8_cau_hinh.py` | Đổi sang "Group by Voucher (Consolidated)"; thêm quyền đọc `Warranty Claim` cho `Sales Manager` (thẻ bảo hành báo thiếu quyền với `giamdoc@`) |
| 6 | `[API]` | Sai sót: kiểm cột giờ dừng | `downtime_analysis` | Báo cáo đã đổi phút ra giờ (680 phút → 11,33); sửa kỳ vọng, bỏ ghi chú "lỗi nhãn" viết nhầm |

Khôi phục: dữ liệu trong volume Docker; không có trạng thái dở. Dựng lại từ site sạch: `k8_cau_hinh.py` sau K1–K7 (cần các báo cáo của K2, K3, K5, K7 để gom vào Workspace). Gỡ: xóa 3 Workspace, 2 Dashboard, 2 Dashboard Chart, 10 Number Card, 12 Report CKKLT, từng cái một. Cần xuất fixtures (Report, Number Card, Dashboard, Dashboard Chart, Workspace, Custom DocPerm).

## 10/12/2026 — Cài Frappe HR và triển khai K6 (Nhân sự – chấm công – lương)

Nhánh `feat/trien-khai-k4-k3-k7`. Chạy từ `scripts/1_ERPNext/trien_khai/` (mật khẩu đọc từ `dev/.env`, không ghi ra). Chi tiết: `docs/3-module/K6-nhan-su/trien-khai.md`. **Trước khi cài hrms đã có bản sao lưu site** lúc 08:44 ngày 10/12: `_luu-tru\saoluu-site-2026-12-10-truoc-k6\` (không sao lưu lại).

| # | Nơi | Thao tác | Lệnh / API | Thay đổi gì → dữ liệu ở đâu |
|---|---|---|---|---|
| 1 | `[Docker]` | Tải app Frappe HR vào bench | `bench get-app --branch v16.52.0 hrms https://github.com/frappe/hrms` (lần đầu) | Thư mục `apps/hrms` trong volume `bench-data` (bản này khai `frappe >= 16.50.0` nên **không dùng**) |
| 2 | `[Docker]` | Chuyển sang bản tương thích | `git -C apps/hrms fetch --depth 1 upstream tag v16.49.0`; `git checkout v16.49.0`; `pip install -e apps/hrms`; ghi lại `sites/apps.txt` (`frappe`, `ckklt`, `erpnext`, `hrms`) | `hrms` tag `v16.49.0` (file `__version__` ghi `16.20.1`, commit `6f5ac24`); khai `frappe >= 16.0.0`. Một lần ghi nhầm `sites/apps.txt` thành `erpnexthrms` (tệp không có xuống dòng cuối), đã sửa ngay |
| 3 | `[Docker]` | Cài lên site | `bench --site ckklt.localhost install-app hrms` | App `hrms` trong `list-apps` (frappe 16.35.0, erpnext 16.35.0, ckklt, hrms). Lần chạy nền đầu bị ngắt khi container khởi động lại, chạy lại báo "đã cài" |
| 4 | `[Docker]` | Web báo lỗi 500 `AttributeError: is_ajax` ngay sau khi cài | `docker compose restart frappe` | Tiến trình web cũ chưa nạp app mới; khởi động lại container (không mất dữ liệu) → đăng nhập được; đọc `Sales Order`, `Work Order` qua REST vẫn được |
| 5 | `[Docker]` | Bật Server Script | `bench set-config -g server_script_enabled true` | `common_site_config.json` (thêm vào `dev/container/02-tao-site.sh` để dựng lại) |
| 6 | `[Windows]` | Cập nhật dựng lại từ máy sạch | sửa `dev/container/01-dung-bench.sh` (get-app hrms v16.49.0), `02-tao-site.sh` (install-app hrms, Server Script), `dev/README.md` | Dựng máy mới có hrms sau erpnext, trước ckklt |
| 7 | `[API]` | Cấu hình đi vào fixtures | `python -X utf8 scripts/1_ERPNext/trien_khai/k6_cau_hinh.py` | HR Settings (tên = mã NV), Payroll Settings (Attendance, phiếu tăng ca); Account `Payroll Payable - CKKLT` loại Payable; user `hanhchinh@`, thêm vai trò cho `giamdoc@`, `quandoc@`; 5 Custom Field (+ `workflow_state`); 3 Server Script; 3 Shift Type; 2 Leave Type; Overtime Type; 4 Salary Component; Salary Structure; Activity Type "Tăng ca đơn hàng"; Workflow "CKKLT Duyệt tăng ca"; 2 Notification; Report "CKKLT Tăng ca lũy kế"; Custom DocPerm (Payroll Entry, Overtime Slip, Salary Slip, Additional Salary, Employee…) |
| 8 | `[Windows]` | Mã trong app | `apps/ckklt/ckklt/tang_ca.py` + `hooks.py` (`doc_events` Overtime Slip; `fixtures` thêm Server Script) | Giờ chuẩn tiền tăng ca = 8 (M1) |
| 9 | `[API]` | Dữ liệu không vào fixtures | `python -X utf8 scripts/1_ERPNext/trien_khai/k6_du_lieu.py` | Holiday List Assignment; 4 Designation; 11 `Employee` `NV-014`…`NV-034`; 3 `Salary Structure Assignment`; 11 `Leave Allocation`; `Project` thử `PROJ-0015`; 141 `Employee Checkin` (3 người, tháng 11) |
| 10 | `[API]` | Sai sót: chạy xử lý chấm công **trước** khi nhập phép, phiếu tăng ca | `Shift Type.process_auto_attendance` bằng Administrator (thử) | Máy tự đánh `Absent` cho NV-022 19/11, NV-031 20, 23, 24/11; đã hủy và xóa đúng 4 bản `Attendance` này (`HR-ATT-2026-00072`…`75`) trước khi chạy kịch bản thật |
| 11 | `[API]` | Sai sót: nhập lượt vào 07:28 cho 9 người tăng ca | `k6_nghiem_thu.py` lần đầu | Giờ thực ra 4,03 thay vì 4,0 (khác thiết kế); đã hủy và xóa `Timesheet` `TS-2026-00006`…`14`, `Attendance` `HR-ATT-2026-00078`…`86`, 18 lượt quét của 9 người, nhập lại 07:30 |
| 12 | `[API]` | Sai sót: dòng nháp thử trần tháng còn sót (lần chạy đứt giữa chừng do URL có dấu cách) | `DELETE` 10 `Shift Assignment` nháp của NV-014 (`HR-SHA-26-12-00002`…`11`) | Đã xóa; sửa script dùng URL mã hóa |
| 13 | `[API]` | Nghiệm thu 6 nhóm, user thật | `python -X utf8 scripts/1_ERPNext/trien_khai/k6_nghiem_thu.py` | **76/76 khớp** → `k6_nghiem_thu_ket_qua.json`. Chứng từ: 10 `Shift Assignment` tăng ca đã duyệt + 1 tăng ca chung (`HR-EMP-00001`, 21/11), 11 `Attendance` tăng ca, 10 `Timesheet`, `HR-LAP-2026-00001`, `Payroll Entry` `HR-PRUN-2026-00001`, 2 `Overtime Slip`, 2 `Additional Salary`, 3 `Salary Slip` đã Submit, 1 `Job Applicant` mẫu |
| 14 | `[API]` | Kiểm không phá khối khác | `k9_nghiem_thu.py` (46/46), `k8_nghiem_thu.py` (65/65), đọc `Sales Order`, `Work Order`, `Asset`, `Purchase Invoice` | Không đổi; hoàn tác file kết quả / mẫu Excel của K8, K9 (`git checkout`) vì chạy lại chỉ làm đổi ngày |

Khôi phục: dữ liệu trong volume Docker. Trở về trước K6: **chỉ khi Lập quyết định**, khôi phục bản sao lưu `_luu-tru\saoluu-site-2026-12-10-truoc-k6\` (thao tác này mất mọi thứ làm sau 08:44 ngày 10/12; không tự làm). Gỡ nhẹ: hủy từng chứng từ K6 (phiếu lương, Payroll Entry, `Shift Assignment`…) — không xóa hàng loạt. Dựng lại từ site sạch: `dev/setup.ps1` (có hrms) → `k3_cau_hinh.py` … → `k6_cau_hinh.py` → `k6_du_lieu.py` → `k6_nghiem_thu.py`. Cần xuất fixtures (Custom Field, Server Script, Workflow + State + Action Master, Notification, Report, Custom DocPerm).

## 10/12/2026 — Triển khai K9.C3 (bảng lương sang MISA)

Nhánh `feat/trien-khai-k4-k3-k7`. Sau K6. Chi tiết: `docs/3-module/K9-dong-bo-misa/trien-khai.md` mục 3.1.

| # | Nơi | Thao tác | Lệnh / API | Thay đổi gì → dữ liệu ở đâu |
|---|---|---|---|---|
| 1 | `[API]` | Cấu hình C3 | `python -X utf8 scripts/1_ERPNext/trien_khai/k9_cau_hinh.py` (hàm `c3`) | Custom Field `Salary Slip.ckklt_da_xuat_misa`; Query Report "CKKLT Xuất Excel cho MISA - Bảng lương" (Accounts Manager) |
| 2 | `[API]` | Nghiệm thu bằng `ketoan@`, tải Excel thật | `python -X utf8 scripts/1_ERPNext/trien_khai/k9_nghiem_thu_c3.py` | 13/13 khớp → `k9_nghiem_thu_c3_ket_qua.json`; `docs/3-module/K9-dong-bo-misa/mau/bang-luong-thang-11.xlsx`. Điền rồi **xóa** `ckklt_da_xuat_misa` trên 3 phiếu lương |

Khôi phục: không có trạng thái dở (script tự xóa ô thử). Cần xuất fixtures (Custom Field, Report).

## 10/12/2026 — Hoàn thiện K10 (tra cứu tài liệu xưởng bằng RAG)

Nhánh `feat/trien-khai-k4-k3-k7`. Chi tiết nghiệm thu: `docs/3-module/K10-tai-lieu-rag/trien-khai.md`; tổng hợp cho nhóm: `rag/THAY-DOI-2026-12-10.md`. **Chưa có khóa Gemini → chưa gọi Gemini lần nào.**

| # | Nơi | Làm gì | Lệnh / API | Thay đổi gì → dữ liệu ở đâu / khôi phục |
|---|---|---|---|---|
| 1 | `[Internet]` | Tìm và tải tài liệu bản gốc | `WebSearch`, `curl` (11 lần tìm kiếm + 3 lần mở trang) | 3 SDS vào `TaiLieu_MRP_Locker/05_HoaChat/`; 3 manual vào `D:\N4-HK1\Cơ sở Hệ thống thông tin\_luu-tru\tai-lieu-rag-ngoai-repo\` (ngoài repo). Không tìm được manual đột CNC, SDS epoxy-polyester |
| 2 | `[Container]` | Cài `numpy` vào bench env | `./env/bin/pip install google-genai numpy` → **sai**: `google-genai` kéo `google-auth` 2.63.4 (Frappe ghim ~=2.48). Gỡ: `pip uninstall google-genai`; đưa về `google-auth~=2.48.0`, `Pillow==13.0.0`, `python-dateutil==4.0.0` (hai bản sau là bản đang chạy từ trước, do hrms kéo lên; `pip check` vẫn báo Frappe ghim Pillow ~=12.3, dateutil ~=2.9 — tình trạng có từ trước) | Còn lại: `numpy` 2.5.5. Khôi phục: `pip uninstall numpy` |
| 3 | `[Docker]` | Chép mã RAG vào container | `docker cp rag/. ckklt-dev-frappe-1:/home/frappe/rag/` | Bản tạm (mất khi tạo lại container); lâu dài dùng mount thêm ở `dev/docker-compose.yml` (cần `docker compose up -d`) |
| 4 | `[Container]` | Áp DocType đã sửa | `bench --site ckklt.localhost migrate` (sau khi kiểm `list-apps` có hrms và không có tiến trình migrate khác) | `Tai Lieu Xuong`, `Doan Tai Lieu` có trên site lần đầu (bản `main` chưa migrate); quyền bỏ All |
| 5 | `[API]` | Thử nạp bằng vector giả 8 chiều (không có khóa) | `python nap_vao_erpnext.py` hai lần (Administrator, mật khẩu từ `dev/.env`) | Lần 1: 21 `Tai Lieu Xuong` (tải 21 tệp lên private files) + 526 `Doan Tai Lieu`; lần 2: tạo 0, sửa 0, giữ 526 |
| 6 | `[Container]` | Thử hỏi với Gemini giả (thay `_goi`) bằng `kinhdoanh@`, `totruong@`, Guest | `python` + `frappe.set_user` | Chỉ kiểm lọc vai trò và đường ống |
| 7 | `[Container]` | **Xóa 526 `Doan Tai Lieu` giả** | `frappe.db.delete("Doan Tai Lieu")` | `Doan Tai Lieu` = 0; `Tai Lieu Xuong` = 21 (tệp thật) còn lại. Nạp thật: `rag/chay_mot_phat.ps1` hoặc `python nap_vao_erpnext.py` sau `python -m rag_core.nap` |
| 8 | `[API]` | Nghiệm thu quyền | `python nghiem_thu_erpnext.py` | 10 đạt, 2 bỏ qua (thiếu khóa); không ghi dữ liệu |

Khôi phục chung: các `Tai Lieu Xuong` xóa được từ giao diện / REST; tệp trong `/private/files` của site; mã RAG là file trong repo (git).


## 10/12/2026 — Luồng trọn: đơn gấp 100 tủ 6N qua K1 → K9

Nhánh `feat/trien-khai-k4-k3-k7`. Chi tiết, mã chứng từ, kỳ vọng và thực tế từng bước: `docs/4-trien-khai/LUONG-TRON.md`. Không đụng `rag/`, DocType của K10, không `bench migrate`, không `export-fixtures`.

| # | Nơi | Thao tác | Lệnh / API | Thay đổi gì → dữ liệu ở đâu / khôi phục |
|---|---|---|---|---|
| 1 | `[API]` | K1: báo giá, duyệt, đơn bán, cọc | `python -X utf8 scripts/1_ERPNext/trien_khai/luong_tron.py k1` (kinhdoanh@, giamdoc@, ketoan@) | `SAL-QTN-2026-00011`, `SAL-ORD-2026-00027` (tự mở `PROJ-0016`), `ACC-PAY-2026-00007` (74.178.720). Hủy lần lượt theo thứ tự ngược |
| 2 | `[API]` | K2: kế hoạch, lệnh 3 cấp | `luong_tron.py k2` (quandoc@) | `MFG-PP-2026-00047`; `MFG-WO-2026-00045` (tủ), `…46` (thân), `…47` (cánh); 78 Job Card tự sinh |
| 3 | `[API]` | K4: mua vật tư thiếu, xe thuê | `luong_tron.py k4` (kho@, ketoan@, giamdoc@) | `MAT-MR-2026-00005`, `DH-26-1210-01`, `MAT-PRE-2026-00015`, `ACC-PINV-2026-00011` (34.533.088); `ACC-PINV-2026-00012` xe thuê (6.000.000, gắn `PROJ-0016`) |
| 4 | `[API]` | K3/K2/K5: lĩnh, Job Card, nhập kho | `luong_tron.py k3 k3b` (quandoc@, kho@, totruong@) | `MAT-STE-2026-00056…61` (lĩnh thân, cánh; nhập thân, cánh; lĩnh tủ; nhập 100 tủ); 78 Job Card đã nộp. Khôi phục: hủy phiếu theo thứ tự ngược |
| 5 | `[API]` | K6: tăng ca | `luong_tron.py k6` (hanhchinh@, giamdoc@; Administrator nhập lượt quét, chạy `process_auto_attendance` của "Ca 1 tăng ca") | 10 `Shift Assignment` (`HR-SHA-26-12-00102…111`), 20 `Employee Checkin`, 10 `Attendance` (`HR-ATT-2026-00098…107`), 10 `Timesheet` (`TS-2026-00023…32`). `last_sync_of_checkin` của Ca 1 tăng ca đặt lại `2026-11-30 23:59:00` sau khi chạy |
| 6 | `[API]` | K3: giao hàng 2 đợt | `luong_tron.py giao` | Lần đầu bỏ dòng phụ phí khỏi phiếu giao (`MAT-DN-2026-00012`, `…13`) làm đơn bán kẹt "To Deliver" 99%; **hủy cả hai** bằng `frappe.client.cancel` (Administrator) rồi lập lại `MAT-DN-2026-00014` (60 tủ, có dòng phụ phí), `…15` (40 tủ) |
| 7 | `[Container]` | Tính lại giá tồn sau khi hủy phiếu giao | `bench --site ckklt.localhost execute erpnext.stock.doctype.repost_item_valuation.repost_item_valuation.repost_entries` | 21 `Repost Item Valuation` đang chờ (do các phiếu kho và lần hủy) chạy xong, hàng đợi về 0; không migrate |
| 8 | `[API]` | K1: hóa đơn bán, thu 70% | `luong_tron.py ban` (ketoan@) | `ACC-SINV-2026-00008` (247.262.400), `ACC-PAY-2026-00008` (173.083.680); hóa đơn Paid, đơn Completed |
| 9 | `[API]` | K7, K8: đo "Lãi đơn", thẻ số, công nợ | `luong_tron.py k7 k8` | Chỉ đọc. Lãi thực 21.791.004 so dự kiến 21.790.951 |
| 10 | `[API]` | K9: Excel cho MISA, chống xuất trùng | `luong_tron.py k9` (ketoan@) | Điền rồi **xóa** `ckklt_da_xuat_misa` (3 phiếu lĩnh, 2 hóa đơn mua) và số hóa đơn MISA thử `LT-THU-0001`; 3 file mẫu `docs/3-module/K9-dong-bo-misa/mau/luong-tron-*.xlsx` |
| 11 | `[API]` | **Sửa chỗ nối K9:** báo cáo xuất vật tư bỏ bán thành phẩm | `k9_cau_hinh.py` hàm `bao_cao` cho "CKKLT Xuất vật tư tháng cho MISA" (thêm `AND i.item_group <> 'Bán thành phẩm'`); sửa tay `apps/ckklt/ckklt/fixtures/report.json` cùng một dòng | Báo cáo trên site và trong fixtures cùng nội dung. Khôi phục: bỏ điều kiện trong `SQL_VAT_TU`, chạy lại hàm. **Cần `export-fixtures` (Report)** |
| 12 | `[API]` | Sửa phép kiểm nghiệm thu | `k9_nghiem_thu.py` (loại bán thành phẩm khỏi đối chiếu độc lập), `k6_nghiem_thu.py` (Timesheet đến 30/11), `k3_nghiem_thu.py` (trả lại mã MISA cũ của `NVL-KHOA`, chạy `k9_du_lieu.py` điền lại `MS-NVL-KHOA`) | Chỉ code kiểm thử; 1 Item được điền lại mã MISA |
| 13 | `[API]` | Chạy lại nghiệm thu K1–K9 | `k1…k9_nghiem_thu.py`, `k9_nghiem_thu_c3.py` | 526/528 mục khớp (2 lệch cũ: K2 phôi 22,2 kg, K4 tên đơn mua theo ngày). `k4_/k5_nghiem_thu_ket_qua.json` đưa về bản trong git (chỉ khác ngày chạy) |

Khôi phục chung: không có thao tác xóa hàng loạt. Gỡ nhẹ: hủy chứng từ theo thứ tự ngược sơ đồ trong `LUONG-TRON.md` mục 2 (hóa đơn, phiếu giao, phiếu kho, lệnh…). Khôi phục toàn bộ chỉ khi Lập quyết (bản sao lưu `_luu-tru\saoluu-site-2026-12-10-truoc-k6\`, mất mọi thứ sau 08:44 ngày 10/12).

## 10/12/2026 15:00 — Kiểm kịch bản demo (`KICH-BAN-DEMO.md`)

| # | Loại | Việc | Lệnh / API | Thay đổi gì, ở đâu |
|---|---|---|---|---|
| 1 | `[Docker]` | Bật môi trường | `dev\bat.ps1` (`docker compose up -d`) | Không đổi dữ liệu |
| 2 | `[API]` | Đọc chứng từ, chạy báo cáo đúng user của kịch bản | `_luu-tru/kiem-kich-ban-demo-2026-12-10/kiem.py` | Chỉ đọc. 61/61 khớp |
| 3 | `[API]` | Thử bước [Bấm] báo giá đơn gấp (kinhdoanh@ → giamdoc@) và tăng ca 5 giờ (hanhchinh@) | `kiem.py`, `kb1_lai.py` | Tạo rồi **xóa** báo giá thử `SAL-QTN-2026-00012` (2 lần, không duyệt); tăng ca 5 giờ bị chặn, không tạo phiếu. Phát hiện: báo giá không chọn bảng giá thì lấy "Standard Selling" → 1.806.300 (giảm hai lần); trên form, chọn khách "Bệnh viện D" tự đổi bảng giá "Niêm yết" → 2.007.000 đúng |
| 4 | `[Docker]` | Xóa stack cũ `frappe_docker` (bản `pwd.yml` cổng 8080, tạo 16/11 từ `Project\repo\frappe_docker\pwd.yml`) — Lập cho xóa sau khi kiểm | `docker rm` 10 container · `docker volume rm` 4 volume · `docker network rm` · `docker rmi frappe/erpnext:v16.35.0` (4,1 GB, không container nào khác dùng) | Đã kiểm trước khi xóa: volume `sites` không có site nào; CSDL chỉ có cơ sở hệ thống (`mysql`, `performance_schema`, `sys`). Không khôi phục được, nhưng không mất dữ liệu nào. `ckklt-dev` không bị đụng |

## 10/12/2026 — K9 khớp mẫu MISA

Nhánh `feat/trien-khai-k4-k3-k7`. Không đụng `rag/`, DocType K10. Chi tiết: `docs/3-module/K9-dong-bo-misa/trien-khai.md` mục 6.3.

| # | Nơi | Thao tác | Lệnh / API | Thay đổi gì → ở đâu → cách gỡ |
|---|---|---|---|---|
| 1 | `[API]` | Thêm Custom Field mã MISA, cập nhật SQL 2 báo cáo, thêm bộ lọc "Hình thức mua" | `python -X utf8 scripts/1_ERPNext/trien_khai/k9_cau_hinh.py` | `Customer-ckklt_ma_misa`, `Supplier-ckklt_ma_misa`; Report hóa đơn bán, hóa đơn mua sửa query + filters. Gỡ: xóa 2 Custom Field, chạy lại `k9_cau_hinh.py` bản git cũ (commit trước `e21a6c2`) |
| 2 | `[API]` | Điền mã MISA thử | `k9_du_lieu.py` (qua `k9_nghiem_thu.py`) | 8 Customer `KH-…`, 10 Supplier `NCC-…` (ghi đè được ở form). Gỡ: đặt `ckklt_ma_misa` = rỗng |
| 3 | `[API]` | Nghiệm thu | `k9_nghiem_thu.py`, `k9_nghiem_thu_c3.py`, `luong_tron.py k9` | 58/58, 13/13, 16/16. Ô thử (`ckklt_da_xuat_misa`, số hóa đơn MISA) điền rồi xóa. `luong_tron_ket_qua.json` bị chế độ `k9` ghi đè nên khôi phục từ git |
| 4 | `[Container]` | Xuất fixtures | `bench --site ckklt.localhost export-fixtures --app ckklt` | Diff chỉ gồm 2 Custom Field mới và 3 Report K9 (không có thay đổi lạ). Gỡ: `git revert e21a6c2` |
| 5 | `[API]` | Kiểm demo Phần A bước 4 bằng `ketoan@` | script tạm ngoài repo (scratchpad) | Báo cáo 07–10/12: 2 dòng, thuế 22.478.400; điền số `DEMO-0001` → 0 dòng; dọn lại → 2 dòng (đã xóa ô). Chỉ đọc cộng ghi-xóa ô thử |


## 10/12/2026 tối — K10: nạp vào ERPNext bằng vector đã tạo trên máy (không gọi Gemini)

| # | Loại | Việc | Lệnh / API | Thay đổi gì, ở đâu |
|---|---|---|---|---|
| 1 | `[Docker]` | Bật lại môi trường | Docker Desktop + `docker compose up -d` | Không đổi dữ liệu |
| 2 | `[bench]` | Nạp tài liệu Chưa nạp / Lỗi từ `rag/du_lieu/cache_vector.json` (648 vector, nạp trên máy chiều 10/12) | `bench --site ckklt.localhost execute ckklt.rag_nap.nap_tu_bo_dem_may` | 22 tài liệu → Xong. `Tai Lieu Xuong`: Xong 41 (558 đoạn), Lỗi 3, Chưa nạp 1 (không phải PDF/DOCX). `Doan Tai Lieu` 574 đoạn, đủ vector. 0 lần gọi Gemini |
| 3 | — | 3 tài liệu thiếu 43 vector (khóa bộ đệm đổi): SH-12010 3 (trang_nap đổi khi nghiệm thu), TT 25/2022 2, NĐ 44 VBHN 38 (tiêu đề rút ngắn → văn bản đem embedding đổi) | — | Để nguyên trạng thái Lỗi; nạp khi có hạn mức Gemini: `python -X utf8 nap_vao_erpnext.py --cho` trong `rag/` |

Gỡ: hủy được bằng cách xóa `Doan Tai Lieu` của tài liệu đó (hoặc bấm Nạp lại). Không xóa dữ liệu nào khác.

## 11/12/2026 — Kiểm thử giao diện tự động, sửa thẻ số K8

| # | Loại | Việc | Lệnh | Thay đổi |
|---|---|---|---|---|
| 1 | `[Giao diện]` | Bấm tự động Phần A + mở chứng từ Phần B trên Chrome (`_luu-tru/kiem-giao-dien/demo_phan_a.py`, ngoài repo) | `python -X utf8 demo_phan_a.py` | Không để lại dữ liệu: báo giá thử `SAL-QTN-2026-00013` đã xóa, hai ô MISA của `ACC-SINV-2026-00008` trả về trống |
| 2 | `[API]` | Ba trang "CKKLT Họp tuần", "Họp tháng", "Tổng kết quý": thẻ số không hiện vì khối thẻ trỏ theo tên, Frappe dò theo nhãn | gọi `workspace()` trong `k8_cau_hinh.py` | `Workspace.content` của 3 trang; khôi phục: chạy lại bản cũ của `k8_cau_hinh.py` |

## 11/12/2026 sáng — K10: xếp hạng lại, ghi bộ đệm theo lô

| # | Loại | Việc | Lệnh / API | Thay đổi gì, ở đâu |
|---|---|---|---|---|
| 1 | — | Mã mới `rag_core/truy_hoi.py` (xếp hạng lại), `rag_nap.py` (ghi bộ đệm theo lô) | sửa file, commit | **Không thao tác nào trên site**: không migrate, restart, ghi DB. Mã mới chỉ chạy khi web / worker nạp lại (chưa) |
| 2 | `[Gemini]` | Chấm mốc 122 câu (tắt rerank); chấm có rerank dừng vì 429 hạn mức ngày | `python -X utf8 -m danh_gia.cham …` | Ghi `rag/danh_gia/ket_qua_truoc-rerank.json`; bộ đệm vector câu hỏi `rag/du_lieu/cache_vector_cau_hoi.json` (không commit). Khôi phục: xóa file |
| 3 | `[Docker]` | Đổi ERPNext sang khóa Gemini 3 (`rag/doi_khoa.ps1 3`), khởi động lại container `frappe` để nạp mã K10 mới | `docker compose restart frappe` | `site_config.json` khóa `gemini_api_key`; đổi lại: `doi_khoa.ps1 2` |
| 4 | `[API]` | Nghiệm thu K10 | `python -X utf8 rag/nghiem_thu_erpnext.py` | 23/23; tài liệu SH-12010 nạp lại rồi khôi phục như cũ (19 đoạn) |

## 12/12/2026 — K6 file chấm công mẫu để demo

- `bench backup` → bản sao `_luu-tru/saoluu-site-2026-12-12-truoc-cham-cong-demo/database.sql.gz`.
- `k6_demo_cham_cong.py csv` → `docs/3-module/K6-nhan-su/mau/cham-cong-mau-01-11-12.csv` (55 lượt quét giả lập, 3 người, 01–11/12).
- `k6_demo_cham_cong.py thu`: Data Import (Administrator; hanhchinh@ bị 403 vì Data Import chỉ System Manager) → Success; hanhchinh@ đặt Last Sync Ca 1 = 11/12 23:59, Mark Attendance → 28 Attendance (27 Present, 1 Absent NV-031 03/12).
- `k6_demo_cham_cong.py don` + xóa Data Import: site về như trước (Dec: 20 Employee Checkin, 10 Attendance; Last Sync Ca 1 = 2026-11-30 23:59). Hướng dẫn bấm: `docs/3-module/K6-nhan-su/mau/HUONG-DAN-DEMO-CHAM-CONG.md`.
