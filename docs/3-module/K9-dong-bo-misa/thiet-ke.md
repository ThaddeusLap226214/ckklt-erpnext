# K9 — Đồng bộ kế toán (MISA)

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Claude làm 09/12 — **chờ Lập duyệt** |
| ③ · ④ · tiêu chí chấp nhận | Agent đề xuất 09/12 — **chờ Claude rà** |
| Triển khai · nghiệm thu | Dựng và nghiệm thu 09/12 (46/46 mục khớp): `trien-khai.md`. **C3 dựng và nghiệm thu 10/12 (13/13 mục khớp)** sau khi K6 cài Frappe HR. Khối hỗ trợ: không có ② nghiệp vụ riêng |

Nguồn: `../../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 3.1, 3.3 (khâu Kế toán), mục 4 (dòng K9) · `../../1-ho-so-doanh-nghiep/BoChungTu/BoChungTu.md` mục 2.4, 2.5, 2.7 · `NhuCau.md` (2.3, 3.1, 3.2).

## 0. Vai trò trong hệ thống

Cầu nối với MISA SME (cài tại PC kế toán) — nơi giữ **bản chính theo luật**: sổ sách, thuế, hóa đơn điện tử. Hệ thống chung giữ số và trạng thái.
Quyết định Lập 23/11 (H4): **không kết nối tự động** — xuất Excel để kế toán nhập MISA, chép số hóa đơn điện tử về ERPNext.

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | K3 Kho | Phiếu nhập, phiếu xuất, tổng hợp xuất tháng |
| Nhận | K1 Bán hàng | Hóa đơn bán (để phát hành ở MISA) |
| Nhận | K4 Mua | Hóa đơn mua |
| Nhận | K6 Nhân sự | Bảng lương |
| Giao | K1 Bán hàng | Số + ngày hóa đơn điện tử |
| Giao | K5, K7 | Chi phí chung (khấu hao, điện, thuê, quản lý) cho giá thành, lãi thực |
| Giao | K8 Báo cáo | Chi phí chung theo MISA (báo cáo tháng, quý) |

## 1. ① Phân rã

| Mã | Việc con | Ai làm | Giấy tờ | Yêu cầu con | Kết quả rõ |
|---|---|---|---|---|---|
| C1 | Xuất tổng hợp xuất vật tư tháng sang MISA | Kế toán | KHO7 | 3.1 | File Excel đúng mẫu nhập khẩu MISA, một lần / tháng |
| C2 | Phát hành hóa đơn điện tử ở MISA, chép số về | Kế toán | BH7 | 3.2 | Hóa đơn bán trong hệ thống có số + ngày hóa đơn điện tử |
| C3 | Xuất bảng lương sang MISA | Kế toán | NS8 | 3.1 | Bảng lương nhập MISA không gõ lại |
| C4 | Xuất hóa đơn mua sang MISA | Kế toán | MUA4 | 3.2 | Hóa đơn mua nhập MISA không gõ lại (đã trả ghi ở K4.C6 — sửa 09/12) |
| C5 | Nhận chi phí chung, sổ sách từ MISA | Kế toán | KT2, KT4, KT5, KT6, KT7, KT8, KT9 | 2.3 | Chi phí chung kỳ (khấu hao, điện, thuê, chi nhỏ) vào hệ thống cho giá thành, lãi |

## 2. ② Quy trình nghiệp vụ

Không có quy trình nghiệp vụ mới (kế toán vẫn làm sổ sách ở MISA như hiện trạng); chỉ đổi cách đưa số sang.

## 3. ③ Tin học hóa + fit-gap tinh

Đi đúng luồng có sẵn của ERPNext: **Report → Menu → Export → Excel** (không viết màn hình mới). MISA SME 2026 "Nhập khẩu từ Excel" (`helpsme.misa.vn/2026/kb/html_10050000`, **Nguồn thật** đọc 09/12): nhập được Bán hàng / Hóa đơn bán hàng, Mua hàng (qua/không qua kho), Nhập kho, Xuất kho, Chứng từ NVK (bút toán); **mỗi loại chứng từ một file mẫu riêng**, chứng từ **chỉ Thêm mới** (nhập sai phải xóa rồi nhập lại), chứng từ nhập xong ở trạng thái **chưa ghi sổ**, không có trường Tham chiếu. Trang **không liệt kê bảng lương** → C3 xuất theo dạng Chứng từ NVK (**Giả định**, xem mục 6).
`E/` = `ma-nguon-doc/erpnext/erpnext/` (v16.35.0); `H/` = `ma-nguon-doc/hrms/hrms/`. Cột MISA ↔ cột Excel: **Giả định** đến khi tải file mẫu thật từ MISA (không tải được từ trang trợ giúp).
Chống xuất trùng: mỗi chứng từ nguồn có ô `ckklt_da_xuat_misa` (Date, chỉ đọc khi đã có giá trị); báo cáo mặc định chỉ lấy dòng ô này trống; kế toán bấm xuất, nhập MISA xong thì điền ngày vào ô (một thao tác hàng loạt `Set value`/`Bulk Update` ở danh sách). (sửa 09/12 khi dựng: bộ lọc "Cách xuất", "đã xuất" là ô chọn (Select) có sẵn giá trị, không phải ô tích, vì báo cáo SQL cần bộ lọc luôn có giá trị; **kế toán cần quyền `export` trên chứng từ nguồn** mới có nút Export Excel — Accounts User chuẩn không có, đã thêm bằng Custom DocPerm; Stock Entry thêm đọc, ghi, **Gửi** vì Frappe đòi quyền Gửi khi sửa ô sau Submit.)

| Việc con | # | Bước trên hệ thống | DocType | Trường / kiểm tra | Trạng thái / duyệt | Vai trò | Mức |
|---|---|---|---|---|---|---|---|
| C1 | 1 | Kế toán mở báo cáo **Xuất vật tư tháng** (KHO7), chọn tháng | `Stock Entry`, `Stock Entry Detail`, `Item` | Lọc `posting_date` trong tháng, `docstatus` = 1, `stock_entry_type` ∈ {Material Transfer for Manufacture, Material Issue}, **bỏ dòng có nhóm hàng "Bán thành phẩm" (thân, cánh chuyển kho là nội bộ, giá trị đã nằm ở phiếu lĩnh thép — sửa 10/12 sau chạy luồng trọn, `trien-khai.md` L5)**, `ckklt_da_xuat_misa` trống. Cột xuất: ngày (`posting_date`), số phiếu (mã chứng từ), mã MISA (`Item.ckklt_ma_misa` — K3.C1.2; trên site thử = `MS-` + mã vật tư, **Giả định G-K9-3**), tên vật tư, ĐVT (`uom`), SL (`qty`), đơn giá (`basic_rate`), thành tiền (`amount`), mã đơn (`project`) ↔ cột mẫu "Xuất kho" của MISA. Gộp theo vật tư nếu kế toán chọn "tổng hợp" (KHO7 là bảng tổng, "÷ 25" bột sơn theo thùng) [mới] | — | Accounts User | Code |
| C1 | 2 | Export Excel, nhập MISA (Tệp → Nhập khẩu từ Excel → Xuất kho); điền ngày xuất vào ô đánh dấu | `Stock Entry` | `ckklt_da_xuat_misa` (Date) [mới]; Custom Field trên `Stock Entry` | Submitted (không đổi) | Accounts User | Thêm trường |
| C2 | 1 | Kế toán mở báo cáo **Hóa đơn bán chờ phát hành** (đã dựng, bổ sung bộ lọc kỳ + ô đánh dấu) | `Sales Invoice`, `Sales Invoice Item`, `Delivery Note` | Lọc `posting_date`, `docstatus` = 1, `ckklt_so_hoa_don_misa` trống. Cột: ngày, số hóa đơn nội bộ, khách (`customer_name`), MST (`tax_id`), phiếu giao (`delivery_note`), mã hàng (`item_code`), ĐVT (`uom`), SL, đơn giá, thành tiền, thuế GTGT chia theo tỷ lệ thành tiền dòng ↔ mẫu "Hóa đơn bán hàng" [đã dựng 04/12: `CKKLT Xuất Excel cho MISA - Hóa đơn bán`; thêm lọc kỳ: mới] | — | Accounts User | Cấu hình |
| C2 | 2 | Nhập MISA, phát hành hóa đơn điện tử; **chép số + ngày hóa đơn về** hóa đơn bán | `Sales Invoice` | `ckklt_so_hoa_don_misa`, `ckklt_ngay_hoa_don_misa` — sửa được sau Submit [đã dựng 04/12]. Kiểm: số trống thì báo cáo lần sau vẫn liệt kê (nhắc việc, không cần ô đánh dấu riêng) | Submitted | Accounts User | Thêm trường |
| C3 | 1 | Báo cáo **Bảng lương tháng** (`CKKLT Xuất Excel cho MISA - Bảng lương`, dựng 10/12), chọn kỳ | `Salary Slip` | Lọc `start_date` trong tháng, `docstatus` = 1, `ckklt_da_xuat_misa` trống. Cột: nhân viên (`employee_name`), lương gộp (`gross_pay`), khấu trừ (`total_deduction`), thực lĩnh (`net_pay`) ↔ dòng Nợ/Có tài khoản lương của **Chứng từ NVK** (**Giả định**: MISA không có mẫu nhập bảng lương riêng). Khung số liệu `Salary Slip` theo `H/payroll/doctype/salary_slip/salary_slip.json`; K6 đã chốt cách tính (dựng 10/12: 9 cột gồm ngày hạch toán, số phiếu, mã NV, họ tên, bộ phận, lương gộp, khấu trừ, thực lĩnh, diễn giải) | — | Accounts Manager | Code |
| C3 | 2 | Export, nhập MISA; điền ngày đã xuất | `Salary Slip` | `ckklt_da_xuat_misa` (Date) [dựng 10/12] | Submitted | Accounts Manager | Thêm trường |
| C4 | 1 | Báo cáo **Hóa đơn mua chờ nhập MISA**, chọn kỳ | `Purchase Invoice`, `Purchase Invoice Item` | Lọc `posting_date`, `docstatus` = 1, `ckklt_da_xuat_misa` trống. Cột: ngày hóa đơn NCC (`bill_date`), số hóa đơn NCC (`bill_no`), NCC (`supplier_name`, `tax_id`), mã MISA, SL, đơn giá, thành tiền, thuế ↔ mẫu "Mua hàng (qua kho)" [mới] | — | Accounts User | Code |
| C4 | 2 | Export, nhập MISA; điền ngày đã xuất. **Không** nhận "đã trả" về (K4.C6 ghi `Payment Entry` ngay trong ERPNext) | `Purchase Invoice` | `ckklt_da_xuat_misa` (Date) [dựng 10/12] | Submitted | Accounts User | Thêm trường |
| C5 | 1 | Đầu quý, kế toán xem chi phí chung trong MISA (khấu hao, điện, thuê, chi nhỏ), **nhập số vào bảng chi phí giờ của trạm** — cùng thao tác K5.C2, không thêm màn hình | `Workstation`, `Workstation Cost` | Bảng `workstation_costs`: `operating_component` (Khấu hao / Điện / Thuê), `operating_cost`; `Workstation.hour_rate` ← tổng (`E/manufacturing/doctype/workstation/workstation.json:70`). Chọn cách này vì K7 đã đọc giá giờ từ trạm; `Journal Entry` thêm bước mà K7 không đọc. Chi phí **ngoài sản xuất** và **công suất chưa dùng** (K7.C2.4) nhập ở `Item.ckklt_phu_phi_ngoai_sx`, `ckklt_phu_phi_cong_suat` [đã dựng 04/12] | Lưu thường | Accounts Manager | Có sẵn |
| C5 | 2 | Số chi phí chung theo tháng/quý cho K8 báo cáo: không nhập thêm; K8 đọc từ chi phí giờ trạm | `Workstation` | Không thêm trường; chuẩn đối chiếu = chi phí chuẩn, **không phải chi phí thật của tháng** (K7 mục 3) | — | Accounts User | Có sẵn |

Số trường mới (Custom Field): **1 tên, 3 DocType** — `ckklt_da_xuat_misa` trên `Stock Entry`, `Purchase Invoice` (đã dựng 09/12), `Salary Slip` (chờ K6); `Sales Invoice` đã có 2 trường MISA. Báo cáo: 1 đã dựng + 2 mới (xuất vật tư tháng, hóa đơn mua) dựng 09/12, bảng lương chờ K6, cùng mẫu SQL Query Report.

## 4. ④ Luồng chứng từ

```
K3 [Stock Entry: lĩnh/xuất bù] ──┐
K1 [Sales Invoice]     ──────────┤  Báo cáo (lọc kỳ, ô "đã xuất" trống)
K4 [Purchase Invoice]  ──────────┤  ──▶ Export Excel ──▶ [PC kế toán] MISA: Nhập khẩu từ Excel
K6 [Salary Slip]       ──────────┘        (mỗi loại 1 file mẫu)          (chưa ghi sổ → kế toán duyệt, ghi sổ)
                                                                              │
   ◀── điền "ngày đã xuất" (Stock Entry, Purchase Invoice, Salary Slip) ◀─────┤
   ◀── chép số + ngày hóa đơn điện tử ──▶ [Sales Invoice] (K1)  ◀── MISA phát hành hóa đơn
