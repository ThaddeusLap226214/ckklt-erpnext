# Báo cáo: môi trường dev + app `ckklt` + dữ liệu nền (04/12/2026)

## Yêu cầu ← bằng chứng

| Yêu cầu | Bằng chứng (kiểm cái gì) | Trạng thái |
|---|---|---|
| Môi trường dev Frappe/ERPNext v16.35.0 bằng Docker, không hrms | `docker compose exec frappe bash -lc "cd frappe-bench && bench version"` ra `erpnext 16.35.0 HEAD (12cd563)`, `frappe 16.35.0 HEAD (012667b)`; `list-apps` chỉ có frappe, erpnext, ckklt | Đạt |
| Site `ckklt.localhost` mở được ở cổng không phải 8080 | `curl http://localhost:8100/api/method/ping` trả `{"message":"pong"}`; `/app` trả 301 (chuyển sang đăng nhập) | Đạt |
| Setup Wizard: Company "Cơ khí Kim loại tấm", CKKLT, VND, Vietnam, FY 2026 | `chay_setup_wizard.py` in "Đã tạo công ty … (viết tắt CKKLT, tiền tệ VND)" | Đạt (chưa mở giao diện kiểm năm tài chính) |
| App `ckklt` tạo bằng `bench new-app`, module "CKKLT", mã trong git repo | `Project/apps/ckklt/` (không có `.git`), `modules.txt` = `CKKLT`; trong container `apps/ckklt` là symlink tới bind mount; `bench list-apps` có `ckklt 0.0.1` | Đạt |
| `fixtures` trong `hooks.py` cho 9 loại | `bench export-fixtures --app ckklt` in đủ 9 dòng "Exporting …" và tạo 9 file ở `apps/ckklt/ckklt/fixtures/` (rỗng vì chưa có cấu hình) | Đạt |
| Script dựng lại + README | `dev/setup.ps1` chạy trọn từ trạng thái bench đã dựng dở (lần cuối thành công, exit 0). **Chưa thử từ máy sạch hoàn toàn** | Đạt một phần |
| Master data số mới (7 mẫu, BOM 3 cấp chỉ 6N, trạm + Workstation Cost, Price List, nhóm khách, đối tác) | Đếm qua REST: 22 Item, 10 Workstation, 11 Operation, 3 BOM, 7 Item Price, 3 Customer, 4 Supplier, 10 Warehouse | Đạt |
| BOM Explorer 100 tủ 6N → 600 cánh | `kiem_tra_bom.py`: `get_bom_items(qty=100, fetch_exploded=0)` trả `CANH-01 600`, `THAN-01 100` | Đạt |
| `BOM.total_cost` 6N ra một số, so với tài liệu | **1.487.544 đ** (vật tư 1.055.554 + chuyển đổi 431.991) so với 1.939.284 đ trong tài liệu: lệch −451.740 đ, giải thích ở mục "Lệch" | Đạt, có lệch có chủ đích |

## Chỗ còn nghi

