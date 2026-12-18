# Bảng demo bộ chứng từ của đơn 100 tủ (báo giá ngày 07/12)

Dùng khi demo với thầy: mở lần lượt các chứng từ do một đơn hàng sinh ra.

- Đăng nhập `giamdoc@ckklt.local`, riêng mục 15 dùng `ketoan@ckklt.local`.
- "Chốt" là nút Submit: khóa chứng từ, ghi sổ, không cần ai duyệt.
- Số liệu đo trên hệ thống ngày 12/12/2026. Ngày 18/12 đã thêm thông báo ở chuông cho bước báo giá chờ duyệt và đơn bán đã chốt.
- Cột **Góp ý** để bạn ghi trong lúc chạy thử hoặc demo.

## 1. Bảng chứng từ

| # | Chứng từ · mã | Mở ở đâu | Do đâu mà có · ai duyệt | Hệ thống tự làm gì | Cần show cho thầy | Connections (sang bước sau) | Góp ý |
|---|---|---|---|---|---|---|---|
| 1 | **Quotation** (báo giá) `SAL-QTN-2026-00011` | Selling → Quotation | Kinh doanh lập → **giám đốc duyệt** (đơn gấp). Giám đốc nhận thông báo ở chuông | Giảm 10% cho nhóm khách Dự án; tính giá thành từ định mức, lãi, mức hòa vốn; **chặn duyệt** nếu phụ phí dưới hòa vốn | Đơn giá 2.007.000 · lãi nếu không có phụ phí **−2.293.049,50** · hòa vốn **1,14%** · phụ phí 12% = **24.084.000** · lãi dự kiến **21.790.950,50** | Sales Order | |
| 2 | **Sales Order** (đơn bán) `SAL-ORD-2026-00027` | Báo giá → Connections → Sales Order | Tạo từ báo giá đã duyệt. Kinh doanh chốt sau khi khách ký hợp đồng (ngoài hệ thống). Quản đốc, kế toán nhận thông báo | Chép hàng, giá, phụ phí từ báo giá; chốt xong **cùng lúc tự sinh** hồ sơ lãi đơn + 2 phiếu giữ hàng | 100 tủ + phụ phí · Total 224.784.000 · Grand Total **247.262.400** (có VAT) · tab Terms: cọc 30% – 70% · tab More Info → Additional Info: hợp đồng `HĐ-26/140/BVD` | Project 1 · Work Order 3 · Delivery Note · Sales Invoice 1 · Stock Reservation Entry 2 | |
| 3 | **Project** (hồ sơ lãi đơn) `PROJ-0016` | Đơn bán → Connections → Project 1 | **Tự động** khi chốt đơn bán | Gom mọi chi phí của đơn: giá vốn, tăng ca, xe | Ô Sales Order = `…00027` · chi phí tăng ca **3.040.000** | — | |
| 4 | **Stock Reservation Entry** (phiếu giữ hàng) × 2 | Đơn bán → Connections | **Tự động** khi chốt đơn bán | Giữ tồn kho cho đơn này, đơn khác không lấy mất | Nói một câu, không cần mở | — | |
| 5 | **Payment Entry** (phiếu thu cọc) `ACC-PAY-2026-00007` | Accounting → Payments → Payment Entry (không hiện trong Connections của đơn bán) | Kế toán tạo từ đơn bán, chốt | Tính cọc theo điều khoản thanh toán | **74.178.720** = 30% × 247.262.400 | Được trừ ở mục 13 | |
| 6 | **Production Plan** (kế hoạch sản xuất) `MFG-PP-2026-00047` | Manufacturing → Material Planning › → Production Plan | Quản đốc tạo (Get Items From = Sales Order), chốt. **Không tự tạo** từ đơn bán — thừa nhận | **Bung định mức 3 cấp**: 1 tủ = 1 thân + 6 cánh; chốt xong báo kinh doanh, kho, kế toán | 1 dòng tủ 100 + 2 dòng bán thành phẩm (thân, cánh) · mục Sales Orders › | Khối Transactions **đầu form** → Work Order 3 | |
| 7 | **Work Order** (lệnh sản xuất) `MFG-WO-2026-00045` (tủ) · `00046` (thân) · `00047` (cánh) | Kế hoạch → Work Order 3 | Quản đốc bấm tạo **cùng lúc** từ kế hoạch, chốt | Lấy vật tư theo định mức; chốt xong **tự sinh phiếu công đoạn** | Lệnh cánh: số lượng **600** = 100 × 6 · ô Project = `PROJ-0016` | Job Card · Stock Entry | |
| 8 | **Job Card** (phiếu công đoạn) — 36 phiếu của lệnh thân | Lệnh `…00046` → Connections → Job Card; bấm **100** cuối danh sách | **Tự động** khi chốt lệnh. Tổ trưởng ghi giờ, thợ không đăng nhập | Chia theo công đoạn và lô theo ngày, gắn máy | Ô Operation (công đoạn) · **Workstation** (trạm máy) · Time Logs (giờ làm) | — | |
| 9 | **Material Request** (đề nghị mua) `MAT-MR-2026-00005` | Stock → Material Request | Kho tạo; số lượng do kế hoạch tính (nút Get Raw Materials for Purchase) | **Thiếu = định mức × 100 − tồn kho** | **12 dòng** phụ kiện, bao bì, bột sơn · **không có thép** (tồn 13.027 kg ≥ cần 2.257 kg) | Purchase Order | |
| 10 | **Purchase Order** (đơn mua) `DH-26-1210-01` → hàng về lập **cùng lúc** Purchase Receipt (phiếu nhập kho) `MAT-PRE-2026-00015` + Purchase Invoice (hóa đơn mua) `ACC-PINV-2026-00011` | Buying → Purchase Order → Connections | Kế toán lập → **giám đốc duyệt** (có thông báo). Hàng về: kho nhập, kế toán ghi hóa đơn | Chép dòng hàng sang chứng từ sau; tăng tồn kho; ghi nợ phải trả nhà cung cấp | Cùng tổng **34.533.088** · trạng thái "CKKLT Đơn mua đã duyệt" | Purchase Receipt · Purchase Invoice | |
| 11 | **Stock Entry** (phiếu kho): lĩnh vật tư `MAT-STE-2026-00056`, `00057` · nhập thành phẩm `MAT-STE-2026-00061` | Lệnh sản xuất → Connections → Stock Entry | Kho bấm **Start** (lĩnh) rồi **Finish** (nhập) trên lệnh sản xuất | Trừ vật tư, nhập thành phẩm, **tính giá vốn** | Ô Work Order · 100 tủ · giá 1 tủ **1.487.544,50** | — | |
| 12 | **Delivery Note** (phiếu giao hàng) `MAT-DN-2026-00014` (60 tủ + phụ phí) · `00015` (40 tủ) | Đơn bán → Connections → Delivery Note — **chỉ mở 2 phiếu này** | **Duyệt 3 bước**: kinh doanh gửi → **kế toán xác nhận đủ cọc** → kho ghi xuất (có thông báo từng bước) | Trừ tồn thành phẩm, giá vốn vào hồ sơ lãi đơn | 158.954.400 + 88.308.000 = 247.262.400 · trạng thái "CKKLT Đã ghi xuất" | — | |
| 13 | **Sales Invoice** (hóa đơn bán) `ACC-SINV-2026-00008` → **Payment Entry** (phiếu thu 70%) `ACC-PAY-2026-00008` | Đơn bán → Connections → Sales Invoice 1; phiếu thu ở tab Payments của hóa đơn | Kế toán tạo từ đơn bán, chốt; phiếu thu tạo từ hóa đơn | **Tự trừ cọc**, ghi doanh thu, công nợ khách | Grand Total 247.262.400 · **Total Advance 74.178.720** · **Outstanding 0** · Paid · phiếu thu **173.083.680** | — | |
| 14 | Báo cáo **Lãi đơn** (lọc `PROJ-0016`) | Thanh địa chỉ: `localhost:8100/desk/ckklt-tổng-kết-quý` → Lãi đơn | **Tự động** đọc mọi chứng từ trên | Doanh thu − giá vốn − xe − tăng ca − 2 phụ phí chung | 224.784.000 − 148.754.396 − 6.000.000 − 3.040.000 − … = **lãi thực 21.791.003,99** ≈ dự kiến 21.790.950,50 | — | |
| 15 | Báo cáo xuất Excel cho MISA — hóa đơn bán (`ketoan@`) | Theo `KICH-BAN-DEMO.md` kịch bản 9–10 | **Bán tự động**: hệ thống ghép số, kế toán xuất file rồi nhập vào MISA | Ghép mã khách, mã hàng MISA, % thuế | 2 dòng → Export. Ô `####` thì kéo rộng cột. Hóa đơn `…00008` phải còn trống ô Số hóa đơn MISA | — | |

