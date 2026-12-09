# Báo cáo: luồng MVP "đơn gấp 100 tủ LOCKER-6N" chạy trọn trên ERPNext (04/12/2026)

Nhánh `feat/mvp-luong-don-gap` (từ `main`). Môi trường: ERPNext / Frappe v16.35.0, site `ckklt.localhost` ở http://localhost:8100.
Tài liệu đi kèm: `docs/4-trien-khai/03-anh-xa-doctype.md` (đổi nghiệp vụ thì sửa ở đâu) · `docs/4-trien-khai/KICH-BAN-DEMO.md` (10 phút bấm) · `docs/4-trien-khai/NhatKy_ThucHien.md` (mục 04/12 buổi chiều).

## Kết quả bàn giao

Giao: một đơn chạy từ báo giá tới thu tiền **trên giao diện ERPNext**, cấu hình theo tinh thần DocType, mã nằm trong app `ckklt`, cho ai: Lập / nhóm để demo và trả lời giảng viên.
Trạng thái: **đủ 6 bước yêu cầu**, còn các chỗ nghi ở cuối. Ai đang chờ: nhóm cần đọc `03-anh-xa-doctype.md` và tập `KICH-BAN-DEMO.md` trước 12/12.

| Số của đơn (đo thật từ ERPNext, đầu vào là Giả định) | Giá trị |
|---|---|
| Doanh thu trước thuế (100 tủ x 2.007.000 + phụ phí 12% = 24.084.000) | **224.784.000 đ** |
| Lãi dự kiến trên báo giá (`SAL-QTN-2026-00001`) | **21.030.950 đ** (9,4%) |
| Lãi thực đầy đủ (báo cáo Lãi đơn, `PROJ-0001`) | **20.231.009 đ** (9,0%) |
| Chênh thực − dự kiến | **−799.941 đ** |
| Lãi gộp theo `Project.gross_margin` của ERPNext (chưa trừ chi phí chung) | 65.429.609 đ (29,1%) |

## Yêu cầu ← bằng chứng

