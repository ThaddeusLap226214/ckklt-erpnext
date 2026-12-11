# K9 — Triển khai và nghiệm thu (bước ⑦ Dựng, bước ⑧ Nghiệm thu)

Ngày làm: 09/12/2026 (C1, C2, C4, C5) và 10/12/2026 (C3 sau K6) · nhánh `feat/trien-khai-k4-k3-k7` · site `ckklt.localhost` (ERPNext/Frappe v16.35.0).
Thiết kế gốc: `thiet-ke.md` (mục 3 bảng ③, mục 5 kịch bản, mục 6). Nhật ký thao tác: `../../4-trien-khai/NhatKy_ThucHien.md` mục "09/12/2026 — Triển khai K9".
Số "máy ra" dưới đây là **đo thật** từ `scripts/1_ERPNext/trien_khai/k9_nghiem_thu.py` (kết quả thô: `k9_nghiem_thu_ket_qua.json`). Cột MISA ↔ cột Excel và mã MISA vẫn là **Giả định** (G-K9-1, G-K9-3): K9 chỉ xuất file đúng cột thiết kế, **không khẳng định MISA nhận được**.

## 1. Yêu cầu ← bằng chứng

| Yêu cầu | Bằng chứng (kiểm cái gì) | Trạng thái |
|---|---|---|
| C1 / kịch bản A (1): tổng thành tiền cột xuất = Σ amount các phiếu lĩnh, xuất bù tháng 11 | `ketoan@` chạy "CKKLT Xuất vật tư tháng cho MISA" kỳ 01–30/11: 12 phiếu (10 Transfer for Manufacture + 2 Issue), 50 dòng, **111.314.556,46** đ. Số kỳ vọng đọc **không qua báo cáo**: Σ `amount` từng dòng của 12 phiếu (đọc từng chứng từ) và Σ `total_amount` đầu phiếu; cả ba khớp | Khớp. **Chưa đối chiếu KHO7 giấy** (tháng 11 trên site là dữ liệu K2/K3 chạy thử, không phải số KHO7 của xưởng) |
| (2) mỗi vật tư có mã MISA, không dòng trống | 0 dòng thiếu mã (sau `k9_du_lieu.py` điền mã thử `MS-<mã vật tư>`) | Khớp — nhưng mã là **Giả định G-K9-3** |
| (3) Export Excel mở được, đủ cột mẫu "Xuất kho" | Tải file thật bằng API mà nút Menu → Export → Excel gọi (`export_query`), đọc lại bằng `openpyxl`: 11 cột đúng tên, 50 dòng, tổng thành tiền = 111.314.556,46. File mẫu: `mau/xuat-vat-tu-thang-11.xlsx` | Khớp; **cột là Giả định G-K9-1** (chưa có file mẫu MISA thật) |
| (4) điền `ckklt_da_xuat_misa` rồi mở lại: 0 dòng | `ketoan@` điền ngày hôm nay cho 12 phiếu đã Submit → báo cáo cùng kỳ ra **0 dòng**; chọn "Gồm cả phiếu đã xuất" → 50 dòng trở lại. Sửa trường khác (`remarks`) của phiếu đã Submit bị chặn. Cuối script xóa hết ô thử | Khớp |
| Chế độ "tổng hợp" (KHO7 là bảng tổng) | "Tổng hợp theo vật tư": 15 dòng = 15 cặp (vật tư, ĐVT) tính tay; tổng không đổi; `NVL-DINHRUT` = 2.592 = Σ các phiếu | Khớp |
| Kịch bản B (1): báo cáo hóa đơn bán ra đủ dòng hàng + phụ phí, thuế khớp | `ACC-SINV-2026-00007` (Đơn 3): 2 dòng (6N × 80 = 160.560.000; `PHU-PHI-DON-GAP` 19.267.200), Σ thành tiền = `net_total` 179.827.200, Σ thuế các dòng = `total_taxes_and_charges` **17.982.720** (chia theo tỷ lệ, làm tròn từng dòng). File: `mau/hoa-don-ban-don-3.xlsx` | Khớp |
| Kịch bản B (2), (3): chép số + ngày sau Submit; báo cáo lần sau không còn | `ketoan@` lưu `ckklt_so_hoa_don_misa` = `K9-THU-0001`, `ckklt_ngay_hoa_don_misa` trên hóa đơn đã Submit (docstatus vẫn 1) → báo cáo hết dòng; "Gồm cả hóa đơn đã có số" → hiện lại, mang số. Cuối script xóa số thử | Khớp |
| C4: hóa đơn mua xuất không gõ lại, không nhận "đã trả" về | Kỳ tháng 11: 3 hóa đơn (`ACC-PINV-2026-00003`, `…00004`, `…00010`), 3 dòng, Σ thành tiền 163.958.000 = Σ `net_total`, Σ thuế 16.075.800; ngày + số hóa đơn NCC có đủ; cột "Hình thức MISA" tách Qua kho / Không qua kho (dòng phụ tùng sửa máy `00010` là Không qua kho); báo cáo không có cột "đã trả". Chống trùng: điền ô → 0 dòng. File: `mau/hoa-don-mua-thang-11.xlsx` | Khớp |
| Quyền thật | `kho@` (Stock User) mở báo cáo xuất vật tư bị chặn; `kinhdoanh@` (Sales User) mở báo cáo hóa đơn bán bị chặn; `ketoan@` mở và tải được cả 3 báo cáo | Khớp |
| C5: chi phí chung nhập vào chi phí giờ trạm, K7/K8 đọc | 48 dòng `Workstation Cost`: mọi trạm có `hour_rate` = Σ `operating_cost`; `ketoan@` (Accounts Manager) có quyền sửa `Workstation`, Accounts User đọc được | Khớp (**có sẵn**, không dựng thêm; chưa chạy thao tác nhập số đầu quý, theo thiết kế chỉ Trình bày) |
| C3: bảng lương tháng 11 xuất Excel, không gõ lại, chống xuất trùng | `ketoan@` chạy "CKKLT Xuất Excel cho MISA - Bảng lương" kỳ 01–30/11: 3 phiếu lương K6; Σ lương gộp 33.106.345,45, khấu trừ 3.351.600, thực lĩnh 29.754.745,45 (đọc độc lập từ từng `Salary Slip`); tải Excel thật 9 cột × 3 dòng; điền `ckklt_da_xuat_misa` → 0 dòng, "Gồm cả" → 3 dòng; `kinhdoanh@`, `hanhchinh@` bị chặn (mục 3.1) | Khớp 13/13. **Giả định G-K9-2** (Chứng từ NVK) chưa kiểm với MISA thật |

