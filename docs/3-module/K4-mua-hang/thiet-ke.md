# K4 — Mua hàng & công nợ nhà cung cấp

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Claude làm 09/12 — **chờ Lập duyệt** |
| Fit-gap thô · tiêu chí chấp nhận · ② · ③ · ④ | đã làm |
| ⑦ Dựng · ⑧ Nghiệm thu | Claude làm 09/12: 54/54 mục khớp — `trien-khai.md` |

Nguồn: `../../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 3.3 (khâu Mua hàng), mục 4 (dòng K4) · `../../1-ho-so-doanh-nghiep/BoChungTu/BoChungTu.md` mục 2.1, 2.5 · `NhuCau.md` (3.2, 3.3).

## 0. Vai trò trong hệ thống

Từ nhu cầu vật tư đến trả tiền nhà cung cấp (Procure-to-Pay). Chủ quản danh mục **nhà cung cấp**; số tự tính **công nợ theo NCC**.
Hiện trạng: kế toán kiêm mua hàng — một người, hai vai trò hệ thống.

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | K3 Kho | Tồn, xuất tuần trước; phiếu nhập; kết quả kiểm nghiệm |
| Nhận | K2 Sản xuất | Nhu cầu vật tư theo kế hoạch, đơn dự án lớn |
| Giao | K3 Kho | Đơn mua (để nhập, đối chiếu số lượng) |
| Giao | K7 Giá thành | Giá mua gần nhất (đã gồm tiền chở thép — G8) |
| Giao | K8 Báo cáo | Công nợ phải trả theo NCC, NCC giao trễ |
| Giao | K9 MISA | Hóa đơn mua |
| Giao | K5 Máy | Phụ tùng mua cho sửa máy |

## 1. ① Phân rã

| Mã | Việc con | Ai làm | Giấy tờ | Yêu cầu con | Kết quả rõ |
|---|---|---|---|---|---|
| C1 | Giữ danh mục nhà cung cấp | Kế toán kiêm mua hàng | ND2 | 3.1 | Mỗi NCC một mã; NCC mới có giám đốc duyệt |
| C2 | Lập đề nghị mua | Thủ kho | MUA1 | 3.3 | Đề nghị mua = lượng cần theo quy tắc đặt lại (đã xuất tuần trước) hoặc theo đơn lớn |
| C3 | Lập đơn mua | Kế toán kiêm mua hàng | MUA2 | 3.3 | Đơn mua gắn đề nghị, NCC, giá, ngày giao |
| C4 | Duyệt đơn mua | Giám đốc | MUA2 | 3.3 | Đơn mua được duyệt (giá, khối lượng) — thay "ok" qua Zalo |
| C5 | Nhận hóa đơn mua, khớp 3 giấy | Kế toán | MUA4, MUA5 | 3.3 | Hóa đơn mua khớp đơn mua – phiếu nhập; đề nghị thanh toán |
| C6 | Trả tiền NCC, theo dõi công nợ NCC | Kế toán | MUA6, MUA7 | 3.2 | Đã trả gắn hóa đơn; số dư, hạn trả từng NCC |

Luồng: C1 → C2 → C3 → C4 → (K3 nhập, kiểm nghiệm) → C5 → C6.

## 2. ② Quy trình nghiệp vụ từng việc con (làm cái gì — không phụ thuộc máy tính)

Số liệu lấy từ `KichBan_Thang11.md`; mọi con số của mô hình doanh nghiệp là **Giả định** (G8 giá 22.900 đ/kg; G22 hạn trả 11 ngày; G28 tuần 44 xuất như tuần mẫu; G30 ngày giờ, giao 3–5 ngày) kèm phép tính; ngày giờ, số giấy là ví dụ.
Hai chuỗi xuyên suốt: **thép tuần** (đặt bù đúng lượng xuất tuần 44, ngày ② 02/11 → nhập T6 06/11 → trả 17/11) và **thép bổ sung cho Đơn 3** (ngày ⑦ 17/11 → nhập 21/11). Đơn 2 (190 tủ 2K, ngày ⑤ 05–10/11) cùng dạng "đơn dự án lớn đặt riêng", dùng làm số đối chiếu.
Khi bảo vệ, **Demo** chạy chuỗi *thép tuần* (C2 → C6); **Trình bày** chỉ nói (C1).

### C1 — Giữ danh mục nhà cung cấp

**Neo:** dữ liệu nền ND2 ở mục 0 kịch bản (NCC Thép tấm A, NCC Phụ kiện B; 4 NCC quen — `FIT-GAP.md` dòng Buying) · **Trình bày** (mở hồ sơ NCC Thép tấm A khi chạy C3)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Kế toán kiêm mua hàng | Có NCC mới: ghi tên, mã số thuế, hàng cung cấp, điều kiện thanh toán, từ báo giá NCC gửi qua Zalo | báo giá NCC (Zalo) | ND2 | Hiện NCC nằm ở Zalo và MISA (ND2). Điều kiện thanh toán: Thép tấm A trả 11 ngày sau hóa đơn (Giả định G22), Phụ kiện B 30 ngày (`KichBan_Thang11.md` ngày ⑤) |
| 2 | Giám đốc | Duyệt NCC mới trước khi đặt hàng lần đầu | ND2 | ND2 (đã duyệt) | ND2 "Giám đốc duyệt NCC mới" — người trả tiền |
| 3 | Kế toán kiêm mua hàng | Báo thủ kho, giám đốc biết NCC mới và điều kiện giao | ND2 | — | Chuyển cho "Thủ kho, giám đốc" (ND2) |

### C2 — Lập đề nghị mua

**Neo:** ngày ② T2 02/11 09:30 (thép tuần, MUA1) · ngày ⑤ 05/11 16:30 (Đơn 2, đặt riêng) · ngày ⑦ 17/11 15:30 (Đơn 3, thép bổ sung) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Thủ kho | Thứ Hai cộng thép **đã xuất tuần trước** (26–31/10) từ sổ xuất `Xuat` | KHO2, KHO3 | — | Tuần 44: phôi 6N 2.489 kg + phôi 4N, 3N, 6V, 1T 3.206 kg = **5.695 kg** (Giả định G28; 2.489 + 3.206) |
| 2 | Kế toán | Kiểm phép tính với sổ xuất | — | — | MUA1 "kế toán kiểm phép tính với sheet `Xuat`" |
| 3 | Thủ kho | Lập đề nghị mua: **đúng lượng đã xuất tuần trước** (chính sách tồn K12); ghi lý do, cần về T6 06/11 | — | MUA1 | Không dựa kế hoạch tuần sau; mức đặt lại là quy tắc K12, chưa ghi thành giấy. Tồn đầu tuần 45 ~8.280 kg ≈ 7,1 ngày (Giả định G24), thấp hơn mức K12 9.314 kg ~1.034 kg |
| 4 | Quản đốc | **Đơn dự án lớn / đơn gấp:** chỉ báo nhu cầu cho thủ kho + kế toán (Đơn 2 05/11 16:00: 190 tủ 2K; Đơn 3 17/11 15:00: 58 tủ 6N) | SX1 | — | Quản đốc báo, **không duyệt**. Đơn lớn đặt **riêng**, không nằm trong mức đặt bù tuần |
| 5 | Thủ kho + kế toán | Tính số cần mua cho đơn: số phôi theo bảng kê + 2% hao, đổi ra kg | SX1 | MUA1 | Đơn 2: 1.939 cái ≈ 3.950 kg · Đơn 3: hông 119 · lưng 60 · khay 415 · cánh 355 = 949 cái ≈ **1.316 kg**. Đơn 3 "lấy từ tồn thép trước, đặt bù đúng lượng xuất thêm" (17/11 15:30) |

### C3 — Lập đơn mua

**Neo:** ngày ② 02/11 11:00–11:40 (`DH-26/1102-01`) · ngày ⑦ 17/11 16:30 (`DH-26/1117-01`) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Kế toán kiêm mua hàng | Hỏi giá NCC Thép tấm A qua Zalo, chốt đơn giá | MUA1 | — | Đơn giá **22.900 đ/kg** (Giả định G8: thép cuộn 21.000 + xả băng 600 + cắt 300 + chở 1.000), tính theo **kg cân thực tế**. Không dùng hỏi giá nhiều NCC (4 NCC quen, `FIT-GAP.md`) |
| 2 | Kế toán | Lập đơn mua: NCC, hàng, khối lượng ước, đơn giá, VAT 10%, ngày giao, hạn trả | MUA1 | MUA2 | Thép tuần: 5.695 × 22.900 = **130.415.500**; VAT 13.041.550; cộng **143.457.050**; giao T6 06/11; hạn trả 11 ngày. Đơn 3: 1.316 × 22.900 = 30.136.400; VAT 3.013.640; cộng **33.150.040**; giao 21/11 (4 ngày — Giả định G30) |
| 3 | Kế toán | Đưa đơn cho giám đốc xem trước khi gửi NCC | MUA2 | — | Chuyển sang C4 |
| 4 | Kế toán | Sau khi giám đốc ok: gửi NCC qua Zalo (11:40) và **gửi bản đơn vào nhóm Zalo "Mua hàng – Kho"** | MUA2 | MUA2 | Thủ kho có bản trước ngày hàng về. Tin Zalo trôi, tra lại phải lướt (V8) — số đơn `DH-26/1102-01` không nối được với dòng Excel/hóa đơn |

### C4 — Duyệt đơn mua

**Neo:** ngày ② 02/11 11:30 (giám đốc "ok" Zalo 30 phút) · ngày ⑦ 17/11 17:00 · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Giám đốc | Xem đơn: giá, khối lượng, NCC, hạn trả; trả lời "ok" | MUA2 | MUA2 (đã ok) | Giám đốc là người trả tiền nên người duyệt; **quản đốc không duyệt**. Người tính–đặt (thủ kho + kế toán) ≠ người ok và trả (giám đốc): bảng "Ổn" của `BoChungTu.md` mục 4 |
| 2 | Giám đốc | Không ok (giá cao, khối lượng lệch quy tắc): nhắn kế toán sửa hoặc hủy | MUA2 | — | Chưa có ví dụ trong kịch bản; **giả định** giá hơn mức G8 thì giám đốc hỏi lại NCC |

### C5 — Nhận hóa đơn mua, khớp 3 giấy

**Neo:** ngày ⑤ lặp T6 06/11 (thép tuần về: phiếu nhập `PN-26/1106-01`, hóa đơn `HD-A-0441` về email) và T5 12/11 (khớp 3 giấy, Đơn 2) · ngày ⑦ 21/11 (thép bổ sung 1.318 kg) · **Demo**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Thủ kho | Hàng về: cân sàn, đếm; so phiếu NCC; lập phiếu nhập (thuộc K3.C2) | MUA3, MUA2 | KHO1 | Thép tuần cân thực **5.702 kg** (đơn ước 5.695; +7 kg); 6N hông 225 · lưng 113 · khay 786 · cánh 674 khớp. Đơn 3: 1.318 kg (+2 kg) |
| 2 | Quản đốc | Đo độ dày vài tấm, kiểm gỉ; không ghi số đo; không đạt mới lập 03-VT (thuộc K3.C3) | — | — | G30 |
| 3 | Kế toán | Nhận hóa đơn mua vào qua email | MUA4 | MUA4 | `HD-A-0441` 06/11: 5.702 × 22.900 = 130.575.800 + VAT 13.057.580 = **143.633.380**; hạn 17/11. Hóa đơn tính theo kg cân thực |
| 4 | Kế toán | **Khớp 3 giấy:** đơn – phiếu nhập – hóa đơn (số lượng, đơn giá, thành tiền) | MUA2, KHO1, MUA4 | MUA5 | Lệch kg do cân thực thì chấp nhận, ghi chú tay (Đơn 2: 3.956 − 3.950 = 6 kg = 137.400 đ; thép tuần: 7 kg = 160.300 đ). Chép sang MISA là việc K9.C4 |
| 5 | Kế toán | Lập **đề nghị thanh toán** kèm đơn + phiếu nhập + hóa đơn; chuyển giám đốc ký | MUA5 | MUA5 (05-TT) | Mẫu 05-TT (Nguồn [90]; doanh nghiệp tự thiết kế nếu đủ nội dung — Nguồn [92]). Đơn 2: `DNTT-26/1112-01`, 99.651.640, hạn 21/11 |
| 6 | Kế toán | **Dịch vụ không qua kho** (xe thuê, cước lô thép): nhận hóa đơn, ghi gắn đơn | hóa đơn NCC xe | — | Giám đốc chọn gắn đơn để K7 cộng lãi thực. Số xe thuê Đơn 3: 2 × 3.000.000 = 6.000.000 (Giả định K6) |

### C6 — Trả tiền NCC, theo dõi công nợ NCC

**Neo:** ngày ⑤ T6 20/11 (UNC `HD-A-0457`, 99.651.640) và T5 10/12 (UNC `HD-B-0112`, 28.215.000); thép tuần `HD-A-0441` hạn 17/11 (UNC 17/11, ở ngày ⑧) · sổ MUA7 tại 12/11 · **Demo** (ghép với C5)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Giám đốc | Duyệt hồ sơ thanh toán, ký **ủy nhiệm chi** trên ngân hàng điện tử đúng hạn | MUA5 | MUA6 | Giám đốc duyệt = người trả (MUA6). Hóa đơn ≥ 5 triệu (gồm VAT) cần chứng từ không dùng tiền mặt mới khấu trừ VAT (NĐ 181/2025, Nguồn [93], chưa mở văn bản gốc) |
| 2 | Giám đốc → kế toán | Báo / đưa ảnh màn hình đã chuyển | MUA6 | — | MUA6: "Kế toán ghi giảm công nợ sau khi giám đốc báo/đưa ảnh" |
| 3 | Kế toán | Ghi **đã trả** gắn hóa đơn: số tiền, ngày, nội dung chuyển khoản | MUA6, MUA4 | MUA7 | Ví dụ: 17/11 trả `HD-A-0441` 143.633.380; 20/11 trả `HD-A-0457` 99.651.640 |
| 4 | Kế toán | Giữ **sổ công nợ NCC**: mỗi hóa đơn có ngày, hạn, phát sinh, đã trả, còn | MUA4, MUA6 | MUA7 | Sổ 12/11: `HD-A-0441` 143.633.380 (hạn 17/11) · `HD-A-0457` 99.651.640 (21/11) · `HD-B-0112` 28.215.000 (10/12) → cộng **271.500.020** |
| 5 | Kế toán → giám đốc | Hằng tuần (T2) đưa công nợ phải trả; giám đốc xem hạn trả | MUA7 | QL1 | Chuyển K8.C1 |

## 3. ③ Tin học hóa + fit-gap tinh

Đi đúng luồng màn hình có sẵn của ERPNext (nút **Tạo →** sinh chứng từ sau), không thêm bước người thật không làm. `Mức` ghi mức cao nhất mà bước đó cần (thứ tự: Có sẵn → Thêm trường → Cấu hình → Code).
Ghi `[đã dựng 04/12]` = MVP đã chạy (`../../4-trien-khai/BAO-CAO-LuongMVP.md`, `03-anh-xa-doctype.md`); `[mới]` = chưa dựng. Bằng chứng: `E/` = `ma-nguon-doc/erpnext/erpnext/` (tag v16.35.0); `F/` = `ma-nguon-doc/frappe/frappe/` (nhánh develop — chỉ để hiểu cơ chế).
Không dùng `Request for Quotation`, `Supplier Quotation` (hỏi giá qua Zalo, `FIT-GAP.md`); không dùng `Item Reorder` (`E/stock/reorder_item.py:64-67` chỉ có mức đặt lại cố định, không có quy tắc "lượng xuất tuần trước").

| Việc con | # | Bước trên hệ thống | DocType | Trường / kiểm tra | Trạng thái / duyệt | Vai trò | Mức |
|---|---|---|---|---|---|---|---|
| C1 | 1 | Kế toán tạo NCC mới: tên, nhóm, MST, mẫu thanh toán | `Supplier` | `supplier_name`, `supplier_group`, `tax_id` (`E/buying/doctype/supplier/supplier.json:130`), `payment_terms` (`:27`). Mặc định `Purchase User` **chỉ đọc** `Supplier`, tạo là `Purchase Master Manager` (`supplier.json` permissions) → thêm `Custom DocPerm` create, write cho `Purchase User` [mới] (sửa 09/12 khi dựng: NCC mới tạo xong phải mặc định chưa duyệt, nên thêm `Property Setter` `Supplier.disabled` mặc định 1) | Nháp | Purchase User | Cấu hình |
| C1 | 2 | Điều kiện thanh toán theo NCC: chọn mẫu | `Payment Terms Template` | 2 mẫu là dữ liệu: "Net 11 ngày" (Thép tấm A, G22), "Net 30 ngày" (Phụ kiện B). Đổ xuống `Purchase Order.payment_terms_template` (`E/buying/doctype/purchase_order/purchase_order.json:130`) và `Purchase Invoice.due_date` (`purchase_invoice.json:258`) [mới: dữ liệu] | — | Accounts Manager dựng mẫu · Purchase User chọn | Có sẵn |
| C1 | 3 | Giám đốc duyệt NCC mới | `Supplier`, `Workflow` | Workflow "CKKLT Duyệt NCC mới": Nháp → Chờ GĐ duyệt → Đã duyệt. Trạng thái "chưa duyệt" đặt `Supplier.disabled` = 1 qua `update_field`, `update_value` của trạng thái (`F/workflow/doctype/workflow_document_state/workflow_document_state.json:12-13`) → NCC chưa duyệt không chọn được vào đơn mua [mới] (sửa 09/12 khi dựng: `update_field` chỉ chạy khi bấm hành động Workflow, không chạy lúc tạo mới; ô `disabled` phải đặt `permlevel` 1 và chỉ `Purchase Manager` được sửa, nếu không Purchase User tự bỏ chọn được; đã kiểm `update_field` có ở v16.35.0; máy chặn lập đơn cho NCC chưa duyệt bằng lỗi `PartyDisabled`) | Nháp → Chờ GĐ duyệt → Đã duyệt | Purchase User gửi · Purchase Manager duyệt | Cấu hình |
| C2 | 1 | Thủ kho xem lượng thép **đã xuất tuần trước** | `Stock Entry` (báo cáo) | Báo cáo `Item-wise Consumption` (`E/stock/report/item_wise_consumption/item_wise_consumption.py:11`), lọc 26–31/10, nhóm phôi thép; kết quả kg | — | Stock User | Có sẵn |
| C2 | 2 | Thủ kho lập **Đề nghị mua** = đúng số kg trên báo cáo | `Material Request` | `material_request_type` = Purchase (`E/stock/doctype/material_request/material_request.json:80`), `schedule_date` = ngày cần về 06/11 (`:102`), dòng mặt hàng × SL kg, lý do ghi ở ghi chú. Kế toán kiểm phép tính bằng cách mở lại báo cáo. `Stock User` có quyền tạo, Submit sẵn | Nháp → Đã gửi (Submit) | Stock User · Purchase User (xem) | Có sẵn |
| C2 | 3 | Đơn dự án lớn / đơn gấp: thủ kho lập đề nghị riêng cho đơn; **không gắn `project`** (sửa 09/12 khi dựng, theo Đ2 đã sửa; phần mô tả sau đây là bản gốc đã bỏ) | `Material Request`, `Production Plan` | Đơn 2: từ `Production Plan.mr_items` (K2.C1 bước 7). Đơn 3: tạo tay. Dòng `project` (`material_request_item.json:286`); đã gặp lỗi "Project must be equal" khi PO/PR khác dự án nên MVP chép `project` xuống PO và PR (`BAO-CAO-LuongMVP.md:65`) [đã dựng 04/12] | Nháp → Đã gửi | Stock User | Có sẵn |
| C3 | 1 | Kế toán bấm **Tạo → Đơn đặt mua** từ đề nghị; chọn NCC | `Purchase Order` | `make_purchase_order` (`E/stock/doctype/material_request/material_request.py:592`); `supplier` (`purchase_order.json:187`), `schedule_date` (`:240`). Dòng nối ngược `material_request` | Nháp | Purchase User | Có sẵn |
| C3 | 2 | Đơn giá, thuế, hạn trả tự điền | `Purchase Order`, `Item Price`, `Purchase Taxes and Charges Template` | `Item Price` (bảng giá mua "Standard Buying") 22.900 đ/kg (Giả định G8); mẫu thuế "CKKLT VAT 10% mua" đặt mặc định; `payment_terms_template` từ NCC. Kiểm thành tiền 130.415.500 [mới: dữ liệu] | — | Purchase User | Có sẵn |
| C3 | 3 | Số đơn tự sinh, nối với đề nghị (hết V8) | `Purchase Order`, `Property Setter` | `naming_series` đặt dạng `DH-.YY.-.MM.DD.-.##` thay số gõ tay `DH-26/1102-01` [mới] (sửa 09/12 khi dựng: bỏ dấu `/` vì tên chứng từ không dùng được trong đường dẫn; ngày trong số lấy theo **ngày lập thật**, không theo `transaction_date` lùi, nên đơn lập 09/12 mang số `DH-26-1209-02`) | — | máy | Thêm trường |
| C3 | 4 | Gửi NCC: In / Email đơn đã duyệt; gửi nhóm Zalo "Mua hàng – Kho" bằng file PDF | `Purchase Order` | Nút In, Email có sẵn; Zalo ngoài hệ thống (giữ — người thật vẫn dùng) | Đã duyệt | Purchase User | Có sẵn |
| C4 | 1 | Kế toán bấm **Gửi giám đốc duyệt**; giám đốc nhận báo | `Purchase Order`, `Workflow`, `Notification` | Workflow "CKKLT Duyệt đơn mua": Nháp → **Chờ GĐ duyệt**. `Notification` khi chuyển trạng thái → Purchase Manager (thay "ok" qua Zalo). `Purchase User` mặc định tự Submit được (`purchase_order.json` permissions) nhưng Workflow thay nút Submit nên chỉ đi qua trạng thái duyệt [mới] (sửa 09/12 khi dựng: **sai** — Workflow chỉ ẩn nút trên form, `PUT docstatus = 1` qua REST của Purchase User vẫn Submit được; phải thêm `Custom DocPerm` tắt `submit` của `Purchase User` trên `Purchase Order`) | Nháp → Chờ GĐ duyệt | Purchase User | Cấu hình |
| C4 | 2 | Giám đốc xem giá, khối lượng và bấm **Duyệt** hoặc **Trả lại** | `Purchase Order`, `Workflow` | Transition Chờ GĐ duyệt → Đã duyệt (docstatus 1) cho `Purchase Manager`; Trả lại → Nháp. Chỉ khi đã Submit mới Tạo → Phiếu nhập (`purchase_order.py:800`) [mới] | Chờ GĐ duyệt → Đã duyệt (docstatus 1) / Nháp | Purchase Manager | Cấu hình |
| C4 | 3 | Bắt buộc đi đủ chuỗi đặt → nhập → hóa đơn | `Buying Settings` | `po_required` = Yes (`E/buying/doctype/buying_settings/buying_settings.json:78`), `pr_required` = Yes (`:84`): hóa đơn mua không Submit được nếu dòng hàng kho không có phiếu nhập hoặc đơn mua (`E/accounts/doctype/purchase_invoice/purchase_invoice.py:666-704`) [mới: cờ] | — | Purchase Manager đặt | Cấu hình |
| C5 | 1 | Thủ kho Tạo → **Phiếu nhập** từ đơn đã duyệt, nhập kg cân thực (K3.C2 làm; nối ở đây) | `Purchase Receipt`, `Stock Settings` | Dòng `received_qty` = 5.702 > 5.695 → phải cho phép nhận vượt: `over_delivery_receipt_allowance` = 1 (`E/stock/doctype/stock_settings/stock_settings.json:141`; 7 ÷ 5.695 = 0,12%, Giả định chọn 1%) [mới: giá trị] (sửa 09/12 khi dựng: thủ kho không đọc được `Account`, `Cost Center`, `Purchase Taxes and Charges Template` nên lập phiếu nhập từ đơn có dòng VAT báo `PermissionError`; thêm 3 `Custom DocPerm` read cho `Stock User`) | Nháp → Submit | Stock User | Cấu hình |
| C5 | 2 | Kế toán đính kèm hóa đơn điện tử NCC (email) rồi **Tạo → Hóa đơn mua** từ phiếu nhập | `Purchase Invoice` | `make_purchase_invoice` (`E/stock/doctype/purchase_receipt/purchase_receipt.py:1521`); dòng nối `purchase_order`, `po_detail`, `purchase_receipt`, `pr_detail` (`purchase_invoice_item.json:106-109`); `bill_no` = `HD-A-0441` (`purchase_invoice.json:392`), `bill_date` (`:407`); `update_stock` **tắt** (`:612`) vì hàng đã nhập bằng phiếu nhập; `due_date` từ mẫu 11 ngày | Nháp | Accounts User | Có sẵn |
| C5 | 3 | Máy giữ **khớp 3 giấy**; chặn hóa đơn trùng số NCC | `Purchase Invoice`, `Accounts Settings` | Khớp: PI chỉ Submit khi có PO và PR (xem C4.3). Trùng số: `check_supplier_invoice_uniqueness` = 1 (`E/accounts/doctype/accounts_settings/accounts_settings.json:141`; kiểm ở `purchase_invoice.py:1877-1884`). Lệch tiền do cân thực: `over_billing_allowance` (`accounts_settings.json:225`) = 1 (Giả định) [mới: cờ] | — | Accounts Manager đặt | Cấu hình |
| C5 | 4 | Kế toán so số lượng, đơn giá, thành tiền; ghi chú lệch kg | `Purchase Invoice`, `Purchase Order` | Báo cáo `Purchase Order Analysis` (`E/buying/report/purchase_order_analysis`): SL đặt, SL nhận, đã xuất hóa đơn theo đơn. Chú thích lệch ở `remarks` | — | Accounts User | Có sẵn |
| C5 | 5 | Đề nghị thanh toán 05-TT: in hồ sơ hóa đơn + đơn + phiếu nhập cho giám đốc ký | `Purchase Invoice`, `Print Format` | Mẫu in "05-TT" trên `Purchase Invoice` (người nhận, số tiền, hạn); giám đốc ký giấy ngoài hệ thống (Đ4) [mới] | Submit | Accounts User | Cấu hình |
| C5 | 6 | **Dịch vụ** (xe thuê, cước lô thép): hóa đơn mua gắn đơn, không qua đơn mua | `Purchase Invoice`, `Supplier` | Mặt hàng `DV-XE-THUE`, `DV-CUOC-THEP`, dòng `project` (`purchase_invoice_item.json:120`) → `Project.total_purchase_cost` [đã dựng 04/12]. NCC xe thuê bật `allow_purchase_invoice_creation_without_purchase_order` (`supplier.json:373`) nếu không `po_required` chặn (`purchase_invoice.py:666-682`) [mới: cờ NCC] | Nháp → Submit | Accounts User | Có sẵn |
| C5 | 7 | ~~**Hóa đơn thép đơn dự án: xóa ô `project`** ở dòng hàng~~ — **bỏ** (sửa 09/12, xem "Sửa sau phản biện" mục 6): thép không gắn dự án từ đề nghị mua | `Purchase Invoice` | FIT-GAP mục C: vật tư qua kho đi một đường (`Stock Entry` xuất); nếu dòng PI thép còn `project` (chép từ phiếu nhập) thì `total_purchase_cost` cộng thêm lần hai. Kế toán xóa tay ô `project`; Đ2 | — | Accounts User | Có sẵn |
| C6 | 1 | Giám đốc ký ủy nhiệm chi ở ngân hàng điện tử | — | Ngoài hệ thống (Claude quyết 09/12) | — | Giám đốc | Có sẵn |
| C6 | 2 | Kế toán bấm **Tạo → Thanh toán** từ hóa đơn mua, ghi đã trả | `Payment Entry`, `Payment Entry Reference` | `get_payment_entry` (`E/accounts/doctype/payment_entry/payment_entry.py:2898`); `payment_type` = Pay (`payment_entry.json:122`), `party_type` = Supplier (`:175`), `mode_of_payment`, `reference_no` = số giao dịch UNC (`:78`), số tiền = `grand_total` | Nháp → Submit | Accounts User | Có sẵn |
| C6 | 3 | Công nợ NCC tự giảm; xem số dư, hạn trả từng NCC | `Purchase Invoice` | `outstanding_amount`, `status`; báo cáo `Accounts Payable` (tuổi nợ theo `due_date`) và `Accounts Payable Summary` (`E/accounts/report/accounts_payable`, `accounts_payable_summary`) thay sổ MUA7 | — | Accounts User · Purchase Manager (xem) | Có sẵn |