| # | Yêu cầu | Bằng chứng (kiểm cái gì) | Trạng thái |
|---|---|---|---|
| 1 | K7: đối chiếu giá thành 6N, theo H1-C BOM = sản xuất, đầy đủ để báo giá; lưu ở Custom Field | `python -X utf8 scripts/1_ERPNext/cap_nhat_gia_thanh.py` in: BOM 1.487.544 + 248.357 + 203.629 = **1.939.530** (đọc lại từ `Item.ckklt_gia_thanh_day_du` qua API). Khác thiết kế 1.939.284: **+246 đ/tủ**. Phụ phí tính lại từ `du_lieu_xuong.py` | Đạt |
| 2 | K7/K1: giá theo kênh | Nhóm khách → `get_item_details`: lẻ giảm 4%, đại lý 16%, dự án 10% (số đọc ra từ ERPNext). Báo giá thật: dự án 6N đơn giá **2.007.000**; báo giá đối chứng 3 tủ khách lẻ tổng **6.422.400** = 3 x 2.140.800. Giá đại lý (2.230.000 x 0,84 = 1.873.200, khớp K7 mục 2 C3) chỉ kiểm bằng % trả về, không có chứng từ | Đạt (đại lý: kiểm gián tiếp) |
| 3a | K1: Custom Field + tính lãi dự kiến, % hòa vốn | Báo giá `SAL-QTN-2026-00001`: giá vốn đầy đủ x SL 193.953.050 · lãi theo bảng 6.746.950 · lãi không phụ phí −3.053.050 · hòa vốn **1,52%** (tính tay 3.053.050 ÷ 200.700.000 = 1,521%) · lãi dự kiến cuối 21.030.950 | Đạt |
| 3b | K1: Workflow chỉ bắt duyệt khi đơn gấp | Script in "ĐẠT": (1) giám đốc đặt phụ phí 0,5% rồi duyệt → **bị chặn** vì dưới hòa vốn; (2) báo giá đơn thường `SAL-QTN-2026-00002` gọi hành động "Gửi giám đốc duyệt" → **bị từ chối** (condition), đi bằng "Duyệt (đơn thường)" → "CKKLT Đã duyệt". Kinh doanh và giám đốc thao tác bằng **đăng nhập riêng** `kinhdoanh@`, `giamdoc@` | Đạt (qua API, chưa bấm giao diện) |
| 3c | 2–3 user mẫu | 5 user: kinh doanh, giám đốc, kế toán, kho, quản đốc; mật khẩu chỉ ở `dev/.env` (`USER_MAU_PASSWORD`); `git grep` không thấy mật khẩu trong commit | Đạt |
| 4 | Chạy luồng bằng script REST, chạy lại được | `chay_luong_mvp.py`: chạy lần 3 với cùng trạng thái → **0 chứng từ mới**. Chuỗi: Quotation → SO + Project → PP → MR → 4 PO → 4 PR → 3 WO (6N, THAN-01, CANH-01; cả ba `project = PROJ-0001`) → 13 Job Card → 6 Stock Entry → DN → SI (trả đủ) → PE. Kiểm: WO đều `Completed`; SI `Paid`, còn nợ 0; tồn thành phẩm sau giao = 0 | Đạt |
| 5 | K7 lãi thực: `Project` có số; so với lãi dự kiến; báo cáo Lãi đơn | `Project`: `total_consumed_material_cost` **148.754.391** (đúng bằng BOM 1.487.544 x 100 — không cộng đôi), `total_billed_amount` 224.784.000, `total_purchase_cost` 6.500.000, `total_costing_amount` 4.100.000, `gross_margin` 65.429.609, `per_gross_margin` 29,11. Báo cáo `Lãi đơn` chạy được bằng `ketoan@` và `giamdoc@`: lãi thực 20.231.009, chênh −799.941. Kiểm chênh: (6.500.000 + 4.100.000) − (6.000.000 + 3.800.000) = 800.000, lệch 59 đ là làm tròn giá vốn | Đạt |
| 6 | K9: báo cáo Excel cho MISA + 2 ô MISA | `ketoan@` chạy `CKKLT Xuất Excel cho MISA - Hóa đơn bán`: 2 dòng (6N 100 x 2.007.000 thuế 20.070.000; phụ phí 24.084.000 thuế 2.408.400). Hai ô `ckklt_so_hoa_don_misa`, `ckklt_ngay_hoa_don_misa` sửa được sau Submit (kế toán ghi số mẫu `MISA-MAU-0001`). Nút **Export → Excel** trên giao diện **chưa bấm** (chỉ kiểm dữ liệu báo cáo) | Đạt một phần |
| 7 | 4 tài liệu, fixtures vào git | `03-anh-xa-doctype.md`, `KICH-BAN-DEMO.md`, nhật ký, báo cáo này. `export-fixtures`: `custom_field.json` 22 · `workflow*.json` 1 / 3 / 4 · `role.json` 1 · `report.json` 2 | Đạt |

## Giá thành 6N: cách xử lý lệch (K7 H1 phương án C)

| Phần | đ/tủ | Vào đâu | Nguồn |
|---|---|---|---|
| Vật tư | 1.055.554 | BOM → giá tồn kho | đo (BOM Explorer); thiết kế 1.055.544, lệch +10 đ do làm tròn thép (D6) |
| Chuyển đổi tại xưởng (phút x giờ trạm) | 431.991 | BOM → giá tồn kho | đo |
| **= Giá thành sản xuất** | **1.487.544** | `Item.ckklt_gia_thanh_san_xuat` (= `BOM.total_cost`) | đo |
| + Phụ phí ngoài sản xuất | 248.357 | `Item.ckklt_phu_phi_ngoai_sx` | tính từ `CHI_PHI_NGOAI_SX_TR` ÷ 1.300 tủ/tháng — Giả định D5 |
| + Phụ phí công suất chưa dùng | 203.629 | `Item.ckklt_phu_phi_cong_suat` | (Σ chi phí tháng của trạm ÷ 1.300) − 431.991 — Giả định D4 |
| **= Giá thành đầy đủ** | **1.939.530** | `Item.ckklt_gia_thanh_day_du` → báo giá, lãi dự kiến, lãi thực | thiết kế 1.939.284: lệch **+246** (+10 vật tư, +236 vì bước dựng tách tổng chi phí tháng 1.149,17 triệu thay vì 1.148,9 triệu) |