**Chỗ còn nghi / chưa làm**
1. **C3 Bảng lương: đã dựng 10/12** (K6 đã cài Frappe HR, xem mục 3.1; 13/13 mục khớp). Vẫn là **Giả định G-K9-2**: MISA nhận bảng lương qua Chứng từ NVK (trang MISA không liệt kê mẫu nhập bảng lương). File Excel xuất 9 cột, **không** có cột tài khoản Nợ / Có (K9 không tự đặt tài khoản chi phí lương; kế toán chọn khi lập NVK). Số tiền là số máy ra (có 2 số lẻ ở tiền tăng ca, xem K6 `trien-khai.md` chỗ còn nghi 3).
2. **Cột MISA ↔ cột Excel và mã MISA** là Giả định (G-K9-1, G-K9-3): chưa có file mẫu tải từ MISA; mã MISA thử `MS-…` do script điền (23 mặt hàng), kế toán phải ghi đè bằng mã thật (K3.C1.2).
3. **Chênh lệch kiểm kê** (`Stock Reconciliation` đã duyệt) kèm file Xuất / Nhập kho tháng (mục "Thêm từ K3 M7" của thiết kế) **chưa làm**: cần thêm mẫu "Nhập kho" riêng; để ngoài phạm vi 09/12.
4. **Quyền rộng hơn mong muốn** (xin Claude chính quyết): để kế toán điền được ô sau Submit, Frappe đòi quyền Gửi (`submit`) trên `Stock Entry`, nên `Accounts User` có thể Gửi phiếu kho nháp của thủ kho. Cách thu hẹp: bỏ `write`, `submit` và thêm một hàm máy chủ nhỏ trong app (kiểm vai kế toán, chỉ ghi ô `ckklt_da_xuat_misa`) kèm nút ở danh sách. Thêm nữa: Accounts User / Manager có nút Export (mọi cột) ở danh sách Sales Invoice, Purchase Invoice, Stock Entry.
5. **Hóa đơn bán lập từ Đơn bán, không gắn phiếu giao**: `ACC-SINV-2026-00006` (K1) và `ACC-SINV-2026-00007` (K7) có cột "Phiếu giao" trống; báo cáo phản ánh đúng chứng từ. Nếu MISA cần số phiếu giao thì phải lập hóa đơn từ phiếu giao (Create → Sales Invoice trong phiếu giao).
6. **Chưa bấm trên giao diện**: nút Export, thao tác điền hàng loạt (Menu → Edit) ở danh sách phiếu kho, bộ lọc chọn (Select) hiện đúng, ô "Ngày đã xuất sang MISA" chuyển chỉ đọc sau khi có giá trị (`read_only_depends_on` chỉ chặn trên form, REST vẫn ghi được — nên Administrator xóa được ô thử). Header tên file tải qua REST bị mã hóa lỗi chữ có dấu (chưa kiểm trên trình duyệt).
7. **Cột "Mã đơn (dự án)" của xuất vật tư trống ở phiếu lĩnh thân và cánh**: lệnh sản xuất thân, cánh do Production Plan tự sinh không có `project` (chỉ lệnh tủ có, ERPNext chép từ đơn), nên 2 trong 3 phiếu lĩnh của một đơn không mang mã đơn. Không ảnh hưởng số tiền hay lãi đơn; ai cần mã đơn trên mọi dòng thì tra qua `Work Order.sales_order`. Chưa sửa (xem `docs/4-trien-khai/LUONG-TRON.md` mục 5).
8. Số tháng 11 phụ thuộc dữ liệu có trên site: script đọc kỳ vọng độc lập từ chứng từ nên không cứng số, nhưng nếu K5 hay K2 thêm phiếu kho tháng 11 thì 111.314.556 đổi theo (và hóa đơn mua `ACC-PINV-2026-00010` của K5 đã vào kỳ tháng 11).