### Vai trò hệ thống rút ra từ K4 (cho bảng vai trò chung)

Không cần tạo vai trò mới. Sửa 09/12 khi dựng: user mẫu `ketoan@` thêm `Purchase User`; `giamdoc@` thêm `Purchase Manager`, `Stock Manager`; `kho@` bỏ `Purchase User`, `Stock Manager` (có sẵn từ dữ liệu thử trước), thêm `Item Manager`, `Delivery User`.

| Người thật | Vai trò hệ thống (có sẵn) | Làm gì trong K4 |
|---|---|---|
| Kế toán kiêm mua hàng (**một người, hai vai trò**) | Phần mua: `Purchase User` (NCC, đơn mua, gửi duyệt). Phần kế toán: `Accounts User` + `Accounts Manager` (hóa đơn mua, thanh toán, công nợ, đặt cờ Buying/Accounts Settings). Cùng một user mẫu `ketoan@` mang cả hai nhóm | C1, C3, C4 (gửi), C5, C6 |
| Giám đốc | `Purchase Manager` (duyệt NCC mới, duyệt đơn mua, xem công nợ) · `Accounts User` (xem) | C1, C4, C6 (ngoài hệ thống) |
| Thủ kho | `Stock User` (lập đề nghị mua, nhận hàng; `Purchase Order` chỉ đọc) | C2, C5.1 |
| Quản đốc | `Manufacturing Manager` — báo nhu cầu đơn dự án ở K2; K4 không cần quyền | báo nhu cầu |