**Chọn cách khớp thiết kế:** K7 mục 2 C2 chia chi phí tháng **theo năng lực 1.300 tủ/tháng** (không theo số bán); BOM chỉ cộng phút thật của 6N ở từng trạm, nên phần năng lực chưa dùng nằm ngoài BOM. Vì giám đốc dùng 1.939.284 để **đặt giá và tính lãi** (K7 mục 6, lấn cấn gốc), phần này **cộng lại vào giá thành đầy đủ** (không vào giá tồn kho, theo H1-C điểm 5). Lý do không chia theo "giờ chạy thực": làm vậy giá thành đầy đủ giảm còn 1.487.544 + 248.357 = 1.735.901, thấp hơn điểm hòa vốn của thiết kế 203.629 đ/tủ, và lãi dự kiến của đơn lớn/gấp bị thổi lên (6N bình quân lãi chỉ +67.116 đ/tủ theo K7). Không sửa số nguồn trong `docs/KienTrucHeThong`.

## Các bước đã làm (theo K7 mục 5)

| Bước | Ngữ cảnh | Thực hiện | Luồng | Kết quả | Tự kiểm chứng |
|---|---|---|---|---|---|
| 1 K7 giá thành | BOM 6N 1.487.544, thiết kế 1.939.284 | 4 Custom Field trên Item; hook `gia_thanh.py` giữ hai ô chỉ đọc | `cap_nhat_gia_thanh.py` → REST sửa Item → hook `Item.validate` → ô "đầy đủ" | Bảng giá thành ở trên | Desk → Item `LOCKER-6N` → mục Giá thành CKKLT; hoặc chạy lại script |
| 2 K7/K1 giá kênh | Đã có Price List "Niêm yết", 3 nhóm khách | 3 Pricing Rule theo Customer Group; `default_price_list` | Chọn khách → ERPNext tìm Pricing Rule theo nhóm khách → giảm % trên dòng | Giảm 4 / 16 / 10% | Desk → Pricing Rule; tạo báo giá thử |
| 3 K1 báo giá | Chưa có Custom Field, Workflow | 12 trường Quotation, Workflow (condition), hook `validate`, JS nhắc, dòng phụ phí | Kinh doanh nhập → Lưu → hook tính lãi/hòa vốn → "Gửi duyệt" → giám đốc đặt phụ phí → "Duyệt" (Submit) | Báo giá duyệt có lãi dự kiến 21.030.950 | Mục 3b ở bảng trên; `KICH-BAN-DEMO.md` bước 3–4 |
| 4 Luồng | Script giữa kỳ viết cho số cũ, cổng 8080 | `chay_luong_mvp.py` viết lại, dùng `erp_client.py`; hai hook gắn dự án | Mỗi bước gọi đúng hàm mà nút trên giao diện gọi (`make_sales_order`, `make_work_order`, `make_stock_entry`…) | mọi chứng từ từ đơn bán tới thu tiền mang mã `PROJ-0001` | Desk → Project `PROJ-0001` → Connections |
| 5 Lãi thực | `Project` có công thức nhưng chưa có dữ liệu | Query Report `Lãi đơn`; Timesheet và Purchase Invoice gắn dự án | `Stock Entry.project` → `Project.total_consumed_material_cost` ← cộng dòng tiêu thụ và chi phí chuyển đổi; Purchase Invoice → `total_purchase_cost`; Timesheet → `total_costing_amount` | Bảng số đơn ở đầu báo cáo | Desk → Report → "Lãi đơn" |
| 6 K9 | H4: hóa đơn lập ở ERPNext, MISA phát hành | 2 Custom Field + Query Report | Sales Invoice → báo cáo SQL → Export Excel → kế toán nhập MISA → chép số hóa đơn về | 2 dòng xuất được | Desk → Report → "CKKLT Xuất Excel…" |

## Lỗi gặp khi làm (để khỏi lặp)