1. **Chưa thử dựng từ máy sạch.** Lần đầu `setup.ps1` hỏng ở `bench new-app` (thiếu một dòng trả lời prompt "Branch Name") và `cp -a` (bind mount Windows không cho giữ thời gian file). Đã sửa script, bước này sau đó chạy lại được; nhưng nhánh "app chưa có mã nguồn" chỉ chạy đúng trọn một lần trong phiên này (bước chép mã làm tay một lần), và nhánh "đã có `apps/ckklt` trong repo" (người clone về) **chưa thử**.
2. Mọi số chi phí giờ máy là **Giả định mới D4–D7** (mục dưới), không đo thật. Phút công đoạn là Giả định G6.
3. Tài liệu có chỗ tự mâu thuẫn: SanPham_ChiTiet ghi thép tinh 21,84 kg × 1,02 hao hụt ≈ 22,57 kg, nhưng 21,84 × 1,02 = 22,28; còn 22,57 khớp với 516.913 đ ÷ 22.900 = 22,5727 kg. Mình giữ 22,5727 (khớp bảng vật tư), không sửa số nguồn.
4. Lương trực tiếp: K7 ghi 372,7 tr, NguonLuc/kq_dong_tien ghi 380,1 tr. Mình dùng 372,7 để cộng đúng 1.148,9 tr của K7.
5. Lịch nghỉ 2026 là lịch chung (Giả định D2), chưa kiểm với quyết định chính thức; ngày Quốc khánh 1–2/9 giữ theo bản cũ.
6. Tên đối tác mẫu là tên chung "(mẫu)", không phải doanh nghiệp thật (hồ sơ không nêu tên): Giả định D8.
7. `Workstation Operating Component` chưa gắn tài khoản chi phí (cần khi nhập kho thành phẩm có công đoạn; việc của bước cấu hình kế toán).
8. Chưa kiểm giao diện bằng mắt (chỉ kiểm qua API và mã HTTP).

## Giả định mới của bước dựng (D)

| Mã | Nội dung | Căn cứ |
|---|---|---|
| D1 | Nhãn "Giả định Dn" cho số tự đặt ở bước này | quy ước |
| D2 | Lịch nghỉ 2026 theo lịch chung, xưởng chưa có lịch riêng | không có lịch xưởng |
| D3 | kVA hàn coi bằng kW khi chia điện | không có hệ số công suất |
| D4 | Chia chi phí tháng cho trạm: khấu hao đúng bảng máy; điện theo kW × giờ máy; gas hết cho lò; bảo trì theo nguyên giá; lương thợ theo phút/tủ trung bình 80/20; chi phí chung xưởng theo giờ-máy. Giờ chạy bình thường/máy/tháng = 26 ngày × 391 phút (+ 263,5 phút ca 2 cho đột, chấn, sơn, lò) | K7 mục 6 H1-C nêu nguyên tắc "chia theo từng trạm ÷ giờ chạy bình thường", không nêu cách chia |
| D5 | Tách 1.148,9 tr thành chi phí sản xuất (vào trạm) và ngoài sản xuất (không vào giá tồn): thuê chia theo diện tích xưởng 2.232 / VP 330 / sân 1.000 m²; lương hỗ trợ SX 106,6 tr và bảo vệ + tạp vụ 29,6 tr vào xưởng; lương văn phòng 156,6, lái xe 13,8, bán hàng 61,7, khấu hao xe + IT 10,5, khác 11,7 ra ngoài | NguonLuc 3.1; K7 mục 2 C2 |
| D6 | Thép mua 22,5727 kg/tủ chia thân 19,111 / cánh 0,577 × 6 (làm tròn 3 số lẻ, tổng 22,573 kg, lệch +7 đ) | tỷ lệ khối lượng tinh cánh 0,558 kg, 02_SanPham mục 4 |
| D7 | Phút công đoạn chia thân / cánh: cắt, đột theo khối lượng thép (cánh 15,3%); chấn theo số nếp (cánh 24/65); hàn, mài thuộc thân; phosphat, sơn, lò, lắp ở cấp tủ | NguonLuc mục 1 (phút 6N); 02_SanPham (65 nếp) |
| D8 | Tên khách hàng, nhà cung cấp mẫu | không có hồ sơ tên |

## Lệch giá thành 6N: 1.487.544 (BOM) so với 1.939.284 (tài liệu)

Tài liệu: 1.055.544 (vật tư) + 883.740 (chuyển đổi) = 1.939.284. ERPNext đo: vật tư 1.055.554 (**lệch +10 đ**, do làm tròn khối lượng thép, D6) + chuyển đổi 431.991.

Chuyển đổi lệch −451.749 đ, gồm (tính theo đúng cách chia D4, D5 và 1.300 tủ/tháng):

