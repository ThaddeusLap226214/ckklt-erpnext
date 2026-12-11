# K7 — Triển khai và nghiệm thu (bước ⑦ Dựng, bước ⑧ Nghiệm thu)

Ngày làm: 09/12/2026 · nhánh `feat/trien-khai-k4-k3-k7` · site `ckklt.localhost` (ERPNext/Frappe v16.35.0).
Thiết kế gốc: `thiet-ke.md` (mục 3 bảng ③, mục 5 kịch bản, mục 6 quyết định). Nhật ký thao tác: `../../4-trien-khai/NhatKy_ThucHien.md` mục "09/12/2026 — Triển khai K7".
Mọi số trong kịch bản là **Giả định** của mô hình doanh nghiệp; số "máy ra" dưới đây là **đo thật** từ `scripts/1_ERPNext/trien_khai/k7_nghiem_thu.py` (kết quả thô: `k7_nghiem_thu_ket_qua.json`).

## 1. Yêu cầu ← bằng chứng

| Yêu cầu | Bằng chứng (kiểm cái gì) | Trạng thái |
|---|---|---|
| Giá thành đầy đủ có đủ **7 mẫu** (kể cả 5 mẫu mới và 1K chưa có định mức) | `Item.ckklt_gia_thanh_day_du` của 7 mẫu so với số tính tay độc lập (vật tư từ `DinhMuc_CongDoan_7Mau.md` mục 5.1 + hệ số phút từ mục 3 × chi phí trạm và ngoài sản xuất ÷ 1.300); 7/7 lệch ≤ 3,8 đ. 6N = 1.939.530,495 (số K1 đã dùng) | Khớp |
| Kịch bản A: lãi dự kiến và phụ phí Đơn 3 (−3.642.400 · 2,27% · +15.624.800) | Đọc lại `SAL-QTN-2026-00004` (K1) bằng `giamdoc@`; thêm báo giá 7 mẫu × 10 tủ `SAL-QTN-2026-00008`: lãi theo bảng dùng giá thành đầy đủ từng mẫu | Khớp (4 số lệch ≤ 40 đ do làm tròn 1.939.530,495) |
| Kịch bản B: lãi thực Đơn 3 theo **giá vốn xuất kho** = lãi dự kiến (+15.624.800, 8,69%) | Phiếu giao `MAT-DN-2026-00007` (80 tủ), hóa đơn `ACC-SINV-2026-00007`, xe thuê `ACC-PINV-2026-00005` (K4 tạo), tăng ca `TS-2026-00002`; báo cáo "Lãi đơn" dòng `PROJ-0002` | Khớp: lãi thực 15.624.800,4; chênh +40 so với báo giá (làm tròn) |
| Minh họa B2: bắt phần không lường trước (thêm 1 xe + 8 giờ → 12.016.800, chênh −3.608.000) | `ACC-PINV-2026-00009`, `TS-2026-00004` | Khớp |
| Làm lại / bảo hành theo đơn đi một đường (phiếu xuất kho gắn dự án) | `MAT-STE-2026-00051` (Material Issue 1 tủ, `PROJ-0003`): "Làm lại, bảo hành" = 1.487.543,91 = giá tồn; lãi thực giảm đúng bấy nhiêu, doanh thu và giá vốn không đổi | Khớp |
| Vật tư sản xuất không bị tính hai lần (giá vốn từ phiếu giao, không từ `Project`) | `PROJ-0001` (đơn MVP, hồ sơ cũ): lãi thực mới 20.231.000 = số MVP 20.231.009 (lệch 9 đ do giá tồn) → đổi nguồn không đổi lãi | Khớp |
| Dòng `PHU-PHI-DON-GAP` (hàng dịch vụ có `project`) không làm giá vốn sai (mục "Kiểm khi dựng" của thiết kế) | Giá vốn `PROJ-0002` = 119.003.519,6 = đúng 80 × giá tồn tủ; phụ phí 19.267.200 không có giá vốn (chưa từng mua nên `Gross Profit` lấy giá mua gần nhất = 0) | Khớp |
| Chỉ quản đốc chốt định mức; KD, thủ kho, kế toán được báo | `giamdoc@` (có `Manufacturing User`) Gửi BOM bị chặn; `quandoc@` Gửi được; thông báo "CKKLT Định mức mới có hiệu lực" tới `ketoan@`, `kho@`, `kinhdoanh@`, `quandoc@` | Khớp |
| Kế toán giá thành chạy `BOM Update Tool` (C2 #5) | `ketoan@` có quyền và tạo được `BOM Update Log`, nhật ký chạy xong; `kinhdoanh@` không có quyền | Quyền khớp. **Phát hiện:** lần chạy đầu làm giá thành 6N tụt từ 1.487.544 xuống 1.022.243 vì dữ liệu kho lúc đó (L13); đã dựng lại, rồi **sửa gốc 09/12** (BOM tính theo bảng giá mua, bấm 2 lần không đổi) |
| Báo cáo giá thành 7 mẫu; giá và lãi theo kênh; giá lẻ −4% chỉ từ 5 tủ | `giamdoc@` chạy 2 báo cáo; khách lẻ 4 tủ = 2.230.000, 5 tủ = 2.140.800 (`SAL-QTN-2026-00009`, `…00010`) | Khớp |

**Chỗ còn nghi**
1. Chưa bấm trên giao diện (form), chỉ chạy REST bằng user mẫu: quyền và logic server kiểm thật; bố cục báo cáo (cột, định dạng tiền), nút hiện / ẩn của `BOM` theo quyền chưa chụp. Danh sách màn hình ở mục 4.
2. Phụ phí 5 mẫu mới + 1K dùng **cách tôi chọn** (mục 5, L1): hệ số = tổng phút ÷ phút 6N. Cách khác (hệ số G51) cho số khác, đặc biệt 6V. Cần Claude chính / Lập xác nhận cách chia.
3. Mọi phút công đoạn 7 mẫu là Giả định chưa bấm giờ (G41–G49); số giá thành 5 mẫu mới và 1K chỉ chắc bằng các phút đó.
4. Tăng ca (K6), xe thuê (K4), phiếu xuất (K3.C9) dùng chứng từ thử thay khối chưa dựng / dựng song song; số 76.000 đ/giờ là Giả định K8. **Đã kiểm lại 10/12 bằng chứng từ thật của cả chuỗi (đơn gấp 100 tủ `PROJ-0016`, K6 chấm công thật, K4 hóa đơn xe thật, K3 phiếu giao qua Workflow): lãi thực 21.791.004 so lãi dự kiến 21.790.951, chênh +53; xem `../../4-trien-khai/LUONG-TRON.md`.** Báo cáo "Lãi đơn" không phải sửa.
5. `BOM Update Tool` đã sửa (09/12, L13): mọi BOM tính vật tư theo bảng giá mua `Standard Buying` (`rm_cost_as_per` = `Price List`), không theo trung bình `Bin` nên bấm lúc nào cũng ra cùng số; xem L13 và mục 6.

## 2. Dòng thiết kế ③ → đã dựng gì → nằm ở đâu

Mức xây: Có sẵn · Thêm trường · Cấu hình · Code. Nơi: **fixture** = tạo trên site, Claude chính xuất bằng `export-fixtures` · **script** = `scripts/1_ERPNext/trien_khai/` dựng lại từ site sạch · **app** = `apps/ckklt`.

| Dòng ③ | Đã dựng gì | Nằm ở đâu | Mức |
|---|---|---|---|
| C1 #1, #3, #4, #5 | Dùng nguyên `Item`, `BOM`, `BOM Operation`, `BOM` bản mới. **BOM 1K mới** (thân `THAN-07`, cánh `CANH-07`, tủ `BOM-LOCKER-1K-001`) từ `DinhMuc_CongDoan_7Mau.md` mục 2.7 và 3; 6 mẫu còn lại do K2 dựng | script `k7_du_lieu.py` (dùng lại hàm của `k2_du_lieu.py`) | Có sẵn |
| C1 #2 | 4 `Custom Field` trên `Item` (1 Section Break + `ckklt_kich_thuoc`, `ckklt_do_day_thep`, `ckklt_hinh_thuc_sx`); điền 7 mẫu (6N, 4N, 3N, 6V, 1T làm sẵn; 2K, 1K theo đơn; thép 0,6 mm) | fixture (`Custom Field`) + script `k7_du_lieu.py` | Thêm trường |
| C1 #6 | `Custom DocPerm` `BOM`: chép quyền chuẩn của `Manufacturing Manager`, `Manufacturing User`, rồi tắt Gửi và Hủy của `Manufacturing User` (3 dòng, kèm 1 dòng đọc cho "CKKLT Kế toán giá thành") | fixture (`Custom DocPerm`) | Cấu hình |
| C1 #7 | `Notification` "CKKLT Định mức mới có hiệu lực": sự kiện Gửi `BOM` → `Manufacturing Manager`, `Stock User`, `Sales User`, `CKKLT Kế toán giá thành`; kênh System Notification | fixture (`Notification`) | Cấu hình |
| C2 #1, #2, #3 | Có sẵn: giá vật tư, `Workstation Cost`, `BOM.total_cost` (K2 đã dựng) | — | Có sẵn |
| C2 #4 | Phụ phí ngoài sản xuất và công suất chưa dùng cho **đủ 7 mẫu** (trước chỉ 6N); hook `gia_thanh.py` tự cộng `ckklt_gia_thanh_day_du` | script `k7_du_lieu.py` + app (`gia_thanh.py`, đã có 04/12) | Code |
| C2 #5 | `Custom DocPerm` `BOM Update Tool` (2 dòng) và `BOM Update Log` (3 dòng) cho "CKKLT Kế toán giá thành" | fixture (`Custom DocPerm`) | Cấu hình |
| C2 #6 | Query Report "CKKLT Giá thành 7 mẫu" (vật tư từ `BOM Explosion Item`, chuyển đổi, giá thành sản xuất, 2 phụ phí, giá thành đầy đủ) | fixture (`Report`) | Code |
| C3 #1, #2, #4 | Dùng lại K1 (bảng giá "Niêm yết", `Pricing Rule` lẻ `min_qty` 5, nhóm khách) | — | Có sẵn / Cấu hình |
| C3 #3 | Query Report "CKKLT Giá và lãi theo kênh" (4 giá, 4 lãi/tủ; mức giảm đọc từ `Pricing Rule`) | fixture (`Report`) | Code |
| C4 #1–#6 | Dùng nguyên bản 04/12 (`bao_gia.py`, `Workflow`); chỉ đo lại | app + fixture cũ | Thêm trường / Code |
| C5 #1 | Hook tự mở `Project` (K1) — đã có | app `du_an.py` | Code |
| C5 #2, #3 | `Purchase Invoice Item.project` (xe thuê), `Timesheet Detail.project` (tăng ca, `Activity Type` thử 76.000) — có sẵn | — | Có sẵn |
| C5 #4 | Phiếu `Stock Entry` loại `Material Issue` gắn `project` — ô có sẵn, không cần cấu hình thêm (sửa thiết kế "Cấu hình" → "Có sẵn") | — | Có sẵn |
| C5 #5, #6 | Hóa đơn bán từ đơn; `Gross Profit` nhóm Project — có sẵn | — | Có sẵn |
| C5 #7 | Script Report **"Lãi đơn"** (14 cột): doanh thu và giá vốn lấy từ `Gross Profit` nhóm Project, trừ xe thuê, tăng ca, làm lại / bảo hành, phụ phí ngoài SX và công suất (chuẩn × SL hóa đơn); so lãi dự kiến báo giá nguồn. Thay Query Report cũ (`SQL_LAI_DON` đã bỏ khỏi `cau_hinh_ckklt.py`, mục "Lãi đơn" đã gỡ khỏi `fixtures/report.json`) | app `apps/ckklt/ckklt/ckklt/report/lãi_đơn/` (3 file + JSON) | Code |

### 2.1 Cấu hình đã tạo trên site (danh sách để xuất fixtures)

Custom Field 4 (Item: `ckklt_sec_quy_cach`, `ckklt_kich_thuoc`, `ckklt_do_day_thep`, `ckklt_hinh_thuc_sx`) · Custom DocPerm 8 dòng (`BOM` 3, `BOM Update Tool` 2, `BOM Update Log` 3) · Notification 1 ("CKKLT Định mức mới có hiệu lực") · Report (Query, module CKKLT) 2: "CKKLT Giá thành 7 mẫu", "CKKLT Giá và lãi theo kênh" · Report chuẩn trong app 1: "Lãi đơn" (đã đồng bộ lên site bằng `bench … reload-doc ckklt report lãi_đơn`; trước đó là Query Report `is_standard` No, đã chuyển thành Script Report `is_standard` Yes). Không thêm Role, Property Setter, Workflow, hook. Dữ liệu (không vào fixtures): Item `THAN-07`, `CANH-07`, 3 BOM của 1K, giá trị 3 ô quy cách + 2 phụ phí của 7 mẫu, `Activity Type` "Tăng ca xưởng 76k (K7 thử)".

Khi xuất fixtures nhớ: `report.json` sẽ có 2 Query Report mới; mục "Lãi đơn" Query cũ đã bị xóa khỏi file (nếu còn thì `migrate` sẽ biến báo cáo trở lại thành Query).

## 3. Kết quả nghiệm thu

Ngày chứng từ theo kịch bản (giao 05–06/12 thay 01–02/12: sau mọi bút toán kho đã có để không làm lùi sổ kho của chứng từ cũ). Đăng nhập đúng user: `kinhdoanh@`, `giamdoc@`, `ketoan@`, `quandoc@`, `kho@`; Administrator chỉ cho bước thay K3.C9 (ghi xuất), tạo `Activity Type` thử, hủy chứng từ thử và đọc đối chiếu.
Tổng: **71/71 mục khớp** (một số có sai số do làm tròn, ghi chú ở cột Khớp?).

### A1 — Giá thành đầy đủ 7 mẫu (đ/tủ)

Hệ số = tổng phút công đoạn tủ (đọc từ BOM trên site: thân + cánh + tủ) ÷ 141,5 phút của 6N. Cột "số tay" = vật tư theo tài liệu + hệ số theo bảng phút tài liệu × 883.977 (chi phí trạm 635.620 + ngoài sản xuất 248.357, mỗi tủ 6N, đều ÷ 1.300).

| Mẫu | Hệ số | Vật tư | Chuyển đổi | Sản xuất (giá tồn) | Ngoài SX | Công suất | **Đầy đủ (máy)** | Số tay | Khớp? |
|---|---|---|---|---|---|---|---|---|---|
| 6N | 1,000 | 1.055.554 | 431.991 | 1.487.544 | 248.357 | 203.629 | **1.939.530** | 1.939.531 | Khớp |
| 4N | 0,842 | 887.906 | 366.711 | 1.254.618 | 209.042 | 168.290 | **1.631.950** | 1.631.946 | Khớp (lệch 3,7) |
| 3N | 0,761 | 804.382 | 333.438 | 1.137.820 | 189.033 | 150.354 | **1.477.207** | 1.477.204 | Khớp (lệch 3,3) |
| 6V | 1,090 | 1.055.577 | 477.235 | 1.532.811 | 270.648 | 215.437 | **2.018.896** | 2.018.893 | Khớp (lệch 3,1) |
| 1T | 0,637 | 563.074 | 282.418 | 845.491 | 158.141 | 122.315 | **1.125.947** | 1.125.946 | Khớp |
| 2K | 0,790 | 812.742 | 343.777 | 1.156.519 | 196.229 | 158.432 | **1.511.180** | 1.511.177 | Khớp (lệch 2,1) |
| 1K | 0,706 | 712.685 | 309.576 | 1.022.260 | 175.342 | 139.178 | **1.336.780** | 1.336.779 | Khớp |

Vật tư máy khớp từng số của `DinhMuc_CongDoan_7Mau.md` mục 5.1 (887.906, 804.382, 1.055.577, 563.074, 812.742, 712.685) — bằng chứng độc lập BOM nạp đúng định mức. Lệch ≤ 3,8 đ do hai phụ phí làm tròn về đồng khi nạp.

### A2 — Báo giá 7 mẫu × 10 tủ, kênh dự án (−10%), `SAL-QTN-2026-00008`

| Mục | Mong đợi | Máy ra | Khớp? |
|---|---|---|---|
| Doanh thu (Σ 7 giá niêm yết × 0,9 × 10) | 119.574.000 | 119.574.000 | Khớp |
| Giá thành đầy đủ × SL (Σ 7 mẫu × 10) | 110.414.909,27 | 110.414.909,27 | Khớp |
| Lãi theo bảng | 9.159.090,73 | 9.159.090,73 | Khớp |

### A3 — Kịch bản A: Đơn 3 (`SAL-QTN-2026-00004`, đọc lại bằng `giamdoc@`)

| Mục | Mong đợi | Máy ra | Khớp? |
|---|---|---|---|
| Đơn giá sau giảm dự án | 2.007.000 | 2.007.000 | Khớp |
| Giá thành đầy đủ × SL | 155.162.400 | 155.162.439,6 | Khớp, lệch làm tròn 39,6 đ |
| Lãi theo bảng | 5.397.600 | 5.397.560,4 | Khớp, lệch 39,6 đ |
| Lãi không phụ phí | −3.642.400 | −3.642.439,6 | Khớp, lệch 39,6 đ |
| Phụ phí hòa vốn | 2,27% | 2,27% | Khớp |
| Phụ phí 12% | 19.267.200 | 19.267.200 | Khớp |
| Lãi dự kiến cuối | 15.624.800 | 15.624.760,4 | Khớp, lệch 39,6 đ |
| Trạng thái | CKKLT Đã duyệt | CKKLT Đã duyệt | Khớp |

Bước "phụ phí 0,5% bị chặn" K1 đã chạy trên cùng báo giá (K1 mục 3); không lặp lại.

### B — Kịch bản B: lãi thực Đơn 3 (`PROJ-0002`, `SAL-ORD-2026-00003`)

Đơn có sẵn từ K1 (đã cọc 59.342.976). Chứng từ thêm: phiếu giao `MAT-DN-2026-00007` (80 tủ, qua Workflow "CKKLT Xuất hàng": `kinhdoanh@` → `ketoan@` → Administrator thay thủ kho), hóa đơn bán `ACC-SINV-2026-00007` (từ đơn, ngày 06/12), hóa đơn mua xe thuê `ACC-PINV-2026-00005` (2 × 3.000.000, **do nghiệm thu K4 tạo**, K7 dùng lại), tăng ca `TS-2026-00002` (40 giờ × 76.000).

| Mục | Mong đợi | Máy ra | Chứng từ | Khớp? |
|---|---|---|---|---|
| Doanh thu (160.560.000 + phụ phí 19.267.200) | 179.827.200 | 179.827.200 | `ACC-SINV-2026-00007` | Khớp |
| Giá vốn xuất kho (80 × 1.487.544) | 119.003.520 | 119.003.519,63 | `MAT-DN-2026-00007` | Khớp |
| `Gross Profit` có sẵn | 60.823.680 | 60.823.680,37 | báo cáo Lãi đơn | Khớp |
| Xe thuê | 6.000.000 | 6.000.000 | `ACC-PINV-2026-00005` | Khớp |
| Tăng ca | 3.040.000 | 3.040.000 | `TS-2026-00002` | Khớp |
| Làm lại, bảo hành | 0 | 0 | — | Khớp |
| Phụ phí ngoài SX 80 × 248.357 | 19.868.560 | 19.868.560 | `Item.LOCKER-6N` | Khớp |
| Phụ phí công suất 80 × 203.629 | 16.290.320 | 16.290.320 | `Item.LOCKER-6N` | Khớp |
| **Lãi thực** | **15.624.800** | **15.624.800,37** | `PROJ-0002` | Khớp |
| Lãi thực (% doanh thu) | 8,69 | 8,69 | — | Khớp |
| Chênh so lãi dự kiến cuối của báo giá | 0 | +39,97 | `SAL-QTN-2026-00004` | Khớp, lệch làm tròn |
| `giamdoc@` mở được "Lãi đơn" | có | có | — | Khớp |
| `kinhdoanh@` mở được "Lãi đơn" | không | không (bị chặn) | — | Khớp |

### B2 — Minh họa bắt phần không lường trước (Giả định, thêm sau B)

Thêm hóa đơn xe `ACC-PINV-2026-00009` (3.000.000) và chấm giờ `TS-2026-00004` (8 giờ × 76.000).

| Mục | Mong đợi | Máy ra | Khớp? |
|---|---|---|---|
| Lãi thực = 15.624.800 − 3.000.000 − 608.000 | 12.016.800 | 12.016.800,37 | Khớp |
| Chênh so lãi dự kiến | −3.608.000 | −3.607.960,03 | Khớp, lệch 40 đ |

`PROJ-0002` giữ ở trạng thái này (chênh −3,6 tr) để Lập chụp màn hình.

### C — Làm lại / bảo hành theo đơn (Đơn 1 THPT B, `PROJ-0003`)

| Mục | Mong đợi | Máy ra | Chứng từ | Khớp? |
|---|---|---|---|---|
| Phiếu `Material Issue` mang dự án của đơn | `PROJ-0003` | `PROJ-0003` | `MAT-STE-2026-00051` | Khớp |
| "Làm lại, bảo hành" = giá trị phiếu (1 tủ × giá tồn) | 1.487.543,91 | 1.487.543,91 | báo cáo Lãi đơn | Khớp |
| Lãi thực giảm đúng khoản đó (6.747.000 → 5.259.456) | 5.259.456,09 | 5.259.456,09 | `PROJ-0003` | Khớp |
| Doanh thu và giá vốn của đơn không đổi | 349.454.400 | 349.454.400 | `PROJ-0003` | Khớp |

### D1 — Quyền và thông báo định mức (C1 #6, #7), BOM thử `BOM-CANH-07-003`

| Mục | Mong đợi | Máy ra | Khớp? |
|---|---|---|---|
| `giamdoc@` (`Manufacturing User`) bấm Gửi BOM | bị chặn | bị chặn | Khớp |
| `quandoc@` (`Manufacturing Manager`) Gửi được | có | có | Khớp |
| Thông báo tới `ketoan@`, `kho@`, `kinhdoanh@`, `quandoc@` | có (4/4) | có (4/4) | Khớp |
| `quandoc@` hủy được BOM thử (dọn) | docstatus 2 | 2 | Khớp |

### D2 — Kế toán giá thành chạy `BOM Update Tool` (C2 #5)

| Mục | Mong đợi | Máy ra | Khớp? |
|---|---|---|---|
| Quyền ghi `BOM Update Tool` + đọc `BOM Update Log`: `kinhdoanh@` · `ketoan@` | không · có | không · có | Khớp |
| `kinhdoanh@` chạy `enqueue_update_cost` | bị chặn | bị chặn | Khớp |
| `ketoan@` tạo `BOM-UPDT-LOG-00001` (Update Cost, chạy nền) | có | có (owner `ketoan@`) | Khớp |
| Nhật ký `BOM-UPDT-LOG-00001` chạy xong (2 tầng, cron 15 phút: 20:26 → 20:48) | Completed | Completed | Khớp |
| 7 mẫu: ô giá thành sản xuất trên `Item` = `BOM.total_cost` sau `cap_nhat_tat_ca` | bằng nhau (7/7) | bằng nhau (7/7) | Khớp |
| Giá thành 6N sau cập nhật so với trước (giả định ban đầu: giá nguyên liệu không đổi → số không đổi) | 1.487.544,5 | **1.022.243,0** (4N 831.264 · 3N 735.451 · 6V 1.067.489 · 1T 554.536 · 2K 728.362 · 1K 615.748) | **Lệch, có nguyên nhân (L13)**; đã dựng lại về 1.487.544,5 và các mẫu khác; ô kiểm này không đưa vào kết quả vì dựng lại |

### D3 — Báo cáo giá thành và giá lẻ

| Mục | Mong đợi | Máy ra | Khớp? |
|---|---|---|---|
| "CKKLT Giá thành 7 mẫu": số dòng · tổng 7 giá thành đầy đủ | 7 · 11.041.490,93 | 7 · 11.041.490,93 | Khớp |
| "CKKLT Giá và lãi theo kênh": 6N giá lẻ từ 5 tủ | 2.140.800 | 2.140.800 | Khớp |
| 6N lãi/tủ đại lý (thiết kế −66.084) | −66.084 | −66.330,5 | Khớp trong ±300 (lệch 246 do giá thành 1.939.530 vs 1.939.284) |
| 6N lãi/tủ dự án (thiết kế +67.716) | +67.716 | +67.469,5 | Khớp trong ±300 |
| Khách lẻ 4 tủ, giá | 2.230.000 | 2.230.000 | Khớp (`SAL-QTN-2026-00009`) |
| Khách lẻ 5 tủ, giảm 4% | 2.140.800 | 2.140.800 | Khớp (`SAL-QTN-2026-00010`) |

Lãi/tủ theo kênh (đ, **đo thật** từ báo cáo; giá bán = niêm yết × (1 − mức giảm)):

| Mẫu | Lẻ dưới 5 tủ | Lẻ từ 5 tủ (−4%) | Đại lý (−16%) | Dự án (−10%) |
|---|---|---|---|---|
| 6N | 290.470 | 201.270 | −66.330 | 67.470 |
| 4N | 294.050 | 217.010 | −14.110 | 101.450 |
| 3N | 381.793 | 307.433 | 84.353 | 195.893 |
| 6V | 211.104 | 121.904 | **−145.696** | **−11.896** |
| 1T | 518.053 | 452.293 | 255.013 | 353.653 |
| 2K | 208.820 | 140.020 | −66.380 | 36.820 |
| 1K | 340.220 | 273.140 | 71.900 | 172.520 |

### D4 — Quy cách mẫu tủ trên `Item`

2K: `378×457×1830`, Theo đơn · 6N: `378×450×1830`, Làm sẵn, thép 0,6 mm — khớp `SanPham_ChiTiet.md`.

## 4. Màn hình Lập cần tự bấm và chụp khi bảo vệ

Địa chỉ `http://localhost:8100`. Mật khẩu user mẫu: `USER_MAU_PASSWORD` trong `dev/.env`.

| # | User | Mở đâu | Thấy gì (chụp) |
|---|---|---|---|
| 1 | `giamdoc@` | Báo cáo "CKKLT Giá thành 7 mẫu" | 7 dòng, 6N 1.939.530 đầy đủ; cột vật tư, chuyển đổi, 2 phụ phí; 6V là mẫu đắt nhất |
| 2 | `giamdoc@` | Báo cáo "CKKLT Giá và lãi theo kênh" | 4 cột giá, 4 cột lãi/tủ; số âm ở 6V (dự án, đại lý), 6N, 2K, 4N (đại lý) |
| 3 | `ketoan@` | Báo cáo "Lãi đơn", lọc Dự án `PROJ-0002` | Doanh thu 179.827.200, giá vốn 119.003.520, xe 9.000.000, tăng ca 3.648.000, 2 phụ phí, lãi thực 12.016.800 so lãi dự kiến 15.624.760, chênh −3.607.960 (đã có B2) |
| 4 | `ketoan@` | Báo cáo "Lãi đơn", lọc `PROJ-0003` | Cột "Làm lại, bảo hành" 1.487.544, lãi thực 5.259.456 |
| 5 | `ketoan@` | Báo cáo `Gross Profit`, nhóm theo Project (company, 01/01–31/12/2026) | Dòng `PROJ-0002`: bán 179.827.200, vốn 119.003.520 (cùng số cột 1–2 của Lãi đơn) |
| 6 | `ketoan@` | Phiếu `MAT-STE-2026-00051` | Loại Material Issue, ô **Project** `PROJ-0003`, 1 tủ 6N |
| 7 | `ketoan@` | `Item` LOCKER-2K | Mục "Giá thành CKKLT (K7)": 2 phụ phí, giá thành sản xuất / đầy đủ; mục "Quy cách mẫu tủ" |
| 8 | `quandoc@` | `BOM` nháp mới | Nút **Submit** hiện; chuông có thông báo "CKKLT Định mức mới có hiệu lực" sau khi gửi |
| 9 | `giamdoc@` | Cùng `BOM` nháp (chưa gửi) | **Không** có nút Submit (có Save) |
| 10 | `ketoan@` | Menu "BOM Update Tool" → "BOM Update Log" `BOM-UPDT-LOG-00001` | Công cụ mở được; nhật ký Completed, 2 tầng. **Không bấm Update Cost khi demo** (L13) |
| 11 | `kinhdoanh@` | Báo giá `SAL-QTN-2026-00008` | 7 mẫu × 10; lãi theo bảng 9.159.091; giá thành đầy đủ 110.414.909 |
| 12 | `kinhdoanh@` | Báo giá `SAL-QTN-2026-00009` (4 tủ), `…00010` (5 tủ) | Giá lẻ 2.230.000 và 2.140.800 |
| 13 | Quản trị | `Custom DocPerm` lọc `BOM` | 3 dòng; `Manufacturing User` bỏ Submit và Cancel |
| 14 | `ketoan@` | Báo cáo "Lãi đơn", không lọc | 3 dòng (`PROJ-0001` 20.231.000, `PROJ-0002`, `PROJ-0003`) |

## 5. Lệch so với thiết kế và lý do

| # | Thiết kế | Thực tế dựng | Lý do |
|---|---|---|---|
| L1 | C2 / mục 6: "hệ số mẫu không nhập, tự ra từ phút × giờ trạm"; chưa nói rõ công thức phụ phí cho 5 mẫu mới | Phụ phí ngoài SX = hệ số × 248.357; công suất = hệ số × 635.620 − chuyển đổi trong BOM; hệ số = tổng phút 10 công đoạn tủ ÷ 141,5 (6N) | Đúng chữ H1-C điểm 3 (phụ phí theo giờ sản xuất của tủ) và đúng 6N. **Khác hệ số G51 của tài liệu** (trung bình MIG, hàn điểm, lắp): 6V 1,090 thay 1,00 vì đột 28,7 phút (G49) vào tổng phút. Hệ quả: lãi/tủ ở giá bán bình quân (SanPham mục 0) máy ra 6N 66.870 · 4N 102.050 · 3N 196.443 · **6V −12.496** · 1T 354.753 · 2K 37.520 · 1K 173.670; số minh họa tài liệu 6V +67.074, 2K +30.802, 4N +110.890, 3N +208.338, 1T +337.403, 1K +167.185. 6V thành **lỗ nhẹ** theo cách chia này. Cần Claude chính / Lập chốt cách chia |
| L2 | ③ C2 #4: phụ phí chỉ có ở 6N | 7 mẫu đều có; **1K chưa có BOM** nên phải dựng (thân, cánh, tủ) | Thiết kế C1 nói 7 mẫu có định mức nhưng K2 chỉ dựng 5 BOM mới (4N, 3N, 6V, 1T, 2K; `K2-ke-hoach-san-xuat/trien-khai.md` mục 5); lô 12 tủ/ngày của 1K là Giả định K7 (không ảnh hưởng giá thành) |
| L3 | ③ C5 #4: "Cấu hình" | "Có sẵn" | Ô `project` đã có trên `Stock Entry`; không có hook hay thiết lập cần thêm. Đã sửa `thiet-ke.md` |
| L4 | ③ C5 #7: Query Report | Script Report trong app, gọi `Gross Profit` bên trong | Cần lấy doanh thu và giá vốn từ báo cáo có sẵn (SQL tự tính lại giá vốn sẽ không khớp `Gross Profit`) và cộng chi phí từ 4 nguồn khác bảng; Python dễ kiểm hơn một câu SQL dài. Giống K2 L1. Cần `reload-doc` (không vào fixtures) |
| L5 | ③ C2 #5: kế toán bấm cập nhật giá thành hàng loạt | Quyền đã dựng và kiểm; nhưng ERPNext chạy mỗi tầng BOM chờ cron 15 phút (`erpnext/hooks.py` `0/15 * * * *`): 2 tầng (thân, cánh rồi tủ) ~30 phút. Trong lúc chạy không tạo được nhật ký thứ hai | Hành vi có sẵn của `BOM Update Log`; không có chỗ sửa trong khuôn "không sửa mã gốc". `Item.ckklt_gia_thanh_*` cập nhật khi scheduler hằng ngày chạy `cap_nhat_tat_ca` (hoặc script gọi tay) |
| L6 | Mục 5 B: "mở `Gross Profit` rồi mở Lãi đơn" | Mở một báo cáo "Lãi đơn" (đã gọi `Gross Profit` nhóm Project) | Đỡ một bước cho kế toán; kết quả `Gross Profit` vẫn mở riêng được (màn hình 5) |
| L7 | Phiếu giao từ đơn có dòng phụ phí | Phải lọc, chỉ giao dòng tủ | `make_delivery_note` giữ cả dòng dịch vụ `PHU-PHI-DON-GAP`; lần chạy đầu script đặt số lượng 80 cho dòng này (160 = 80 + 80), phát hiện qua kiểm "80 tủ", hủy phiếu `MAT-DN-2026-00006` và lập lại `…00007`. K3 khi dựng Workflow xuất hàng nên lọc dòng dịch vụ ra khỏi phiếu giao (hoặc dặn thủ kho) |
| L8 | B: 2 xe thuê do K7 tạo | Dùng `ACC-PINV-2026-00005` do K4 tạo (cùng 2 × 3.000.000, gắn dự án) | Tránh nhân đôi chi phí (lần đầu tạo thêm 2 hóa đơn → xe 12.000.000, đã hủy `…00006`, `…00007`). K7 chỉ bù khi thiếu |
| L9 | Mục 5 B: giao 01–02/12 | Giao 05/12, hóa đơn 06/12 | Tránh lùi ngày kho: đã có phiếu nhập/xuất tủ ngày 04/12 của MVP; lùi sổ kho thì giá tồn các phiếu sau bị tính lại |
| L10 | Lãi dự kiến báo giá = lãi thực khi không có phát sinh | Chênh +39,97 đ | Giá thành đầy đủ 1.939.530,495 (máy) so với 1.939.530 (thiết kế), × 80 tủ; cùng nguyên nhân K1 mục 5.2 |
| L11 | `PROJ-0001` (đơn MVP) trong báo cáo mới | Lãi thực 20.231.000; xe thuê hiện 6.500.000 (gồm dòng cước 500.000 MVP) so với lãi dự kiến 21.030.950: chênh −799.950 | Dữ liệu MVP cũ giữ nguyên (K4 đã sửa kịch bản MVP nhưng không nạp lại); không phải lỗi báo cáo |
| L12 | Thông báo tới KD, kho, kế toán | Cả 4 user nhận (quản đốc, thủ kho, KD, kế toán) | Đúng thiết kế; người nhận theo vai trò nên user mẫu nào cũng có `Stock User` cũng nhận (như K1 mục 5.7); người dùng thật cần quyết có thu hẹp không |
| L13 | C2 #5: kế toán bấm cập nhật giá thành khi giá thép / chi phí đổi, giá thành tự đúng | Bấm lần đầu: giá thành sản xuất 7 mẫu giảm 31–40% (6N 1.487.544 → 1.022.243), vật tư thân 6N từ 439.982 xuống 46.043 | **Nguyên nhân (đã kiểm 09/12 21:00):** BOM đặt `rm_cost_as_per` = `Valuation Rate` → `bom.py` `get_valuation_rate` lấy Σ `Bin.stock_value` ÷ Σ `Bin.actual_qty` của **mọi** kho công ty. Hai chỗ làm số thấp: (1) `Bin` NVL-THEP-06 "Kho nguyên vật liệu" tồn 13.027 kg nhưng `stock_value` 0, NVL-KHOA 200 bộ `stock_value` 0, vì có 12 `Repost Item Valuation` ở trạng thái Queued (vd. `nhshl8k36f`, `0ipb12rnt5`, `0j0tf388l8`, `qmes7619f5`) do các phiếu nhập/xuất **lùi ngày** của nghiệm thu K3 (Stock Entry `MAT-STE-2026-00048…50`, Purchase Receipt `MAT-PRE-2026-00009…14`, ngày ghi sổ 25/10–26/11, trước các phiếu 04/12); `repost_entries` chỉ chạy mỗi giờ (Scheduled Job Type 'Hourly Maintenance', lần cuối 20:20) nên `Bin` lệch tới 1 giờ; (2) kho thử K3/K2 cộng thêm vào trung bình (vd. thép: 9.325 kg × 22.900 ở "Kho thử K3 kiểm kê" và 812 kg ở "Kho sản phẩm dở dang" chung mẫu số). Tái hiện: tính thử không lưu (`calculate_cost(save_updates=False)`) trên site khi Repost còn chờ: THAN-01 vật tư 439.982 → 193.867 (−56%), CANH-01 69.613 → 40.548; Valuation Rate cho THAN/CANH ra số thấp, Price List ra đúng số đã lưu. **Cách sửa:** đặt `rm_cost_as_per` = `Price List`, `buying_price_list` = `Standard Buying` (giá mua K4 đã nạp) cho 24 BOM đã Gửi (trường cho sửa sau khi Gửi) + 2 Property Setter đặt mặc định cho BOM mới + Item Price `NVL-SUOTTREO` 12.000 (G38; mặt hàng chưa từng mua nên bảng giá thiếu, tính ra 0 làm 1K, 1T, 2K lệch 12.000–24.000) — `k7_du_lieu.py` `gia_thanh_chuan`. **Kiểm:** bấm `BOM Update Tool` 2 lần liên tiếp (`BOM-UPDT-LOG-00002`, `…00003`, đều Completed, Repost vẫn Queued) → 24 BOM không đổi `total_cost`, 7 mẫu giữ 6N 1.487.544,5 / đầy đủ 1.939.530,5 (4N 1.254.617,69 · 3N 1.137.820,28 · 6V 1.532.811,33 · 1T 845.491,04 · 2K 1.156.518,59 · 1K 1.022.260,49). Hệ quả khi đó: Item.ckklt_gia_thanh_* cũng tụt ~10 phút; đã dựng lại bằng script một lần (không đưa vào repo) |

## 6. Chưa làm / việc còn lại

| Việc | Ai | Ghi chú |
|---|---|---|
| Xuất fixtures (danh sách ở 2.1) và `bench migrate`/`reload-doc` báo cáo "Lãi đơn" khi dựng lại từ site sạch | Claude chính | Không chạy `export-fixtures` ở K7 |
| Chốt cách chia phụ phí cho 5 mẫu mới (L1): theo tổng phút (đang dùng) hay hệ số G51; 6V đang lỗ nhẹ | Claude chính / Lập | Nếu đổi, sửa `k7_du_lieu.py` hàm `phu_phi` rồi chạy lại |
| Nạp lại phút 5 mẫu mới sau khi bấm giờ thật (G41–G49) → giá thành đổi | Sau này | Hướng phát triển (K2 M1) |
| Chụp 14 màn hình ở mục 4; xác nhận `BOM Update Log` chạy xong (L5) | Lập | |
| Tăng ca thật từ K6 (Frappe HR); xe thuê thật từ K4; thủ kho ghi xuất từ K3.C9 | K3, K4, K6 | K7 hiện dùng chứng từ thử (remark "K7") |
| ~~Lọc dòng dịch vụ khỏi phiếu giao (L7)~~ → **Làm ngược lại (10/12, luồng trọn):** đừng lọc. Bỏ dòng `PHU-PHI-DON-GAP` khỏi phiếu giao thì đơn bán kẹt "To Deliver" 99% mãi (phụ phí 0/1 đã giao). Để dòng này ở phiếu giao đợt 1 (số lượng 1, không ra kho; phiếu đợt 2 máy tự bỏ dòng đã giao đủ) thì đơn về "Completed", như đơn MVP | Claude chính | `luong_tron.py` hàm `phieu_giao` |
| ~~Quyết cách cập nhật giá thành thật (L13)~~ → **Đã quyết và làm 09/12:** `rm_cost_as_per` = `Price List` (Standard Buying) cho mọi BOM. Khi giá mua đổi, kế toán sửa `Item Price` rồi mới bấm `BOM Update Tool` (giá thành theo bảng giá, không theo tồn kho) | Claude chính | K7 đổi cấu hình BOM; cần xuất fixtures `property_setter.json` (2 dòng mới) |