## 2. Dòng thiết kế ③ → đã dựng gì → nằm ở đâu

Mức xây: Có sẵn · Thêm trường · Cấu hình · Code. Nơi: **fixture** = tạo trên site, Claude chính xuất bằng `export-fixtures` · **script** = `scripts/1_ERPNext/trien_khai/` dựng lại từ site sạch.

| Dòng ③ | Đã dựng gì | Nằm ở đâu | Mức |
|---|---|---|---|
| C1 #1 | Query Report "CKKLT Xuất vật tư tháng cho MISA" (ref `Stock Entry`): lọc Từ ngày, Đến ngày, Cách xuất (Chi tiết theo phiếu / Tổng hợp theo vật tư), Phiếu đã xuất (Chỉ chưa xuất / Gồm cả); 11 cột (mã MISA, đơn giá, thành tiền, mã đơn…) | fixture (`Report`) | Code |
| C1 #2, C4 #2 | Custom Field `ckklt_da_xuat_misa` (Date, sửa được sau Submit, không chép khi nhân bản, chỉ đọc khi đã có ngày) trên `Stock Entry` (sau `project`) và `Purchase Invoice` (sau `bill_date`) | fixture (`Custom Field`) | Thêm trường |
| C2 #1 | Báo cáo "CKKLT Xuất Excel cho MISA - Hóa đơn bán" (đã dựng 04/12) **thêm** (10/12 chiều: Mã khách hàng MISA, Mã hàng MISA, % thuế GTGT, Kiêm phiếu xuất kho — mục 6.3) bộ lọc Từ ngày, Đến ngày, "Hóa đơn đã phát hành" (Chỉ chưa có số MISA / Gồm cả) | fixture (`Report`, sửa) | Cấu hình |
| C2 #2 | Hai trường `ckklt_so_hoa_don_misa`, `ckklt_ngay_hoa_don_misa` (đã có từ 04/12; nghiệm thu lại sau Submit) | fixture cũ | Thêm trường |
| C3 #1 | Query Report "CKKLT Xuất Excel cho MISA - Bảng lương" (ref `Salary Slip`, Accounts Manager): lọc Từ ngày, Đến ngày, "Phiếu lương đã xuất" (Chỉ chưa xuất / Gồm cả); 9 cột (ngày hạch toán = ngày cuối kỳ, số phiếu, mã NV, họ tên, bộ phận, lương gộp, khấu trừ, thực lĩnh, diễn giải "Lương tháng M/YYYY - tên") | fixture (`Report`), dựng bằng `k9_cau_hinh.py` (hàm `c3`) | Code |
| C3 #2 | Custom Field `Salary Slip.ckklt_da_xuat_misa` (Date, sửa được sau Submit, không chép khi nhân bản, chỉ đọc khi đã có ngày); quyền ghi / Submit của Accounts Manager trên `Salary Slip` do K6 cấp | fixture (`Custom Field`, `Custom DocPerm`) | Thêm trường |
| C4 #1 | Query Report "CKKLT Xuất Excel cho MISA - Hóa đơn mua" (ref `Purchase Invoice`): lọc kỳ, đã xuất, **Hình thức mua** (Qua kho / Không qua kho, mỗi file một loại, từ 10/12 chiều); 17 cột gồm ngày + số hóa đơn NCC, mã + tên NCC, MST, mã hàng MISA, % thuế GTGT, tiền thuế chia theo tỷ lệ | fixture (`Report`) | Code |
| (quyền) | `Custom DocPerm`: `Stock Entry` (Accounts User: đọc, ghi, Gửi, báo cáo, xuất), `Sales Invoice` và `Purchase Invoice` (Accounts User, Accounts Manager: bật xuất). Lần đầu máy chép toàn bộ quyền chuẩn của 3 DocType sang `Custom DocPerm` nên fixture có thêm các dòng chép | fixture (`Custom DocPerm`) | Cấu hình |
| C1 #1 (mã MISA) | `Item.ckklt_ma_misa` điền mã thử `MS-<mã>` cho 23 mặt hàng có trong chứng từ; từ 10/12 chiều thêm mã thử `KH-…` cho `Customer`, `NCC-…` cho `Supplier` | script `k9_du_lieu.py` (dữ liệu, không vào fixtures) | — |
| C5 #1, #2 | Có sẵn: bảng `workstation_costs` của `Workstation`, kế toán sửa được; K7, K8 đọc `hour_rate` | — | Có sẵn |

