# Kịch bản demo — đơn gấp 100 tủ `LOCKER-6N` đi trọn K1 → K9

Viết 10/12/2026 từ `LUONG-TRON.md` mục 8 và mục 4 "Màn hình cần bấm" trong `docs/3-module/K?-…/trien-khai.md`.
Thay bản 04/12 (bản cũ dùng đơn `SAL-ORD-2026-00002`, xem lịch sử Git).

**Đã kiểm 10/12 lúc 15:00** trên site đang chạy, bằng REST (API — gọi hệ thống qua mạng) với **đúng user** ghi trong từng bước:
61/61 mục khớp — mọi chứng từ mở được và đúng số, các báo cáo ra đúng số, `kinhdoanh@` bị chặn khi mở Lãi đơn,
bước [Bấm] báo giá và bước tăng ca 5 giờ chạy thử rồi xóa bản thử. Script kiểm: `_luu-tru/kiem-kich-ban-demo-2026-12-10/`.
**Chưa bấm bằng chuột**: bố cục màn hình, vị trí nút có thể khác chút; thấy lệch thì ghi vào mục 5.

**Demo bây giờ: chỉ làm Phần A (kịch bản MVP, ~10 phút).** Phần B (kịch bản đầy đủ theo từng khối) để sau.

K10 (trợ lý tra tài liệu RAG) **không nằm trong demo này**: K1–K9 không đọc gì từ K10.

---

## 0. Bật hệ thống

| Bước | Làm gì | Xong khi |
|---|---|---|
| 1 | Mở **Docker Desktop**, chờ biểu tượng cá voi chuyển xanh ("Engine running") | Cửa sổ Docker không còn báo "Starting" |
| 2 | Mở PowerShell, chạy hai lệnh dưới | In ra dòng "Cho 1-2 phut roi mo http://ckklt.localhost:8100" |
| 3 | Chờ 2–5 phút (container đang chạy `bench start` và dựng giao diện) | `docker compose ps` thấy 4 dòng (frappe, mariadb, redis-cache, redis-queue), cột STATUS đều bắt đầu bằng **`Up`** (vd. "Up 12 minutes"); dòng nào ghi `Exited` / `Restarting` là lỗi |
| 4 | Mở trình duyệt `http://localhost:8100` | Hiện trang đăng nhập Frappe |

```powershell
cd "D:\N4-HK1\Cơ sở Hệ thống thông tin\Project\dev"
.\bat.ps1
# nếu bị chặn chạy script:  powershell -ExecutionPolicy Bypass -File .\bat.ps1
docker compose ps                     # kiểm 4 dịch vụ đang chạy
docker compose logs -f frappe         # (khi trang chưa lên) xem tiến trình, Ctrl+C để thoát
```

**Tắt sau khi xong:** `.\tat.ps1` (dừng container, **giữ** dữ liệu). Không bao giờ dùng `docker compose down -v` (mất toàn bộ site).

### 0.1. Tài khoản

Mật khẩu nằm trong `dev\.env`: `Administrator` dùng dòng `ADMIN_PASSWORD`; mọi user mẫu dùng chung dòng `USER_MAU_PASSWORD`.
Không đọc to, không chiếu file `.env` lên màn hình.

| User | Vai trò trong xưởng | Dùng ở kịch bản |
|---|---|---|
| `kinhdoanh@ckklt.local` | Kinh doanh | 1, 2, 6 |
| `giamdoc@ckklt.local` | Giám đốc | 1, 4, 5, 8, 9 |
| `ketoan@ckklt.local` | Kế toán (kiêm mua hàng) | 2, 4, 6, 7, 10 |
| `quandoc@ckklt.local` | Quản đốc | 3, 5 |
| `totruong@ckklt.local` | Tổ trưởng | 3 |
| `kho@ckklt.local` | Thủ kho | 4, 6 |
| `hanhchinh@ckklt.local` | Hành chính – nhân sự | 5 |

**Mẹo đổi người không phải đăng xuất:** mỗi cửa sổ giữ một người — Chrome thường = `kinhdoanh@`, Chrome ẩn danh = `giamdoc@`,
Edge thường = `ketoan@`, Edge InPrivate = `kho@` / `quandoc@` (đổi người trong cửa sổ này khi cần). Đăng nhập sẵn **trước giờ demo**.

### 0.2. Kiểm nhanh trước giờ demo (2 phút)

| Kiểm | Đúng khi |
|---|---|
| `giamdoc@` mở báo cáo **Lãi đơn**, lọc Dự án `PROJ-0016` | Lãi thực **21.791.003,99**, lãi dự kiến **21.790.950,50** |
| `ketoan@` mở báo cáo **CKKLT Xuất Excel cho MISA - Hóa đơn bán**, từ 07/12 đến 10/12/2026 | Có **2 dòng** (tủ, phụ phí) — nghĩa là ô "Số hóa đơn MISA" còn trống, kịch bản 10 bấm được |