## 2. Cây chứng từ (đăng nhập `giamdoc@`)

Đọc từ trên xuống: chứng từ nào sinh chứng từ nào, ai làm, ai duyệt, cần show gì.

| Cây chứng từ | Góp ý |
|---|---|
| **① Báo giá** `SAL-QTN-2026-00011` — kinh doanh lập → **GIÁM ĐỐC DUYỆT** (nhận thông báo ở chuông) | |
| &nbsp;&nbsp;&nbsp;Show: giá 2.007.000 · lãi nếu không phụ phí −2,29 tr · hòa vốn 1,14% · phụ phí 12% · lãi dự kiến 21,79 tr | |
| &nbsp;&nbsp;│ | |
| **② Đơn bán** `SAL-ORD-2026-00027` — kinh doanh tạo từ báo giá, chốt (sau khi khách ký hợp đồng ngoài hệ thống) | |
| &nbsp;&nbsp;&nbsp;Show: 100 tủ + phụ phí = 247.262.400 có VAT · Terms: cọc 30%–70% · More Info: hợp đồng HĐ-26/140/BVD | |
| &nbsp;&nbsp;│&nbsp;&nbsp;Chốt xong, **CÙNG LÚC** hệ thống **TỰ** sinh: | |
| &nbsp;&nbsp;├─ Hồ sơ lãi đơn `PROJ-0016` (gom mọi chi phí của đơn) | |
| &nbsp;&nbsp;├─ 2 phiếu giữ hàng (giữ tồn kho cho đơn) | |
| &nbsp;&nbsp;├─ Thông báo cho quản đốc (lập kế hoạch) và kế toán (thu cọc) | |
| &nbsp;&nbsp;│&nbsp;&nbsp;Sau đó mỗi người làm phần mình: | |
| &nbsp;&nbsp;├─ Phiếu thu cọc `ACC-PAY-2026-00007` — kế toán chốt. Show: 74.178.720 = 30% | |
| &nbsp;&nbsp;│ | |
| &nbsp;&nbsp;├─ **③ Kế hoạch sản xuất** `MFG-PP-2026-00047` — quản đốc tạo từ đơn bán, chốt | |
| &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Hệ thống tự bung định mức: 1 tủ = 1 thân + 6 cánh. Chốt xong → thông báo kinh doanh, kho, kế toán | |
| &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;├─ 3 lệnh sản xuất (tủ 100 · thân 100 · cánh 600) — quản đốc bấm tạo **CÙNG LÚC** từ kế hoạch, chốt | |
| &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;Show: lệnh cánh 600 = 100 × 6, ô Project = PROJ-0016 | |
| &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;Mỗi lệnh khi chốt **TỰ** sinh phiếu công đoạn (tổ trưởng ghi giờ, có trạm máy) | |
| &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;Rồi **TUẦN TỰ**: kho lĩnh vật tư (Start) → làm → kho nhập 100 tủ (Finish, giá 1 tủ 1.487.544,50) | |
| &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│ | |
| &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;└─ Đề nghị mua `MAT-MR-2026-00005` — số lượng do kế hoạch tính (định mức × 100 − tồn), kho tạo | |
| &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show: 12 dòng, **KHÔNG** có thép vì tồn đủ | |
| &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;└─ Đơn mua `DH-26-1210-01` — kế toán lập → **GIÁM ĐỐC DUYỆT**. Show: 34.533.088 | |
| &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;└─ Hàng về: phiếu nhập kho + hóa đơn mua lập cùng lúc (kho, kế toán) | |
| &nbsp;&nbsp;│ | |
| &nbsp;&nbsp;├─ **④ Phiếu giao** `MAT-DN-2026-00014` (60 tủ + phụ phí), `…00015` (40 tủ) | |
| &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Kinh doanh gửi → **KẾ TOÁN XÁC NHẬN ĐỦ CỌC** → kho ghi xuất (có thông báo ở từng bước) | |
| &nbsp;&nbsp;│ | |
| &nbsp;&nbsp;└─ **⑤ Hóa đơn bán** `ACC-SINV-2026-00008` — kế toán tạo từ đơn bán, chốt | |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show: 247.262.400 · tiền ứng trước 74.178.720 (tự trừ cọc) · còn nợ 0 · Paid | |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;└─ Phiếu thu 70% `ACC-PAY-2026-00008` — kế toán. Show: 173.083.680 | |
| **⑥ Báo cáo Lãi đơn** (`PROJ-0016`) — **TỰ** đọc mọi chứng từ trên | |
| &nbsp;&nbsp;&nbsp;Show: doanh thu 224.784.000 − giá vốn 148.754.396 − xe 6 tr − tăng ca 3,04 tr − 2 phụ phí chung = lãi thực 21.791.003,99 ≈ dự kiến 21.790.950,50 | |
| **⑦ Báo cáo xuất Excel cho MISA** (`ketoan@`) — bán tự động: 2 dòng → Export → kế toán nhập vào MISA | |

