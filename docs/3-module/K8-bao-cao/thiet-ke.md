# K8 — Báo cáo

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Claude làm 09/12 — **chờ Lập duyệt** |
| ③ · ④ · tiêu chí chấp nhận | Agent đề xuất 09/12 — **chờ Claude rà**, chờ Lập duyệt |
| Triển khai · nghiệm thu | Dựng và nghiệm thu 09/12 (65/65 mục khớp): `trien-khai.md`. Khối hỗ trợ: không có ② nghiệp vụ riêng — báo cáo chỉ đọc |

Nguồn: `../../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 3.3 (khâu Kế toán, quản lý), mục 4 (dòng K8) · `../../1-ho-so-doanh-nghiep/BoChungTu/BoChungTu.md` mục 2.8 · `NhuCau.md` (3.2, 3.4).

## 0. Vai trò trong hệ thống

Chỉ đọc từ CSDL chung, không ghi chứng từ. Thay việc gộp Excel tay (chỗ vướng V5) bằng báo cáo tự ra.

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | K1–K7, K9 | Mọi chứng từ và số tự tính |
| Giao | Giám đốc, quản đốc | Báo cáo tuần, tháng, quý; số cho kế hoạch năm |

## 1. ① Phân rã

| Mã | Việc con | Ai làm | Giấy tờ | Yêu cầu con | Kết quả rõ |
|---|---|---|---|---|---|
| C1 | Báo cáo công nợ tuần (phải thu, phải trả, tuổi nợ) | Kế toán | QL1 | 3.2 | Báo cáo tự ra, một nguồn số (hết lệch hai sổ V6) |
| C2 | Báo cáo tháng (dòng tiền, tồn, nợ) | Kế toán | QL2 | 3.2 | Báo cáo tháng trước họp T7 đầu tháng |
| C3 | Báo cáo tổng kết quý | Kế toán | QL3 | 3.4 | Đơn, sản xuất, nhân sự, bảo trì, mua, bảo hành, tài chính — từ một chỗ |
| C4 | Lấy số cho kế hoạch năm | Giám đốc | QL4 | — | Số liệu năm (sản lượng mẫu × kênh, tăng ca, dòng tiền) |

## 2. ② Quy trình nghiệp vụ

Không có (khối hỗ trợ — báo cáo không tạo nghiệp vụ mới; nghiệp vụ "họp tuần / tháng / quý" giữ như hiện trạng).

## 3. ③ Tin học hóa + fit-gap tinh

Nguyên tắc: **dùng báo cáo có sẵn** của ERPNext (thêm bộ lọc, lưu "Report View" / Report Builder, gom vào Dashboard); chỉ tạo Query / Script Report khi không có sẵn.
Báo cáo của khối khác (K1–K7) **gom lại, không dựng lại**. Tên trong backtick ở cột "Trường / kiểm tra" = tên thư mục báo cáo trong `E/<phân hệ>/report/` (`E/` = `ma-nguon-doc/erpnext/erpnext/`, tag v16.35.0).
Ngày: họp tuần T2 · họp tháng T7 đầu tháng sau · họp quý (CN ngay sau họp tháng cuối quý) — theo `BoChungTu.md` QL1–QL3.

| Việc con | # | Bước trên hệ thống | DocType | Trường / kiểm tra | Trạng thái / duyệt | Vai trò | Mức |
|---|---|---|---|---|---|---|---|
| C1 | 1 | Kế toán mở **phải thu theo tuổi nợ**: cột số dư, quá hạn theo khoảng ngày (0–30, 31–60…), lọc khách / nhóm kênh. Một nguồn số thay Excel KD + MISA (V6) | `Sales Invoice` | `accounts_receivable` (tuổi nợ theo `due_date`); K1.C10 đã dùng cùng báo cáo | Chỉ đọc | Accounts User | Có sẵn |
| C1 | 2 | Bản **tóm tắt theo khách** để Giám đốc đọc nhanh (một dòng một khách) | `Sales Invoice` | `accounts_receivable_summary` | Chỉ đọc | Accounts User · giám đốc | Có sẵn |
| C1 | 3 | **Phải trả theo tuổi nợ** theo nhà cung cấp | `Purchase Invoice` | `accounts_payable`, `accounts_payable_summary` (K4.C6 đã dùng) | Chỉ đọc | Accounts User | Có sẵn |
| C1 | 4 | Cột "số dư đầu tuần · phát sinh · đã thu / đã trả · số dư cuối" của QL1: đổi **khoảng ngày** trong bộ lọc về đúng tuần; "đã thu" xem thêm sổ thanh toán | `Payment Entry` | `payment_ledger` (sổ thanh toán) **và `trial_balance_for_party`** (đầu kỳ nợ/có, phát sinh nợ/có, cuối kỳ nợ/có từng khách; chọn Từ ngày – Đến ngày = tuần) — (sửa 09/12 khi dựng: `accounts_receivable` không có cột đầu tuần / phát sinh, cột đó nằm ở báo cáo này; xem M1) | Chỉ đọc | Accounts User | Cấu hình |
| C1 | 5 | **Lưu sẵn bộ lọc tuần** và thêm vào Workspace "Họp tuần" (2 báo cáo công nợ một chỗ) | `Workspace` | Lưu Report View / Prepared Report; không code | — | Accounts Manager dựng | Cấu hình |
| C2 | 1 | **Tiền thu – chi trong tháng**, đầu kỳ và cuối kỳ | `Payment Entry` | **`general_ledger` lọc tài khoản `Cash - CKKLT`** (nhóm theo chứng từ: dòng Opening, các phiếu, Total, Closing). (sửa 09/12 khi dựng: **không dùng `cash_flow`** — báo cáo này tính gián tiếp từ lãi lỗ + biến động tồn kho, tháng 11 ra −166.125.084 trong khi tiền mặt thật −18.059.404). Chỉ đủ khi chứng từ thu / chi nhập vào ERPNext (xem mục 6, M2) | Chỉ đọc | Accounts Manager | Cấu hình |
| C2 | 2 | **Khách nợ theo nhóm kênh và quá hạn**, **nợ NCC** | `Sales Invoice`, `Purchase Invoice` | `accounts_receivable_summary` (nhóm theo `Customer Group`), `accounts_payable_summary` | Chỉ đọc | Accounts User | Có sẵn |
| C2 | 3 | **Hàng tồn** theo nhóm (thép, bột sơn, thành phẩm) | `Bin` | `stock_balance`, `stock_ageing` (tồn chậm luân chuyển, dùng lại ở C3); K3.C6 đã dùng | Chỉ đọc | Stock Manager | Có sẵn |
| C2 | 4 | **Lương / bảo hiểm chưa trả**: lấy từ K6 (bảng lương) và K9 (MISA) — không có báo cáo riêng trong ERPNext | — | Ngoài `E/`; ghi "Trình bày" — Kế toán đọc bảng lương K6, MISA K9; không dựng ở K8 | — | Accounts Manager | Cấu hình |
| C2 | 5 | **Gom 1–3** vào Dashboard "Tháng" (số: tiền, khách nợ, nợ NCC, tồn) cho họp T7. **Không có lãi/lỗ** (QL2 nói rõ) | `Dashboard`, `Number Card` | Number Card đọc từ các báo cáo trên, không báo cáo mới | — | Accounts Manager dựng · giám đốc xem | Cấu hình |
| C3 | 1 | **Đơn hàng quý**: số đơn, doanh thu **mẫu × kênh** | `Sales Order` | `sales_analytics` (theo quý; **một chiều mỗi lần**: Item hoặc Customer Group — hai báo cáo lưu sẵn, không có bảng chéo; sửa 09/12 khi dựng); `sales_order_analysis` | Chỉ đọc | Sales Manager | Có sẵn |
| C3 | 2 | **Giao đúng hạn** (đơn trễ so `delivery_date`) | `Sales Order` | `delayed_order_report` (chọn Based On = Delivery Note: so ngày giao thật với ngày hẹn của đơn) | Chỉ đọc | Sales Manager | Cấu hình |
| C3 | 3 | **Phạt trễ, phụ phí gấp, lãi đơn**: gom từ K7.C5 "Lãi đơn" (đã dựng 04/12), không dựng lại. Phạt trễ chỉ có hai trường ghi số (K1.C5), chưa tự tính | `Project` | Báo cáo "Lãi đơn" của K7 + `gross_profit` nhóm theo dự án | Chỉ đọc | Giám đốc · kế toán | Có sẵn |
| C3 | 4 | **Sản xuất**: sản lượng so kế hoạch, hàng lỗi, tải nút thắt | `Work Order`, `Job Card` | `production_analytics`, `job_card_summary`, `process_loss_report`; K2.C1 "Phần năng lực còn trống theo tuần" cho tải trạm | Chỉ đọc | Manufacturing Manager | Có sẵn |
| C3 | 5 | **Bảo trì**: sự cố, giờ dừng, chi phí | `Downtime Entry`, `Asset Maintenance Log` | `downtime_analysis`, `asset_maintenance` (K5 giao K8) | Chỉ đọc | Maintenance Manager | Có sẵn |
| C3 | 6 | **Mua hàng**: giá thép theo kỳ, NCC giao trễ | `Purchase Order` | `purchase_analytics`, `purchase_order_analysis`, `procurement_tracker`. Không có cột "giao trễ theo NCC" → **Query Report "CKKLT NCC giao trễ"** (ngày nhận so ngày cần hàng của dòng đơn mua; sửa 09/12 khi dựng, M3) | Chỉ đọc | Purchase Manager | Code |
| C3 | 7 | **Bảo hành**: số yêu cầu, thời gian xử lý, chi phí | `Warranty Claim` | Report Builder "CKKLT Bảo hành" trên `Warranty Claim` (trạng thái, `complaint_date`, ngày xử lý); chi phí lấy từ K7. Thêm quyền đọc `Warranty Claim` cho `Sales Manager` (giám đốc không có vai `Sales User` nên không đọc được; sửa 09/12 khi dựng) | Chỉ đọc | Sales Manager | Cấu hình |
| C3 | 8 | **Nhân sự** (vào/ra, tăng ca lũy kế so trần, nghỉ phép): gom từ K6.C6, ngoài ERPNext lõi | — | Trình bày: K6 giao số; K8 chỉ đặt vào Workspace nếu K6 dựng báo cáo | — | Hành chính – nhân sự | Cấu hình |
| C3 | 9 | **Tài chính quý**: dòng tiền quý, nợ quá hạn, tồn chậm. VAT quý **lấy từ MISA** (K9) | `GL Entry` | `cash_flow`, `accounts_receivable`, `stock_ageing`, `balance_sheet` | Chỉ đọc | Accounts Manager | Có sẵn |
| C3 | 10 | **Một chỗ xem**: Workspace + Dashboard **"Tổng kết quý"** gom C3.1–C3.9 (mỗi mục một thẻ / liên kết). Thay file Excel gộp nhiều nguồn (V5). Sheet "Kết luận" là chữ do kế toán gõ ở ô ghi chú — không tự sinh | `Workspace`, `Dashboard` | Cấu hình trên giao diện rồi `export-fixtures`; không dựng báo cáo quý riêng | — | Accounts Manager dựng · giám đốc, quản đốc xem | Cấu hình |
| C4 | 1 | **Số cho kế hoạch năm**: sản lượng mẫu × kênh theo năm | `Sales Order` | `sales_analytics` (kỳ năm, nhóm Item × Customer Group) | Chỉ đọc | Giám đốc | Có sẵn |
| C4 | 2 | Tăng ca, bảo trì lớn, trả gốc vay, tuyển người: **số do K6, K5, K9 giao**; ERPNext chỉ cung cấp sản lượng và dòng tiền | `Project` | `cash_flow` (dòng tiền năm); phần còn lại ngoài phạm vi (QL4 làm Excel của giám đốc — giữ "Trình bày") | — | Giám đốc | Cấu hình |

Gom lại, **không làm trùng**: Phần năng lực còn trống · Tủ thiếu cho đơn (K2.C1) · Xe còn trống · Chuyến xe theo đơn (K3.C8, C10) · Lãi đơn, Giá thành 7 mẫu (K7) · Công nợ khách (K1.C10) · Công nợ NCC (K4.C6).
K8 **không tạo Script Report mới** trong bản này; Mức cao nhất là `Cấu hình` (Workspace, Dashboard, Number Card, bộ lọc lưu — Custom Report), **trừ một Query Report SQL "CKKLT NCC giao trễ"** (09/12). Workspace để **trống module** (sửa 09/12 khi dựng: Frappe chỉ cho người dùng thấy workspace của module mà họ có DocType đọc được; module CKKLT không có DocType nào nên workspace gắn module CKKLT bị 403). Chỉ phần không có sẵn (lương, VAT, kết luận quý, tăng ca) để ngoài hoặc trình bày.

## 4. ④ Luồng chứng từ

K8 **chỉ đọc**, không tạo chứng từ. Họp tuần T2, tháng T7 đầu tháng sau, quý (CN ngay sau họp tháng cuối quý):

```
K1 Sales Invoice, Payment Entry ──▶ accounts_receivable(_summary) ─┐
K4 Purchase Invoice ──────────────▶ accounts_payable(_summary) ────┴─▶ Workspace "Họp tuần" ──▶ Giám đốc (T2 hằng tuần)