### 0.3. Cách mở nhanh một màn hình

- **Chứng từ có mã:** gõ thẳng địa chỉ `http://localhost:8100/desk/<loại>/<mã>`, ví dụ `…/desk/quotation/SAL-QTN-2026-00011`,
  `…/desk/sales-order/SAL-ORD-2026-00027`, `…/desk/project/PROJ-0016`.
- **Báo cáo, danh sách:** bấm ô tìm kiếm trên cùng (hoặc `Ctrl + G`), gõ tên (vd. "Lãi đơn"), chọn dòng hiện ra.
- **Đi theo chuỗi chứng từ:** trong một chứng từ, mục **Connections** (liên kết) cuối form liệt kê chứng từ trước / sau — dùng khi thầy hỏi "từ đây sinh ra gì".

---

## A. Kịch bản MVP — demo bây giờ (~10 phút, 3 người dùng)

**Câu chuyện một dòng:** đơn gấp 100 tủ → hệ thống báo trước đơn lỗ nếu không thu phụ phí → giám đốc chốt phụ phí → làm xong, hệ thống tự ra **lãi thật** của đơn → kế toán xuất Excel sang MISA.

Chuẩn bị: 3 cửa sổ đăng nhập sẵn — **Chrome thường `kinhdoanh@`**, **Chrome ẩn danh `giamdoc@`**, **Edge `ketoan@`**. Làm mục 0.2 trước.

Câu mở đầu: *"Xưởng nhận đơn gấp mà không biết lãi hay lỗ, làm xong cũng không biết lãi thật. Em demo một đơn gấp 100 tủ, từ báo giá tới lúc biết lãi thật và chuyển số sang MISA."*

### Bước 1 — Kinh doanh lập báo giá đơn gấp (2 phút) · cửa sổ `kinhdoanh@`

1. Ô tìm kiếm gõ **Quotation** → chọn danh sách Quotation (báo giá) → **+ Add Quotation**.
2. **Chọn khách trước:** ô Customer (khách hàng) = **Bệnh viện D**. Kiểm ô **Price List** (bảng giá) tự đổi thành **Niêm yết**.
3. Bảng hàng: dòng 1, Item = `LOCKER-6N`, Quantity = **100**. Trước khi lưu, ô Rate có thể còn hiện **2.230.000** (giá niêm yết chưa giảm) — **bấm Lưu là thành 2.007.000** (Lập bấm thử 10/12). Có thể lưu một lần ở đây rồi làm tiếp bước 4.
4. Kéo xuống mục **Đơn lớn/gấp CKKLT (K1, K7)**: tick **Đơn lớn/gấp** · **Ngày giao hứa** = hôm nay + 15 ngày · **Tăng ca dự kiến** = 3040000 · **Xe thuê dự kiến** = 6000000 · **Cước lô thép nhỏ dự kiến** = 0.
5. **Ctrl + S** (lưu). Chỉ vào 3 ô:

| Ô | Số | Nói |
|---|---|---|
| Lãi theo bảng (giá kênh − giá thành) | 6.746.950,50 | Đơn thường thì có lãi |
| Lãi không phụ phí (đã trừ tăng ca, xe, cước) | **−2.293.049,50** | Đơn gấp phải tăng ca, thuê xe → **lỗ** |
| Phụ phí hòa vốn (%) | **1,14** | Phải thu thêm ít nhất 1,14% mới không lỗ |

6. Nút **Actions** → **CKKLT Gửi giám đốc duyệt** → trạng thái "CKKLT Chờ GĐ duyệt". Ghi nhớ mã báo giá (thường là `SAL-QTN-2026-00012`).

### Bước 2 — Giám đốc chốt phụ phí (2 phút) · cửa sổ `giamdoc@`

1. Mở báo giá vừa gửi (danh sách Quotation, dòng trên cùng).
2. Ô **Phụ phí chọn (%) — giám đốc nhập** = **0,5** → Ctrl + S → **Actions → CKKLT Giám đốc duyệt**
   → **bị chặn**: *"Phụ phí 0.5% thấp hơn mức hòa vốn 1.14%. Nhập 'Lý do duyệt dưới hòa vốn' nếu vẫn muốn duyệt."*
   Nói: *giám đốc không thể vô tình nhận đơn lỗ; muốn nhận vẫn được nhưng phải ghi lý do.*