| Triệu chứng | Nguyên nhân (đã kiểm) | Cách xử lý |
|---|---|---|
| Quotation tạo bằng REST có `rate` = 0 | REST không chạy phần điền giá của form | Gọi `erpnext.stock.get_item_details.get_item_details` và `get_taxes_and_charges` (hàm trình duyệt gọi) rồi điền vào dòng |
| Giá trị tủ nhập kho 7,5 triệu, chi phí chuyển đổi gấp ~14 lần | Script giữa kỳ `hoan_thanh_san_xuat.py` ghi đè **mọi** dòng chi phí bằng chi phí cả lệnh (ERPNext v16 nay sinh mỗi dòng theo thành phần chi phí); thêm: ghi giờ Job Card bằng khoảng giờ đồng hồ dự kiến (gồm đêm, Chủ nhật) nên thời gian thực gấp 2–3 lần định mức | Viết lại trong `chay_luong_mvp.py`: không ghi đè chi phí; ghi giờ = phút định mức của lệnh (Giả định M6) |
| `Work-in-Progress Warehouse is required before Submit` | Company chưa có kho dở dang mặc định | `cau_hinh_ckklt.py` đặt `default_wip_warehouse`, `default_fg_warehouse` |
| Material Request rỗng | Production Plan phải có `mr_items` (nút "Get Raw Materials for Purchase" = `get_items_for_material_requests`) | Gọi hàm đó rồi lưu vào PP trước khi Submit |
| Purchase Order lỗi `Project must be equal to 'PROJ-0001'` | Dòng Material Request mang dự án của đơn | Chép `project` xuống PO và PR |
| Lệnh THAN-01, CANH-01 không có dự án → vật tư của hai cụm không vào lãi thực | `Production Plan` chỉ chép `project` xuống lệnh của thành phẩm | Hook `ckklt/san_xuat.py`: lệnh trong kế hoạch có đúng một dự án thì lấy dự án đó |
| Nếu cả ba lệnh cùng dự án: cộng hai lần | ERPNext cộng mọi dòng `Stock Entry Detail` có `project` và không có kho nhận; phiếu Manufacture 6N tiêu thụ THAN-01, CANH-01 (đã tính ở phiếu của chính chúng) | Hook `ckklt/kho.py`: bỏ `project` khỏi dòng bán thành phẩm của phiếu Manufacture. Kiểm: `total_consumed_material_cost` = 148.754.391 = 100 x BOM |
| Không xóa được chứng từ đã hủy của lần chạy lỗi | Còn liên kết GL Entry / Stock Ledger Entry | Để ở trạng thái Cancelled (liệt kê ở `NhatKy_ThucHien.md` mục 9) |

## Giả định (số nào không đo thật)

| Mã | Nội dung | Căn cứ |
|---|---|---|
| G3, D4, D5, D6 | Giảm kênh 4/16/10%; cách chia chi phí tháng; làm tròn thép | `NguonThamKhao.md`, K7, báo cáo 04/12 |
| M1 | Phụ phí chọn 12% | Như Đơn 3 trong K7 C4 bước 5 |
| M2 | Chi phí dự kiến: tăng ca 3.800.000 (38.000 đ/tủ x 100), xe thuê 6.000.000, cước lô thép 0 | Cùng tỷ lệ Đơn 3 K7 C4 bước 3 |
| M3 | Chi phí thực: xe thuê 6.500.000, tăng ca 41 giờ x 100.000 đ/giờ = 4.100.000 | Tự đặt để có chênh; K6 sẽ cho số thật (H3) |
| M4 | Thuế GTGT 10% | Thuế suất phổ thông, **chưa kiểm** mức giảm thuế đang áp dụng |
| M5 | Giá mua thực = giá vốn đã nạp (G7, G8) | Nên chênh vật tư thực − dự kiến luôn 0, không phản ánh biến động giá thép |
| M6 | Giờ máy thực = phút định mức; hoàn thành nhanh cả đơn trong ngày làm việc ảo | Chưa có số bấm giờ thật (G6) |
| M7 | Sáu thành phần chi phí giờ trạm cùng dùng tài khoản `Expenses Included In Valuation` | Bảng tài khoản chuẩn chưa có tài khoản 627x |
| M8 | Hạn giao hứa 15 ngày; số hóa đơn MISA `MISA-MAU-0001`; mã đơn mẫu | Kịch bản demo |

## Lệch thiết kế (ghi để nhóm xét, không sửa `docs/KienTrucHeThong`)

