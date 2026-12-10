# Môi trường phát triển CKKLT (Frappe + ERPNext v16.35.0 + app `ckklt`)

Dựng bằng Docker theo cách chuẩn của `frappe_docker` cho phát triển (container `frappe/bench`, MariaDB, hai Redis),
thêm vài điều chỉnh cho dự án này:

| Điểm | Cách làm | Vì sao |
|---|---|---|
| Cổng | Web **8100**, realtime 9100 (đổi trong `.env`) | Không đụng cổng 8080 của bản demo `pwd.yml` cũ |
| Bench | Nằm trong **volume Docker** `bench-data` | Bind mount cả bench trên Windows rất chậm (`node_modules`, `env`) |
| App `ckklt` | Mã nguồn ở `Project/apps/ckklt` (trong repo), **bind mount** vào container, nối vào bench bằng symlink + `pip install -e` | Sửa code từ Windows, commit cùng repo, không có `.git` lồng |
| Phiên bản | Frappe và ERPNext cùng tag `v16.35.0`; Frappe HR (`hrms`) tag `v16.49.0` (từ 10/12, khối K6) | Khớp bản đã chạy giữa kỳ. hrms từ v16.50 đòi frappe >= 16.50 nên dùng v16.49.0 (khai frappe >= 16.0) |
| Site | `ckklt.localhost` (`*.localhost` tự trỏ về máy bạn trong Chrome/Edge/Firefox) | Theo hướng dẫn dev của frappe_docker |

## Yêu cầu máy

- Windows 10/11, **Docker Desktop** (WSL2), cấp cho Docker **≥ 6 GB RAM** (Settings → Resources).
- **Python 3** trên Windows (chỉ để chạy script nạp dữ liệu qua REST API, không cần cài thư viện).
- Git; ~12 GB ổ đĩa trống; mạng (tải image ~1 GB, clone Frappe + ERPNext, `yarn install`).
- PowerShell 5.1 trở lên.

## Dựng từ đầu (người mới clone repo)

```powershell
git clone https://github.com/ThaddeusLap226214/ckklt-erpnext.git
cd ckklt-erpnext\dev
powershell -ExecutionPolicy Bypass -File .\setup.ps1
```

`setup.ps1` làm lần lượt (chạy lại an toàn, bước nào xong thì bỏ qua; **không xóa volume, không `drop-site`**):

1. Tạo `dev\.env` từ `.env.example` với mật khẩu ngẫu nhiên (file này **không commit**).
2. `docker compose up -d` (MariaDB, Redis, container `frappe`).
3. `container/01-dung-bench.sh`: `bench init` (Frappe v16.35.0), `bench get-app erpnext` (v16.35.0), `bench get-app hrms` (v16.49.0), nối `apps/ckklt`.
4. `container/02-tao-site.sh`: `bench new-site ckklt.localhost`, cài `erpnext`, `hrms` và `ckklt`, bật `developer_mode`.
5. Khởi động lại container → chạy `bench start` (web, realtime, scheduler, worker, build giao diện).
6. `scripts/1_ERPNext/chay_setup_wizard.py` (công ty "Cơ khí Kim loại tấm", viết tắt CKKLT, VND, Vietnam, năm tài chính 2026)
   rồi `scripts/1_ERPNext/nap_du_lieu.py` (dữ liệu nền, số mới).

Lần đầu mất khoảng 15–30 phút tùy mạng.

## Địa chỉ và tài khoản

| Mục | Giá trị |
|---|---|
| Web | http://ckklt.localhost:8100 (hoặc http://localhost:8100) |
| Tài khoản | `Administrator` |
| Mật khẩu | dòng `ADMIN_PASSWORD` trong `dev\.env` (không đưa vào chat, commit, tài liệu) |
| MariaDB | chỉ trong mạng Docker (host `mariadb`), mật khẩu root ở `DB_ROOT_PASSWORD` trong `.env` |