## 4. ④ Luồng chứng từ của khối

```
[K2] Production Plan.mr_items ── nhu cầu vật tư đơn lớn ──┐
[K3] báo cáo Item-wise Consumption ── xuất tuần trước ────┤    (quản đốc chỉ báo, không duyệt)
                                                           ▼
 NCC mới ──▶ [Supplier] Workflow "Duyệt NCC mới" (giám đốc)  (C1)       [Material Request: Purchase]  (C2, thủ kho)
 mẫu 11 / 30 ngày: Payment Terms Template                                      │ Tạo →
                                                           ▼                   ▼
                          Workflow "Duyệt đơn mua": kế toán gửi ──▶ giám đốc Duyệt ──▶ [Purchase Order đã duyệt]  (C3, C4)
                          (thay "ok" Zalo)                                      │ In / Email → NCC + nhóm Zalo
                                                                                │ Tạo →
        K3.C2 thủ kho cân, đếm; K3.C3 kiểm nghiệm ──▶ [Purchase Receipt]  hàng vào kho, giá = đơn giá × kg cân thực
                                                                                │ Tạo →
              email hóa đơn NCC (đính kèm) ─────────▶ [Purchase Invoice]  (C5: bill_no, update_stock tắt, khớp 3 giấy)
                                                       │  po_required + pr_required chặn nếu thiếu đơn / phiếu nhập
                                                       │  ▲ dịch vụ xe thuê, cước thép: Purchase Invoice gắn `project` (K7), không qua đơn mua
                                                       │ Tạo →  (sau khi giám đốc ký UNC ở ngân hàng)
                                                       ▼
                                                [Payment Entry: Pay]  (C6)  ──▶ báo cáo Accounts Payable (công nợ NCC theo hạn)
```