3. Đổi thành **12** → Ctrl + S → thấy thêm dòng **Phụ phí đơn gấp 24.084.000**, ô **Lãi dự kiến cuối 21.790.950,50**.
4. **Actions → CKKLT Giám đốc duyệt** → "CKKLT Đã duyệt".

Chuyển ý: *"Đơn này em đã cho chạy hết các bước sản xuất, mua hàng, giao hàng từ 07–10/12 — đúng các số vừa thấy. Giờ xem kết quả."*

### Bước 3 — Đơn đã làm xong: từ đơn bán tới lãi thật (4 phút) · vẫn cửa sổ `giamdoc@`

| # | Mở (gõ vào thanh địa chỉ `localhost:8100/desk/…`) | Chỉ vào | Nói |
|---|---|---|---|
| 3.1 | `sales-order/SAL-ORD-2026-00027` | Trạng thái Completed; tab **Terms**: mẫu thanh toán Cọc 30% – 70%; tab **Connections** → **Projects → Project 1** = `PROJ-0016` (ô Project trên form bị ẩn, chỉ thấy qua Connections) | Duyệt đơn bán là hệ thống **tự mở một hồ sơ** gom mọi chi phí của đơn |
| 3.2 | Cùng đơn bán, tab **Connections** | Sales Invoice 1, Delivery Note 4, Project 1, Work Order 3, BOM 1, Quotation 1 (Production Plan và Payment Entry **không hiện số** ở đây — kiểm 12/12) | Một đơn kéo theo cả chuỗi chứng từ: kế hoạch → lệnh sản xuất → giao hàng → hóa đơn → thu tiền |
| 3.3 | Từ Connections mở 1 Work Order (lệnh sản xuất) cánh `MFG-WO-2026-00047` | Số lượng **600** | 100 tủ × 6 cánh — hệ thống tự bung định mức 3 cấp |
| 3.4 | `sales-invoice/ACC-SINV-2026-00008` | 247.262.400, cọc đã tự trừ 74.178.720, **Paid** | Thu đủ |
| 3.5 | Ô tìm kiếm gõ **Lãi đơn** → bộ lọc Dự án = `PROJ-0016` | Doanh thu 224.784.000 · giá vốn 148.754.396 · xe 6.000.000 · tăng ca 3.040.000 · 2 phụ phí chung · **Lãi thực 21.791.003,99 (9,69%)** · **Lãi dự kiến 21.790.950,50** · Chênh +53,49 | ★ **Câu chốt:** lãi thật lấy từ chứng từ thật — tiền xe từ hóa đơn xe, tăng ca từ máy chấm công. Đơn chạy đúng kế hoạch nên khớp dự kiến; xe hay tăng ca vượt thì cột Chênh hiện ngay phần vượt |

### Bước 4 — Kế toán xuất Excel sang MISA, không xuất trùng (2 phút) · cửa sổ `ketoan@`

1. Ô tìm kiếm gõ **CKKLT Xuất Excel cho MISA - Hóa đơn bán** → Từ ngày **07/12/2026**, Đến ngày **10/12/2026** (gõ theo định dạng ô ngày đang hiện) → thấy **2 dòng** (tủ 6N, phụ phí), có cột **Mã khách hàng** (`KH-BENH-VIEN-D`), **Mã hàng** (MISA), **% thuế GTGT** (10), tiền thuế GTGT 22.478.400.
2. Nút **⋯ (Menu) → Export** → Excel → mở file vừa tải. Nói (đúng theo trợ giúp MISA SME 2026, chi tiết + nguồn ở `docs/3-module/K9-dong-bo-misa/trien-khai.md` mục 6):
   - *"Sổ sách, thuế, hóa đơn điện tử vẫn ở MISA vì ERPNext không có chuẩn kế toán Việt Nam. MISA SME có chức năng **Tệp → Nhập khẩu từ Excel** cho chứng từ bán hàng, mua hàng, xuất kho và chứng từ nghiệp vụ khác; kế toán chọn file này, **ghép cột**, kiểm tra rồi nhập."*
   - *"Chứng từ nhập vào MISA ở trạng thái **chưa ghi sổ**, kế toán vẫn duyệt lần cuối. MISA không tự chặn nhập trùng, nên bên ERPNext phải đánh dấu hóa đơn đã chuyển — đó là bước tiếp theo."*
   - **Nói thật nếu thầy hỏi "nhập được ngay chưa":** *"Chưa thử trên MISA thật. File đã có cột mã khách hàng, mã hàng, % thuế đặt theo tên cột trong trợ giúp MISA, nhưng mã đang là mã thử của em (danh mục MISA thật của xưởng chưa có) và tên cột chưa đối chiếu với tệp mẫu tải từ MISA; tài khoản Nợ/Có kế toán tự chọn khi ghép cột. Bước tiếp là tải tệp mẫu thật trong MISA để đối chiếu."*