K1 + K4 + K3 (Payment Entry, Bin) ─▶ cash_flow, stock_balance, 2 báo cáo công nợ ─▶ Dashboard "Tháng" ─▶ Giám đốc, kế toán (T7 đầu tháng)
K6 bảng lương, K9 MISA ───────────▶ (ngoài ERPNext, kế toán đọc cạnh)                          ┘

K1 Sales Order ──▶ sales_analytics, sales_order_analysis, delayed_order_report ─┐
K2 Work Order, Job Card ──▶ production_analytics, job_card_summary, process_loss_report, Phần năng lực trống ─┤
K5 Downtime Entry ──▶ downtime_analysis, asset_maintenance ─────────────────────┤
K4 Purchase Order ──▶ purchase_analytics, purchase_order_analysis ──────────────┼─▶ Workspace + Dashboard "Tổng kết quý" ─▶ Giám đốc, quản đốc (họp quý)
K1 Warranty Claim ──▶ Report View ──────────────────────────────────────────────┤
K7 Lãi đơn, K3 tồn ──▶ gross_profit, stock_ageing ──────────────────────────────┤
K6 tăng ca, K9 VAT ──▶ (ngoài, Trình bày) ──────────────────────────────────────┘

Giám đốc ──▶ sales_analytics (năm), cash_flow (năm) + số K5, K6, K9 ──▶ kế hoạch năm (Excel giám đốc, QL4)
```

Chỗ nối: K1, K2, K3, K4, K5, K6, K7, K9 giao K8 (khớp mục 0 các khối đó); K8 giao Giám đốc, quản đốc. Vai trò đọc: Accounts User / Manager (công nợ, tiền), Sales Manager, Manufacturing Manager, Maintenance Manager, Purchase Manager; giám đốc: `Sales Master Manager`, xem Workspace.

## 5. Tiêu chí chấp nhận

**Kịch bản 1 — họp tuần T2 23/11: công nợ phải thu / phải trả theo tuổi nợ** (Demo; neo QL1, KB ngày 23/11).
Điều kiện: dữ liệu tháng 11 trong `KichBan_Thang11.md` đã nhập (hóa đơn bán đại lý, hóa đơn mua NCC, thanh toán đã có).
Các bước: (1) Kế toán mở Workspace "Họp tuần"; (2) mở `accounts_receivable`, ngày báo cáo 23/11, nhóm theo khách; (3) mở `accounts_payable`, cùng ngày.

Kết quả mong đợi (cột phải có, mỗi dòng một khách / một NCC):

| Báo cáo | Cột phải có |
|---|---|
| `accounts_receivable` | Khách · nhóm kênh · số hóa đơn · ngày hóa đơn · hạn thanh toán (`due_date`) · còn nợ · **các khoảng tuổi nợ** (chưa đến hạn, 0–30, 31–60…) · dòng tổng |
| `accounts_payable` | NCC · số hóa đơn · hạn trả · còn nợ · các khoảng tuổi nợ · dòng tổng |

Kiểm: tổng "còn nợ" khách đại lý E ngày 23/11 khớp dòng BH8 (K1 ghi 92.163.456 ngày 06/11) — **đã đo 09/12: 92.163.456** (42.710.976 hạn 21/11 + 49.452.480 hạn 06/12); tổng tuổi nợ = tổng còn nợ (bản chi tiết); phải trả khớp sổ MISA (V6) — **không đo được** (sổ MISA ngoài ERPNext), chỉ đối chiếu sổ cái ERPNext. Lưu ý (sửa 09/12 khi dựng): báo cáo công nợ phải đặt **"Age as on" = Report Date**, nếu không tuổi nợ tính từ hôm nay chứ không từ ngày báo cáo.

## 6. Chỗ hở, Claude quyết

- Claude quyết (09/12): báo cáo **lãi đơn** thuộc K7.C5 (đã dựng 04/12), K8 chỉ gom vào báo cáo quý.

**Agent đề xuất (09/12) — chờ Claude rà**

- Quyết (đề xuất): báo cáo quý = **Workspace + Dashboard "Tổng kết quý"** gom báo cáo có sẵn, không tạo báo cáo mới; K8 không có mức Code.
- (đã giải 09/12: dùng `trial_balance_for_party`) M1. `accounts_receivable` có cột số dư đầu tuần / phát sinh / đã thu theo QL1? Chưa tra mã (không đọc mã theo yêu cầu) — nếu thiếu, dùng cột "Còn nợ" + `payment_ledger`, hoặc K8 thêm Query Report (mức `Code`).
- M2. `cash_flow`, `balance_sheet` chỉ đúng khi thu – chi, hóa đơn được ghi vào ERPNext. K7 H4 vẫn treo ("hóa đơn lập ở đâu"); nếu sổ nằm ở MISA thì các báo cáo tiền, công nợ lệch (V6).
- M3. NCC giao trễ: chưa chắc `purchase_order_analysis` có cột trễ theo NCC; kiểm khi dựng, nếu thiếu thì Report View trên `Purchase Receipt` (`posting_date` so `schedule_date`).
- M4. Nhân sự, lương chưa trả, VAT: ngoài ERPNext lõi — K8 chỉ trỏ tới K6, K9; chưa có số.
- M5. Số 23/11 của kịch bản chưa tra `KichBan_Thang11.md` (chỉ đọc đoạn được giao) — điền khi dựng.
- **Claude rà 09/12:** đồng ý cách gom (không báo cáo quý riêng; Workspace + Dashboard; mức cao nhất Cấu hình).
  - M2 → **sửa:** H4 (hóa đơn lập ở đâu) **đã quyết 23/11** — hóa đơn bán lập trong ERPNext, phát hành hóa đơn điện tử ở MISA. Thu tiền khách (K1.C9) và trả NCC (K4.C6) ghi trong ERPNext → `cash_flow` đủ phần thu – chi theo đơn; **chi nhỏ tiền mặt (KT2) ở MISA** → báo cáo tháng ghi rõ "chưa gồm chi nhỏ tiền mặt".
  - M1, M3, M5 → kiểm khi dựng (cột đầu / cuối tuần; NCC giao trễ; số công nợ 23/11 từ kịch bản). M4 → đúng, nhân sự / lương / VAT nằm ngoài ERPNext lõi.
  - (từ K5 M2, 09/12) C3.5 bảo trì: chi phí sửa lấy từ `Asset Repair` (`total_repair_cost`); giờ dừng từ `Downtime Entry`.