MISA (khấu hao, điện, thuê, chi nhỏ) ──đầu quý, nhập tay──▶ [Workstation.workstation_costs] (K5.C2) ──▶ K7 giá thành, lãi · K8 báo cáo
```

Chỗ nối: K1 Giao Hóa đơn bán ↔ K9 Nhận; K3 Giao phiếu nhập/xuất ↔ K9 Nhận; K4 Giao hóa đơn mua ↔ K9 Nhận; K6 Giao bảng lương ↔ K9 Nhận; K9 Giao số hóa đơn ↔ K1 Nhận; K9 Giao chi phí chung ↔ K5, K7 Nhận. Vai trò: Accounts User làm C1, C2, C4; Accounts Manager làm C3, C5 (số lương nhạy cảm). Một chiều dữ liệu duy nhất ngược về ERPNext là số hóa đơn điện tử (chép tay) và số chi phí chung (nhập tay).

## 5. Tiêu chí chấp nhận

**Kịch bản A — cuối tháng (⑧): xuất vật tư tháng 11.** Đầu vào: các `Stock Entry` đã Submit tháng 11 (Đơn 1 `00001768` và các đơn khác). Làm: mở báo cáo xuất vật tư tháng, kỳ 01–30/11. Mong đợi: (1) tổng thành tiền cột xuất = tổng `amount` các phiếu lĩnh/xuất bù tháng 11 (đối chiếu tay với KHO7, **kiểm tay**); (2) mỗi vật tư có mã MISA, không có dòng trống mã; (3) Export Excel mở được, đủ cột mẫu "Xuất kho"; (4) sau điền `ckklt_da_xuat_misa`, mở lại báo cáo cùng kỳ: 0 dòng (chống trùng). Nhãn: số liệu tháng 11 lấy từ **Nguồn thật** `BoChungTu.md` KHO7; kỳ vọng tổng = **tính tay khi dựng**.

**Kịch bản B — hóa đơn bán Đơn 1 `00001768`.** Đầu vào: `Sales Invoice` của Đơn 1 đã Submit. Làm: mở báo cáo hóa đơn bán chờ phát hành, kỳ chứa ngày hóa đơn; Export; (giả lập MISA phát hành) điền `ckklt_so_hoa_don_misa`, `ckklt_ngay_hoa_don_misa` trên hóa đơn đã Submit. Mong đợi: (1) báo cáo ra đủ dòng hàng + dòng phụ phí (nếu có), thuế GTGT tổng khớp `total_taxes_and_charges` của hóa đơn (MVP đo thật 04/12: 20.070.000 + 2.408.400 cho hóa đơn mẫu, `BAO-CAO-LuongMVP.md` dòng 30); (2) lưu được số/ngày sau Submit; (3) báo cáo lần sau không còn hóa đơn này. **Trình bày** (không demo): C3 bảng lương, C5 đầu quý.

## 6. Chỗ hở, Claude quyết

- Còn **Giả định**: MISA SME nhập khẩu được hóa đơn bán, phiếu kho, bảng lương từ Excel (`KienTruc_TongThe.md` mục 5.1 dòng K9 "chưa kiểm") — kiểm nguồn ở bước ③.
- Claude quyết (09/12): KT4, KT7, KT8, KT9 giữ hẳn ở MISA — K9.C5 chỉ nhận về **số chi phí** cần cho giá thành, lãi; không chép sổ sách.

### Agent đề xuất (09/12) — chờ Claude rà

- **Giả định G-K9-1:** mẫu cột MISA (Xuất kho, Hóa đơn bán hàng, Mua hàng qua kho, NVK) chưa có file mẫu thật; cột Excel ở ③ đặt theo tên trường thường gặp, phải đối chiếu khi kế toán tải mẫu từ MISA ("Chọn tệp nguồn" có nút tải mẫu — chưa xác nhận trong trang trợ giúp).
- **Giả định G-K9-2:** bảng lương xuất dạng Chứng từ NVK vì trang MISA không liệt kê nhập khẩu bảng lương. Mâu thuẫn nhẹ với K9 ① C3 ("Bảng lương nhập MISA không gõ lại"): vẫn đạt nếu NVK nhập được; nếu không, hạ C3 thành "Trình bày, kế toán gõ tổng tháng".
- **Lưu ý MISA:** chứng từ chỉ Thêm mới, nhập từ Excel không có trường Tham chiếu và ở trạng thái chưa ghi sổ → ô `ckklt_da_xuat_misa` là cách duy nhất để không nhập trùng; xóa-nhập lại khi sai là việc ở MISA.
- **Chỗ nối cần K5 xác nhận:** C5 dùng `Workstation.workstation_costs` (K5.C2) — K5 ③ chưa viết; nếu K5 chọn chỗ khác thì sửa dòng C5.1.
- **Nhãn số liệu:** mọi số ở mục 5 là Nguồn thật (MVP 04/12 hoặc BoChungTu) hoặc "tính tay khi dựng"; không có số tự ước lượng mới.
- **Claude rà 09/12:** đồng ý cả bộ (ô `ckklt_da_xuat_misa` chống xuất trùng; chi phí chung vào `workstation_costs` cùng K5.C2; bảng lương qua chứng từ nghiệp vụ khác NVK là **Giả định** — không được thì C3 hạ xuống Trình bày).
  - Thêm (từ K3 M7): chênh lệch kiểm kê cuối tháng (`Stock Reconciliation` đã duyệt) xuất kèm file Xuất / Nhập kho tháng để kế toán nhập MISA — thay cột MISA của biên bản KHO5.
- **Sửa sau phản biện 09/12:** hóa đơn `00001768` trên máy MVP có dòng phụ phí (24.084.000), khác Đơn 1 của K1 (không phụ phí, 220.770.000) → kịch bản B **nghiệm thu bằng hóa đơn Đơn 3** (hoặc dựng lại dữ liệu Đơn 1 khi triển khai). (Đã làm 09/12: hóa đơn Đơn 3 là `ACC-SINV-2026-00007`, 2 dòng 160.560.000 + 19.267.200, thuế 17.982.720.)