**Điểm nối với khối khác** (kiểm hai đầu):

| # | Khối | Chiều | Chứng từ / dữ liệu | Hai đầu khớp? |
|---|---|---|---|---|
| 1 | K2 | K2 → K4 | `Production Plan.mr_items` = nhu cầu vật tư đơn lớn; K4 lập `Material Request` (K2 mục 4 dòng K4; K2 C1.7) | Khớp (K2 ghi "K4 tự quyết lượng mua") |
| 2 | K3 | K4 → K3 | `Purchase Order` đã duyệt để nhập, đối chiếu số lượng (K3 mục 0 "Nhận K4: Đơn mua") | Khớp |
| 3 | K3 | K3 → K4 | `Purchase Receipt`, kết quả kiểm nghiệm để khớp 3 giấy (K3 mục 0 "Giao K4: Phiếu nhập, kết quả kiểm nghiệm") | Khớp |
| 4 | K3 | K3 ⇄ K4 | Thuê xe ngoài, phí vận chuyển: K3.C10 ghi chuyến thực; K4.C5.6 lập hóa đơn mua dịch vụ | **Hở** — ai nhập hóa đơn xe: M2 |
| 5 | K7 | K4 → K7 | Giá mua gần nhất (`Item Price` mua, `Purchase Order` rate); `Purchase Invoice.project` xe thuê, cước lô thép → `Project.total_purchase_cost` (K7 mục 0 "Nhận K3 Kho, K4 Mua"; K7 sơ đồ "hóa đơn mua xe thuê, cước") | Khớp |
| 6 | K8 | K4 → K8 | Báo cáo `Accounts Payable` (K8.C1 "phải trả, tuổi nợ"); NCC giao trễ = `schedule_date` so với ngày phiếu nhập | Khớp (K8 chưa làm — chờ) |
| 7 | K9 | K4 → K9 | `Purchase Invoice` → Excel MISA (K9.C4, MUA4) | Khớp |
| 8 | K9 | K9 → K4 | "Đã trả NCC" từ MISA về K4 (K9 mục 0) — thiết kế K4 ghi `Payment Entry` trực tiếp ở C6 | **Lệch** — M1 |