### 2.1 Cấu hình đã tạo trên site (danh sách để xuất fixtures)

Custom Field 5 (thêm 10/12 chiều `Customer-ckklt_ma_misa`, `Supplier-ckklt_ma_misa`; `Stock Entry-ckklt_da_xuat_misa`, `Purchase Invoice-ckklt_da_xuat_misa`, và từ 10/12 `Salary Slip-ckklt_da_xuat_misa`) · Custom DocPerm: `Stock Entry` (chép quyền chuẩn + Accounts User), `Sales Invoice` (chép + export cho Accounts User, Accounts Manager), `Purchase Invoice` (chép + export cho hai vai trên) · Report (Query, module CKKLT) 4: "CKKLT Xuất vật tư tháng cho MISA" (mới), "CKKLT Xuất Excel cho MISA - Hóa đơn mua" (mới), "CKKLT Xuất Excel cho MISA - Bảng lương" (mới 10/12), "CKKLT Xuất Excel cho MISA - Hóa đơn bán" (đã có, **đổi query và thêm 3 bộ lọc** — phải xuất lại `report.json`; nếu file cũ còn bản không bộ lọc thì `migrate` đè lại).

## 3. Kết quả nghiệm thu

Đăng nhập đúng user: `ketoan@` (Accounts Manager + Accounts User) làm các bước kế toán; `kho@`, `kinhdoanh@` kiểm bị chặn; Administrator chỉ đọc số kỳ vọng và xóa ô thử. Chứng từ dùng lại của K1–K5, K7, không tạo mới. Tổng: **46/46 mục khớp** (09–10/12 sáng; sau sửa khớp MISA chiều 10/12: **58/58**, mục 6.3).

| Kịch bản | Mục | Mong đợi | Máy ra | Chứng từ |
|---|---|---|---|---|
| A | Số phiếu kho tháng 11 | 12 | 12 | `MAT-STE-2026-00017` … |
| A | Số dòng báo cáo = số dòng vật tư | 50 | 50 | |
| A | Tổng thành tiền (Σ amount từng dòng) | 111.314.556,46 | 111.314.556,46 | 12 phiếu |
| A | Tổng thành tiền (Σ `total_amount` đầu phiếu) | 111.314.556,46 | 111.314.556,46 | |
| A | Dòng thiếu mã MISA | 0 | 0 | |
| A | Excel: tiêu đề · số dòng · tổng | 11 cột · 50 · 111.314.556,46 | giống | `mau/xuat-vat-tu-thang-11.xlsx` |
| A | Tổng hợp: số dòng · tổng · `NVL-DINHRUT` | 15 · 111.314.556,46 · 2.592 | giống | |
| A | Điền ô "đã xuất": mở lại · gồm cả đã xuất | 0 · 50 | 0 · 50 | |
| A | Sửa `remarks` phiếu đã Submit · `kho@` mở báo cáo | bị chặn · bị chặn | bị chặn · bị chặn | |
| B | Hóa đơn chưa có số, kỳ 01–09/12 | chỉ `ACC-SINV-2026-00007` | giống | hóa đơn MVP 04/12 đã có số thì vắng |
| B | Số dòng · dòng phụ phí · 6N SL | 2 · có · 80 | giống | |
| B | Σ thành tiền · Σ thuế | 179.827.200 · 17.982.720 | giống | `ACC-SINV-2026-00007` |
| B | Lưu số + ngày sau Submit | docstatus 1 · `K9-THU-0001` · ngày | giống | |
| B | Báo cáo lần sau · gồm cả đã có số | 0 dòng · hiện lại có số | giống | |
| B | `kinhdoanh@` mở báo cáo · sửa `remarks` | bị chặn · bị chặn | bị chặn · bị chặn | |
| B | Kỳ tháng 11, chưa có số | `…00005`, `…00006` | giống | BH7 |
| B | Cột Phiếu giao phản ánh đúng chứng từ | `…00006` trống | `…00006` trống | lập từ Đơn bán |
| C | Số hóa đơn · số dòng · Σ thành tiền · Σ thuế | 3 · 3 · 163.958.000 · 16.075.800 | giống | `…00003`, `…00004`, `…00010` |
| C | Số hóa đơn NCC đủ · thiếu mã MISA · cột "đã trả" | đủ · 0 · 0 | đủ · 0 · 0 | |
| C | Excel · điền ô rồi mở lại · gồm cả đã xuất | 3 dòng, 15 cột · 0 · 3 | giống | `mau/hoa-don-mua-thang-11.xlsx` |
| C | Dòng cước xe thuê kỳ 01–09/12 xếp Không qua kho | có | có | |
| D | Mọi trạm: `hour_rate` = Σ `operating_cost` | không trạm lệch | không trạm lệch | 48 dòng chi phí |
| D | Kế toán sửa được trạm; Accounts User đọc được | có · có | có · có | |