3. Mở `sales-invoice/ACC-SINV-2026-00008` → điền **Số hóa đơn MISA** = `DEMO-0001`, **Ngày hóa đơn MISA** = hôm nay → Ctrl + S.
4. Quay lại báo cáo, bấm chạy lại → **0 dòng**. Nói: *hóa đơn đã sang MISA thì không xuất lần hai.*
5. **Dọn sau demo (bắt buộc):** xóa 2 ô vừa điền ở bước 3 → Ctrl + S → báo cáo trở lại 2 dòng.

Câu kết: *"Một đơn đi qua 9 khối, mỗi người nhập đúng phần của mình một lần; giám đốc thấy lãi trước khi nhận và lãi thật sau khi giao."*

**Nếu thầy hỏi phần khác** (mua hàng, kho, tăng ca, máy móc…): mở kịch bản tương ứng ở Phần B, hoặc trả lời bằng sơ đồ chuỗi chứng từ `LUONG-TRON.md` mục 2.

---

# B. Kịch bản đầy đủ theo khối — để sau

## 1. Tổng quan các kịch bản

Hai kiểu: **[Bấm]** = làm thao tác mới ngay khi demo · **[Xem]** = mở chứng từ của luồng trọn đã chạy 07–10/12.
Đơn demo: **Bệnh viện D, 100 tủ 6N, hợp đồng `HĐ-26/140/BVD`, hồ sơ lãi đơn `PROJ-0016`**.

| # | Kịch bản | Khối | Kiểu | Phút |
|---|---|---|---|---|
| 1 | Báo giá đơn gấp: hệ thống tính lãi, giám đốc bị chặn khi phụ phí dưới hòa vốn | K1, K7 | Bấm | 4 |
| 2 | Đơn bán tự mở hồ sơ lãi đơn, thu cọc 30% | K1 | Xem | 1,5 |
| 3 | Kế hoạch → 3 lệnh sản xuất → phiếu công đoạn có trạm máy | K2, K5 | Xem | 2 |
| 4 | Thiếu vật tư → đề nghị mua → giám đốc duyệt đơn mua → nhập kho → hóa đơn mua | K4 | Xem | 2 |
| 5 | Tăng ca gắn vào đơn; thử vượt trần 4 giờ/ngày bị chặn | K6 | Bấm + Xem | 2,5 |
| 6 | Lĩnh vật tư, nhập thành phẩm, giao hàng 3 bước duyệt | K3 | Xem | 2 |
| 7 | Hóa đơn bán tự trừ cọc, thu 70% | K1 | Xem | 1 |
| 8 | **Lãi thực của đơn so lãi dự kiến** | K7 | Xem | 2 |
| 9 | Màn hình tổng kết quý của giám đốc | K8 | Xem | 1 |
| 10 | Xuất Excel cho MISA, chống xuất trùng | K9 | Bấm | 3 |
| P | Phụ (khi thầy hỏi): máy hỏng – sửa máy | K5 | Xem | 1,5 |

**Bản 10 phút:** dùng Phần A (kịch bản MVP) ở trên.
**Bản đầy đủ:** 1 → 10, khoảng 21 phút.

Câu mở đầu gợi ý: *"Bài toán của xưởng: nhận đơn gấp mà không biết lãi hay lỗ, làm xong cũng không biết lãi thật bao nhiêu. Demo đi một đơn gấp 100 tủ từ báo giá tới lúc biết lãi thật và chuyển số sang MISA."*

---

## 2. Từng kịch bản và cách bấm

### Kịch bản 1 — Báo giá đơn gấp, giám đốc duyệt phụ phí [Bấm] (K1, K7)

**Ý cần nói:** kinh doanh biết ngay đơn gấp **lỗ** nếu không thu phụ phí; giám đốc không duyệt được dưới mức hòa vốn.