1. **K7 mục 5 C4** nêu `margin_type` trên `Quotation Item` làm phụ phí. Dòng đang áp Pricing Rule bị ERPNext xóa margin (`taxes_and_totals.py` 172–174) → làm bằng một dòng phụ phí riêng. Hệ quả: khách thấy phụ phí thành dòng riêng trên báo giá, hóa đơn và báo cáo MISA.
2. **K7 mục 2 C4 bước 1** (đơn gấp = hạn < 3 tuần **và** vượt phần năng lực trống). Với ước lượng của thiết kế (10,5 tủ/ngày), 15 ngày có 13 ngày làm việc ≈ 136 tủ > 100 → 100 tủ **không** bị coi là gấp, trái kịch bản MVP. Chưa có K2 nên ô "đơn gấp" tick tay.
3. **K7 H1**: C2 chia theo năng lực 1.300, còn H1-C điểm 5 gọi phần chưa dùng là chi phí kỳ. Hai chỗ khớp nhau khi tách "giá tồn" (BOM) và "giá thành đầy đủ" như đã làm, nhưng K7 nên viết rõ phần 203.629 nằm ở đâu.
4. **K7 mục 5 C5** chưa nêu: lệnh bán thành phẩm không có dự án, và dự án cộng hai lần bán thành phẩm nếu gắn mọi lệnh. Đã bù bằng hai hook.
5. **Lịch lệnh sản xuất**: ERPNext xếp từng lệnh độc lập — lệnh 6N có kế hoạch bắt đầu 04/12 trong khi cụm thân chỉ xong 17/12 13:57 và cánh xong 05/12. Đơn gấp 15 ngày (hạn 19/12) vì vậy phải tăng ca / chen kế hoạch; K2 cần xếp lệnh theo thứ tự phụ thuộc.

## Chỗ còn nghi

- **Chưa kiểm giao diện bằng mắt**: mọi thao tác kiểm qua REST API (hàm giống nút bấm) và `node --check` cho `quotation.js`. Cần một người bấm theo `KICH-BAN-DEMO.md` một lần, nhất là: thanh nhắc màu, nút Workflow đúng tên, Export Excel.
- Lãi thực dùng phụ phí **chuẩn** x SL (248.357 + 203.629 mỗi tủ) chứ không phải chi phí thật của tháng → lãi thực phản ánh biến động xe, tăng ca, giá lô, không phản ánh chi phí cố định thật.
- Tăng ca thật thuộc K6 (Frappe HR): đã dùng Timesheet tạm (H3, phương án đầu), chưa nối `Overtime Slip`.
- K7 mục 5 còn hai việc **chưa làm** vì nằm ngoài danh sách yêu cầu: bỏ quyền Gửi (Submit) `BOM` của `Manufacturing User` (chỉ quản đốc chốt) và `Notification` khi có định mức mới; vai trò `CKKLT Kế toán giá thành` mới tạo, **chưa cấp quyền** `BOM Update Tool`.
- Báo giá đã duyệt nằm trong Workflow nên không hủy xóa tự động được: `don_dep_mvp.py` giữ báo giá và `PROJ-0001`.
- Chưa thử dựng từ máy sạch toàn bộ chuỗi `setup.ps1` → `nap_du_lieu.py` → ba script mới; đã chạy lại từng script trên site hiện tại (bỏ qua cái đã có). Fixtures chỉ nạp lại được khi `bench migrate`; **chưa thử** import fixtures vào site trống (tạo lại trường `workflow_state` tự sinh).
- Pricing Rule, mẫu thuế, user, mặt hàng dịch vụ, kho mặc định **không** nằm trong fixtures → phải chạy `cau_hinh_ckklt.py` trên site mới.

## Chạy lại

```powershell
cd dev ; .\bat.ps1                                     # bật; xong việc: .\tat.ps1
$env:ERP_URL = "http://localhost:8100"
$env:ERP_PASSWORD = "<ADMIN_PASSWORD trong dev/.env>"
$env:CKKLT_USER_PASSWORD = "<USER_MAU_PASSWORD trong dev/.env>"
python -X utf8 scripts\1_ERPNext\cau_hinh_ckklt.py     # cấu hình (bỏ qua cái đã có)
python -X utf8 scripts\1_ERPNext\cap_nhat_gia_thanh.py # giá thành đầy đủ 6N
python -X utf8 scripts\1_ERPNext\chay_luong_mvp.py     # luồng; --moi: đơn hoàn toàn mới
python -X utf8 scripts\1_ERPNext\don_dep_mvp.py        # hủy chứng từ của đơn (giữ báo giá + dự án) để chạy lại
```

## Commit trên nhánh

`feat(ckklt)` script cấu hình · `feat(k7)` giá thành đầy đủ · `feat(k1)` workflow + lãi dự kiến · `feat(k9)` MISA · `feat(k7)` chạy luồng + Lãi đơn · `docs` bốn tài liệu (xem `git log feat/mvp-luong-don-gap`).