### 3.1 K9.C3 — bảng lương tháng 11 (10/12)

Nghiệm thu bằng `scripts/1_ERPNext/trien_khai/k9_nghiem_thu_c3.py` (kết quả thô: `k9_nghiem_thu_c3_ket_qua.json`), đăng nhập `ketoan@` (Accounts Manager); dùng 3 phiếu lương đã Submit của K6 (`Sal Slip/NV-014/00001`, `…/NV-022/00001`, `…/NV-031/00001`, kỳ 01–30/11/2026), không tạo chứng từ mới. Cần chạy trước: `k6_cau_hinh.py`, `k6_du_lieu.py`, `k6_nghiem_thu.py`, `k9_cau_hinh.py`. Tổng: **13/13 mục khớp**. Ô thử `ckklt_da_xuat_misa` được xóa lại cuối script.

| Mục | Mong đợi | Máy ra | Khớp? |
|---|---|---|---|
| Báo cáo kỳ 01–30/11 (chỉ chưa xuất): số phiếu lương | 3 | 3 | Khớp |
| Σ lương gộp (đọc từ `gross_pay` từng phiếu, không qua báo cáo) | 33.106.345,45 | 33.106.345,45 | Khớp |
| Σ khấu trừ = 1.207.500 + 1.146.600 + 997.500 | 3.351.600 | 3.351.600 | Khớp |
| Σ thực lĩnh (K6 mục 5: 29.754.745; máy giữ 2 số lẻ) | 29.754.745 | 29.754.745,45 | Khớp (dung sai 1–2 đ) |
| Mỗi dòng: lương gộp − khấu trừ = thực lĩnh | đúng | đúng | Khớp |
| Diễn giải mỗi dòng "Lương tháng 11/2026 - tên" | đúng | đúng | Khớp |
| Tải Excel thật (API của Menu → Export → Excel): số cột, số dòng | 9 · 3 | 9 · 3 | Khớp. File mẫu: `mau/bang-luong-thang-11.xlsx` |
| Điền `ckklt_da_xuat_misa` trên 3 phiếu → báo cáo cùng kỳ | 0 dòng | 0 | Khớp |
| "Gồm cả phiếu lương đã xuất" | 3 dòng | 3 | Khớp |
| Phiếu đã Submit: sửa trường khác (tên) | bị chặn | bị chặn | Khớp |
| Xóa ô thử: báo cáo ra lại | 3 dòng | 3 | Khớp |
| `kinhdoanh@` mở báo cáo | bị chặn | bị chặn | Khớp |
| `hanhchinh@` (HR User) mở báo cáo | bị chặn | bị chặn | Khớp |

## 4. Màn hình Lập cần tự bấm và chụp khi bảo vệ

Địa chỉ `http://localhost:8100`. Mật khẩu user mẫu: `USER_MAU_PASSWORD` trong `dev/.env`. Sau nghiệm thu, mọi ô đánh dấu và số hóa đơn thử đã được xóa nên bấm lại từ đầu được.