| Bước | User | Bấm | Thấy |
|---|---|---|---|
| 1.1 | `kinhdoanh@` | Tìm "Quotation" (báo giá) → **+ Add Quotation** | Form báo giá trống |
| 1.2 | | **Chọn khách trước:** **Bệnh viện D** (ô Price List tự thành **Niêm yết**) · rồi bảng hàng: thêm dòng `LOCKER-6N`, số lượng **100** | Đơn giá tự hiện **2.007.000** (giá niêm yết 2.230.000 − 10% kênh dự án, do `Pricing Rule` (quy tắc giá) tự áp) |
| 1.3 | | Kéo xuống mục **Đơn lớn/gấp CKKLT (K1, K7)**: tick **Đơn lớn/gấp** · **Ngày giao hứa** = hôm nay + 15 ngày · **Tăng ca dự kiến** 3.040.000 · **Xe thuê dự kiến** 6.000.000 · **Cước lô thép nhỏ dự kiến** 0 → **Lưu** (`Ctrl + S`) | **Giá thành đầy đủ** 193.953.049,50 · **Lãi theo bảng** 6.746.950,50 · **Lãi không phụ phí −2.293.049,50** · **Phụ phí hòa vốn 1,14%** |
| 1.4 | | Nút **Actions** (hành động) → **CKKLT Gửi giám đốc duyệt** | Trạng thái "CKKLT Chờ GĐ duyệt". (Đơn thường thì chỉ có "CKKLT Gửi khách", không qua giám đốc) |
| 1.5 | `giamdoc@` | Mở cùng báo giá (chuông thông báo hoặc danh sách Quotation) → ô **Phụ phí chọn (%) — giám đốc nhập** = **0,5** → Lưu → Actions → **CKKLT Giám đốc duyệt** | **Bị chặn**: "Phụ phí 0.5% thấp hơn mức hòa vốn 1.14%. Nhập 'Lý do duyệt dưới hòa vốn' nếu vẫn muốn duyệt." |
| 1.6 | | Đổi phụ phí thành **12** → Lưu → Actions → **CKKLT Giám đốc duyệt** | Thêm dòng **Phụ phí đơn gấp 24.084.000**; **Lãi dự kiến cuối 21.790.950,50**; trạng thái "CKKLT Đã duyệt" |

**Nói thêm:** số 2.007.000, 1,14%, 21.790.950,50 trùng đúng báo giá `SAL-QTN-2026-00011` của luồng trọn → "báo giá vừa bấm chính là bước đầu của đơn sẽ xem tiếp".
Báo giá thử này **dừng ở đây**, không tạo đơn bán (nên không ảnh hưởng số liệu báo cáo). Từ kịch bản 2 chuyển sang đơn đã chạy sẵn.

**Cấu hình nằm ở đâu (khi thầy hỏi):** trường đơn gấp = Custom Field (trường thêm) trên `Quotation` · luồng duyệt = Workflow "CKKLT Duyệt báo giá đơn gấp" · phép tính lãi và chặn hòa vốn = mã Python trong app `ckklt` (hook) · % giảm theo kênh = `Pricing Rule`.

### Kịch bản 2 — Đơn bán tự mở hồ sơ lãi đơn, thu cọc [Xem] (K1)

| Bước | User | Mở | Thấy / nói |
|---|---|---|---|
| 2.1 | `kinhdoanh@` | Báo giá `SAL-QTN-2026-00011` | Báo giá gốc của đơn, "CKKLT Đã duyệt", phụ phí 12% |
| 2.2 | `kinhdoanh@` | Đơn bán `SAL-ORD-2026-00027` | Mẫu thanh toán **Cọc 30% – 70%**, số hợp đồng `HĐ-26/140/BVD` (tab More Info → Additional Info), trạng thái Completed. **Kinh doanh không thấy `PROJ-0016`** (không có quyền Project; ô Project trên form bị ẩn) — muốn chỉ hồ sơ lãi đơn thì dùng `giamdoc@`, tab Connections → Project 1. Nói: *"bấm Submit đơn bán là hệ thống tự mở một hồ sơ để gom mọi chi phí của đơn này"* |
| 2.3 | `ketoan@` | Phiếu thu `ACC-PAY-2026-00007` | Cọc **74.178.720** (30% × 247.262.400 có VAT) |

### Kịch bản 3 — Kế hoạch, lệnh sản xuất, phiếu công đoạn [Xem] (K2, K5)

| Bước | User | Mở | Thấy / nói |
|---|---|---|---|
| 3.1 | `quandoc@` | `Production Plan` (kế hoạch sản xuất) `MFG-PP-2026-00047` | Gắn đơn bán; 1 dòng sản phẩm + 2 dòng bán thành phẩm (thân, cánh) |
| 3.2 | `quandoc@` | 3 `Work Order` (lệnh sản xuất): `MFG-WO-2026-00045` (tủ, 100) · `…00046` (thân `THAN-01`, 100) · `…00047` (cánh `CANH-01`, **600**) | Nói: *BOM 3 cấp — 1 tủ = 1 thân + 6 cánh, 100 tủ → 600 cánh*. Cả 3 lệnh Completed |
| 3.3 | `totruong@` | Từ lệnh thân → Connections → `Job Card` (phiếu công đoạn) | 36 phiếu thân (6 công đoạn, chia lô); mỗi phiếu có ô **Workstation** (trạm máy, K5) |