## 5. Tiêu chí chấp nhận

Hai kịch bản lấy từ `KichBan_Thang11.md`. Mọi giá, thuế, hạn trả là **Giả định** (G8 22.900 đ/kg; G22 11 ngày; G28; G30; VAT 10%); **đo thật** chưa có (hệ thống chưa dựng K4 — dựng xong ghi lệnh đo vào `trien-khai.md`).
Số kg cân thực (5.702 và 1.318) là số ví dụ trong kịch bản.

### Kịch bản A — Thép tuần (ngày ② 02/11 → ⑤ 06/11 → UNC 17/11; C2 → C6)

**Dữ liệu vào:** NCC Thép tấm A (mẫu "Net 11 ngày") · tuần 44 xuất 5.695 kg (2.489 + 3.206, G28) · đơn giá 22.900 đ/kg (G8) · VAT 10% · cân thực 06/11 = 5.702 kg · hóa đơn `HD-A-0441` ngày 06/11.

**Các bước bấm:**
1. `thukho@`: mở báo cáo Item-wise Consumption 26–31/10 → Material Request loại Purchase, 5.695 kg, cần về 06/11 → Submit.
2. `ketoan@`: mở đề nghị → **Tạo → Đơn đặt mua** → NCC Thép tấm A → kiểm giá tự hiện 22.900, mẫu 11 ngày, VAT 10% → Lưu → **Gửi giám đốc duyệt**.
3. `giamdoc@`: nhận báo → mở đơn → **Duyệt**.
4. `ketoan@`: In PDF đơn gửi NCC (bản gửi nhóm Zalo ngoài hệ thống).
5. `thukho@` (06/11): mở đơn → **Tạo → Phiếu nhập** → sửa SL nhận 5.702 → Submit (K3.C2).
6. `ketoan@`: mở phiếu nhập → **Tạo → Hóa đơn mua**; số hóa đơn NCC `HD-A-0441`, ngày 06/11 → Submit. Thử một hóa đơn mua mới **không** nối đơn/phiếu → bị chặn.
7. `ketoan@` (17/11): mở hóa đơn → **Tạo → Thanh toán**, số tham chiếu UNC → Submit.