| # | User | Mở đâu | Thấy gì (chụp) |
|---|---|---|---|
| 1 | `ketoan@` | Báo cáo "CKKLT Xuất vật tư tháng cho MISA", Từ ngày 01/11, Đến ngày 30/11 | 12 phiếu, 50 dòng, cột "Mã vật tư MISA" đủ; Menu → Export → Excel |
| 2 | `ketoan@` | Cùng báo cáo, "Cách xuất" = Tổng hợp theo vật tư | 15 dòng (KHO7 dạng bảng tổng) |
| 3 | `ketoan@` | Danh sách `Stock Entry`, chọn 12 phiếu tháng 11 → Menu → Edit → "Ngày đã xuất sang MISA" | Điền ngày; mở lại báo cáo thấy 0 dòng (chụp trước và sau) |
| 4 | `ketoan@` | Báo cáo "CKKLT Xuất Excel cho MISA - Hóa đơn bán", 01/12–09/12 | 2 dòng của `ACC-SINV-2026-00007` (tủ 6N và phụ phí đơn gấp), cột thuế GTGT |
| 5 | `ketoan@` | Mở `ACC-SINV-2026-00007` → điền "Số hóa đơn MISA", "Ngày hóa đơn MISA" | Lưu được sau Submit; báo cáo ở #4 hết dòng |
| 6 | `ketoan@` | Báo cáo "CKKLT Xuất Excel cho MISA - Hóa đơn mua", tháng 11 | 3 dòng, cột "Hình thức MISA" (Qua kho / Không qua kho) |
| 7 | `ketoan@` | `Workstation` "Cắt thủy lực" → bảng chi phí giờ | Dòng khấu hao / điện / thuê (C5, nơi nhập chi phí chung đầu quý; **Trình bày**, không bấm lưu) |
| 8 | `ketoan@` | Báo cáo "CKKLT Xuất Excel cho MISA - Bảng lương", 01/11–30/11/2026; Menu → Export → Excel | 3 dòng (NV-014, NV-022, NV-031), thực lĩnh cộng 29.754.745,45; mở file xlsx |
| 9 | `ketoan@` | `Salary Slip` `Sal Slip/NV-022/00001` → ô "Ngày đã xuất sang MISA" (sau khi Submit) | Điền được; báo cáo ở #8 còn 2 dòng (xóa ô để bấm lại) |


## 5. Lệch giữa thiết kế và lúc dựng

| # | Thiết kế nói | Dựng thấy | Xử lý |
|---|---|---|---|
| L1 | Kế toán "bấm Export" ở Menu | Frappe chỉ cho xuất báo cáo nếu có quyền `export` trên DocType gốc; Accounts User chuẩn không có (cả báo cáo hóa đơn bán dựng 04/12 cũng chưa xuất được cho `ketoan@`) | Custom DocPerm bật `export` cho 3 DocType nguồn |
| L2 | Điền ô sau Submit bằng "Bulk Update" | Sửa ô cho phép sửa sau Submit vẫn đòi quyền `submit` | Accounts User thêm `write`, `submit` trên `Stock Entry` (xin quyết, mục "Chỗ còn nghi" 4) |
| L3 | Bộ lọc kiểu ô tích | Query Report SQL không chịu bộ lọc thiếu giá trị | Dùng ô chọn (Select) có giá trị mặc định |
| L4 | C3 Bảng lương | Chưa có Frappe HR (09/12) | Đã dựng 10/12 sau K6 (mục 3.1); không có lệch thiết kế mới |
| L5 | C1 #1: xuất vật tư = mọi dòng của phiếu `Material Transfer for Manufacture` và `Material Issue` | Phiếu lĩnh cho lệnh tủ chứa cả **thân, cánh (bán thành phẩm)**; báo cáo lúc đầu xuất luôn hai dòng này, đếm hai lần giá trị thép (luồng trọn đơn 100 tủ: 216.907.598 đ thay vì 105.555.370 đ) | **Sửa 10/12** (`luong_tron.py`, `LUONG-TRON.md`): báo cáo bỏ dòng mà `Item.item_group` = "Bán thành phẩm" (thêm một điều kiện vào SQL; `k9_cau_hinh.py` + `fixtures/report.json`). Kiểm: Σ xuất của 3 phiếu lĩnh của đơn = 105.555.370 ≈ 100 × vật tư 1.055.554 (K7 mục 3 A1, lệch 30 đ). `k9_nghiem_thu.py` sửa phép đối chiếu độc lập theo cùng quy tắc; vẫn 46/46. Chỉ nguyên liệu thật được xuất sang MISA; chuyển thân, cánh giữa kho là nội bộ xưởng |

## 6. Đối chiếu với MISA thật (tra nguồn 10/12/2026)