### Kịch bản 4 — Mua vật tư thiếu [Xem] (K4)

| Bước | User | Mở | Thấy / nói |
|---|---|---|---|
| 4.1 | `kho@` | `Material Request` (đề nghị mua) `MAT-MR-2026-00005` | **12 dòng** phụ kiện, bao bì, bột sơn — hệ thống tự tính từ BOM × 100 trừ tồn. **Không có thép** vì tồn 13.027 kg ≥ cần 2.257 kg |
| 4.2 | `ketoan@` | Đơn mua `DH-26-1210-01` | 34.533.088; đã qua giám đốc duyệt (Workflow "CKKLT Duyệt đơn mua": kế toán chỉ có nút gửi duyệt, không tự Submit được) |
| 4.3 | `kho@` | Phiếu nhập `MAT-PRE-2026-00015` | Nhận đủ theo đơn, 34.533.088 |
| 4.4 | `ketoan@` | Hóa đơn mua `ACC-PINV-2026-00011` | Bằng phiếu nhập; ô Project **trống** — nói: *vật tư tính vào lãi đơn qua giá vốn xuất kho, gắn thêm ở đây là cộng hai lần* |

### Kịch bản 5 — Tăng ca gắn vào đơn [Bấm + Xem] (K6)

| Bước | User | Bấm / mở | Thấy / nói |
|---|---|---|---|
| 5.1 | `hanhchinh@` | Danh sách `Shift Assignment` (phân ca), lọc **Đơn (dự án) tăng ca** = `PROJ-0016` | **10 phiếu** "CKKLT Tăng ca đã duyệt": 6 người ngày 08/12, 4 người ngày 09/12, mỗi người 4 giờ |
| 5.2 | `hanhchinh@` | **+ Add Shift Assignment**: một nhân viên bất kỳ (vd. NV-014), ca **Ca 1 tăng ca**, ngày làm việc kế tiếp, **Giờ tăng ca dự kiến = 5** → Lưu | **Bị chặn**: "Không lưu được phiếu tăng ca của Thợ CNC 014 (mẫu) ngày …: giờ tăng ca 5 vượt trần 4 giờ/ngày. Bớt giờ hoặc bỏ dòng này rồi lưu lại." Nói: *luật lao động giới hạn tăng ca, hệ thống chặn ngay lúc lập phiếu* |
| 5.3 | | (không cần lưu) Đóng form, hoặc xóa bản nháp nếu đã lưu được | — |
| 5.4 | `ketoan@` | Project `PROJ-0016` | Tổng chi phí tăng ca **3.040.000** = 40 giờ × 76.000, đến từ 10 `Timesheet` (bảng giờ công) `TS-2026-00023…00032` do máy chấm công → Attendance (chấm công) tự sinh |

### Kịch bản 6 — Kho và giao hàng [Xem] (K3)

| Bước | User | Mở | Thấy / nói |
|---|---|---|---|
| 6.1 | `kho@` | `Stock Entry` (phiếu kho) lĩnh vật tư `MAT-STE-2026-00056` (thân), `…00057` (cánh) | Lĩnh theo lệnh, không lĩnh tự do |
| 6.2 | `kho@` | `MAT-STE-2026-00061` | Nhập kho **100 tủ** thành phẩm, mang `PROJ-0016`; giá nhập 1 tủ 1.487.544,50 = giá thành BOM |
| 6.3 | `kho@` | Phiếu giao `MAT-DN-2026-00014` (60 tủ + dòng phụ phí) và `…00015` (40 tủ) | Trạng thái "CKKLT Đã ghi xuất". Kéo xuống lịch sử (Timeline) cuối form — chưa bấm thử, nếu không hiện thì mở Workflow "CKKLT Xuất hàng" để chỉ sơ đồ: 3 người bấm lần lượt **kinh doanh Gửi yêu cầu xuất → kế toán Xác nhận đủ điều kiện xuất → thủ kho Ghi xuất kho**. Nói: *kế toán kiểm tiền cọc rồi kho mới được xuất* |

### Kịch bản 7 — Hóa đơn và thu đủ [Xem] (K1)

| Bước | User | Mở | Thấy |
|---|---|---|---|
| 7.1 | `ketoan@` | Hóa đơn bán `ACC-SINV-2026-00008` | 247.262.400 có VAT; bảng Advances (tiền ứng trước) tự trừ cọc 74.178.720; trạng thái **Paid** |
| 7.2 | `ketoan@` | Phiếu thu `ACC-PAY-2026-00008` | Thu 70% = **173.083.680** |

### Kịch bản 8 — Lãi thực của đơn [Xem] (K7) ★ điểm nhấn