| Phần | đ/tủ | Vì sao không nằm trong BOM |
|---|---|---|
| Chi phí ngoài sản xuất (văn phòng, bán hàng, khấu hao xe + IT, quản lý) | ≈ 248.357 | Phương án C của H1: phụ phí, không vào giá tồn kho; cộng khi tính lãi dự kiến (việc bước sau) |
| Công suất trạm chưa dùng hết | ≈ 203.629 | Chi phí giờ trạm chia cho giờ chạy bình thường của cả nhóm máy (100% năng lực), còn 6N chỉ chiếm phút thực; phần chi phí cố định không chia hết vào tủ là chi phí của kỳ (K7 H1 mục 5) |
| Cộng | ≈ 451.986 | |

Sai khác còn lại ≈ 237 đ/tủ là do tổng tách (1.149,17 tr) lệch 0,27 tr so với 1.148,9 tr của K7 (khấu hao: 88,9 so với 88,7). Số 248.357 và 203.629 là Giả định D4, D5, không phải số đo.

## Các bước

1. **Dựng container.** `dev/docker-compose.yml`: MariaDB 11.8, hai Redis, container `frappe` (image `frappe/bench`). Cổng web 8100 (8080 để nguyên); bench trong volume `bench-data`; chỉ `apps/ckklt` bind mount; giới hạn RAM 4 GB/1 GB/128 MB. Luồng: `setup.ps1` → `docker compose up -d` → script `container/01-dung-bench.sh` (bench init, get-app erpnext, nối app) → `02-tao-site.sh` (new-site, install-app, developer_mode) → khởi động lại để `bench start`. Tự kiểm: `docker compose ps`; `curl http://localhost:8100/api/method/ping`.
2. **App `ckklt`.** `bench new-app` rồi chép vào `Project/apps/ckklt`, symlink vào `apps/`, `pip install -e`. `hooks.py` khai 9 loại fixtures (Custom Field, Property Setter, Notification, Report lọc theo module "CKKLT"; Workflow, Workflow State, Workflow Action Master, Role lọc theo tên bắt đầu `CKKLT`; Custom DocPerm xuất toàn bộ). Tự kiểm: `bench --site ckklt.localhost export-fixtures --app ckklt`.
3. **Setup Wizard.** `scripts/1_ERPNext/chay_setup_wizard.py` gọi `setup_complete`. Tự kiểm: mở `/app/company`.
4. **Dữ liệu nền.** `scripts/1_ERPNext/nap_du_lieu.py` (chạy lại được) đọc `du_lieu_xuong.py`. Luồng: UOM → Item Group (cây NVL: thép tấm, phụ kiện, sơn và hóa chất, bao bì) → 5 kho → Item (13 vật tư, 2 BTP, 7 mẫu) → Holiday List → Workstation Operating Component (6 thành phần) → 10 Workstation có Workstation Cost → 10 Operation → BOM CANH-01, THAN-01, LOCKER-6N (đã Submit) → Customer Group lẻ/đại lý/dự án, khách, nhà cung cấp mẫu → Price List "Niêm yết" + 7 Item Price (giá niêm yết CKKLT theo SanPham_ChiTiet, Giả định G1, G2). Tự kiểm: `/app/bom/BOM-LOCKER-6N-001`, `/app/workstation`, `/app/item-price`.
5. **Kiểm BOM.** `python -X utf8 scripts/1_ERPNext/kiem_tra_bom.py` (cần `ERP_URL`, `ERP_PASSWORD` từ `dev/.env`). In 600 cánh, 22,573 kg thép/tủ, total_cost.

## Việc chưa làm

- Phút công đoạn, giá và hệ số của 6 mẫu còn lại (chỉ có Item + giá, theo yêu cầu).
- Cấu hình tài khoản chi phí cho các thành phần chi phí giờ máy.
- Thử `setup.ps1` trên máy sạch và nhánh "đã có mã app trong repo".
- Mọi cấu hình nghiệp vụ (Workflow, Pricing Rule, báo cáo lãi) theo đề bài là việc bước sau.