Nguồn chính: trang trợ giúp **MISA SME 2026** "Làm thế nào để nhập khẩu các Danh mục, Số dư, Chứng từ từ file excel vào phần mềm?"
(https://helpsme.misa.vn/2026/kb/html_10050000, "Cập nhật 12/10/2026"). Phụ: trợ giúp AMIS Kế toán (bản đám mây của MISA) — chỉ dùng
cho chi tiết cột, ghi rõ nhãn. **Chưa thử nhập vào phần mềm MISA thật, chưa có tệp mẫu thật** (tệp mẫu chỉ tải được từ trong phần mềm).

### 6.1 Đã xác nhận bằng nguồn (thay một phần Giả định G-K9-1, G-K9-2)

| Ý | Trích nguyên văn | Nhãn |
|---|---|---|
| MISA SME có nhập chứng từ từ Excel | menu "Tệp\Nhập khẩu từ Excel", 4 bước; "Tải tệp dữ liệu mẫu…"; "Ghép dữ liệu" → "Kiểm tra dữ liệu" → "Thực hiện" | SME 2026 |
| Nhập được đúng 4 loại K9 cần | Bán hàng: "Bán hàng", "Hóa đơn bán hàng" · Mua hàng: "Mua hàng qua kho", "Mua hàng không qua kho", "Mua dịch vụ" · Kho: "Xuất kho" · Tổng hợp: "Chứng từ NVK" | SME 2026 |
| Bảng lương **không** có mẫu nhập riêng | danh sách không có mục tiền lương → đi qua "Chứng từ NVK" như G-K9-2 | SME 2026 (suy từ danh sách) |
| Mỗi loại chứng từ một file | "01 file Excel mẫu riêng biệt"; "Không gộp nhiều loại chứng từ vào cùng 1 file Excel" | SME 2026 |
| Nhập xong chưa vào sổ | chứng từ ở trạng thái "chưa ghi sổ" — kế toán kiểm rồi mới ghi sổ | SME 2026 |
| Không nhập đè | chứng từ chỉ "Thêm mới", "chưa hỗ trợ hình thức Cập nhật hoặc Ghi đè"; sửa thì "xóa chứng từ đã nhập khẩu trước đó" rồi nhập lại | SME 2026 |
| File tự làm dùng được nếu ghép cột | cột "Bắt buộc" phải được ghép; tên cột khác phần mềm thì "phải chọn lại cột ghép" | SME 2026 + AMIS |
| Đối tượng tìm theo mã | phần mềm "căn cứ theo MÃ"; khách chưa có thì "phải khai báo Khách hàng này vào danh mục trước" | AMIS |

→ Ô "đã xuất sang MISA" của K9 **đúng là cần thiết**: MISA không chặn nhập trùng (chỉ "Thêm mới"), nên chống trùng phải làm ở phía ERPNext.

### 6.2 Chỗ file K9 còn thiếu so với mẫu MISA (bảng gốc 10/12 sáng; đã sửa phần lớn ở mục 6.3)

| File K9 | Thiếu | Nhãn | Hậu quả khi nhập |
|---|---|---|---|
| Hóa đơn bán | **Mã khách hàng** MISA (đang xuất tên khách); **mã hàng MISA** (đang xuất mã ERPNext `LOCKER-6N`); **% thuế GTGT** (đang chỉ có tiền thuế); Số chứng từ, "Kiêm phiếu xuất kho"/"Số phiếu xuất", "TK giá vốn", TK Nợ/Có, "Hình thức thanh toán" | AMIS (tên cột) | Không ghép được mã → báo lỗi "không có trên danh mục"; kế toán phải thêm cột tay |
| Hóa đơn mua | Gộp "Qua kho" và "Không qua kho" trong một file | SME 2026 (một loại một file) | Lọc theo cột "Hình thức MISA" thành 2 file rồi nhập 2 lần |
| Hóa đơn mua | Mã nhà cung cấp MISA; % thuế | AMIS | Như trên |
| Xuất vật tư | Mã kho, lý do xuất, TK Nợ/Có | Suy luận Claude (mẫu xuất kho chưa đọc được cột) | Kế toán chọn khi ghép hoặc thêm cột |
| Bảng lương | TK Nợ/Có (cố ý không đặt, G-K9-2) | SME 2026 + thiết kế | Kế toán chọn TK khi lập NVK |

Cách sửa nếu làm tiếp (mức Code nhỏ, sửa SQL báo cáo + fixtures): thêm Custom Field mã MISA cho `Customer`, `Supplier`; báo cáo lấy mã MISA thay mã ERPNext; thêm cột % thuế.
Trước khi sửa nên **tải tệp mẫu thật trong MISA SME** (Tệp → Nhập khẩu từ Excel → chọn loại → "Tải tệp dữ liệu mẫu…") để đặt đúng tên cột, rồi tự động ghép được.

**Lập 10/12:** sửa các chỗ thiếu ở 6.2 làm cùng lúc với K10 nếu nhanh → đã làm chiều 10/12, xem 6.3.

### 6.3 Đã sửa 10/12 (chiều)

Tên cột đặt theo nhãn AMIS đã trích ở 6.1/6.2 ("Mã khách hàng", "Mã hàng", "% thuế GTGT", "Kiêm phiếu xuất kho", "Số chứng từ"). **Chưa có tệp mẫu thật nên tên cột vẫn là Giả định G-K9-1**; kế toán ghép cột khi nhập.

| Chỗ thiếu ở 6.2 | Đã sửa thế nào | Còn lại |
|---|---|---|
| Hóa đơn bán: mã khách hàng | Custom Field `Customer.ckklt_ma_misa` (nhãn "Mã MISA", duy nhất); báo cáo xuất cột **Mã khách hàng** và giữ **Tên khách hàng** | Mã thử `KH-<tên không dấu>` (**Giả định G-K9-3**, điền bởi `k9_du_lieu.py`, chạy lại an toàn); kế toán ghi đè bằng mã MISA thật |
| Hóa đơn bán: mã hàng MISA | Cột **Mã hàng** = `Item.ckklt_ma_misa` (đã có từ trước, dùng lại, không thêm trường); mã ERPNext đổi tên thành "Mã hàng ERPNext" | Mã thử `MS-<mã>` |
| Hóa đơn bán: % thuế GTGT | Cột **% thuế GTGT** = Σ `rate` các dòng thuế "On Net Total" của hóa đơn (đọc từ `Sales Taxes and Charges`); cột tiền thuế đổi tên "Tiền thuế GTGT" | Thuế theo hóa đơn, không theo từng mặt hàng; hóa đơn không có dòng thuế ra 0 (không phân biệt "0%" với "không chịu thuế") |
| Hóa đơn bán: "Kiêm phiếu xuất kho", Số chứng từ | **Kiêm phiếu xuất kho** = `update_stock` của hóa đơn (hiện toàn "Không" vì xuất kho qua phiếu giao riêng); **Số chứng từ** = cột "Hóa đơn bán (nội bộ)" (mã ERPNext); "Số phiếu xuất" = cột Phiếu giao | |
| Hóa đơn bán: TK giá vốn, TK Nợ/Có, Hình thức thanh toán | **Không thêm** | ERPNext không có sẵn trong chứng từ theo cách MISA cần; **kế toán chọn khi ghép cột** (không bịa tài khoản) |
| Hóa đơn mua: gộp Qua kho / Không qua kho | Bộ lọc Select **Hình thức mua** (mặc định "Qua kho", chọn thêm "Không qua kho"): mỗi lần xuất một file một loại | Kế toán chạy hai lần, nhập hai file |
| Hóa đơn mua: mã NCC MISA, % thuế | Custom Field `Supplier.ckklt_ma_misa`; cột **Mã nhà cung cấp**, **Tên nhà cung cấp**, **Mã hàng**, **% thuế GTGT**, **Tiền thuế GTGT** | Mã thử `NCC-<tên không dấu>` (Giả định G-K9-3) |
| Xuất vật tư: mã kho, lý do xuất, TK Nợ/Có | **Chưa sửa** | Cần tệp mẫu "Xuất kho" thật mới đặt đúng cột |
| Bảng lương: TK Nợ/Có | **Không đổi** (cố ý, G-K9-2) | Kế toán chọn khi lập NVK |

Cơ chế chống xuất trùng giữ nguyên (ô số hóa đơn MISA / `ckklt_da_xuat_misa`). Nghiệm thu sau sửa: `k9_nghiem_thu.py` **58/58** (46 cũ + 12 phép kiểm mới: mã khách / mã hàng không trống, % thuế, kiêm phiếu xuất kho, hai phần mua không trùng dòng, Σ hai phần = Σ `net_total`, số dòng, hình thức đúng từng phần, mã NCC không trống); `k9_nghiem_thu_c3.py` **13/13**; `luong_tron.py k9` (chỉ chạy báo cáo, điền rồi xóa ô thử trên chứng từ có sẵn) **16/16**. File mẫu: `mau/hoa-don-mua-thang-11-qua-kho.xlsx`, `mau/hoa-don-mua-thang-11-khong-qua-kho.xlsx` (thay `hoa-don-mua-thang-11.xlsx` cũ).
**Vẫn chưa thử nhập vào MISA thật, chưa có tệp mẫu thật.**