| Bước | User | Mở | Thấy / nói |
|---|---|---|---|
| 8.1 | `giamdoc@` | Báo cáo **Lãi đơn**, lọc Dự án `PROJ-0016` | Doanh thu **224.784.000** · giá vốn xuất kho 148.754.396 · xe thuê 6.000.000 · tăng ca 3.040.000 · phụ phí ngoài sản xuất 24.835.700 · phụ phí công suất 20.362.900 · **Lãi thực 21.791.003,99** so **lãi dự kiến 21.790.950,50** · chênh +53,49 (làm tròn) |
| 8.2 | | Nói | *Lãi thực khớp dự kiến vì đơn chạy đúng kế hoạch (tăng ca 40 giờ, xe 6 triệu). Nếu xe hay tăng ca phát sinh thêm, cột Chênh lớn lên đúng bằng phần đó — đơn `PROJ-0002` chênh −3,6 triệu là ví dụ* |
| 8.3 | `kinhdoanh@` | (tùy chọn) mở báo cáo Lãi đơn | **Bị chặn** — chỉ giám đốc, kế toán xem lãi |

**Khi thầy hỏi "sao không dùng lãi gộp có sẵn của ERPNext":** `Project` có ô lãi gộp (`gross_margin`) ~29% nhưng chưa trừ chi phí chung (2 phụ phí, 45,2 triệu) → phải có báo cáo riêng.

### Kịch bản 9 — Tổng kết quý của giám đốc [Xem] (K8)

| Bước | User | Mở | Thấy |
|---|---|---|---|
| 9.1 | `giamdoc@` | Thanh bên trái → **CKKLT Tổng kết quý** | Thẻ số: đơn bán trong quý **15**, doanh thu quý **913.880.160** (có 224.784.000 của đơn), lệnh đang chạy **16** (3 lệnh của đơn đã xong nên không tính) |
| 9.2 | | Bấm liên kết **Lãi đơn** trong trang | Về đúng báo cáo của kịch bản 8 |
| 9.3 | `kinhdoanh@` | (tùy chọn) Thanh bên | Không có "Họp tuần", "Họp tháng" — trang báo cáo theo vai trò |

### Kịch bản 10 — Xuất Excel cho MISA, chống xuất trùng [Bấm] (K9)

**Ý cần nói:** ERPNext không có hệ thống tài khoản và hóa đơn điện tử Việt Nam → sổ sách, thuế vẫn ở MISA; hệ thống xuất Excel để kế toán nhập, và **không xuất trùng**.

| Bước | User | Bấm | Thấy |
|---|---|---|---|
| 10.1 | `ketoan@` | Báo cáo **CKKLT Xuất Excel cho MISA - Hóa đơn bán**, từ 07/12 đến 10/12/2026 | **2 dòng** (tủ, phụ phí), Σ thành tiền 224.784.000, tiền thuế GTGT 22.478.400, % thuế GTGT 10, có Mã khách hàng / Mã hàng MISA |
| 10.2 | | Nút **⋯ / Menu → Export** → chọn Excel → mở file tải về | File `.xlsx` cùng 2 dòng (mẫu đối chiếu: `docs/3-module/K9-dong-bo-misa/mau/luong-tron-hoa-don-ban.xlsx`) |
| 10.3 | | Mở hóa đơn `ACC-SINV-2026-00008` → điền **Số hóa đơn MISA** (vd. `DEMO-0001`) và **Ngày hóa đơn MISA** → Lưu | Lưu được dù hóa đơn đã Submit. Nói: *hóa đơn điện tử thật phát hành ở MISA, kế toán chép số về đây* |
| 10.4 | | Chạy lại báo cáo 10.1 | **0 dòng** — hóa đơn đã chuyển sang MISA không xuất lần hai |
| 10.5 | | **Dọn sau demo:** xóa hai ô vừa điền ở 10.3 → Lưu | Báo cáo trở lại 2 dòng (để lần sau demo lại được) |

Hai báo cáo cùng kiểu (mở nếu còn giờ, cùng kỳ 07–10/12): **CKKLT Xuất vật tư tháng cho MISA** → 14 dòng nguyên vật liệu, Σ 105.555.370, không có thân / cánh ·
**CKKLT Xuất Excel cho MISA - Hóa đơn mua** → bộ lọc **Hình thức mua**: "Qua kho" 12 dòng, "Không qua kho" 1 dòng (cước xe thuê); MISA nhập mỗi loại một file, nên xuất hai lần.

### Kịch bản phụ P — Máy hỏng và sửa máy [Xem] (K5)