**Kết quả mong đợi (tính tay):**

| Chỗ kiểm | Số mong đợi | Phép tính |
|---|---|---|
| Đề nghị mua | 5.695 kg | 2.489 + 3.206 |
| Đơn mua: thành tiền · VAT · cộng | 130.415.500 · 13.041.550 · 143.457.050 | 5.695 × 22.900; × 10% |
| Đơn mua duyệt | Chỉ `Purchase Manager` thấy nút Duyệt; `Purchase User` không Submit được | Workflow |
| Phiếu nhập | 5.702 kg × 22.900 = 130.575.800 (chấp nhận vì nhận vượt 0,12% ≤ 1%) | 7 ÷ 5.695 = 0,12% |
| Hóa đơn mua: cộng | 130.575.800 + 13.057.580 = **143.633.380**; hạn 17/11 | 06/11 + 11 ngày |
| Chênh hóa đơn so với đơn | +160.300 (trước thuế) | 7 × 22.900 |
| Hóa đơn không nối đơn/phiếu | Bị chặn: "Purchase Order Required" | `po_required` |
| Công nợ NCC Thép tấm A | 143.633.380 (hạn 17/11) → **0** sau thanh toán | `Accounts Payable` |

### Kịch bản B — Mua thêm thép cho Đơn 3, đơn gấp (ngày ⑦ 17/11 → 21/11; C2 → C6, kèm kiểm quy tắc `project`)