## Bật, tắt

```powershell
cd dev
.\bat.ps1      # bật lại sau khi tắt máy / tắt Docker (docker compose up -d); chờ 1–2 phút
.\tat.ps1      # tắt container, GIỮ dữ liệu (docker compose stop)
```

Không dùng `docker compose down -v` (cờ `-v` xóa volume = mất site và dữ liệu).

## Làm việc hằng ngày

```powershell
# Vào container
docker compose exec frappe bash          # rồi: cd frappe-bench

# Xuất cấu hình làm trên giao diện ra file fixture trong apps/ckklt
docker compose exec frappe bash -lc "cd frappe-bench && bench --site ckklt.localhost export-fixtures --app ckklt"

# Nạp lại dữ liệu nền (chạy lại an toàn)
$env:ERP_URL="http://ckklt.localhost:8100"; $env:ERP_PASSWORD="<ADMIN_PASSWORD trong .env>"
python -X utf8 ..\scripts\1_ERPNext\nap_du_lieu.py
python -X utf8 ..\scripts\1_ERPNext\kiem_tra_bom.py
```

`apps/ckklt/ckklt/hooks.py` đã khai `fixtures` cho Custom Field, Property Setter, Workflow, Workflow State,
Workflow Action Master, Notification, Role, Custom DocPerm, Report. Custom Field, Property Setter, Workflow, Notification,
Report lọc theo module "CKKLT"; Custom DocPerm xuất toàn bộ; Workflow, Role, Workflow State, Workflow Action Master không có trường module nên
lọc theo tiền tố tên `CKKLT` — đặt tên vai trò / trạng thái / hành động bắt đầu bằng `CKKLT` để được xuất.
Sửa code app: sửa trực tiếp trong `apps/ckklt` trên Windows (đã bind mount); Python tự nạp lại khi `bench start` chạy ở chế độ dev.

## Lỗi hay gặp

| Triệu chứng | Cách xử lý |
|---|---|
| `docker info` lỗi, setup dừng | Bật Docker Desktop, đợi đến khi biểu tượng xanh, chạy lại |
| Trình duyệt không mở được `ckklt.localhost:8100` | Chờ 1–2 phút sau `bat.ps1` (đang build giao diện). Xem log: `docker compose logs -f frappe`. Thử `http://localhost:8100` |
| Cổng 8100 bị chiếm | Đổi `WEB_PORT` trong `.env`, chạy `docker compose up -d` lại |
| Thiếu RAM, container bị kill (exit 137) | Cấp thêm RAM cho Docker Desktop (≥ 6 GB) |
| `fatal: detected dubious ownership` | Script đã chạy `git config --global --add safe.directory '*'` trong container; nếu còn, chạy lại lệnh đó |
| Lỗi `01-dung-bench.sh: ... \r` | File `.sh` bị đổi sang CRLF. `dev/.gitattributes` ép LF; chạy `git add --renormalize .` rồi checkout lại |
| `ERP_PASSWORD` báo thiếu khi chạy script nạp | Đặt biến môi trường như mục "Làm việc hằng ngày" |
| Dữ liệu nền nạp dở | Chạy lại `nap_du_lieu.py` (bỏ qua cái đã có) |
| Bản demo cũ `pwd.yml` (cổng 8080) | Là stack khác (`frappe_docker-*`), không liên quan; có thể để nguyên hoặc `docker compose -f ... stop` |

## Cấu trúc

```
dev/
  docker-compose.yml      mariadb, redis x2, frappe (bench)
  .env.example            mẫu cấu hình (cổng, tên site, mật khẩu)
  setup.ps1 bat.ps1 tat.ps1
  container/              script chạy TRONG container (khoi-dong.sh, 01-dung-bench.sh, 02-tao-site.sh)
apps/ckklt/               mã nguồn app riêng (bind mount vào bench)
scripts/1_ERPNext/        script nạp dữ liệu qua REST API
```