| Bước | User | Mở | Thấy |
|---|---|---|---|
| P.1 | `quandoc@` | `Asset Repair` (phiếu sửa tài sản) `ACC-ASR-2026-00001` | Máy `MC-CH30-02` (chấn CNC), hỏng 12/11 14:10, giao 13/11 11:00, dừng 20,83 giờ, phụ tùng 3.200.000 |
| P.2 | `quandoc@` | Báo cáo **CKKLT Năng lực còn trống theo tuần**, trạm Chấn CNC, 09/11 → 15/11/2026 | Cột **Dừng máy 680** phút — máy hỏng làm giảm năng lực, kế hoạch nhìn thấy ngay |

---

## 3. Khi thầy hỏi — mở đâu

| Câu hỏi | Mở |
|---|---|
| "Đổi nghiệp vụ thì sửa ở đâu?" | `docs/4-trien-khai/03-anh-xa-doctype.md` (cột cuối) · mục 2 của `docs/3-module/K?-…/trien-khai.md` (cột "Mức xây") |
| "Có sửa mã ERPNext không?" | Không: mọi thứ nằm trong app `apps/ckklt` — Custom Field, Workflow, quyền xuất ra `fixtures`; code trong `apps/ckklt/ckklt/hooks.py` |
| "Luồng duyệt này cấu hình ở đâu?" | Quản trị → tìm "Workflow" → mở workflow có tiền tố "CKKLT" (có sơ đồ trạng thái) |
| "Số nào đo thật, số nào giả định?" | `docs/4-trien-khai/LUONG-TRON.md` mục 3 (cột Nguồn) và mục 6 (chỗ còn nghi) |
| "Toàn bộ chuỗi chứng từ của đơn?" | `LUONG-TRON.md` mục 2 (sơ đồ mã chứng từ) |
| "Trợ lý tài liệu (RAG) đâu?" | Khối K10, đang hoàn thiện riêng, không thuộc luồng chứng từ này |

---

## 4. Sự cố khi demo

| Triệu chứng | Xử lý |
|---|---|
| Trang trắng / không vào được `localhost:8100` | Chờ thêm 1–2 phút; `docker compose logs -f frappe` xem còn đang dựng giao diện không |
| Không thấy nút Actions / nút duyệt | Sai người (kiểm góc phải trên) hoặc chưa **Lưu** form — Workflow chỉ hiện nút sau khi lưu |
| Đơn giá báo giá ra **1.806.300** (giảm hai lần) | Ô Price List đang là "Standard Selling" (bảng này đã là giá sau giảm 2.007.000, rồi bị giảm thêm 10%). Đổi Price List thành **Niêm yết** → giá về 2.007.000. Phòng tránh: luôn chọn khách trước khi thêm hàng (đã gặp khi kiểm 10/12) |
| Đơn giá ra 2.230.000 (không giảm) | Khách không thuộc nhóm "Dự án" — kiểm đúng "Bệnh viện D" |
| Báo cáo MISA ra 0 dòng ngay từ đầu | Lần trước quên dọn bước 10.5 → xóa ô Số / Ngày hóa đơn MISA của `ACC-SINV-2026-00008` |
| Quên mật khẩu | `dev\.env` (mở trên máy, không chiếu) |

**Không bấm khi demo:** "Update Cost" ở BOM Update Tool (làm đổi giá thành) · hủy (Cancel) bất kỳ chứng từ nào của `PROJ-0016`.

---

## 5. Ghi lệch khi bấm thử

| Ngày | Kịch bản · bước | Thấy gì khác tài liệu | Đã xử lý |
|---|---|---|---|
| 10/12 | Phần A bước 1 (giá) | Trước khi lưu, Rate hiện 2.230.000; lưu xong thành 2.007.000 | Đã ghi vào bước 1.3 |
| 10/12 | Làm quen giao diện (chuông thông báo) | `kinhdoanh@` nhận thông báo "Kế hoạch sản xuất MFG-PP-2026-00047 đã nộp" nhưng bấm vào báo "Not permitted" — kinh doanh **không có quyền đọc `Production Plan`** (REST 403) | **Chưa sửa.** Hai cách: cho Sales User quyền đọc `Production Plan` (Custom DocPerm, chỉ read) hoặc bỏ kinh doanh khỏi người nhận / ghi đủ thông tin trong nội dung thông báo. Khi demo: không bấm thông báo này bằng `kinhdoanh@` |
| 12/12 | Phần A bước 3.1–3.2, kịch bản 2.2 | Ô **Project** không hiện trên form đơn bán đã nộp (mục Accounting Dimensions bị ẩn); Connections không có Production Plan, Payment Entry; `kinhdoanh@` chỉ thấy Delivery Note, Quotation, Stock Reservation Entry | Đã sửa 3 dòng: chỉ Project qua Connections bằng `giamdoc@` |