**Dữ liệu vào:** quản đốc báo 17/11 15:00 cần 58 tủ 6N thêm · phôi 119 + 60 + 415 + 355 = 949 cái ≈ 1.316 kg · đơn giá 22.900 · giao 21/11 (G30) · cân thực 1.318 kg · hạn trả 11 ngày · dòng đề nghị mang `project` Đơn 3.

**Các bước bấm:**
1. `thukho@` (17/11 15:30): Material Request Purchase, 1.316 kg, cần về 21/11, **không** chọn `project` (thép không gắn đơn — Đ2) → Submit.
2. `ketoan@` (16:30): **Tạo → Đơn đặt mua** NCC Thép tấm A → **Gửi giám đốc duyệt**.
3. `giamdoc@` (17:00): **Duyệt**.
4. `thukho@` (21/11): **Tạo → Phiếu nhập**, SL 1.318 → Submit.
5. `ketoan@`: **Tạo → Hóa đơn mua** → Submit (không có `project` nên không phải xóa gì). Mở `Project` Đơn 3: `total_purchase_cost` chỉ gồm xe thuê 6.000.000.
6. `ketoan@`: mở `Accounts Payable` xem hạn trả.

**Kết quả mong đợi (tính tay):**

| Chỗ kiểm | Số mong đợi | Phép tính |
|---|---|---|
| Đơn mua | 30.136.400 + VAT 3.013.640 = **33.150.040** | 1.316 × 22.900 |
| Phiếu nhập | 1.318 kg = 30.182.200 (nhận vượt 0,15% ≤ 1%) | 1.318 × 22.900 |
| Hóa đơn mua | 30.182.200 + 3.018.220 = **33.200.420**; hạn 02/12 | 21/11 + 11 ngày |
| `Project.total_purchase_cost` Đơn 3 | **không tăng** so với trước bước 5 (thép đi đường `Stock Entry`, không đi hóa đơn mua) | FIT-GAP mục C |
| Thời gian đặt → hàng về | 4 ngày (17/11 → 21/11), nằm trong khoảng 3–5 ngày | G30 |

Phép đối chiếu Đơn 2 (không chạy demo): thép 3.950 kg → cân 3.956 kg; hóa đơn 3.956 × 22.900 = 90.592.400 + VAT 9.059.240 = 99.651.640 (`HD-A-0457`, hạn 21/11).

## 6. Chỗ hở, Claude quyết

- Claude quyết (09/12): đề nghị mua (C2) giao **thủ kho** — BoChungTu ghi "Thủ kho + kế toán tính", thủ kho nắm số xuất; kế toán kiểm phép tính ở C3.
- Claude quyết (09/12): ủy nhiệm chi (MUA6) vẫn làm ở ngân hàng điện tử (bên ngoài); hệ thống ghi "đã trả" ở C6.

**Agent đề xuất (09/12) — chờ Claude rà** (đánh mã Đ để nhắc lại):