**Ba chỗ phải duyệt:** giám đốc duyệt báo giá gấp · giám đốc duyệt đơn mua · kế toán xác nhận đủ cọc trước khi xuất hàng.

**Câu tóm để nói với thầy:** *"Người làm chỉ nhập và chốt phần của mình. Hệ thống tự tính giá, lãi, bung định mức, tính vật tư thiếu, tự sinh phiếu công đoạn, phiếu giữ hàng và hồ sơ lãi đơn, tự trừ cọc, rồi tự ra lãi thật."*

## 3. Chỗ thừa nhận nếu thầy hỏi

| Chỗ | Góp ý |
|---|---|
| Kế hoạch sản xuất không tự tạo từ đơn bán: quản đốc tạo khi nhận thông báo | |
| Chưa kiểm tăng ca hợp lệ lúc duyệt báo giá (chỉ chặn ở phiếu tăng ca, quá 4 giờ/ngày) | |
| Hợp đồng ký ngoài hệ thống, chưa in hợp đồng trong hệ thống | |
| Ô Required By (ngày cần hàng) trên đơn mua có thể trống | |
| Báo cáo MISA là bán tự động: kế toán vẫn xuất file và nhập vào MISA | |

## 4. Góp ý chung sau buổi demo

| # | Góp ý |
|---|---|
| 1 | |
| 2 | |
| 3 | |