- **Đ1.** Không dùng `Request for Quotation`, `Supplier Quotation` (hỏi giá Zalo, FIT-GAP) và không dùng `Item Reorder`; quy tắc "đúng lượng xuất tuần trước" = thủ kho đọc `Item-wise Consumption` rồi lập `Material Request` (đã chốt ở FIT-GAP, không tự động hóa).
- **Đ2.** Thép mua cho đơn dự án: dòng đề nghị / đơn / phiếu nhập **mang `project`** (MVP đã gặp lỗi lệch dự án, `BAO-CAO-LuongMVP.md:65`), nhưng dòng **hóa đơn mua phải bỏ `project`** (FIT-GAP mục C) để không cộng đôi. Cách làm: kế toán xóa tay (C5.7). Rủi ro quên → muốn chắc thì thêm `Client Script` / hook xóa tự động (mức Code); chưa đưa vào.
- **Đ3.** "Giám đốc duyệt NCC mới" = Workflow trên `Supplier` (không submit được), NCC chưa duyệt `disabled` = 1 qua `update_field` của trạng thái → không chọn được khi lập đơn. Phụ thuộc `update_field` của Workflow (`F/` nhánh develop) có ở bản v16.35.0 — kiểm khi dựng.
- **Đ4.** Đề nghị thanh toán 05-TT chỉ là **mẫu in** của `Purchase Invoice`, giám đốc ký giấy; không làm Workflow duyệt hóa đơn mua (giám đốc đã duyệt ở đơn mua, ký UNC ở ngân hàng).
- **Đ5.** Nhận vượt do cân thực (+0,12% thép tuần, +0,15% Đơn 3, 6 kg ở Đơn 2): đặt `over_delivery_receipt_allowance` = 1% và `over_billing_allowance` = 1% — số 1% là **Giả định** của thiết kế (kịch bản chỉ cho kg lệch), cần Lập chốt.
- **Đ6.** `po_required` và `pr_required` = Yes để ép khớp 3 giấy; hóa đơn **dịch vụ** (xe thuê) không có đơn mua nên bật cờ riêng ở NCC xe (`allow_purchase_invoice_creation_without_purchase_order`). `pr_required` đã loại hàng không kho, không cần cờ.
- **Đ7.** Số đơn mua tự sinh bằng `naming_series` (hết V8); số dạng `DH-26/1102-01` của kịch bản chỉ là ví dụ (G30), không giữ nguyên tắc đánh số.
- **Đ8.** Giá thép 22.900 đ/kg đặt vào `Item Price` mua (Giả định G8); đổi giá thì cập nhật bảng giá, K7 lấy giá mua gần nhất ở đó.
- **Đ9.** Ngày giao hứa NCC và ngày thực nhận (NCC giao trễ cho K8) lấy từ `schedule_date` và ngày `Purchase Receipt`, chưa tạo báo cáo riêng — K8 làm.
- **Đ10.** Lệch so với MVP 04/12: `03-anh-xa-doctype.md` chỉ có dòng 14 (hóa đơn mua dịch vụ gắn `project`); `BAO-CAO-LuongMVP.md:64-65` cho biết MVP đã tạo `Material Request` từ `Production Plan` và PO/PR có `project`. **Chưa dựng:** Workflow `Supplier`, Workflow đơn mua, `Notification`, `Custom DocPerm` `Supplier`, ba nhóm cờ (Buying, Stock, Accounts Settings), 2 mẫu thanh toán, `Item Price` mua, mẫu thuế mua, `naming_series`, mẫu in 05-TT, cờ NCC xe. MVP **chưa có** hóa đơn mua thép / thanh toán NCC (M5: giá mua thực = giá vốn đã nạp).

**Mâu thuẫn / cần Lập quyết:**

- **M1.** K9 mục 0 ghi "Giao K4: đã trả NCC" (từ MISA về) và K9.C4 "nhận lại đã trả", nhưng ① C6 của K4 (Claude quyết 09/12) kế toán ghi `Payment Entry` trực tiếp khi giám đốc báo. Hai chiều trùng. Đề xuất: bỏ "nhận lại đã trả" khỏi K9.C4, K9 chỉ xuất hóa đơn mua ra MISA.
- **M2.** Hóa đơn xe thuê (BH13): K3.C10 ghi chuyến thực + phí gắn đơn, K4.C5.6 lập hóa đơn mua dịch vụ, K7 ghi "xe thuê thực (K3/K4)". Đề xuất: K3.C10 ghi chuyến (phí dự kiến), **K4 lập hóa đơn mua** gắn `project`; K3 bỏ lập hóa đơn.
- **M3.** Đề nghị mua đơn lớn/gấp (K2.C1.7 nói "thủ kho lập `Material Request`"): `Production Plan` sinh được `Material Request` nhưng kịch bản Đơn 3 là tính tay từ tồn thép sau khi trừ tồn; bấm từ `Production Plan` có thể cho số khác 1.316 kg. Cần so khi dựng, nếu lệch thì thủ kho lập tay (như kịch bản B).
- **Claude rà 09/12:**
  - Đ2 → **sửa:** thép mua **không gắn `project` ở mọi chứng từ mua** (đề nghị, đơn mua, phiếu nhập, hóa đơn) — lãi thực lấy vật tư qua xuất kho / giá vốn (K2 mục 6, báo cáo `Gross Profit`), nên không cần dự án ở chiều mua; tránh bước "kế toán xóa tay dự án" (dễ quên, demo cấn). Chỉ **dịch vụ** (xe thuê, cước lô) gắn `project` ở hóa đơn mua. MVP 04/12 gắn dự án ở đơn mua / phiếu nhập → sửa khi triển khai.
  - Đ5 → đồng ý: cho nhận vượt 1% (Giả định — số thật +7/5.695 kg = 0,12%, +6/3.950 = 0,15%; 1% đủ rộng cho cân lệch).
  - Đ3, Đ6 → đồng ý (kiểm lại cờ / Workflow trên v16.35.0 khi dựng).
  - M1 → bỏ "nhận lại đã trả" ở K9.C4: kế toán ghi trả tiền một lần ở K4.C6 (đã sửa K9 ① và mục 0 của K4, K9).
  - M2 → hóa đơn hãng xe thuê do **kế toán lập ở K4.C5** (thủ kho K3.C10 chỉ ghi chuyến thực).
  - M3 → so lại khi dựng (số Production Plan sinh ra vs 1.316 kg kịch bản).
  - (từ K5 M4, 09/12) NCC phụ tùng (mua bằng tạm ứng khi sửa máy) bật cờ cho phép hóa đơn mua không cần đơn mua, như NCC xe thuê.
- **Sửa sau phản biện 09/12 (thay ③ C5.7, KB-B bước 1 và 5, chữ "cước lô thép" ở C5.6 và ② C5.6):** không còn bước "xóa ô `project`" — thép không gắn dự án từ đề nghị mua. **Bỏ "cước lô thép"** khỏi danh sách dịch vụ gắn đơn: giá thép 22.900 đ/kg **đã gồm chở 1.000 đ/kg** (Giả định G8) → cước đi theo giá vốn cùng thép. Chỉ **xe thuê** (và phụ tùng sửa máy — K5) dùng hóa đơn mua không qua đơn mua. Dòng cước 500.000 của MVP Đơn 3 bỏ khi triển khai.
