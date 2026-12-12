
Người đọc: Lập, Kim, Tuấn Anh (tài liệu nội bộ để hiểu và làm nguồn cho slide, không đem nộp).
Quy ước nhãn: `(Nguồn: …)` = chép từ tài liệu dự án · `(Mã: …)` = đọc từ mã trong `apps/ckklt`, `rag`, `dev` · `[suy luận]` = tôi tự suy ra · `[kiến thức Frappe chung, chưa đối chiếu mã]` / `[kiến thức CSDL chung]` = kiến thức nền không có trong tài liệu dự án.
Mọi số "đo thật" là số máy ra từ script nghiệm thu; số "Giả định" giữ nhãn của nguồn. Chưa có bước nào trong phần này được bấm trên giao diện (chỉ chạy qua REST API, tức là chương trình tự gọi), trừ khi ghi khác.

---

# ⑦ DỮ LIỆU TẬP TRUNG TRÊN ERPNEXT

## 7.0 Đọc trước: "dữ liệu", "bảng", "bản ghi" là gì (dành cho người chưa học phần dữ liệu)

`[kiến thức CSDL chung]` — phần này không có trong tài liệu dự án, viết để đọc được 7.1–7.6.

- **Cơ sở dữ liệu (CSDL, database)**: nơi lưu dữ liệu của hệ thống một cách có tổ chức, để nhiều người và nhiều chương trình cùng đọc, cùng ghi. Hiện nay ở xưởng, dữ liệu nằm rải rác: Excel trên máy thủ kho, Excel trên máy quản đốc, Excel riêng của 4 người kinh doanh, nhóm Zalo, MISA… (Nguồn: `docs/5-trinh-bay/MoTa_Slide_NotebookLM.md` slide 4). Slide 5 gọi đó là vấn đề gốc: "dữ liệu phân tán, không tự liên kết". Giải pháp (slide 7): "nhập một lần tại nơi phát sinh, lưu một chỗ, tự liên kết, ai cần thì tự xem đúng lúc".
- **Bảng (table)**: một CSDL gồm nhiều bảng; mỗi bảng chứa **một loại thông tin**, giống một sheet Excel có tiêu đề cột cố định. Ví dụ bảng "khách hàng", bảng "đơn bán".
- **Bản ghi (record)** = một dòng của bảng. Ví dụ: Bệnh viện D là một dòng trong bảng khách hàng; đơn 100 tủ của Bệnh viện D là một dòng trong bảng đơn bán.
- **Cột / trường (field)** = một ô của khuôn: ngày đặt, khách, số lượng…
- **Khóa (key)**: giá trị **không trùng** giữa các dòng, dùng để gọi đúng một dòng. Ví dụ mã đơn `SAL-ORD-2026-00027`.
- **Khóa ngoại (foreign key)**: một ô trong bảng này **ghi khóa của dòng ở bảng khác**, để "trỏ" sang đó thay vì chép lại thông tin. Ví dụ ô "khách" của đơn bán chỉ ghi chữ "Bệnh viện D" (khóa), không chép địa chỉ, mã số thuế. Sửa địa chỉ ở bảng khách một lần thì mọi chỗ trỏ tới đều thấy. Đây chính là cách để "lưu một chỗ, tự liên kết".
- **Quan hệ một–nhiều**: một đơn có nhiều dòng hàng. Dòng hàng nằm ở **bảng riêng**, mỗi dòng ghi "tôi thuộc đơn nào". Đây là điều Frappe gọi là bảng con (xem 7.2).

Câu kiểm tra tự hỏi: *Vì sao ô "khách" của đơn chỉ nên ghi tên/mã khách, không chép cả địa chỉ khách vào đơn?* (Đáp án ở 7.2.)

---

## 7.1 Frappe/ERPNext tổ chức thế nào: site → app → module → DocType

(Nguồn: `docs/tham-khao/frappe/BaoCao_KienTruc_Frappe_3SoDo.md` mục 2.1, 4.1; `ca-nhan/SoTay_HieuHeThong.md` khung một trang, mục 2.)

**Frappe** (khung nền, tiếng Anh "framework": bộ khung dựng sẵn để làm phần mềm) lo phần chung: lưu trữ, giao diện, phân quyền, tiến trình. **ERPNext** là một ứng dụng xây trên Frappe, bổ sung nghiệp vụ doanh nghiệp (bán hàng, kho, sản xuất, kế toán…). Báo cáo kiến trúc viết: "ERPNext là một ứng dụng xây dựng trên Frappe Framework: Frappe cung cấp khung (lưu trữ, giao diện, phân quyền, tiến trình), ERPNext bổ sung nghiệp vụ."

Bốn tầng, từ ngoài vào trong:

| Tầng | Là gì | Ở hệ thống CKKLT | Nguồn |
|---|---|---|---|
| **Bench** (bộ cài) | Một bộ cài Frappe, chứa mã nguồn các app dùng chung và dữ liệu của các site | Một bench chạy trong Docker, cổng web 8100 | `dev/README.md`; báo cáo 3 sơ đồ mục 2.1 |
| **Site** (đơn vị dùng) | Một đơn vị dùng hệ thống: CSDL riêng, tệp riêng, cấu hình riêng, tên miền riêng, ghi nhận các app đã cài | Một site: `ckklt.localhost` (một doanh nghiệp → một site, một công ty "Cơ khí Kim loại tấm", viết tắt CKKLT) | `dev/README.md`; báo cáo mục 2.2 ("Một doanh nghiệp → **một site, một Company**") |
| **App** (gói mã nguồn) | Gói chức năng cài vào site | `frappe` (khung, bắt buộc) · `erpnext` (nghiệp vụ, v16.35.0) · `hrms` (Frappe HR: nhân sự – chấm công – lương, tag v16.49.0) · `ckklt` (app tự viết của nhóm, v0.0.1) | `dev/README.md`; `BAO-CAO-MoiTruong-DuLieuNen-04-12.md`; K6 `trien-khai.md` mục 1 |
| **Module** (ngăn gom một mảng nghiệp vụ trong một app) | Gom DocType, báo cáo, màn hình của cùng mảng | `erpnext` có 21 module (`modules.txt`), ví dụ module Stock (Kho) có 75 DocType, 50 báo cáo; app `ckklt` có một module tên "CKKLT" (`modules.txt` = `CKKLT`) | Sổ tay mục 2, 2.1; BAO-CAO 04/12 |
| **DocType** | Một **loại dữ liệu** (khuôn) — mục 7.2 | `Sales Order`, `Item`, `BOM`… | Sổ tay mục 1 |

Quan hệ (Nguồn: Sổ tay, khung một trang): một app có nhiều module; một module có nhiều DocType; **một quy trình nghiệp vụ đi qua nhiều module** — đơn bán (`Sales Order`, module Selling) → phiếu xuất (`Delivery Note`, module Stock) → hóa đơn (`Sales Invoice`, module Accounts).

Một nét quan trọng cho dự án này (Nguồn: báo cáo 3 sơ đồ mục 4.2, hàng đầu): *"Không sửa mã gốc vì bản cập nhật ERPNext sẽ ghi đè"* — nên mọi thứ nhóm thêm đều nằm trong app riêng `ckklt`, ERPNext và Frappe giữ nguyên.

Một yêu cầu đi qua hệ thống như sau (Nguồn: báo cáo 3 sơ đồ mục 3.1): trình duyệt → nginx (cổng vào) → máy chủ ứng dụng Gunicorn chạy mã Python của mọi app → bộ máy DocType → MariaDB (CSDL, mỗi site một CSDL). Redis là bộ đệm và hàng đợi, "dữ liệu tạm, mất không ảnh hưởng dữ liệu nghiệp vụ". Worker và scheduler chạy việc nặng và việc định kỳ.

![Sơ đồ 1 — tổng thể Frappe: bench, site, app, dịch vụ nền](../../tham-khao/frappe/hinh/Frappe_1_TongThe_2x.png)

*Cách đọc sơ đồ 1:* khối giữa "Nhiều khách thuê (Multi-Tenant)" là bench; trong bench, `apps/` là mã dùng chung (frappe đỏ, erpnext tím, app tự viết xanh), `sites/` là dữ liệu riêng từng site (cam). Hàng dưới là dịch vụ nền (MariaDB, Redis, nginx…). Ở CKKLT chỉ có **một** site.

[Slide: sơ đồ 1 + một dòng "1 bench → 1 site `ckklt.localhost` → 4 app: frappe, erpnext, hrms, ckklt".]

---

## 7.2 DocType là gì

(Nguồn: Sổ tay mục 1.1–1.8; báo cáo 3 sơ đồ mục 4.1.)

**Định nghĩa.** Một DocType (Document Type, "loại tài liệu") là **một khuôn khai báo cho một loại dữ liệu**. Khai báo xong, Frappe **tự sinh** ra:

| Từ một khuôn DocType | Frappe tự sinh | Nguồn |
|---|---|---|
| Danh sách trường (`fields`) | Bảng CSDL tên `tab<Tên DocType>`, biểu mẫu nhập (form), trang danh sách | Sổ tay 1.6 |
| (không khai thêm gì) | Giao diện lập trình **REST API** (cửa để chương trình khác đọc/ghi dữ liệu) tại `/api/resource/<Tên>` | Sổ tay 1.6, 1.7 |
| Quyền (`permissions`) | Vai trò nào được xem / tạo / sửa / duyệt (Submit) / hủy | Sổ tay 1.6 |
| `is_submittable` | Nút **Submit** (gửi/duyệt) và **Cancel** (hủy): chứng từ đã Submit thì khóa sửa | Sổ tay 1.6; báo cáo 3 sơ đồ mục 4.1 ("0 Nháp → 1 Đã duyệt (khóa sửa) → 2 Đã hủy") |
| `track_changes` | Lịch sử ai sửa ô nào, lúc nào (bản ghi `Version`) | Sổ tay 1.6 |
| `autoname` | Tự đánh số chứng từ, ví dụ `SAL-ORD-2026-00001` | Sổ tay 1.6 |

Hệ quả (Nguồn: báo cáo 3 sơ đồ mục 4.1): *"khi nghiệp vụ thay đổi, chỉ cần sửa định nghĩa DocType; bảng, biểu mẫu, API được cập nhật theo mà không phải viết SQL hay HTML."* Đây là gốc của câu "nghiệp vụ đổi thì sửa ở cấu hình".

**DocType khác bảng thường ở đâu?** Bảng thường chỉ lưu dữ liệu. DocType là một **bản khai báo**, và bản thân khai báo cũng được lưu như dữ liệu trong các bảng `tabDocType`, `tabDocField`, `tabDocPerm`… nên có thể sửa bằng giao diện (Customize Form) mà không phải sửa mã (Nguồn: báo cáo 3 sơ đồ mục 4.1, hàng "Bảng định nghĩa").

![Sơ đồ 3 — DocType: các khối tạo nên một DocType và dữ liệu đi qua chúng](../../tham-khao/frappe/hinh/Frappe_3_DocType_2x.png)

*Cách đọc sơ đồ 3:* ô tím trên cùng là **định nghĩa** (8 tab: Fields, Permissions, Naming, Settings, Actions, Links, States, Web View). Từ định nghĩa, Frappe ghép thành bản mô tả hoàn chỉnh (Meta, ô tím giữa), rồi từ Meta sinh ra các ô xanh lá: biểu mẫu & danh sách, REST API, báo cáo. Ô cam giữa (Document/ORM) là chỗ đọc/ghi dữ liệu; ô bên phải là bảng thật trong CSDL. Ví dụ trên hình là đơn mua (`Purchase Order`): bảng `tabPurchase Order` và bảng con `tabPurchase Order Item`.

### Hai cách nối DocType với nhau: Link và Table

| Kiểu trường | Ô đó lưu gì | Giống gì trong CSDL | Ví dụ |
|---|---|---|---|
| **Link** (liên kết) | Chỉ **khóa** của bản ghi ở DocType khác | Khóa ngoại | Ô `customer` của đơn bán trỏ tới `Customer` |
| **Table** (bảng con) | Nhiều dòng con nằm ở **bảng riêng**, mỗi dòng ghi `parent` (thuộc chứng từ nào) | Quan hệ một–nhiều | Ô `items` của đơn bán chứa các dòng ở `Sales Order Item` |

(Nguồn: Sổ tay 1.3, 1.5.) Trả lời câu tự hỏi ở 7.0: Link **không chép** thông tin khách mà chỉ giữ khóa, nên sửa địa chỉ khách ở một chỗ thì mọi đơn trỏ tới khách đó thấy địa chỉ mới (Sổ tay 1.3). Ngoại lệ có chủ ý: ô `fetch_from` **chép một lần khi lưu** để chứng từ giữ nguyên như lúc lập (Sổ tay 1.4).

### Ví dụ cụ thể: đơn bán 100 tủ 6N

Đơn của Bệnh viện D (100 tủ `LOCKER-6N`) chạm 4 bảng. Tên bảng và tên trường lấy từ Sổ tay mục 1.4 (`customer`, `item_code`, `qty`, `parent`…); **giá trị trong hình dưới là minh họa theo đơn demo** `SAL-ORD-2026-00027` (Nguồn: `LUONG-TRON.md` mục 2) — mã khách và mã dòng con là `[suy luận]`.

```
tabCustomer          (DocType Customer = khách hàng)
┌───────────────┐
│ name (khóa)   │
│ Bệnh viện D   │ ◀──────────── Link: ô customer của đơn chỉ ghi "Bệnh viện D"
└───────────────┘                         │
tabSales Order       (DocType Sales Order = đơn bán, bảng CHA)
┌──────────────────────┬───────────────┬───────────────┐
│ name (khóa)          │ customer      │ delivery_date │
│ SAL-ORD-2026-00027   │ Bệnh viện D   │ …             │      ← 1 dòng cho cả đơn
└──────────────────────┴───────────────┴───────────────┘
        ▲  Table: mỗi dòng con ghi "tôi thuộc đơn nào" ở cột parent
tabSales Order Item  (DocType Sales Order Item = dòng hàng, bảng CON)
┌────────────────────┬───────────┬─────┬────────────────┐
│ parent             │ item_code │ qty │ (rate…)        │
│ SAL-ORD-2026-00027 │ LOCKER-6N │ 100 │                │      ← 1 dòng hàng thật
│ SAL-ORD-2026-00027 │ PHU-PHI-DON-GAP │ 1 │            │      ← dòng phụ phí
└────────────────────┴───────────┴─────┴────────────────┘
                          │ Link
                          ▼
tabItem              (DocType Item = vật tư / sản phẩm)
│ LOCKER-6N │ Tủ locker 6 ngăn │
```

Ghi chú về dòng hàng thứ hai: đơn demo gồm tủ và một dòng phụ phí đơn gấp, hóa đơn bán của đơn có 2 dòng (Nguồn: `LUONG-TRON.md` bước 81; `03-anh-xa-doctype.md` hàng 7: phụ phí là mặt hàng dịch vụ `PHU-PHI-DON-GAP` thêm thành **một dòng** `Quotation Item`). Đơn **một** bản ghi ở bảng cha, **nhiều** bản ghi ở bảng con (Sổ tay 1.4: "đơn có 2 dòng hàng → `tabSales Order` 1 dòng, `tabSales Order Item` 2 dòng").

**Tách rời "khuôn" và "dữ liệu"**: DocType `Sales Order` là khuôn; "đơn của Bệnh viện D" là một **bản ghi** đổ vào khuôn đó. Phân biệt với **kiểu trường** (Date, Float, Currency, Link, Table…) — Frappe có 44 kiểu, đó không phải DocType (Sổ tay 1.3).

Ngoài ra, DocType còn có thể **mở rộng không sửa mã gốc**: *Custom Field* (thêm trường vào DocType có sẵn), *Property Setter* (đổi thuộc tính của trường/DocType có sẵn), *Custom DocPerm* (thêm quyền) — các thứ này nhóm dùng nhiều, xem 7.5 và ⑧ (Nguồn: báo cáo 3 sơ đồ mục 4.2; `03-anh-xa-doctype.md` bảng "Cách mở rộng ERPNext").

[Slide: ảnh sơ đồ 3 + hình bốn bảng trên (đơn 100 tủ), kèm một câu "Một DocType = một khuôn → tự sinh bảng, form, API, quyền".]

---

## 7.3 Bốn loại dữ liệu → DocType thật đang dùng

Slide 7 chia dữ liệu thành 4 loại: **danh mục · kế hoạch · chứng từ · số tự tính** (Nguồn: `MoTa_Slide_NotebookLM.md` slide 7). Việc xếp từng DocType vào loại là cách đọc của tôi `[suy luận]`; tên DocType đều có trong tài liệu dự án (đã đối chiếu `03-anh-xa-doctype.md`, `LUONG-TRON.md`, các `trien-khai.md`).

| Loại | Ý nghĩa | DocType đang dùng (nghĩa tiếng Việt) | Ví dụ ở xưởng |
|---|---|---|---|
| **Danh mục** (dữ liệu nền, ít đổi, nhiều nơi dùng lại) | "Từ điển" của doanh nghiệp: có gì, của ai | `Item` (vật tư / sản phẩm) · `BOM` (định mức vật tư — Bill of Materials) · `Customer` (khách) · `Supplier` (nhà cung cấp) · `Workstation` (trạm / máy làm việc) · `Operation` (công đoạn) · `Warehouse` (kho) · `Item Price` (giá niêm yết) · `Employee` (nhân viên) · `Asset` (tài sản / máy) | 7 mẫu tủ; BOM 3 cấp: tủ 6N = `THAN-01` × 1 + `CANH-01` × 6 + phụ kiện; 10 trạm |
| **Kế hoạch** (cái *dự định* làm, chưa phải sự thật đã xảy ra) | Kế hoạch sản xuất, lệnh, lịch bảo trì | `Production Plan` (kế hoạch sản xuất) · `Work Order` (lệnh sản xuất) · `Asset Maintenance` (lịch bảo trì máy) | Kế hoạch `MFG-PP-2026-00047` sinh 3 lệnh |
| **Chứng từ** (giấy tờ ghi nhận việc **đã xảy ra**, có Submit, khóa sửa) | Mỗi bước nghiệp vụ một giấy | `Quotation` (báo giá) · `Sales Order` (đơn bán) · `Material Request` (đề nghị mua) · `Purchase Order` (đơn mua) · `Purchase Receipt` (phiếu nhập kho) · `Purchase Invoice` (hóa đơn mua) · `Stock Entry` (phiếu kho nội bộ) · `Delivery Note` (phiếu giao) · `Sales Invoice` (hóa đơn bán) · `Payment Entry` (phiếu thu / chi tiền) · `Job Card` (phiếu công đoạn) · `Shift Assignment` (phiếu tăng ca) · `Attendance` (bản chấm công) · `Timesheet` (bảng chấm giờ) · `Asset Repair` (yêu cầu sửa máy) | Báo giá `SAL-QTN-2026-00011`, đơn `SAL-ORD-2026-00027` |
| **Số tự tính** (không ai gõ, máy ra từ chứng từ) | Tồn kho, công nợ, lãi, giá thành | `Bin` (tồn kho từng mặt hàng ở từng kho) và sổ kho · `GL Entry` (sổ cái, nguồn của công nợ) · `Project` (hồ sơ lãi đơn, tổng chi phí) · các ô chỉ-đọc: `Item.ckklt_gia_thanh_day_du`, `Quotation.ckklt_lai_du_kien`, `BOM.total_cost` · **báo cáo** `Lãi đơn`, công nợ theo tuổi nợ | Tồn, công nợ, `PROJ-0016` |

Chứng cứ cho từng ô "số tự tính" (Nguồn):
- `Bin`: báo cáo K2 "Tủ thiếu cho đơn" "đọc `Bin`"; K8 thẻ số "giá trị tồn 1.512.781.414 (Σ Bin)" (K2 `trien-khai.md` mục 1; K8 `trien-khai.md` mục 1, đo 09/12).
- Công nợ: K8 "số còn nợ từng khách = Σ(nợ − có) tài khoản phải thu trong `GL Entry`" (K8 `trien-khai.md` mục 1).
- `Project`: tự mở khi Submit đơn; `Project.gross_margin`, `total_purchase_cost`, `total_costing_amount` có sẵn (`03-anh-xa-doctype.md` hàng 11–16; `LUONG-TRON.md` bước 28, 42).
- `BOM.total_cost` 6N = 1.487.544 đ (vật tư 1.055.554 + chuyển đổi 431.991) (BAO-CAO 04/12).

Số bản ghi (chỉ những số có nguồn, kèm ngày):

| Số | Nguồn |
|---|---|
| 22 `Item` · 10 `Workstation` · 11 `Operation` · 3 `BOM` · 7 `Item Price` · 3 `Customer` · 4 `Supplier` · 10 `Warehouse` (khi nạp dữ liệu nền 04/12; về sau tăng lên khi các khối thêm) | `BAO-CAO-MoiTruong-DuLieuNen-04-12.md` |
| 24 BOM đã gửi (09/12) | K7 `trien-khai.md` L13 |
| 15 `Asset` (máy M01–M15) | K5 `trien-khai.md` mục 1 |
| 11 `Employee` | K6 `trien-khai.md` mục 5 (chỗ còn nghi 5) |
| 3 `Work Order` + 78 `Job Card` của đơn demo (24 + 36 + 18) | `LUONG-TRON.md` mục 2 |

Điều cần lưu ý: **ranh giới giữa "kế hoạch" và "chứng từ" mờ** (ví dụ `Work Order` vừa là kế hoạch vừa là lệnh đã Submit). Slide nên nói theo cách dễ hiểu: *danh mục = từ điển; kế hoạch = dự định; chứng từ = giấy đã xảy ra; số tự tính = kết quả cộng từ chứng từ.* `[suy luận]`

[Slide: bảng 4 cột loại dữ liệu → 3–4 tên DocType tiêu biểu mỗi loại; nhấn "số tự tính: không ai gõ".]

---

## 7.4 Các bảng nối nhau: chuỗi liên kết của một đơn gấp

(Nguồn chính: `docs/4-trien-khai/LUONG-TRON.md` mục 2, ngày chạy 10/12/2026. Đơn demo: Bệnh viện D, 100 tủ `LOCKER-6N`, hồ sơ lãi đơn `PROJ-0016`.)

Mỗi mũi tên là một nút **Tạo →** trên chứng từ trước hoặc một ô Link; chứng từ sau **mang theo** thông tin của chứng từ trước, người dùng không gõ lại.

```mermaid
flowchart TD
  QTN["Quotation<br/>báo giá SAL-QTN-2026-00011"] -->|Submit/Tạo đơn| SO["Sales Order<br/>đơn bán SAL-ORD-2026-00027"]
  SO -->|tự mở khi Submit| PROJ["Project<br/>hồ sơ lãi đơn PROJ-0016"]
  SO -->|Tạo → Thanh toán: cọc 30%| PAY1["Payment Entry<br/>ACC-PAY-2026-00007"]
  SO -->|dòng đơn bán| PP["Production Plan<br/>kế hoạch MFG-PP-2026-00047"]
  PP --> WO["Work Order<br/>3 lệnh: tủ, thân, cánh"]
  WO --> JC["Job Card<br/>78 phiếu công đoạn"]
  PP -->|Get Raw Materials for Purchase| MR["Material Request<br/>đề nghị mua MAT-MR-2026-00005"]
  MR --> PO["Purchase Order<br/>đơn mua DH-26-1210-01"]
  PO --> PR["Purchase Receipt<br/>phiếu nhập MAT-PRE-2026-00015"]
  PR --> PINV["Purchase Invoice<br/>hóa đơn mua ACC-PINV-2026-00011"]
  WO --> SE["Stock Entry<br/>phiếu kho: lĩnh vật tư, nhập bán thành phẩm / thành phẩm"]
  SO -->|Tạo → Delivery Note, 2 đợt| DN["Delivery Note<br/>phiếu giao MAT-DN-2026-00014, 00015"]
  DN -->|ghi xuất kho| BIN["Bin / sổ kho<br/>tồn kho, giá vốn"]
  SO -->|Tạo → Sales Invoice| SINV["Sales Invoice<br/>hóa đơn bán ACC-SINV-2026-00008"]
  SINV -->|Tạo → Thanh toán: thu 70%| PAY2["Payment Entry<br/>ACC-PAY-2026-00008"]
  TS["Timesheet<br/>10 bảng chấm giờ tăng ca"] -.->|ô Project| PROJ
  PINV2["Purchase Invoice<br/>xe thuê ACC-PINV-2026-00012"] -.->|ô Project| PROJ
  SE -.->|ô Project| PROJ
  PROJ --> LAI["Báo cáo Lãi đơn<br/>lãi thực so lãi dự kiến"]
  DN --> LAI
  SINV --> LAI
```

`[suy luận]` Chiều mũi tên "Tạo → …" và các cạnh nét đứt (ô `Project` trên chứng từ khác) rút từ: `LUONG-TRON.md` mục 2 (sơ đồ), `03-anh-xa-doctype.md` hàng 11–16 (ô `project` có trên `Sales Order`, `Work Order`, `Stock Entry`, `Purchase Invoice Item`, `Timesheet Detail`), Sổ tay 1.7 (nút "Tạo → Phiếu xuất kho" gọi `make_delivery_note`). Mã chứng từ chép nguyên văn từ `LUONG-TRON.md` mục 2. Hóa đơn bán lập **từ đơn bán, không từ phiếu giao** (`LUONG-TRON.md` mục 6, chỗ còn nghi 6) nên mũi tên `Sales Order → Sales Invoice` đúng thực tế; phiếu giao nối vào "Lãi đơn" qua giá vốn trong sổ kho.

Chuỗi theo thứ tự nghiệp vụ, kèm số máy ra (Nguồn: `LUONG-TRON.md` mục 3, 4):

| # | Bước | Chứng từ thật | Con số kiểm được |
|---|---|---|---|
| 1 | Báo giá đơn gấp | `SAL-QTN-2026-00011` | Đơn giá sau giảm kênh dự án 2.007.000 (= niêm yết 2.230.000 − 10%); lãi dự kiến cuối 21.790.950,50 |
| 2 | Đơn bán + hồ sơ lãi đơn | `SAL-ORD-2026-00027` → `PROJ-0016` | Tổng đơn 247.262.400; cọc 30% = 74.178.720 |
| 3 | Thu cọc | `ACC-PAY-2026-00007` | `advance_paid` 74.178.720 |
| 4 | Kế hoạch → lệnh | `MFG-PP-2026-00047` → `MFG-WO-2026-00045/46/47` | 100 tủ, 100 thân, 600 cánh; 78 `Job Card` |
| 5 | Mua vật tư còn thiếu | `MAT-MR-2026-00005` → `DH-26-1210-01` → `MAT-PRE-2026-00015` → `ACC-PINV-2026-00011` | 12 mặt hàng thiếu; 34.533.088 đ; thép đủ tồn nên không mua |
| 6 | Lĩnh vật tư, ghi công đoạn, nhập kho | `MAT-STE-2026-00056…00061` | nhập kho 100 tủ; giá nhập 1 tủ 1.487.544,50 = giá thành BOM |
| 7 | Tăng ca | 10 `Shift Assignment` → 10 `Attendance` → 10 `Timesheet` | 40 giờ × 76.000 = 3.040.000 |
| 8 | Giao hai đợt | `MAT-DN-2026-00014` (60 tủ), `MAT-DN-2026-00015` (40 tủ) | tổng 100 tủ; đơn bán về "Completed" |
| 9 | Xe thuê | `ACC-PINV-2026-00012` (gắn `PROJ-0016`) | 2 × 3.000.000 = 6.000.000 |
| 10 | Hóa đơn bán + thu nốt | `ACC-SINV-2026-00008`, `ACC-PAY-2026-00008` | 247.262.400; cọc tự trừ; thu 173.083.680; trạng thái Paid |
| 11 | Hồ sơ lãi đơn | báo cáo "Lãi đơn" | lãi thực 21.791.003,99; lãi dự kiến 21.790.950,50; chênh +53,49 đ (làm tròn) |

Kết quả kiểm cả chuỗi: **96/96 bước khớp** (Nguồn: `LUONG-TRON.md` mục 1, 3). Chạy lại lần hai không nhân đôi chứng từ.

Ý nghĩa cho phần dữ liệu: "lãi thực" **không ai gõ**. Nó là số tự tính cộng từ 5 nguồn chứng từ khác nhau (hóa đơn bán, sổ kho của phiếu giao, hóa đơn xe thuê, bảng chấm giờ, phụ phí chuẩn trên `Item`) vì tất cả cùng gắn về `PROJ-0016` (Nguồn: `LUONG-TRON.md` mục 4).

[Slide: sơ đồ mermaid trên (vẽ lại thành hình), tô đậm `Project` ở giữa; kèm dòng "96/96 bước khớp, lãi thực 21.791.004 so dự kiến 21.790.951".]

---

## 7.5 Đưa dữ liệu doanh nghiệp lên ERPNext

Có ba lớp, mỗi lớp một cách đưa lên:

| Lớp | Là gì | Cách đưa lên | Nguồn |
|---|---|---|---|
| **Dữ liệu nền** (danh mục: vật tư, 7 mẫu tủ, BOM, trạm, giá, khách, nhà cung cấp) | Bản ghi thường | Script Python gọi REST API: `scripts/1_ERPNext/nap_du_lieu.py` đọc số liệu từ `scripts/1_ERPNext/du_lieu_xuong.py`; chạy lại được nhiều lần ("cái gì đã có thì bỏ qua") | Mã: `nap_du_lieu.py` đầu file; `BAO-CAO-MoiTruong-DuLieuNen-04-12.md` mục "Các bước" 4 |
| **Cấu hình** (Custom Field, Workflow, Notification, Report, quyền…) | Cấu hình làm trên giao diện | **fixtures**: file xuất cấu hình (`.json`) nằm trong app `ckklt`, mang sang máy khác | Mã: `apps/ckklt/ckklt/hooks.py` (biến `fixtures`) |
| **Môi trường** (bench, site, các app) | Cài đặt | Script `dev/setup.ps1` dựng lại máy mới | `dev/README.md` |

**Dữ liệu nền.** Luồng nạp (Nguồn: BAO-CAO 04/12 mục "Các bước" 4): đơn vị tính → nhóm vật tư → 5 kho → vật tư (13 vật tư, 2 bán thành phẩm, 7 mẫu tủ) → lịch nghỉ → thành phần chi phí → 10 trạm (kèm chi phí giờ) → 10 công đoạn → BOM `CANH-01`, `THAN-01`, `LOCKER-6N` → nhóm khách, khách, nhà cung cấp mẫu → bảng giá "Niêm yết" + 7 giá. Kết quả đo qua REST ngày 04/12: 22 `Item`, 10 `Workstation`, 11 `Operation`, 3 `BOM`, 7 `Item Price`, 3 `Customer`, 4 `Supplier`, 10 `Warehouse`. Giá thành 6N ra 1.487.544 đ (vật tư 1.055.554 + chuyển đổi 431.991), lệch so với 1.939.284 trong tài liệu mô hình vì hai phụ phí (≈ 248.357 và ≈ 203.629 đ/tủ) cố ý không vào BOM mà cộng khi tính lãi (BAO-CAO 04/12 mục "Lệch giá thành 6N"; hai số này là **Giả định D4, D5**, không phải số đo).

> **Chỗ khác với yêu cầu đầu bài:** đề bài nói dữ liệu nền nạp "từ CSV `TaiLieu_MRP_Locker\07_MasterData`". Tôi kiểm thấy thư mục `07_MasterData` **đang trống (0 tệp)** và `docs/1-ho-so-doanh-nghiep/MucLuc_TaiLieu_ChungTu.md` dòng 22 cũng ghi "còn trống". Script nạp đọc số liệu từ **tệp Python** `du_lieu_xuong.py`, không đọc CSV. Báo cáo này viết theo thực tế đo được. (Mã: `scripts/1_ERPNext/nap_du_lieu.py` dòng 11 `import du_lieu_xuong as d`; kiểm bằng lệnh đếm tệp thư mục.)
> Nguồn gốc số liệu trong `du_lieu_xuong.py` được ghi ở `docs/tham-khao/NguonDuLieu_MasterData.md` (mỗi số ghi nguồn URL hoặc "Giả định + căn cứ"; tra cứu ngày 22/09/2026, một số mục có khối "Quyết định mới 20/10/2026 thay thế" nên file này **không phải số đang chạy**).

**Cấu hình đóng trong app `ckklt` bằng `fixtures`.** (Mã: `hooks.py`.) Mỗi loại cấu hình được lọc theo module "CKKLT" hoặc theo tiền tố tên `CKKLT`; làm xong trên giao diện, xuất ra file bằng lệnh `bench --site ckklt.localhost export-fixtures --app ckklt` (Nguồn: `dev/README.md` mục "Làm việc hằng ngày"). 10 loại đã khai trong `hooks.py`: `Custom Field`, `Property Setter`, `Workflow`, `Workflow State`, `Workflow Action Master`, `Notification`, `Role`, `Custom DocPerm`, `Report`, `Server Script`. Đếm số bản ghi trong các tệp `apps/ckklt/ckklt/fixtures/*.json` (đo bằng lệnh đọc JSON): 56 Custom Field · 8 Property Setter · 6 Workflow (`CKKLT Duyệt tăng ca`, `Duyệt báo giá đơn gấp`, `Xuất hàng`, `Duyệt NCC mới`, `Duyệt đơn mua`, `Kiểm kê`) · 10 Notification · 25 Report · 3 Server Script · 2 Role (`CKKLT Kế toán giá thành`, `CKKLT Tổ trưởng`) · 121 Custom DocPerm. Cấu hình viết bằng mã thì nằm thẳng trong app: `bao_gia.py`, `du_an.py`, `gia_thanh.py`, `san_xuat.py`, `tang_ca.py`, `rag_api.py`, `rag_nap.py`, ba báo cáo chuẩn trong `ckklt/ckklt/report/` (Lãi đơn, Tủ thiếu cho đơn, Năng lực còn trống theo tuần) và các DocType `Tai Lieu Xuong`, `Doan Tai Lieu` (K10).

**Dựng máy mới: `dev/setup.ps1`.** (Nguồn: `dev/README.md` mục "Dựng từ đầu".) Chạy lại an toàn, "không xóa volume, không `drop-site`", làm lần lượt: tạo `dev\.env` mật khẩu ngẫu nhiên → `docker compose up -d` (MariaDB, Redis, container `frappe`) → dựng bench, cài `erpnext` v16.35.0, `hrms` v16.49.0, nối `apps/ckklt` → tạo site `ckklt.localhost`, cài ba app, bật `developer_mode` → khởi động → chạy Setup Wizard (công ty "Cơ khí Kim loại tấm", VND, năm tài chính 2026) và nạp dữ liệu nền. Lần đầu "khoảng 15–30 phút tùy mạng". Web tại cổng 8100.

**Chưa kiểm:** (a) `setup.ps1` **chưa thử từ máy sạch hoàn toàn**, nhánh "người clone về đã có `apps/ckklt`" chưa thử (BAO-CAO 04/12, chỗ còn nghi 1); (b) cấu hình K8 (Workspace, Number Card, Dashboard, Dashboard Chart) được tài liệu K8 ghi là "fixture" nhưng `hooks.py` hiện **không khai** các loại này và thư mục `fixtures/` không có tệp tương ứng → dựng lại từ máy sạch có thể thiếu (xem "Chỗ còn nghi").

[Slide: ba hàng "Dữ liệu nền → script REST", "Cấu hình → fixtures trong app ckklt", "Máy mới → dev/setup.ps1"; dán ảnh `docker compose ps` hoặc màn hình `/app` nếu có.]

---

## 7.6 Từ bảng thành luồng: dữ liệu nhập một lần, chảy theo

Bảng chỉ lưu. Để dữ liệu **chảy**, Frappe/ERPNext có ba cơ chế mà nhóm đã dùng:

1. **Chứng từ trước sinh chứng từ sau** (nút **Tạo →** / "Create"). Đứng sau nút là hàm `make_…` trong `.py` của DocType, **chép** khách, dòng hàng, số lượng từ chứng từ trước sang chứng từ mới đã điền sẵn (Nguồn: Sổ tay 1.7: `make_delivery_note`, `make_sales_invoice`, `make_work_orders`; hàm dùng `get_mapped_doc`). Ví dụ ở xưởng: đơn bán → phiếu giao → (từ đơn) hóa đơn bán; đề nghị mua → đơn mua → phiếu nhập → hóa đơn mua; hóa đơn → phiếu thu.
2. **Workflow** (quy trình duyệt nhiều bước, có trạng thái và vai trò duyệt). Nhóm dựng 6: ví dụ `CKKLT Duyệt báo giá đơn gấp` (Nháp → Chờ giám đốc duyệt → Đã duyệt; chỉ đơn gấp mới qua giám đốc), `CKKLT Xuất hàng` trên `Delivery Note` (kinh doanh gửi → kế toán xác nhận → thủ kho ghi xuất), `CKKLT Duyệt đơn mua`, `CKKLT Duyệt tăng ca` (Nguồn: `03-anh-xa-doctype.md` hàng 8; K1 `trien-khai.md` mục 2.1; K4/K6 `trien-khai.md`; danh sách tên đếm từ `workflow.json`).
3. **Notification** (thông báo tự gửi theo sự kiện hoặc điều kiện). Nhóm dựng 10, ví dụ "CKKLT Yêu cầu xuất chờ kế toán xác nhận", "CKKLT Kế hoạch sản xuất đã nộp", "CKKLT Định mức mới có hiệu lực". Kênh hiện tại: thông báo trong hệ thống (`System Notification`); site chưa cấu hình email gửi đi (K2 `trien-khai.md` L13).

Thêm vào đó là **hook** (móc): hàm Python của app `ckklt` chạy đúng lúc có sự kiện của DocType, không sửa mã ERPNext. Khai trong `hooks.py` mục `doc_events` (Mã: `hooks.py`): `Quotation.validate` → tính lãi dự kiến; `Sales Order.on_submit` → tự mở `Project`; `Item.validate`, `BOM.on_submit` → cập nhật giá thành; `Overtime Slip.validate` → giờ chuẩn 8.

**Nối lại 5 vấn đề ban đầu** (Nguồn: `MoTa_Slide_NotebookLM.md` slide 5, 6) — điều dưới đây là **bằng chứng ở đâu** trong hệ thống, `[suy luận]` ở cột "cơ chế":

| Vấn đề gốc | Cơ chế dữ liệu | Bằng chứng đã đo |
|---|---|---|
| ① Hứa giao theo cảm tính | Báo cáo "Tủ thiếu cho đơn" và "Năng lực còn trống theo tuần" đọc tồn (`Bin`) + kế hoạch | Khả dụng 22, thiếu 58 tủ khớp tính tay (K2 mục 1, KB-1) |
| ② Không biết đơn lời hay lỗ | Báo giá tự tính lãi dự kiến; `Project` gom chi phí thật; báo cáo "Lãi đơn" | Lãi thực 21.791.003,99 vs dự kiến 21.790.950,50 (`LUONG-TRON.md` mục 4) |
| ③ Một số liệu nhập nhiều lần | Link + nút Tạo → chép từ chứng từ trước; Excel xuất cho MISA thay gõ lại | Hóa đơn bán xuất Excel 2 dòng, Σ thành tiền 224.784.000 = `net_total` (K9, `LUONG-TRON.md` bước 81–86) |
| ④ Hạn không ai nhắc | Workflow + Notification; trần tăng ca chặn ngay khi lưu | 5 giờ bị chặn "vượt trần 4 giờ/ngày" (K6 mục 1) |
| ⑤ Thông tin ở máy một người | Tài liệu nạp vào DocType, hỏi đáp có nguồn và có phân quyền (K10 RAG) | 106/106 truy hồi đúng trên bộ 122 câu (8.10) |

Chú ý trung thực: các bằng chứng trên đều từ chạy qua REST bằng user mẫu, **chưa bấm giao diện** (xem "Chỗ còn nghi").

[Slide: một dòng "nhập một lần → chảy theo" và bảng 5 vấn đề ↔ cơ chế ↔ số đo; dán ảnh một Workflow ("CKKLT Xuất hàng") và chuông thông báo nếu chụp được.]

---

# ⑧ TRIỂN KHAI MODULE MẪU VÀ RAG

## 8.0 Quá trình: chuỗi 9 bước dựng mỗi khối

(Nguồn: `docs/3-module/README.md` mục 1, 2.) "Khối" là một nhóm chức năng K1…K10.

| # | Bước | Ra cái gì | Cổng kiểm (xong khi) |
|---|---|---|---|
| 1 | ① Phân rã khối | Bảng việc con, giấy tờ, yêu cầu con | Script truy vết: 73 giấy tờ đều thuộc một khối hoặc ghi ngoài phạm vi; 14/14 yêu cầu con có việc con |
| 2 | Fit-gap thô | 21 module ERPNext → dùng / bỏ / vì sao | Mỗi khẳng định "có sẵn" dẫn thư mục DocType trong mã nguồn v16.35.0 |
| 3 | Tiêu chí chấp nhận | 1–3 kịch bản/khối từ kịch bản tháng 11 | Có số đầu vào, kết quả mong đợi tính tay |
| 4 | ② Quy trình nghiệp vụ | Bảng bước từng việc con | Chạy được qua kịch bản trên giấy |
| 5 | ③ Tin học hóa + fit-gap tinh | Bảng bước trên hệ thống: DocType, mức xây | Script: mọi DocType có thật trong mã nguồn hoặc app `ckklt` |
| 6 | ④ Luồng chứng từ | Sơ đồ chứng từ, chỗ nối khối khác | Chỗ nối khớp hai đầu |
| 7 | Dựng | Cấu hình trong ERPNext, xuất fixtures | Dựng lại được từ site sạch |
| 8 | Nghiệm thu | `trien-khai.md`: chạy kịch bản bằng user mẫu | Số trên ERPNext khớp số tính tay |
| 9 | Học, ôn, slide | | |

**Mức xây** (thứ tự ưu tiên, giảm dần "đụng mã"): `Có sẵn` (chỉ nhập dữ liệu/chọn tùy chọn) → `Thêm trường` (Custom Field, Property Setter) → `Cấu hình` (Workflow, Notification, quyền, báo cáo, Client/Server Script) → `Code` (Python trong app `ckklt`). Ba lớp gác chống sinh nội dung sai: truy vết bằng máy, cổng kiểm từng bước, 10 tiêu chí chung; kết hợp "mỗi số có phép tính + nhãn Nguồn thật/Giả định".

Cách nói với người nghe: *mỗi khối trước khi dựng đã có kịch bản kiểm; sau khi dựng thì chạy kịch bản bằng user đúng vai trò và so với số tính tay.* Tổng nghiệm thu K1–K9 lúc chạy lại 10/12: **526/528 mục khớp**, 2 mục lệch đều có từ trước (K2 "phôi 52,5 tủ" thiết kế 22,2 kg/tủ so BOM 22,573; K4 "tên đơn mua theo ngày") (Nguồn: `LUONG-TRON.md` mục 7). K9 sau sửa chiều 10/12 lên 58/58 (xem 8.6); con số 526/528 tính theo K9 = 46/46 + 13/13 như ghi ở mục 7 `LUONG-TRON.md`.

[Slide: bảng 9 bước + dòng "526/528 mục nghiệm thu khớp".]

---

## 8.0b Xây một hành lang: từ viên gạch đến đường đi

Các mục 8.1–8.7 liệt kê **vật liệu** của từng khối (đã cấu hình gì). Mục này kể **trình tự xây**: bắt đầu từ một loại dữ liệu, dựng những thứ nó cần có trước, gắn những thứ nó tác động tới, rồi nối các chứng từ thành một đường đi có nhiều vai trò cùng làm. Không kể hết 10 khối mà chọn **3 hành lang đại diện**, mỗi hành lang nối vài việc trọng tâm đã chọn ở 5.3.

### Hình ảnh dùng trong mục này

| Hình ảnh | Trên ERPNext là gì | Ví dụ ở xưởng |
|---|---|---|
| **Viên gạch** | Một DocType (khuôn của một loại dữ liệu): bảng CSDL + biểu mẫu + API + quyền | `Item` `LOCKER-6N`, `Customer` Bệnh viện D |
| **Phòng** | Một chứng từ, nơi một vai trò làm việc | `Quotation` (báo giá) là phòng của kinh doanh |
| **Cửa và khóa** | Role (vai trò), quyền trên DocType, Workflow (luồng duyệt có trạng thái) | Chỉ `Sales Manager` (giám đốc) bấm được "CKKLT Giám đốc duyệt" |
| **Hành lang** | Cơ chế nối hai phòng: ô Link (khóa ngoại), nút **Tạo →** (chép chứng từ trước sang chứng từ sau), hook / Server Script (mã tự chạy khi có sự kiện), Notification (thông báo) | Đơn bán Submit → tự mở `Project` |
| **Đường đi** | Chuỗi phòng + hành lang một đơn hàng đi qua, kiểm bằng kịch bản với đúng tài khoản từng vai trò | Đơn 100 tủ từ báo giá đến lãi thực |

Phân biệt: viên gạch là **khuôn** (DocType), còn một đơn cụ thể là **bản ghi** đổ vào khuôn (7.2). Xây là dựng khuôn và nối khuôn; đi thử là đổ bản ghi chạy qua.

### Viên gạch: cấu hình một DocType thay cho "tạo bảng + viết DAO"

`[kiến thức CSDL chung]` Cách làm truyền thống (ví dụ đồ án Java dùng JDBC): mỗi loại dữ liệu phải tự viết năm thứ là câu `CREATE TABLE`, lớp dữ liệu, lớp DAO (Data Access Object, lớp truy cập CSDL, chứa câu SQL cho thêm / đọc / sửa / xóa), lớp nghiệp vụ, giao diện và kiểm quyền. Đổi một ô thì sửa cả năm chỗ.

Trên Frappe chỉ **khai báo** DocType; khung tự sinh phần còn lại `[kiến thức Frappe chung, khớp Sổ tay 1.6 ở 7.2]`. Ví dụ là DocType nhóm tự tạo cho K10, `Tai Lieu Xuong` (tài liệu xưởng) (Mã: `apps/ckklt/ckklt/ckklt/doctype/tai_lieu_xuong/`):

| Truyền thống phải viết | Trên Frappe | Ở `Tai Lieu Xuong` |
|---|---|---|
| `CREATE TABLE`, khóa chính, khóa ngoại | Khai báo trường trong `.json`; `bench migrate` tự tạo bảng `tabTai Lieu Xuong`, kèm cột chuẩn `name`, `owner`, `creation`, `modified`, `docstatus` | `autoname: field:tieu_de` (khóa chính lấy theo tiêu đề) · `loai` (Select: ATLD, SDS, SOP, BanVe…) · `mau_tu` **Link → `Item`**, `tram_lam_viec` Link → `Workstation`, `cong_doan` Link → `Operation` (ba khóa ngoại) |
| Lớp DAO với 4 câu SQL | Lớp `Document` của Frappe (ORM, ánh xạ đối tượng ↔ dòng bảng) | Không có dòng SQL nào trong `tai_lieu_xuong.py` |
| Giao diện nhập, danh sách | Tự sinh tại `/app/tai-lieu-xuong` | |
| `if` kiểm quyền | Khai báo `permissions` | `System Manager` thêm / đọc / sửa / **xóa**; `Manufacturing Manager` (quản đốc) thêm / đọc / sửa, **không xóa** |
| Lớp nghiệp vụ | Các hàm trong `.py` mà khung **tự gọi** đúng lúc | `validate` (kiểm vai trò được xem có thật, sai thì chặn lưu) · `on_update` (tài liệu mới hoặc đổi tệp → yêu cầu nạp vào kho tra cứu) · `on_trash` (xóa các đoạn đã cắt) |

Thêm / đọc / sửa / xóa (CRUD) đi qua ba cửa, cùng một lõi, nên quyền và các hàm `validate` chạy giống nhau ở cả ba:

| | Giao diện | REST API (chương trình khác gọi qua mạng) | Mã Python trong app |
|---|---|---|---|
| Thêm | nút "+ Thêm" | `POST /api/resource/Tai Lieu Xuong` | `frappe.get_doc({...}).insert()` |
| Đọc | danh sách / biểu mẫu | `GET /api/resource/Tai Lieu Xuong/<tên>` | `frappe.get_doc(...)`, `frappe.get_all(...)` |
| Sửa | sửa rồi Lưu | `PUT /api/resource/Tai Lieu Xuong/<tên>` | `doc.save()` |
| Xóa | nút Xóa | `DELETE /api/resource/Tai Lieu Xuong/<tên>` | `frappe.delete_doc(...)` |

Có **hai cách có viên gạch**: (1) tạo DocType mới khi ERPNext chưa có loại dữ liệu đó (chỉ `Tai Lieu Xuong`, `Doan Tai Lieu` của K10); (2) dùng DocType có sẵn rồi **thêm trường** bằng Custom Field (Frappe tự thêm cột vào bảng có sẵn), đổi thuộc tính bằng Property Setter. Ba hành lang dưới đây đều theo cách (2), đúng quy tắc "không sửa mã gốc, có sẵn → thêm trường → cấu hình → code".

### Ba hành lang, chọn từ 12 việc trọng tâm (5.3)

| Hành lang | Nối các việc trọng tâm | Vai trò đi qua | Đại diện cho kiểu xây | Người nói |
|---|---|---|---|---|
| **H1** Báo giá đơn gấp → đơn bán → hồ sơ lãi đơn | Việc 1 (duyệt báo giá, lãi dự kiến) + việc 2 (chốt đơn, giữ hàng, cọc) | Kinh doanh → giám đốc → kinh doanh → kế toán | Phòng có sẵn + gạch thêm + **logic tự tính** + **cửa duyệt có điều kiện** | Lập |
| **H2** Kế hoạch → lệnh → phiếu công đoạn → đề nghị mua → đơn mua | Việc 3 (kế hoạch → lệnh → phiếu công đoạn) + việc 4 (mua vật tư thiếu) | Quản đốc → tổ trưởng; thủ kho → kế toán → giám đốc | **Dữ liệu chảy theo định mức**, gần như toàn bộ có sẵn, qua nhiều vai trò nhất | Lập |
| **H3** Phiếu tăng ca có trần → chấm công → bảng chấm giờ → hồ sơ lãi đơn | Việc 7 (tăng ca có trần) nối vào việc 6 (lãi thực) | Hành chính → giám đốc → máy chấm công → (kế toán, giám đốc xem lãi) | **Nối hai app khác nhau** (`hrms` ↔ `erpnext`) bằng Server Script, không sửa mã | Tuấn Anh |

Mỗi hành lang được kể theo cùng một khung **8 tầng xây**: 0 nền → 1 gạch danh mục → 2 phòng chính → 3 logic gắn vào phòng → 4 cửa và khóa → 5 hành lang sang phòng sau → 6 đóng gói → 7 đi thử. Thứ tự tầng là **thứ tự phụ thuộc** (tầng sau cần tầng trước đã có) `[suy luận: rút từ thứ tự lệnh trong các script cấu hình và từ ô Link của từng DocType]`. Thực tế nhóm dựng theo khối K1 → K10, không dựng đúng tuần tự tầng như kể ở đây.

---

### H1. Báo giá đơn gấp → đơn bán → hồ sơ lãi đơn

**Đường đi** (đơn demo, Nguồn: `LUONG-TRON.md` mục 2, 3):

```
[Kinh doanh]  Quotation SAL-QTN-2026-00011 ── lưu: máy tính lãi, hòa vốn 1,14%
                │ Workflow: "CKKLT Gửi giám đốc duyệt" (chỉ khi tick đơn gấp)
[Giám đốc]    Quotation "Chờ GĐ duyệt" ── nhập phụ phí 12%, "CKKLT Giám đốc duyệt" (dưới hòa vốn → bị chặn)
                │ nút Tạo → Sales Order (chép khách, dòng hàng)
[Kinh doanh]  Sales Order SAL-ORD-2026-00027 ── Submit
                │ hook on_submit                       │ Tạo → Thanh toán
                ▼                                      ▼
              Project PROJ-0016 (hồ sơ lãi đơn)   [Kế toán] Payment Entry ACC-PAY-2026-00007 (cọc 30%)
```

**Các tầng xây** (Nguồn: 7.5; 8.1; 8.1b; K1 `trien-khai.md` mục 2. Mã: `scripts/1_ERPNext/cau_hinh_ckklt.py` hàm `main`, `apps/ckklt/ckklt/hooks.py`, `bao_gia.py`, `du_an.py`):

| Tầng | Xây gì (tên thật) | Làm bằng gì, nằm ở đâu | Cần có trước |
|---|---|---|---|
| **0 Nền** | Company "Cơ khí Kim loại tấm", VND, năm tài chính 2026; đơn vị tính; nhóm vật tư; kho | Setup Wizard (trình cài đặt ban đầu) + `nap_du_lieu.py` | Không có gì |
| **1 Gạch danh mục** | (a) `Workstation` (trạm, kèm chi phí giờ) và `Operation` (công đoạn) → `BOM` `CANH-01`, `THAN-01`, rồi `LOCKER-6N` (= thân × 1 + cánh × 6) → `Item` `LOCKER-6N` có 4 Custom Field giá thành (`ckklt_gia_thanh_san_xuat`, `ckklt_gia_thanh_day_du`…). Giá thành tự cập nhật nhờ hook `Item.validate`, `BOM.on_submit` và một việc chạy mỗi ngày (`gia_thanh.py`). (b) `Customer Group` Lẻ / Đại lý / Dự án, mỗi nhóm trỏ bảng giá "Niêm yết" → `Customer`. (c) `Item Price` "Niêm yết" → 3 `Pricing Rule` "CKKLT Giảm kênh …" (áp cho nhóm vật tư "Thành phẩm", theo nhóm khách). (d) Mẫu thuế "CKKLT VAT 10%". (e) 3 mặt hàng dịch vụ `PHU-PHI-DON-GAP`, `DV-XE-THUE`, `DV-CUOC-THEP` | `nap_du_lieu.py` (a, b, c); `cau_hinh_ckklt.py` hàm `tao_truong`, `tao_gia_theo_kenh`, `tao_thue_va_dich_vu` | Tầng 0. Trong (a), BOM cấp thấp phải có trước BOM cấp cao, vì BOM tủ trỏ tới BOM thân và cánh |
| **2 Phòng chính** | `Quotation` (có sẵn) + Custom Field: ô nhập `ckklt_don_gap`, `ckklt_ngay_giao_hua`, `ckklt_cp_tang_ca`, `ckklt_cp_xe_thue`, `ckklt_cp_cuoc_thep`, `ckklt_phu_phi_pct`, `ckklt_ly_do_duoi_hoa_von`; ô chỉ đọc `ckklt_gia_von_day_du`, `ckklt_lai_theo_bang`, `ckklt_lai_khong_phu_phi`, `ckklt_hoa_von_pct`, `ckklt_lai_du_kien` | `cau_hinh_ckklt.py` (`TRUONG_QUOTATION`) → `fixtures/custom_field.json` | Không phụ thuộc dữ liệu, nhưng vô nghĩa nếu chưa có tầng 1 (báo giá cần khách, mặt hàng, giá) |
| **3 Logic gắn vào phòng** | Hook `Quotation.validate` → `bao_gia.tinh_lai_du_kien`: đọc giá thành từ `Item` (tầng 1), ghi các ô chỉ đọc (tầng 2), thêm / sửa / bỏ dòng `PHU-PHI-DON-GAP`, chặn khi đã duyệt mà phụ phí < hòa vốn và chưa ghi lý do. `public/js/quotation.js`: thanh nhắc màu trên biểu mẫu | `hooks.py` (`doc_events`, 1 dòng) + `bao_gia.py` | Tầng 1 và 2 |
| **4 Cửa và khóa** | Vai trò `Sales User` (kinh doanh), `Sales Manager` (giám đốc); tài khoản mẫu `kinhdoanh@`, `giamdoc@`. Workflow dựng theo thứ tự: 3 `Workflow State` (CKKLT Nháp, Chờ GĐ duyệt, Đã duyệt) → 4 `Workflow Action Master` (Gửi giám đốc duyệt, Gửi khách, Giám đốc duyệt, Trả lại kinh doanh) → `Workflow` "CKKLT Duyệt báo giá đơn gấp" gắn vào `Quotation`: mỗi trạng thái có `doc_status` (0, 0, 1) và vai trò được sửa; 4 bước chuyển, mỗi bước có vai trò được bấm và **điều kiện** (`doc.ckklt_don_gap == 1` thì đi qua giám đốc, ngược lại "Gửi khách" duyệt thẳng) | `cau_hinh_ckklt.py` hàm `tao_workflow`, `tao_user` → fixtures `workflow.json`, `workflow_state.json`, `workflow_action_master.json` | Trạng thái và hành động phải có trước Workflow; điều kiện đọc ô `ckklt_don_gap` của tầng 2 |
| **5 Hành lang sang phòng sau** | (a) Nút **Tạo → Sales Order** (có sẵn): chép khách, dòng hàng; mỗi dòng đơn bán giữ mã báo giá nguồn. (b) Trên `Sales Order`: 2 Custom Field phạt trễ; `Payment Terms Template` "Cọc 30% – 70% sau nghiệm thu" gắn vào khách; hạn mức nợ (`Customer Credit Limit` + `Accounts Settings.credit_controller`). (c) `Stock Settings` bật giữ hàng → Submit đơn tự sinh `Stock Reservation Entry`. (d) Hook `Sales Order.on_submit` → `du_an.tu_tao_project`: khách nhóm "Dự án" **hoặc** báo giá nguồn có `ckklt_don_gap` thì tạo `Project`, ghi ngược ô `project` của đơn; đã có thì bỏ qua. (e) Nút **Tạo → Thanh toán** → `Payment Entry`, số đã thu ghi vào `advance_paid` của đơn | (a), (c), (e) có sẵn; (b), (c) script `k1_cau_hinh.py`, `k1_du_lieu.py`; (d) `du_an.py` + 1 dòng `hooks.py` | (d) đọc `Customer.customer_group` (tầng 1) và `Quotation.ckklt_don_gap` (tầng 2): **đây là chỗ hai phòng được lắp vào nhau** |
| **6 Đóng gói** | Cấu hình (Custom Field, Workflow, trạng thái, hành động, Property Setter) → `bench export-fixtures` thành JSON trong app; dữ liệu (Pricing Rule, mẫu thanh toán, mặt hàng dịch vụ, tài khoản) không vào fixtures nên dựng lại bằng script; mã nằm trong app | `apps/ckklt/ckklt/fixtures/`, `scripts/1_ERPNext/` | Mọi tầng |
| **7 Đi thử** | Kịch bản đơn gấp, mỗi bước bấm bằng đúng tài khoản vai trò; so với số tính tay | `k1_nghiem_thu.py` **40/40**, `k7_nghiem_thu.py` **71/71**; đơn demo `SAL-QTN-2026-00011` → `SAL-ORD-2026-00027` → `PROJ-0016` → `ACC-PAY-2026-00007` (8.1, 8.1b) | |

**Chỗ hở ở bàn giao giữa vai trò** (Claude kiểm `fixtures/workflow.json`, `fixtures/notification.json` ngày 12/12): báo giá chuyển sang "Chờ GĐ duyệt" **không có Notification** và Workflow đặt `send_email_alert` = 0, nên giám đốc phải tự mở danh sách báo giá lọc theo trạng thái. Đơn bán Submit cũng **không thông báo quản đốc**; quản đốc biết đơn mới qua danh sách đơn hoặc báo cáo "Tủ thiếu cho đơn". Hướng xử lý ở mức Cấu hình: thêm 2 Notification (báo giá đổi `workflow_state` → `Sales Manager`; `Sales Order` Submit → `Manufacturing Manager`).

**Nối sang hành lang khác:** đơn bán là đầu vào của H2 (dòng kế hoạch trỏ về đơn); `Project` là đích của H3 và nguồn của báo cáo "Lãi đơn" (8.2).

---

### H2. Kế hoạch → lệnh → phiếu công đoạn → đề nghị mua → đơn mua

**Đường đi** (đơn demo, Nguồn: `LUONG-TRON.md` mục 2, bước 15–26):

```
[Quản đốc]  Production Plan MFG-PP-2026-00047 (dòng trỏ đơn SAL-ORD-2026-00027) ── Submit
              │ Notification "CKKLT Kế hoạch sản xuất đã nộp" → kinh doanh, thủ kho, kế toán
              ├─ Make Work Order → 3 Work Order (100 tủ, 100 thân, 600 cánh) ── Submit → 78 Job Card theo lô
              │                     [Tổ trưởng] ghi số lượng từng Job Card cuối ca
              └─ Get Raw Materials for Purchase (BOM × 100 − tồn)
[Thủ kho]   Material Request MAT-MR-2026-00005 (12 dòng, không thép vì đủ tồn)
              │ Tạo → Purchase Order
[Kế toán]   Purchase Order DH-26-1210-01 (34.533.088) ── "Gửi giám đốc duyệt đơn mua"
              │ Notification "CKKLT Đơn mua chờ giám đốc duyệt"
[Giám đốc]  "Duyệt đơn mua" (= Submit)
              │ Tạo → Purchase Receipt                     │ Tạo → Purchase Invoice
[Thủ kho]   MAT-PRE-2026-00015                [Kế toán]  ACC-PINV-2026-00011
```

**Các tầng xây** (Nguồn: 6.3, 6.4, 8.3; K2 và K4 `trien-khai.md` mục 2):

| Tầng | Xây gì (tên thật) | Làm bằng gì, nằm ở đâu | Cần có trước |
|---|---|---|---|
| **0 Nền** | Như H1, cộng cây kho Nguyên vật liệu → Bán thành phẩm → WIP (đang sản xuất) → Thành phẩm → Phế phẩm; lịch nghỉ (`Holiday List`); `Company.default_operating_cost_account` (tài khoản chi phí giờ trạm) | `nap_du_lieu.py`, `cau_hinh_ckklt.py` (`dat_kho_mac_dinh`, `gan_tai_khoan_chi_phi_tram`) | |
| **1 Gạch danh mục** | (a) `Workstation`: giờ làm 391 phút / ca, chi phí giờ. (b) `Operation`: bật `create_job_card_based_on_batch_size` (sinh phiếu theo lô). (c) `BOM` 3 cấp, mỗi công đoạn có `batch_size` (6N: 18 tủ / lô). (d) `Supplier` "NCC Thép tấm A", "NCC Phụ kiện B": mặc định **khóa** (`disabled` = 1) cho tới khi qua Workflow "CKKLT Duyệt NCC mới"; gắn mẫu thanh toán "Nợ 11 ngày" / "Nợ 30 ngày". (e) `Item Price` "Standard Buying" (giá mua), mẫu thuế "CKKLT VAT 10% mua" | `k2_du_lieu.py`, `k4_cau_hinh.py`, `k4_du_lieu.py` | Tầng 0. Trạm và công đoạn phải có trước BOM, vì BOM trỏ tới chúng |
| **2 Phòng chính** | 7 phòng **đều có sẵn**: `Production Plan`, `Work Order`, `Job Card`, `Material Request`, `Purchase Order`, `Purchase Receipt`, `Purchase Invoice`. Chỉ chỉnh thuộc tính: Property Setter `Purchase Order.naming_series` = `DH-.YY.-.MM.DD.-.##` (số đơn mua theo ngày); Property Setter `Work Order.update_consumed_material_cost_in_project` = 0 (vật tư không cộng thẳng vào `Project`, tránh tính hai lần với giá vốn xuất kho) | fixtures `property_setter.json` | |
| **3 Logic gắn vào phòng** | `Manufacturing Settings`: lập lịch theo công suất 30 ngày, tắt tăng ca tự xếp. Mixin `LenhSanXuatMixin` (~12 dòng, gắn vào `Work Order` bằng `extend_doctype_class`): xếp lịch mỗi phiếu theo giờ của **lô**, không theo cả lệnh. 2 Script Report "CKKLT Tủ thiếu cho đơn", "CKKLT Năng lực còn trống theo tuần" đọc `Bin`, `Production Plan`, `Job Card`, `Downtime Entry`. `Buying Settings.po_required`, `pr_required` = Yes: hóa đơn mua không Submit được nếu thiếu đơn mua và phiếu nhập | script `k2_du_lieu.py`, `k4_du_lieu.py`; app `san_xuat.py`, `ckklt/ckklt/report/` | Tầng 1, 2 |
| **4 Cửa và khóa** | Vai trò mới `CKKLT Tổ trưởng` + quyền trên `Job Card` (đọc, sửa, nộp) và `Work Order`. Workflow "CKKLT Duyệt đơn mua" (4 trạng thái: nháp, chờ giám đốc, đã duyệt `docstatus` 1, đã hủy `docstatus` 2). **Kèm** `Custom DocPerm` tắt quyền `submit` của `Purchase User` trên đơn mua, vì Workflow chỉ kiểm chuyển trạng thái chứ không chặn Submit qua REST (K4 lệch số 1). 3 quyền đọc `Account`, `Cost Center`, mẫu thuế cho thủ kho để lập phiếu nhập từ đơn có VAT | fixtures `role.json`, `custom_docperm.json`, `workflow.json` | Vai trò phải có trước quyền và Workflow |
| **5 Hành lang sang phòng sau** | (a) Dòng kế hoạch mang ô `sales_order` (Link về đơn của H1). (b) **Make Work Order** (có sẵn): mỗi dòng mẫu và mỗi cụm thân / cánh thành một lệnh; Submit lệnh thì tự sinh `Job Card` từng công đoạn × lô. (c) **Get Raw Materials for Purchase** (có sẵn): định mức × số lượng − tồn → `Material Request`. (d) **Tạo →** `Purchase Order` → `Purchase Receipt` → `Purchase Invoice` (có sẵn). (e) Notification "CKKLT Kế hoạch sản xuất đã nộp" (→ `Sales User`, `Stock User`, `Accounts User`), "CKKLT Đơn mua chờ giám đốc duyệt" (→ `Purchase Manager`) | Có sẵn + fixtures `notification.json` | (b), (c) đọc BOM của tầng 1: **định mức là thứ nối kế hoạch với kho và mua hàng** |
| **6 Đóng gói** | Vai trò, quyền, Property Setter, Notification, Workflow, báo cáo lưu → fixtures; cài đặt loại Single (`Manufacturing Settings`, `Buying Settings`, `Stock Settings`) và dữ liệu → script; báo cáo Script Report, mixin → app | | |
| **7 Đi thử** | K2 **51/52** (1 lệch có chủ ý: phôi 22,2 kg so 22,573 kg / tủ), K4 **59/59**. Đơn demo: 3 lệnh, 78 phiếu công đoạn (24 + 36 + 18), đề nghị mua 12 dòng, đơn mua 34.533.088 qua giám đốc duyệt | `k2_nghiem_thu.py`, `k4_nghiem_thu.py`, `luong_tron.py` | |

**Bàn giao giữa vai trò:** kế hoạch nộp → kinh doanh, thủ kho, kế toán **có thông báo**; đơn mua chờ duyệt → giám đốc **có thông báo**. Tổ trưởng biết việc qua báo cáo lưu "CKKLT Việc ngày theo trạm" (`Job Card` có ngày bắt đầu hôm nay, nhóm theo trạm), không qua thông báo.

**Quyết định thiết kế đáng nói:** đề nghị mua và đơn mua **không gắn** `Project`. Thép, phụ kiện đi vào lãi đơn qua giá vốn xuất kho khi giao hàng; gắn thêm ở chỗ mua là cộng hai lần (6.4; K2 `trien-khai.md` C2 #2).

---

### H3. Phiếu tăng ca có trần → chấm công → bảng chấm giờ → hồ sơ lãi đơn

**Đường đi** (đơn demo, Nguồn: `LUONG-TRON.md` bước 37–42; 8.4):

```
[Hành chính]  Shift Assignment (phiếu tăng ca): 4 giờ, ô "đơn" = PROJ-0016 ── lưu: Server Script kiểm trần 4 / 40 / 200
                │ Workflow "CKKLT Duyệt tăng ca"
[Giám đốc]    "Duyệt" (HR Manager)
[Máy chấm công] 20 lượt quét Employee Checkin ── tính giờ → Attendance (giờ tăng ca thực 4,0) ── Submit
                │ Server Script "CKKLT Tăng ca vào đơn"
              Timesheet TS-2026-00023…00032 (Activity Type "Tăng ca đơn hàng", 76.000 / giờ, ô project = PROJ-0016)
                ▼
              Project PROJ-0016: chi phí 40 giờ × 76.000 = 3.040.000 → báo cáo "Lãi đơn"
```

**Các tầng xây** (Nguồn: 8.4; K6 `trien-khai.md` mục 2. Mã: `fixtures/server_script.json`):

| Tầng | Xây gì (tên thật) | Làm bằng gì, nằm ở đâu | Cần có trước |
|---|---|---|---|
| **0 Nền** | Cài app `hrms` (Frappe HR, nhân sự – chấm công – lương) **sau** `erpnext` và **trước** `ckklt`, vì fixtures của `ckklt` có trường trên DocType của `hrms`. Bật `server_script_enabled` trong cấu hình site; thiếu dòng này thì kiểm trần **im lặng không chạy** | `dev/setup.ps1`, `dev/container/02-tao-site.sh` | Bench, site |
| **1 Gạch danh mục** | `Employee` (11 người) + Custom Field `ckklt_tang_ca_dau_nam` (giờ tăng ca cộng dồn từ 01/01). `Shift Type` Ca 1, Ca 2, "Ca 1 tăng ca". `Overtime Type` "Tăng ca ngày thường" (trần 4 giờ / ngày, hệ số 1,5). `Activity Type` "Tăng ca đơn hàng" (76.000 / giờ, **Giả định K8**). `Project` lấy từ H1 | `k6_du_lieu.py` (dữ liệu); Custom Field → fixtures | Tầng 0 |
| **2 Phòng chính** | `Shift Assignment` (có sẵn trong `hrms`) + Custom Field `ckklt_gio_tang_ca_du_kien`, `ckklt_project` (**Link → `Project`**, ô trỏ phiếu tăng ca về hồ sơ đơn). `Attendance`, `Timesheet` dùng nguyên | fixtures `custom_field.json` | `Project` phải có (H1) thì ô Link mới chọn được |
| **3 Logic gắn vào phòng** | Server Script `CKKLT Trần tăng ca` (chạy trước khi lưu `Shift Assignment`): cộng giờ dự kiến của các phiếu khác chưa hủy, thay bằng **giờ thực** ở ngày đã có `Attendance`, cộng số đầu năm → vượt 4 giờ / ngày, 40 giờ / tháng hay 200 giờ / năm thì chặn và báo còn được bao nhiêu giờ. Query Report "CKKLT Tăng ca lũy kế" | fixtures `server_script.json`, `report.json` | Tầng 1 (`Employee.ckklt_tang_ca_dau_nam`), tầng 2 |
| **4 Cửa và khóa** | Workflow "CKKLT Duyệt tăng ca": nháp → chờ giám đốc → đã duyệt; Duyệt và Trả lại chỉ `HR Manager`. `hanhchinh@` thử Duyệt bị chặn | fixtures `workflow.json` | |
| **5 Hành lang sang phòng sau** | Server Script `CKKLT Tăng ca vào đơn` (chạy sau khi Submit `Attendance`): giờ tăng ca thực > 0 thì tìm phiếu tăng ca **cùng người, cùng ngày, đã duyệt, có `ckklt_project`** → tạo và Submit một `Timesheet` có `project` = hồ sơ đơn; chống trùng bằng ghi chú "Tăng ca <mã chấm công>". `Timesheet` có ô `project` nên ERPNext tự cộng chi phí vào `Project` | fixtures `server_script.json` | Đọc `Shift Assignment.ckklt_project` (tầng 2) và `Activity Type` (tầng 1): **đây là chỗ app `hrms` lắp vào app `erpnext`** |
| **6 Đóng gói** | Server Script, Custom Field, Workflow, báo cáo → fixtures; `Shift Type`, `Overtime Type`, `Employee`, cơ cấu lương → script `k6_du_lieu.py`; thứ tự cài app ghi trong `dev/README.md` | | |
| **7 Đi thử** | K6 **76/76**: 5 giờ bị chặn "vượt trần 4 giờ/ngày"; dòng thứ 11 đạt 44 giờ / tháng bị chặn; 202 giờ / năm bị chặn. Đơn demo: 10 phiếu → 20 lượt quét → 10 `Attendance` → 10 `Timesheet` → `PROJ-0016` 3.040.000 | `k6_nghiem_thu.py`, `luong_tron.py` | |

**Vì sao tăng ca vào đơn chỉ đi "một đường":** chỉ có `Attendance` (giờ **thực**) mới sinh `Timesheet`; phiếu tăng ca không ghi đơn thì có giờ công nhưng không sinh chi phí đơn. Giờ dự kiến (trên phiếu) chỉ dùng để kiểm trần, không vào lãi. Nhờ vậy chi phí không bị tính hai lần (8.4).

---

### Rút ra từ ba hành lang

| | H1 | H2 | H3 |
|---|---|---|---|
| Phòng tạo mới | 0 (dùng `Quotation`, `Sales Order` có sẵn) | 0 (7 phòng có sẵn) | 0 (`Shift Assignment`, `Attendance`, `Timesheet` có sẵn) |
| Gạch thêm (Custom Field) | 12 ô báo giá, 2 ô đơn bán, 4 ô giá thành trên `Item` | Không; chỉ 2 Property Setter | 2 ô phiếu tăng ca, 1 ô nhân viên |
| Logic bằng mã | `bao_gia.py`, `du_an.py` (hook) | mixin ~12 dòng + 2 báo cáo | 2 Server Script (cấu hình trên giao diện) |
| Cửa duyệt | Workflow có điều kiện (đơn gấp mới qua giám đốc) | Workflow + tắt quyền Submit | Workflow |
| Chỗ lắp ráp chính | Hook `on_submit` đọc báo giá nguồn → mở `Project` | Định mức (BOM) nối kế hoạch → lệnh → đề nghị mua | Server Script đọc ô Link `ckklt_project` → `Timesheet` → `Project` |

Bốn loại "hành lang" lặp lại ở cả ba nơi: **ô Link** (trỏ, không chép), **nút Tạo →** (chép chứng từ trước sang chứng từ sau), **hook / Server Script** (máy tự làm khi có sự kiện), **Workflow + Notification** (chuyển việc giữa người). Cả ba hành lang **không tạo phòng mới nào**; phần nhóm xây chủ yếu là gạch thêm, cửa và hành lang, đúng thứ tự ưu tiên "có sẵn → thêm trường → cấu hình → code".

[Slide: mỗi hành lang 1–2 trang: hình tầng gạch 0 → 7 (cột trái) + đường đi theo vai trò (cột phải); trang cuối là bảng "Rút ra" và bốn loại hành lang.]

---

## Khuôn chung mỗi module mẫu

Mỗi mục 8.1–8.7: **nghiệp vụ → DocType → đã cấu hình gì → mức xây → đổi nghiệp vụ thì sửa ở đâu → số nghiệm thu → màn hình demo**. Các số "máy ra" là đo thật từ script `scripts/1_ERPNext/trien_khai/k*_nghiem_thu.py`.

---

## 8.1 K1 + K7: báo giá đơn gấp có lãi dự kiến, Workflow chặn phụ phí dưới hòa vốn

**Nghiệp vụ.** Doanh nghiệp nhận đơn lớn, hạn gấp (dưới 3 tuần). Trước đây "nhận đơn mà không biết lời hay lỗ" (slide 6: đơn bệnh viện không phụ phí lỗ 3,8 tr). Cần: báo giá tự ra lãi dự kiến; nếu lỗ thì tính **phụ phí hòa vốn**; giám đốc duyệt, không cho duyệt phụ phí thấp hơn mức hòa vốn nếu không ghi lý do. (Nguồn: `03-anh-xa-doctype.md` hàng 5–9.)

**DocType (nghĩa tiếng Việt).** `Quotation` (báo giá) + `Quotation Item` (dòng hàng); `Item` (chứa giá thành); `Customer`/`Customer Group` (nhóm khách: lẻ, đại lý, dự án); `Pricing Rule` (quy tắc giảm giá theo kênh); `Workflow` trên `Quotation`; `Project` (hồ sơ lãi đơn).

**Đã cấu hình gì** (Nguồn: `03-anh-xa-doctype.md`; K1 `trien-khai.md` mục 2; Mã: `bao_gia.py`, `du_an.py`, `hooks.py`):

| Thành phần | Tên thật | Làm gì |
|---|---|---|
| Custom Field trên `Quotation` | `ckklt_don_gap`, `ckklt_ngay_giao_hua`, `ckklt_cp_tang_ca`, `ckklt_cp_xe_thue`, `ckklt_cp_cuoc_thep`; ô chỉ đọc `ckklt_gia_von_day_du`, `ckklt_lai_theo_bang`, `ckklt_lai_khong_phu_phi`, `ckklt_hoa_von_pct`, `ckklt_lai_du_kien`; ô nhập `ckklt_phu_phi_pct`, `ckklt_ly_do_duoi_hoa_von` | Nhập chi phí phát sinh, xem lãi |
| Custom Field trên `Item` | `ckklt_phu_phi_ngoai_sx`, `ckklt_phu_phi_cong_suat`, `ckklt_gia_thanh_san_xuat`, `ckklt_gia_thanh_day_du` | Giá thành đầy đủ của từng mẫu tủ |
| Code Python | `ckklt/bao_gia.py` hàm `tinh_lai_du_kien` (móc vào `Quotation.validate`); `ckklt/gia_thanh.py`; `public/js/quotation.js` (thanh nhắc màu) | Tính lãi, hòa vốn, chèn dòng phụ phí |
| Workflow | `CKKLT Duyệt báo giá đơn gấp` (3 Workflow State, 4 Action, 4 chuyển trạng thái): đơn gấp (`doc.ckklt_don_gap == 1`) đi qua giám đốc; đơn thường duyệt thẳng ("CKKLT Gửi khách") | Quy trình duyệt |
| Vai trò | `Sales User` (kinh doanh), `Sales Manager` (giám đốc) | |
| Pricing Rule | 3 quy tắc `CKKLT Giảm kênh …` (lẻ −4%, đại lý −16%, dự án −10%, **Giả định G3**) | Giá theo kênh |
| Hook | `Sales Order.on_submit` → `ckklt.du_an.tu_tao_project` | Tự mở `Project` khi đơn dự án / đơn gấp |

**Chặn phụ phí dưới hòa vốn nằm ở đâu — điểm cần nói đúng.** Việc chặn không phải một "ô" của Workflow mà là **mã Python** trong `bao_gia.py`: nếu `ckklt_don_gap` bật, `workflow_state` = "CKKLT Đã duyệt", phụ phí chọn < mức hòa vốn và chưa nhập lý do thì `frappe.throw` báo "Phụ phí …% thấp hơn mức hòa vốn …%. Nhập 'Lý do duyệt dưới hòa vốn' nếu vẫn muốn duyệt." Workflow lo *ai duyệt*, mã lo *điều kiện duyệt* (Mã: `bao_gia.py` dòng 56–66).

**Mức xây.** Có sẵn (`Quotation`, `Project`, `Pricing Rule`) + Thêm trường + Cấu hình (Workflow) + Code (hook tính lãi).

**Công thức** (Nguồn: `bao_gia.py` đầu file; K7 thiết kế C4):
lãi theo bảng = doanh thu − giá thành đầy đủ × SL · lãi không phụ phí = lãi theo bảng − (tăng ca + xe thuê + cước lô thép) · phụ phí hòa vốn % = lỗ ÷ doanh thu (0 nếu không lỗ) · lãi dự kiến cuối = lãi không phụ phí + doanh thu × phụ phí chọn.

**Số nghiệm thu — đơn demo 100 tủ** (Nguồn: `LUONG-TRON.md` bước 1–10, `SAL-QTN-2026-00011`): doanh thu 100 × 2.007.000 = 200.700.000 · giá thành đầy đủ × SL 193.953.049,50 · lãi theo bảng 6.746.950,50 · lãi không phụ phí −2.293.049,50 (trừ tăng ca 3.040.000 và xe 6.000.000) · phụ phí hòa vốn 1,14% · phụ phí chọn 12% = 24.084.000 · lãi dự kiến cuối 21.790.950,50 · tổng có VAT 10% 247.262.400. Cả 10 mục khớp.
Nghiệm thu từng khối: **K1 40/40** (K1 `trien-khai.md`), **K7 71/71** (K7 `trien-khai.md`); trong đó kịch bản A (đơn 80 tủ, `SAL-QTN-2026-00004`) cho hòa vốn 2,27%, phụ phí 12% = 19.267.200, và phụ phí 0,5% **bị chặn** khi giám đốc duyệt. Lệch ≤ 40 đ ở vài số do làm tròn giá thành 1.939.530,495 đ/tủ.

**Đổi nghiệp vụ thì sửa ở đâu** (ví dụ cụ thể, Nguồn: `03-anh-xa-doctype.md` hàng 4, 5, 6, 8, 9):

| Muốn đổi | Sửa ở | Cần mã không |
|---|---|---|
| % giảm kênh đại lý từ 16% thành 14% | Desk → Pricing Rule (giám đốc, vai trò `Sales Manager`) | Không |
| Thêm bước duyệt hoặc đổi vai trò duyệt | Desk → Workflow "CKKLT Duyệt báo giá đơn gấp" (cột Allowed, điều kiện) | Không |
| Thêm khoản phát sinh mới (ví dụ phí bốc xếp) | Thêm Custom Field trên `Quotation` **và** cộng vào biến `phat_sinh` trong `bao_gia.py` | Một dòng mã |
| Đổi công thức hòa vốn | `ckklt/bao_gia.py` hàm `tinh_lai_du_kien` | Có |
| Đổi ngưỡng "hạn < 3 tuần = gấp" | hằng `SO_NGAY_GAP` (hiện 21) trong `bao_gia.py` | Có |
| Đổi phụ phí/tủ ngoài sản xuất | Desk → Item `LOCKER-6N` → mục "Giá thành CKKLT (K7)" | Không |

Lưu ý nghiệp vụ: "đơn gấp" hiện là **ô tick tay**. Phần "vượt phần năng lực trống" cần K2 nên chưa tự xét; hạn dưới 21 ngày mà chưa tick thì chỉ nhắc, không chặn (`03-anh-xa-doctype.md` hàng 9).

**Màn hình demo** (K1 `trien-khai.md` mục 4; `LUONG-TRON.md` mục 8): `kinhdoanh@` mở báo giá `SAL-QTN-2026-00011` — ô "Đơn lớn/gấp", lãi dự kiến, thanh nhắc hòa vốn, trạng thái "CKKLT Đã duyệt"; `giamdoc@` mở một báo giá mới ở "Chờ GĐ duyệt", nhập phụ phí 0,5%, bấm Duyệt → thấy thông báo chặn; `kinhdoanh@` mở đơn `SAL-ORD-2026-00027` thấy ô `Project` = `PROJ-0016`.

### 8.1b K1.C5: chốt đơn, giữ hàng, mở hồ sơ lãi đơn, thu cọc

**Nghiệp vụ.** Khách đồng ý → kinh doanh chốt đơn, ghi điều khoản hợp đồng (mốc thanh toán, mức phạt trễ), **giữ hàng** nếu hàng đã có tồn (hứa ngày giao lần 2), kế toán theo dõi cọc. Đơn dự án / đơn gấp phải có **hồ sơ lãi đơn** để gom chi phí. (Nguồn: `K1-ban-hang/thiet-ke.md` mục 2, C5, bước 1–5.) Quy tắc đáng nhớ: cọc 30% trong 3 ngày kể từ ký; phạt trễ 0,1%/ngày, tối đa 5% giá trị phần trễ (Giả định K14); hàng chưa làm thì **không giữ được**, ngày giao = `delivery_date` và K2 xếp lịch (thiết kế C5 #5).

**DocType.** `Sales Order` (đơn bán) + `Sales Order Item`; `Stock Reservation Entry` (phiếu giữ tồn); `Stock Settings` (cài đặt kho, loại DocType "Single" — một bản ghi duy nhất); `Project` (hồ sơ lãi đơn); `Payment Entry` (phiếu thu cọc); `Payment Terms Template` (mẫu điều khoản thanh toán); `Customer.credit_limit` (hạn mức nợ).

**Đã cấu hình gì** (Nguồn: K1 `trien-khai.md` mục 2; Mã: `du_an.py`, `hooks.py`):

| Việc | Cách làm | Tên thật |
|---|---|---|
| Điều khoản thanh toán | `Payment Terms Template` "Cọc 30% – 70% sau nghiệm thu" (30% hạn 0 ngày, 70% hạn 30 ngày) gắn vào khách | dữ liệu, tạo bằng `k1_du_lieu.py` |
| Phạt trễ hợp đồng | 2 Custom Field trên `Sales Order` (chỉ ghi số, **chưa tự tính phạt**) | `ckklt_phat_tre_pct_ngay` (0,1), `ckklt_phat_tre_tran_pct` (5) |
| Giữ hàng | Bật 3 ô trong `Stock Settings`; từ đó Submit đơn thì ERPNext **tự sinh** `Stock Reservation Entry` cho hàng có tồn | `enable_stock_reservation`, `auto_reserve_stock`, `allow_partial_reservation` = 1 (mức Cấu hình, không mã) |
| Kiểm hạn mức nợ | Có sẵn của ERPNext khi Submit đơn; **phải đặt** `Accounts Settings.credit_controller` = `Sales Master Manager`, nếu để trống thì không ai (kể cả giám đốc) Submit được đơn vượt hạn mức (K1 mục 5 số 1) | cấu hình |
| Tự mở hồ sơ lãi đơn | Hook `Sales Order.on_submit` → hàm `tu_tao_project` trong `apps/ckklt/ckklt/du_an.py`; chỉ mở cho đơn thuộc nhóm khách "Dự án" **hoặc** có báo giá nguồn tick `ckklt_don_gap`; đã có `Project` thì bỏ qua (không tạo trùng) | Mức Code, 1 dòng trong `doc_events` |
| Thu cọc | Nút **Tạo → Thanh toán** từ đơn; số tiền đã thu ghi ngược lên đơn ở ô `advance_paid` | `Payment Entry` — có sẵn |

**Cho tồn khả dụng: báo cáo "CKKLT Tủ thiếu cho đơn" (K2).** Báo cáo (Script Report trong app) đọc `Bin` (tồn), phần "khách khác đang chờ" (`reserved_qty` — số đã giữ cho đơn khác), phần "làm sẵn còn phải làm" từ `Production Plan`, rồi ra **khả dụng** và **thiếu** cho một đơn; "khách chờ" trừ chính đơn đang xét (K2 `trien-khai.md` mục 2 C1 #4, L1). Nối với giữ hàng: tồn đã được `Stock Reservation Entry` giữ cho đơn khác thì **không** tính là khả dụng cho đơn mới. Ví dụ đơn 80 tủ 6N (KB-1): tồn 21, khách chờ 11, làm sẵn 104 trừ bán thường 92 → khả dụng **22**, thiếu **58** (80 − 22). Phép ghép 21 − 11 + (104 − 92) = 22 là cách tôi tự khớp từ các cột báo cáo `[suy luận]`. `kinhdoanh@` (Sales User) cũng chạy ra 58.

**Số nghiệm thu** (K1 `trien-khai.md`, tổng 40/40):
- Giữ hàng: `Stock Reservation Entry` `MAT-SRE-2026-00001…00004` sinh tự động (80, 24, 24 rồi hủy khi đơn thử bị hủy, 100) — K1 mục 1.
- Hồ sơ lãi đơn tự mở: `PROJ-0002` (Bệnh viện D, đơn gấp), `PROJ-0003` (Trường THPT B, nhóm Dự án); đơn Đại lý E (không gấp, không dự án) **không** mở.
- Cọc: đơn Trường THPT B tổng 220.770.000 → cọc 30% = **66.231.000**, `advance_paid` đúng sau thu (`ACC-PAY-2026-00004`); hóa đơn bán sau đó tự trừ cọc, còn nợ 154.539.000.
- Hạn mức: Đại lý E dư nợ 92.163.456 ≤ hạn mức 100.000.000 → đơn thứ nhất qua; đơn thứ hai (141.615.936 > 100.000.000) `kinhdoanh@` bị chặn "Credit limit has been crossed…", `giamdoc@` Submit qua.
- **Đơn demo** (`LUONG-TRON.md` bước 11–14): `SAL-ORD-2026-00027` tổng 247.262.400; cọc 30% = **74.178.720** (dòng 1 lịch thanh toán); `Project` tự mở = `PROJ-0016`; `advance_paid` sau `ACC-PAY-2026-00007` = 74.178.720. Đơn demo là hàng làm mới nên không có bước giữ hàng; bằng chứng giữ hàng là các đơn K1 ở trên. `[suy luận: tài liệu luồng trọn không nhắc Stock Reservation Entry của đơn demo]`

**Đổi nghiệp vụ thì sửa ở đâu:**

| Muốn đổi | Sửa ở |
|---|---|
| Mức cọc 30/70 thành 40/60 | Desk → Payment Terms Template "Cọc 30% – 70% sau nghiệm thu" |
| Hạn mức nợ một đại lý | Desk → Customer → bảng Credit Limit |
| Tắt giữ hàng tự động | Desk → Stock Settings → bỏ `auto_reserve_stock` |
| Đơn nào được tự mở hồ sơ lãi đơn (ví dụ thêm nhóm khách "Nhà máy") | `apps/ckklt/ckklt/du_an.py` (hàm `_thuoc_dien`, hằng `NHOM_DU_AN`); phương án không mã: nút **Tạo → Project** trên đơn |
| Mức phạt trễ | Sửa ô trên từng đơn (`ckklt_phat_tre_pct_ngay`) — hệ thống chỉ ghi số, chưa tính phạt |

**Màn hình demo** (`KICH-BAN-DEMO.md` kịch bản 2; K1 mục 4): `kinhdoanh@` mở đơn `SAL-ORD-2026-00027` → mẫu thanh toán Cọc 30% – 70%, số hợp đồng `HĐ-26/140/BVD`, ô Project = `PROJ-0016` (nói: "bấm Submit đơn bán là hệ thống tự mở một hồ sơ gom mọi chi phí của đơn"); `ketoan@` mở phiếu thu `ACC-PAY-2026-00007` = 74.178.720; K2: chạy "CKKLT Tủ thiếu cho đơn" để cho tồn khả dụng.

**Chưa kiểm:** nhánh "giám đốc duyệt xuất ngoại lệ" và "trả kinh doanh" của Workflow xuất hàng; hạn mức chỉ kiểm lúc Submit đơn, không kiểm lại lúc xuất hàng; ô Địa chỉ giao chưa làm (K1 mục 6).

[Slide: cột trái công thức 4 dòng; cột phải số đơn demo (200,7 tr → lãi −2,29 tr → phụ phí 12% → +21,79 tr); ảnh chụp báo giá đơn gấp + thông báo chặn.]

---

## 8.2 K7: báo cáo "Lãi đơn", lãi thực so với dự kiến

**Nghiệp vụ.** Biết lãi từng đơn **sau khi giao** bằng số thật, so với lãi dự kiến lúc báo giá, để thấy phần không lường trước (thêm xe, thêm giờ tăng ca…). (Nguồn: K7 `trien-khai.md` mục 1.)

**DocType.** `Project` (hồ sơ lãi đơn, gom chi phí theo đơn); `Sales Invoice` (doanh thu); `Delivery Note` + sổ kho (giá vốn xuất kho); `Purchase Invoice Item.project` (xe thuê); `Timesheet Detail.project` (tăng ca); `Stock Entry` loại `Material Issue` có ô `project` (làm lại / bảo hành); báo cáo có sẵn `Gross Profit` (lãi gộp).

**Đã cấu hình gì** (Nguồn: K7 `trien-khai.md` mục 2, L4, L6; `03-anh-xa-doctype.md` hàng 11–16):
- **Script Report "Lãi đơn"** (14 cột) viết thành code trong app: `apps/ckklt/ckklt/ckklt/report/lãi_đơn/` (3 tệp + JSON). Doanh thu và giá vốn lấy từ báo cáo `Gross Profit` nhóm theo `Project`; trừ xe thuê, tăng ca, làm lại / bảo hành, phụ phí ngoài sản xuất và phụ phí công suất (mức chuẩn × SL hóa đơn); so với lãi dự kiến của báo giá nguồn. Lý do làm Script Report thay vì Query Report SQL: tự tính lại giá vốn bằng SQL sẽ không khớp `Gross Profit` (K7 L4).
- Quyền: chỉ giám đốc, kế toán mở được; `kinhdoanh@` bị chặn (K7 mục 3 B).
- Mặt hàng dịch vụ `DV-XE-THUE`, `DV-CUOC-THEP`, `PHU-PHI-DON-GAP` (dữ liệu, không vào fixtures).

**Mức xây.** Code (báo cáo) + Có sẵn (các ô `project` có sẵn trên chứng từ).

**Số nghiệm thu — đơn demo `PROJ-0016`** (Nguồn: `LUONG-TRON.md` bước 59–69, mục 4):

| Khoản | Lãi dự kiến (báo giá) | Lãi thực (báo cáo "Lãi đơn") |
|---|---|---|
| Doanh thu chưa VAT | 224.784.000 | 224.784.000 |
| Giá vốn xuất kho | 148.754.449 | 148.754.393,77 |
| Xe thuê | 6.000.000 | 6.000.000 |
| Tăng ca (40 giờ × 76.000, Giả định K8) | 3.040.000 | 3.040.000 |
| Phụ phí ngoài sản xuất (100 × 248.357) | 24.835.700 | 24.835.700 |
| Phụ phí công suất (100 × 203.629) | 20.362.900 | 20.362.900 |
| **Lãi** | **21.790.950,50** | **21.791.003,99** (9,69% doanh thu) |
| Chênh | | +53,49 (làm tròn FIFO và làm tròn từng dòng của `Gross Profit`) |

**Đọc đúng ý nghĩa** (nguyên văn tinh thần `LUONG-TRON.md` mục 4): lãi thực = lãi dự kiến vì báo giá đã nhập đúng giả định tăng ca và xe thuê và thực hiện đúng bấy nhiêu. Phần được kiểm là **chuỗi chứng từ không làm lệch số**. Khi thực tế khác kế hoạch, "Chênh" lớn lên đúng bằng phần khác: minh họa trên đơn 80 tủ `PROJ-0002`, thêm 1 xe (3.000.000) và 8 giờ tăng ca (608.000) → lãi thực 12.016.800, chênh −3.608.000 (K7 mục 3 B2, "Giả định thêm sau B"). Làm lại một tủ rỗ sơn (phiếu `Material Issue` gắn `PROJ-0003`) làm lãi giảm đúng 1.487.543,91 (K7 mục 3 C).

**Đổi nghiệp vụ thì sửa ở đâu:**

| Muốn đổi | Sửa ở |
|---|---|
| Đơn giá giờ tăng ca (hiện 76.000, Giả định K8) | Desk → Activity Type "Tăng ca đơn hàng" (`03-anh-xa-doctype.md` hàng 15 nay là "Tăng ca xưởng"; K6 dùng "Tăng ca đơn hàng") |
| Thêm cột chi phí mới vào "Lãi đơn" | `apps/ckklt/ckklt/ckklt/report/lãi_đơn/lãi_đơn.py` rồi chạy `reload-doc` (K7 L4: không vào fixtures) |
| Vật tư khỏi tính hai lần | Nhóm "Bán thành phẩm" bỏ khỏi `Project`: hằng `NHOM_BAN_THANH_PHAM` trong `ckklt/kho.py` (ghi ở tài liệu `03-anh-xa-doctype.md` hàng 12; K2 `trien-khai.md` ghi file `kho.py` **đã xóa** ở K2 nên hàng này có thể lỗi thời — xem "Chỗ còn nghi") |

**Màn hình demo:** `giamdoc@` mở báo cáo "Lãi đơn", lọc Dự án `PROJ-0016` → doanh thu 224.784.000 … lãi thực 21.791.003,99 so dự kiến 21.790.950,50; `kinhdoanh@` mở thì bị chặn; `ketoan@` mở `PROJ-0002` thấy chênh −3.607.960 (B2).

[Slide: bảng 2 cột dự kiến / thực của `PROJ-0016` + dòng "chênh +53 đ — chuỗi chứng từ không làm lệch số"; ảnh báo cáo Lãi đơn.]

---

## 8.3 K2: kế hoạch → lệnh → phiếu công đoạn có trạm máy

**Nghiệp vụ.** Quản đốc lập kế hoạch sản xuất tuần (80% làm sẵn, 20% theo đơn), biết **đơn gấp còn thiếu bao nhiêu tủ** và **trạm còn trống bao nhiêu**, sinh lệnh sản xuất; tổ trưởng ghi số lượng từng công đoạn; thủ kho nhập kho thành phẩm. (Nguồn: K2 `trien-khai.md` mục 1.)

**DocType.** `Production Plan` (kế hoạch sản xuất) → `Work Order` (lệnh sản xuất) → `Job Card` (phiếu công đoạn: mỗi công đoạn × mỗi lô một phiếu, gắn `Workstation`); `BOM` (định mức, nay có `batch_size`); `Operation` (công đoạn); `Workstation` (trạm); `Stock Entry` (lĩnh vật tư `Material Transfer for Manufacture`, nhập kho `Manufacture`); `Downtime Entry` (giờ dừng máy); `Bin` (tồn kho).

**Đã cấu hình gì** (Nguồn: K2 `trien-khai.md` mục 2; Mã: `san_xuat.py`, `hooks.py`):

| Thành phần | Tên thật |
|---|---|
| Báo cáo (Script Report, code) | "CKKLT Tủ thiếu cho đơn" · "CKKLT Năng lực còn trống theo tuần" (thư mục `ckklt/ckklt/report/`) |
| Báo cáo (Report view lưu) | "CKKLT Việc ngày theo trạm" · "CKKLT Giao ca - việc dở" |
| Role | `CKKLT Tổ trưởng` + user mẫu `totruong@`; `Custom DocPerm` cho Job Card (đọc, sửa, nộp), Work Order |
| Notification | "CKKLT Kế hoạch sản xuất đã nộp" (→ Sales User, Stock User, Accounts User) |
| Property Setter | `Work Order.update_consumed_material_cost_in_project` mặc định 0 (vật tư không cộng thẳng vào `Project`, tránh tính hai lần) |
| Code | `LenhSanXuatMixin` trong `san_xuat.py` (~12 dòng), gắn bằng `extend_doctype_class` trong `hooks.py` |
| Cấu hình | `Operation.create_job_card_based_on_batch_size` = 1; lô theo ngày ở `BOM Operation.batch_size` (6N 18, 4N 10, 3N 7, 6V 4, 1T 3, 2K 11); `Workstation.working_hours` 391 phút/ca; `Manufacturing Settings` |

**Vì sao cần mã nhỏ** (K2 L2): ERPNext xếp lịch **mỗi** Job Card theo thời gian của **cả lệnh** dù thẻ chỉ làm một lô → lệnh 63 tủ 2K 6 lô bị xếp lùi đến 04/12. Mixin nhân giờ theo tỷ lệ lô rồi trả lại thời gian của lệnh. Sau sửa, tải hàn MIG đo 10.958 phút = số tính tay.

**Mức xây.** Có sẵn là chính (kế hoạch, lệnh, phiếu công đoạn, nhập kho đều của ERPNext); Cấu hình (Role, Notification, báo cáo lưu); Code (hai báo cáo + mixin).

**Số nghiệm thu** (Nguồn: K2 `trien-khai.md` mục 3, 52 mục, 51 khớp, 1 lệch có chủ ý):
- KB-1 đơn gấp 80 tủ: khả dụng 22, **thiếu 58**; dồn làm sẵn 40 tủ 6N, bớt 4 mẫu 40 tủ → còn thiếu 18; tải hàn MIG tăng 216,9 phút; giờ tăng ca cần 2,47; khả dụng hàn MIG 12 ngày = 13.716 phút.
- KB-2: lô 6N chia 6 thẻ × 18 + 1 thẻ × 2 mỗi công đoạn; nhập kho 19 khi mới xong 18 bị chặn (`OperationsNotCompleteError`); giá nhập kho 1.487.545 so giá thành BOM 1.487.544.
- Lệch có chủ ý: phôi lĩnh cả ngày thiết kế 1.165,5 kg (22,2 kg/tủ) so máy 1.185,1 kg (22,573 kg/tủ).
- **Đơn demo 100 tủ** (`LUONG-TRON.md` bước 15–19, 31–34, 44–47): `MFG-PP-2026-00047` sinh 3 lệnh (100 tủ, 100 thân, 600 cánh); 78 `Job Card` (24 + 36 + 18), mọi thẻ có trạm; lệnh tủ Completed.

**Đổi nghiệp vụ thì sửa ở đâu:**

| Muốn đổi | Sửa ở |
|---|---|
| Đổi số tủ mỗi lô (ví dụ 6N từ 18 lên 20) | Desk → BOM (tạo bản mới, Submit) → `BOM Operation.batch_size` |
| Đổi phút công đoạn / chi phí giờ máy | Desk → BOM / Workstation → bảng Workstation Cost, rồi **BOM Update Tool** (`03-anh-xa-doctype.md` hàng 1) |
| Cho tổ trưởng thêm quyền | Desk → Role Permission Manager (sinh `Custom DocPerm`) rồi export-fixtures |
| Đổi cách tính "năng lực còn trống" (hệ số 0,85, phút cố định/ngày) | `ckklt/ckklt/report/ckklt_năng_lực_còn_trống_theo_tuần/*.py` hoặc bộ lọc "phút cố định" trên báo cáo |

**Màn hình demo** (K2 `trien-khai.md` mục 4; `LUONG-TRON.md` mục 8): `quandoc@` mở Production Plan `MFG-PP-2026-00047` → 3 Work Order Completed; báo cáo "Năng lực còn trống theo tuần" Hàn MIG, 16–29/11, số tủ thiếu 18 → giờ tăng ca cần 2,47; `totruong@` mở một Job Card, bảng Time Logs chỉ có số lượng, không giờ; `kho@` thử nhập kho vượt số công đoạn xong → thấy lỗi.

**Cần nói trung thực:** mô hình "phiếu công đoạn chỉ ghi số lượng, không ghi giờ" (Lập chọn 09/12) nên giá nhập kho dùng **chi phí giờ trạm định mức**, nhờ thiết lập `Company.default_operating_cost_account` (K2 L7). Chỉ mẫu 6N chạy chuỗi lĩnh → ghi → nhập kho bằng máy; 4 mẫu còn lại cùng cơ chế nhưng **chưa chạy** (K2 L10).

[Slide: sơ đồ `Production Plan → Work Order → Job Card → Stock Entry`, kèm "78 phiếu công đoạn, mọi thẻ có trạm"; ảnh báo cáo Năng lực còn trống.]

---

## 8.4 K6: Frappe HR là app riêng, kiểm trần tăng ca, tăng ca vào lãi đơn

**Nghiệp vụ.** Tăng ca có trần pháp lý của xưởng: **4 giờ/ngày, 40 giờ/tháng, 200 giờ/năm**. Hành chính lập phiếu, giám đốc duyệt, máy chấm công cho giờ thực, giờ tăng ca của đơn phải vào chi phí đơn **một lần**, không tính hai lần. (Nguồn: K6 `trien-khai.md` mục 1.)

**DocType.** Của app `hrms` (Frappe HR, cài như một app riêng, cùng site): `Employee` (nhân viên), `Shift Type` (loại ca), `Employee Checkin` (lượt quét), `Attendance` (bản chấm công), `Shift Assignment` (phiếu tăng ca), `Overtime Type`, `Overtime Slip`, `Leave Application` (đơn nghỉ), `Payroll Entry` (kỳ lương), `Salary Slip` (phiếu lương). Của ERPNext: `Timesheet` (bảng chấm giờ), `Activity Type`, `Project`.

**Vì sao là app riêng.** Ở v16, "nhân sự – lương là app riêng `hrms`, không thuộc ERPNext" (Nguồn: báo cáo 3 sơ đồ mục 3.1). Cài `hrms` tag `v16.49.0`; bản 16.52.0 theo thiết kế đòi `frappe >= 16.50.0` còn site là 16.35.0 (K6 L1). Máy mới phải cài theo thứ tự `erpnext` → `hrms` → `ckklt` vì fixture trên DocType của `hrms` chỉ nhập được khi `hrms` đã có (K6 chỗ còn nghi 10).

**Đã cấu hình gì** (Nguồn: K6 `trien-khai.md` mục 2, 2.1; Mã: `fixtures/server_script.json`, `tang_ca.py`):

| Thành phần | Tên thật | Làm gì |
|---|---|---|
| Server Script (mã chạy ở máy chủ, cấu hình trên giao diện, nằm trong fixtures) | `CKKLT Trần tăng ca` (Shift Assignment, Before Save) · `CKKLT Tăng ca vào đơn` (Attendance, After Submit) · `CKKLT Đếm ngày có mặt` (Salary Slip, Before Validate) | Chặn quá trần · tạo `Timesheet` vào `Project` · đếm ngày công cho lương |
| Workflow | `CKKLT Duyệt tăng ca` (nháp → chờ giám đốc → đã duyệt; Duyệt và Trả lại do `HR Manager`) | `hanhchinh@` thử Duyệt bị chặn |
| Custom Field | `Shift Assignment.ckklt_gio_tang_ca_du_kien`, `ckklt_project`, `Employee.ckklt_tang_ca_dau_nam` (giờ cộng dồn 01/01), `Salary Slip.ckklt_ngay_co_mat`, `Salary Slip.ckklt_da_xuat_misa` | |
| Báo cáo | Query Report `CKKLT Tăng ca lũy kế` (giờ tháng, còn tháng, cộng dồn năm, còn năm, cảnh báo) | |
| Notification | `CKKLT Hợp đồng sắp hết hạn` (30 ngày), `CKKLT Sắp đến ngày nghỉ việc` (7 ngày) | |
| Mã Python | `apps/ckklt/ckklt/tang_ca.py` hàm `dat_gio_chuan` (móc vào `Overtime Slip.validate`): giờ chuẩn mỗi dòng = 8 | khớp bảng lương xưởng chia 8 giờ |
| Dữ liệu (script, không fixtures) | `Shift Type` Ca 1 / Ca 2 / "Ca 1 tăng ca", `Overtime Type` "Tăng ca ngày thường" (trần 4 giờ/ngày, hệ số 1,5), `Salary Component` ×4, `Salary Structure` "CKKLT Lương theo công", 11 `Employee` | |

Điều kiện chạy (K6 chỗ còn nghi 9): Server Script chỉ chạy khi bật `server_script_enabled` trong `common_site_config.json`; máy mới thiếu thì "trần tăng ca và H3 im lặng không chạy" (`dev/container/02-tao-site.sh` đã thêm dòng này).

**Mức xây.** Có sẵn (Frappe HR) + Thêm trường + Cấu hình (Server Script, Workflow, báo cáo) + một hàm Code nhỏ.

**Số nghiệm thu: 76/76** (K6 `trien-khai.md` mục 3):
- Thử vượt ngày: 5 giờ → bị chặn "vượt trần 4 giờ/ngày". Thử vượt năm: NV-014 cộng dồn 198 (minh họa) + 4 = 202 → chặn, báo "còn được thêm 2 giờ". Thử vượt tháng: 9 dòng × 4 giờ = 36, dòng 10 → 40 lưu được, dòng 11 → 44 bị chặn.
- Giờ thực từ máy chấm công (file 07:30 → 20:30 của 10 người): giờ làm 13, giờ chuẩn 9, giờ tăng ca thực **4,0** cả 10 người.
- Tăng ca vào đơn **một đường**: mỗi người một `Timesheet` 4 giờ × 76.000 = 304.000; 10 người **3.040.000** = chi phí của hồ sơ đơn; phiếu không ghi đơn thì `Attendance` có giờ tăng ca nhưng **không** sinh `Timesheet`.
- Bảng lương tháng 11: thực lĩnh NV-014 10.475.192; NV-022 10.293.400; NV-031 8.986.153,45 (máy giữ số lẻ, dung sai 1 đ).
- Trong luồng trọn đơn demo: 10 `Shift Assignment` `HR-SHA-26-12-00102…00111` → 20 lượt quét → 10 `Attendance` → 10 `Timesheet` `TS-2026-00023…00032` → `PROJ-0016`; chi phí 40 giờ × 76.000 = 3.040.000 (`LUONG-TRON.md` bước 37–42).

**Đổi nghiệp vụ thì sửa ở đâu:**

| Muốn đổi | Sửa ở |
|---|---|
| Trần ngày 4 giờ | Desk → Overtime Type "Tăng ca ngày thường" (và hằng số trong Server Script `CKKLT Trần tăng ca`) `[suy luận: số 4 cũng nằm trong script, cần mở script xem]` |
| Trần tháng 40 giờ / năm 200 giờ | Desk → Server Script → `CKKLT Trần tăng ca` |
| Đơn giá giờ tăng ca vào đơn | Desk → Activity Type "Tăng ca đơn hàng" (76.000, Giả định K8) |
| Ai được duyệt tăng ca | Desk → Workflow "CKKLT Duyệt tăng ca" |
| Giờ chuẩn 8 giờ | `tang_ca.py` (hằng `GIO_CHUAN_NGAY`) |

**Màn hình demo** (K6 mục 4): `hanhchinh@` lập phiếu tăng ca giờ **5** → hộp báo đỏ "vượt trần 4 giờ/ngày"; `giamdoc@` thấy nút **Duyệt tăng ca** / **Trả lại phiếu tăng ca** (hành chính không thấy nút Duyệt); báo cáo "CKKLT Tăng ca lũy kế" đến 30/11/2026; `Project` `PROJ-0016` chi phí 3.040.000.

[Slide: ba trần 4/40/200 + dòng "máy chặn khi lưu"; sơ đồ phiếu duyệt → chấm công → Timesheet → Project; ảnh hộp báo vượt trần.]

---

### 8.4b K6.C7–C8: bảng công tháng → bảng lương → phiếu lương, nối sang K9.C3

**Nghiệp vụ.** Cuối tháng hành chính tổng hợp ngày công từ chấm công + phép + tăng ca (C7), quản đốc xác nhận ngày quên quét, giám đốc duyệt; kế toán tính lương từng người, giám đốc kiểm **tổng** bảng lương rồi ký, phiếu lương gửi từng người, số liệu sang MISA (C8). Bảo hiểm: chỉ **khấu trừ** trên bảng lương; khai báo, nộp bảo hiểm nằm ngoài phạm vi. (Nguồn: `K6-nhan-su/thiet-ke.md` mục 2, C7, C8.) Quy tắc tính (K6 thiết kế C8 bước 1): lương theo công = lương tháng ÷ 26 × số ngày công; ăn ca 25.000 đ × số ngày làm; bảo hiểm người lao động 10,5%.

**DocType** (của `hrms`, trừ khi nói khác): `Attendance` (công ngày; "chốt công" = đã Submit), `Leave Application` (đơn nghỉ), `Payroll Entry` (bảng lương kỳ), `Overtime Slip` (phiếu tăng ca của kỳ), `Additional Salary` (khoản lương cộng thêm), `Salary Slip` (phiếu lương), `Salary Structure` / `Salary Structure Assignment` (cấu trúc lương và mức lương từng người), `Salary Component` (thành phần: Lương công, Ăn ca, Tiền tăng ca, Bảo hiểm NLĐ), `Payroll Settings`; báo cáo có sẵn `Monthly Attendance Sheet` (bảng công tháng) và `Salary Register` (sổ lương).

**Đã cấu hình gì** (K6 `trien-khai.md` mục 2, 2.1):

| Thành phần | Tên thật |
|---|---|
| Công thức lương | `Salary Structure` "CKKLT Lương theo công": Lương công = `round(base / 26 * payment_days)`; Ăn ca = `25000 * ckklt_ngay_co_mat`; Bảo hiểm = `round(base * 0.105)`; lương **không** theo Timesheet (`salary_slip_based_on_timesheet` = 0) để tăng ca không tính hai lần |
| Custom Field + Server Script | `Salary Slip.ckklt_ngay_co_mat`, Server Script `CKKLT Đếm ngày có mặt` (đếm `Attendance` Present của người trong kỳ) |
| Payroll Settings | lương theo chấm công, không tính ngày nghỉ vào ngày làm, bật tạo phiếu tăng ca khi chạy lương |
| Quyền | `Custom DocPerm` cho `Accounts Manager` trên `Payroll Entry`, `Overtime Slip`, `Salary Slip`, `Additional Salary` (đọc, sửa, tạo, Submit…); đọc `Employee`, `Attendance`, `Salary Structure`, `Salary Structure Assignment`; HR Manager sửa, Submit `Salary Slip` |
| Mã nhỏ | `apps/ckklt/ckklt/tang_ca.py` đặt giờ chuẩn mỗi dòng phiếu tăng ca = 8 |
| Kế toán | `Account` "Payroll Payable - CKKLT" đổi loại Payable chỉ để `Payroll Entry` cho Submit; sổ sách thật ở MISA (K6 L8) |
| Dữ liệu (script, không fixtures) | 11 `Employee`; 3 `Salary Structure Assignment` (NV-014 11.500.000; NV-022 10.920.000; NV-031 9.500.000) |

**Mức xây.** Có sẵn (toàn bộ `hrms`: chấm công, phép, bảng lương, phiếu lương, báo cáo) + Cấu hình (công thức lương, quyền, 1 Server Script) + một hàm Code nhỏ.

**Quy trình trên hệ thống** (K6 thiết kế C8 bước 4): kế toán tạo `Payroll Entry` kỳ 01–30/11 → bước Tạo phiếu tăng ca → Submit → Tạo phiếu lương hàng loạt; giám đốc kiểm tổng bằng `Salary Register` rồi Submit phiếu lương; Email / In từng phiếu.

**Số nghiệm thu — kịch bản B bảng công → lương tháng 11** (K6 `trien-khai.md` mục 3 B, tổng K6 76/76):
- Công tháng 11 (Present · nghỉ phép · giờ tăng ca): NV-014 (25, 0, 0) · NV-022 (25, 0, 4) · NV-031 (23, 2, 4). NV-031 quên quét 03/11: máy gộp thành `Absent` → hành chính **hủy** (docstatus 2, không xóa) rồi tạo `Attendance` Present có ghi chú ai xác nhận. `Monthly Attendance Sheet` (Present) 25 · 25 · 23.
- Bảng lương: `Payroll Entry` `HR-PRUN-2026-00001` → phiếu tăng ca `HR-OT-SLIP-00001/2` (chỉ NV-022, NV-031, không NV-014) → 3 phiếu lương `Sal Slip/NV-014/00001`, `…/NV-022/00001`, `…/NV-031/00001`.
- Khớp tính tay (từng thành phần, dung sai 1 đ): lương công 11.057.692 · 10.500.000 · 9.134.615; tiền tăng ca 0 · 315.000 · 274.038 (máy ra 274.038,45); ăn ca 625.000 · 625.000 · 575.000; bảo hiểm 1.207.500 · 1.146.600 · 997.500; **thực lĩnh 10.475.192 · 10.293.400 · 8.986.153** (máy 8.986.153,45); cộng 3 người 29.754.745 (máy 29.754.745,45).
- Kiểm lại một con số bằng phép tính đơn giản: NV-022 = 10.500.000 + 315.000 + 625.000 − 1.146.600 = 10.293.400 (đúng số trên).
- `giamdoc@` kiểm bằng `Salary Register`: 3 dòng, tổng thực lĩnh 29.754.745,45, rồi Submit 3 phiếu; `kinhdoanh@` đọc phiếu lương bị chặn.

**Chỗ nối sang K9.C3 (phần của Kim): báo cáo "CKKLT Xuất Excel cho MISA - Bảng lương"** (K9 `trien-khai.md` mục 2 C3, mục 3.1). Query Report trên `Salary Slip`, `Accounts Manager` mở; bộ lọc Từ ngày, Đến ngày, "Phiếu lương đã xuất"; **9 cột**: ngày hạch toán (= ngày cuối kỳ), số phiếu, mã nhân viên, họ tên, bộ phận, lương gộp, khấu trừ, thực lĩnh, diễn giải "Lương tháng M/YYYY - tên". Chống xuất trùng bằng `Salary Slip.ckklt_da_xuat_misa` (ô Date sửa được sau Submit, nằm ở fixtures K9/K6). **Nối hai khối:** K9 đọc đúng 3 phiếu K6 đã Submit: Σ lương gộp 33.106.345,45; Σ khấu trừ 3.351.600; Σ thực lĩnh 29.754.745,45 (đọc độc lập từ từng phiếu, 13/13 mục khớp; `k9_nghiem_thu_c3.py`). Kiểm phép cộng: 33.106.345,45 − 3.351.600 = 29.754.745,45. File mẫu: `docs/3-module/K9-dong-bo-misa/mau/bang-luong-thang-11.xlsx`. `kinhdoanh@` và `hanhchinh@` (HR User) mở báo cáo bị chặn.
Hai điều cần nói thẳng: (1) tài liệu K9 ghi MISA nhận bảng lương qua "Chứng từ NVK" là **Giả định G-K9-2**; file xuất **không** có cột tài khoản Nợ/Có, kế toán chọn khi lập chứng từ; (2) trong luồng trọn đơn demo, tăng ca tháng 12 đã vào `Attendance` và `Timesheet` nhưng **bảng lương tháng 12 chưa chạy**, nên Excel bảng lương chưa có dòng của đơn demo (`LUONG-TRON.md` mục 6, chỗ 4). Tiền tăng ca của lãi đơn lấy từ `Timesheet` (76.000 đ/giờ), không từ phiếu lương.

**Đổi nghiệp vụ thì sửa ở đâu:**

| Muốn đổi | Sửa ở |
|---|---|
| Mức lương một người | Desk → Salary Structure Assignment (tạo bản mới, giám đốc Submit) |
| Công thức lương công, ăn ca 25.000, bảo hiểm 10,5% | Desk → Salary Structure "CKKLT Lương theo công" / Salary Component |
| Ngày công đếm cho ăn ca | Desk → Server Script `CKKLT Đếm ngày có mặt` |
| Giờ chuẩn 8 giờ khi tính tiền tăng ca | `apps/ckklt/ckklt/tang_ca.py` (`GIO_CHUAN_NGAY`) |
| Thêm / đổi cột Excel cho MISA | Desk → Report "CKKLT Xuất Excel cho MISA - Bảng lương" → Edit (SQL) → `export-fixtures` |
| Làm tròn đồng tiền tăng ca | Chưa chốt (K6 L9): máy giữ 2 số lẻ, xuất MISA đúng số máy ra |

**Màn hình demo** (K6 mục 4; K9 mục 4): `hanhchinh@` mở `Monthly Attendance Sheet` tháng 11/2026 (NV-014 25; NV-022 25; NV-031 23 + 2 nghỉ phép); `ketoan@` mở `Payroll Entry` `HR-PRUN-2026-00001` rồi `Salary Slip` NV-022 → lương công 10.500.000, tiền tăng ca 315.000, ăn ca 625.000, bảo hiểm 1.146.600, thực lĩnh 10.293.400; `giamdoc@` mở `Salary Register` 01–30/11/2026 (3 dòng, 29.754.745,45); `ketoan@` mở "CKKLT Xuất Excel cho MISA - Bảng lương", Menu → Export → Excel.

**Chưa kiểm:** các nút trên form (Tạo phiếu tăng ca, Tạo phiếu lương); lương chỉ có 3 người (8 người còn lại chưa có cấu trúc lương vì không có nguồn); hủy công không tự hủy `Timesheet` (K6 chỗ còn nghi 8).

[Slide: sơ đồ "Attendance → Payroll Entry → Salary Slip → Excel MISA" và bảng 3 người × (lương công, tăng ca, ăn ca, bảo hiểm, thực lĩnh).]

---

## 8.5 K5: máy hỏng → báo cáo năng lực giảm

**Nghiệp vụ.** Máy chấn 30 tấn số 2 hỏng 12/11 lúc 14:10, giao lại 13/11 lúc 11:00. Cần: ghi hỏng, giao việc, ghi chi phí phụ tùng **không vốn hóa** (khấu hao chỉ ở MISA), và **số giờ dừng trừ vào năng lực** của trạm (để K2 hứa ngày giao đúng). (Nguồn: K5 `trien-khai.md` mục 1, 3 B.)

**DocType.** `Asset` (máy, 15 máy M01–M15, mỗi máy gắn một `Workstation`); `Asset Maintenance` (lịch bảo trì); `Asset Maintenance Log` (nhật ký); `Asset Repair` (yêu cầu sửa); `Purchase Invoice` (hóa đơn phụ tùng); `Downtime Entry` (giờ dừng máy); `Workstation` (trạm); `ToDo` (việc giao).

**Đã cấu hình gì** (K5 `trien-khai.md` mục 2, 2.1):

| Thành phần | Tên thật |
|---|---|
| Custom Field | `Asset.ckklt_tram` (Link tới `Workstation`) |
| Custom DocPerm | `Workstation` (Accounts Manager đọc, sửa), `Asset Repair` (Manufacturing User, Accounts User), `Asset` (Manufacturing User đọc) |
| Báo cáo (Query Report) | `CKKLT Sửa chữa theo máy` · `CKKLT Bảo trì định kỳ theo máy` (báo cáo chuẩn "Asset Maintenance" chỉ mở cho System Manager nên không dùng được) |
| Dữ liệu (script `k5_du_lieu.py`) | `Location`, `Item Group` "Máy sản xuất", `Asset Category` (**`non_depreciable_category` = 1**: không khấu hao), 9 `Item` loại máy, 15 `Asset`, 2 user bảo trì `baotri1@`, `baotri2@`, `Asset Maintenance Team`, 5 `Asset Maintenance` tuần |
| Không thêm | Role, Workflow, Property Setter, Notification, hook |

**Mức xây.** Có sẵn là chính + 1 Custom Field + Custom DocPerm + 2 Query Report. Không có mã Python mới.

**Số nghiệm thu: 56/56** (K5 mục 3):
- 15 `Asset`, tổng nguyên giá 6.543.400.000; 0 máy bật khấu hao; **0 dòng sổ cái** do `Asset`.
- Bảo trì thứ Bảy 07/11: 5 máy, `baotri1@` hoàn thành 5 log, hạn kế tiếp 14/11 (= 07/11 + 7), log mới tự sinh.
- Máy hỏng `ACC-ASR-2026-00001`: máy tự sang "Out of Order"; giờ dừng liền (ô `downtime`) **20,83 giờ**; hóa đơn phụ tùng `ACC-PINV-2026-00010` 3.200.000 vào `repair_cost`, `capitalize_repair_cost` = 0, nguyên giá máy giữ 450.000.000.
- **Nối sang K2:** `Downtime Entry` `DT-00001` (470 phút) + `DT-00002` (210 phút) = **680 phút**. Báo cáo năng lực trạm Chấn tuần 46: Khả dụng = 6 ngày × 3 máy × 654 phút = 11.772; Dừng máy 680; khả dụng còn lại 11.092; năng lực giảm = 680 ÷ 11.772 = **5,78%**; quy ra tủ 6N ở chấn = 680 ÷ 24 = 28,3 tủ. (Phép chia ghi theo K5 mục 3; thiết kế cũ ghi 15.660 / 4,34% đã tính lại, K5 L3.)

**Đổi nghiệp vụ thì sửa ở đâu:**

| Muốn đổi | Sửa ở |
|---|---|
| Thêm lịch bảo trì tuần cho máy khác | Desk → Asset Maintenance (tạo mới) — "Chờ SX8 thật của bảo trì", chưa bịa lịch cho cắt, hàn, phosphat, sơn, lò (K5 mục 6) |
| Đổi chu kỳ (tuần → tháng) | Desk → Asset Maintenance → trường chu kỳ (Weekly) |
| Ai được tạo / nộp yêu cầu sửa | Desk → Role Permission Manager → `Asset Repair` |
| Đổi cách trừ giờ dừng vào năng lực | báo cáo K2 "Năng lực còn trống theo tuần" (cột "Dừng máy" đọc `Downtime Entry`) |

**Hai điều cần nói thẳng:** (1) hệ thống hiện **nhập giờ dừng ở hai nơi** (`Asset Repair.downtime` và `Downtime Entry`); hook tự sinh `Downtime Entry` khi nộp yêu cầu sửa được "đề xuất hoãn" (K5 mục 6, Đ5); (2) vì `baotri1@` không có quyền đọc `Purchase Invoice`, **kế toán** (không phải thợ bảo trì) chọn hóa đơn vào yêu cầu sửa (K5 L2).

**Màn hình demo** (K5 mục 4): `quandoc@` mở `Asset Repair` `ACC-ASR-2026-00001` → Downtime 20.83 Hrs, hóa đơn 3.200.000, Completed; báo cáo "CKKLT Năng lực còn trống theo tuần", Chấn CNC, 09–15/11/2026 → Khả dụng 11.772, **Dừng máy 680**.

[Slide: dòng thời gian 14:10 12/11 → 11:00 13/11; ba số 680 phút · 5,78% · 28,3 tủ; ảnh báo cáo năng lực.]

---

## 8.6 K9: xuất Excel đúng mẫu MISA, chống xuất trùng

**Nghiệp vụ.** Giữ MISA làm sổ sách, thuế, hóa đơn điện tử (pháp lý). ERPNext phải xuất ra Excel để kế toán **nhập vào MISA không gõ lại**, và **không xuất trùng** (MISA nhập chứng từ chỉ ở dạng "Thêm mới", chưa hỗ trợ cập nhật / ghi đè nên chống trùng phải làm ở phía ERPNext). (Nguồn: K9 `trien-khai.md` mục 6.1: "MISA không chặn nhập trùng (chỉ 'Thêm mới')".)

**DocType.** `Sales Invoice` (hóa đơn bán), `Stock Entry` (xuất vật tư), `Purchase Invoice` (hóa đơn mua), `Salary Slip` (phiếu lương), `Item`, `Customer`, `Supplier` (mã MISA); báo cáo (Query Report).

**Đã cấu hình gì** (K9 `trien-khai.md` mục 2, 2.1, 6.3):

| Thành phần | Tên thật |
|---|---|
| Query Report (4) | `CKKLT Xuất vật tư tháng cho MISA` · `CKKLT Xuất Excel cho MISA - Hóa đơn bán` · `CKKLT Xuất Excel cho MISA - Hóa đơn mua` · `CKKLT Xuất Excel cho MISA - Bảng lương` |
| Custom Field chống trùng | `Stock Entry.ckklt_da_xuat_misa`, `Purchase Invoice.ckklt_da_xuat_misa`, `Salary Slip.ckklt_da_xuat_misa` (kiểu Date, sửa được sau Submit); `Sales Invoice.ckklt_so_hoa_don_misa`, `ckklt_ngay_hoa_don_misa` |
| Custom Field mã MISA | `Item.ckklt_ma_misa` (dùng lại), `Customer.ckklt_ma_misa`, `Supplier.ckklt_ma_misa` |
| Custom DocPerm | bật quyền xuất (`export`) trên `Sales Invoice`, `Purchase Invoice`, `Stock Entry` cho Accounts User / Manager; thêm `write`, `submit` cho Accounts User trên `Stock Entry` để điền ô sau Submit |
| Mã Python | **không có**; mọi logic là SQL trong báo cáo |

**Chống xuất trùng hoạt động thế nào.** Báo cáo mặc định chỉ liệt kê chứng từ có ô "đã xuất" **trống**. Kế toán xuất Excel, nhập vào MISA, rồi điền ngày vào ô → lần mở báo cáo sau chứng từ đó **biến mất** khỏi danh sách; chọn "Gồm cả …đã xuất" thì hiện lại. Với hóa đơn bán thì ô là số + ngày hóa đơn MISA. (K9 mục 1.)

**Mức xây.** Thêm trường + Cấu hình (Custom DocPerm) + Code (SQL của báo cáo).

**Số nghiệm thu** (đo thật):
- Đơn demo `PROJ-0016` trong luồng trọn (`LUONG-TRON.md` bước 81–96, 16/16): hóa đơn bán `ACC-SINV-2026-00008` ra 2 dòng (tủ + phụ phí), Σ thành tiền **224.784.000** = `net_total`, Σ thuế GTGT **22.478.400**; sau khi điền số hóa đơn MISA báo cáo hết dòng; xuất vật tư 14 dòng nguyên vật liệu Σ **105.555.370** (≈ 100 tủ × vật tư 1.055.554 = 105.555.400, lệch 30 đ), **không** có thân/cánh; hóa đơn mua 13 dòng Σ **40.533.088**, cước xe thuê xếp "Không qua kho".
- Nghiệm thu từng khối: `k9_nghiem_thu.py` **46/46** buổi sáng 10/12, **58/58** sau khi sửa khớp mẫu MISA chiều 10/12; `k9_nghiem_thu_c3.py` (bảng lương) **13/13**; `luong_tron.py k9` 16/16 (K9 mục 3, 6.3).
- Một lỗi thật bắt được nhờ so với số độc lập: báo cáo xuất vật tư đã **đếm hai lần thép** vì phiếu lĩnh lệnh tủ chứa cả thân, cánh (bán thành phẩm): ra 216.907.598 đ thay vì 105.555.370 đ. Sửa một điều kiện SQL (bỏ nhóm "Bán thành phẩm") (`LUONG-TRON.md` mục 5 dòng 1; K9 L5).

**Cần nói đúng về MISA** (K9 mục 6, tra nguồn 10/12): theo trang trợ giúp **MISA SME 2026** có nhập chứng từ từ Excel, gồm "Hóa đơn bán hàng", "Mua hàng qua kho", "Mua hàng không qua kho", "Xuất kho", "Chứng từ NVK"; bảng lương không có mẫu riêng nên đi qua "Chứng từ NVK" (Giả định G-K9-2). **Chưa thử nhập vào MISA thật, chưa có tệp mẫu thật**; tên cột là Giả định G-K9-1; mã MISA trong dữ liệu là mã thử (`MS-…`, `KH-…`, `NCC-…`, Giả định G-K9-3).

**Đổi nghiệp vụ thì sửa ở đâu:**

| Muốn đổi | Sửa ở |
|---|---|
| Đổi tên / thứ tự cột Excel cho khớp MISA thật | Desk → Report → mở báo cáo → Edit (SQL) → `export-fixtures` (`03-anh-xa-doctype.md` hàng 18) |
| Ghi mã MISA thật | Trường `Mã MISA` trên `Item` / `Customer` / `Supplier` |
| Mua hàng qua kho / không qua kho | Bộ lọc "Hình thức mua" của báo cáo hóa đơn mua (mỗi file một loại) |

**Màn hình demo** (`LUONG-TRON.md` mục 8, 14–16): `ketoan@` mở "CKKLT Xuất Excel cho MISA - Hóa đơn bán", kỳ 07–10/12, rồi Menu → Export → Excel → 2 dòng; điền số hóa đơn MISA → báo cáo hết dòng. File mẫu: `docs/3-module/K9-dong-bo-misa/mau/luong-tron-hoa-don-ban.xlsx`.

[Slide: luồng "ERPNext → Excel → nhập MISA → điền ô đã xuất → báo cáo hết dòng"; ảnh báo cáo + file Excel mở ra.]

---

## 8.7 K8: ba Workspace theo nhịp họp, mỗi vai trò thấy bộ báo cáo khác

**Nghiệp vụ.** Giám đốc, kế toán, quản đốc họp theo nhịp **tuần – tháng – quý**; mỗi cuộc họp cần đúng bộ số và đúng quyền xem. K8 **chỉ đọc**: không thêm trường, không ghi chứng từ. (Nguồn: K8 `trien-khai.md` đầu file.)

**DocType / thành phần của Frappe.** `Workspace` (khu làm việc — trang gom đường dẫn báo cáo), `Number Card` (thẻ số), `Dashboard`, `Dashboard Chart`, `Report` (loại Custom Report: báo cáo có sẵn của ERPNext lưu lại với bộ lọc sẵn).

**Đã cấu hình gì** (K8 mục 2, 2.1):

| Workspace | Gồm | Ai thấy (đo thật) |
|---|---|---|
| **CKKLT Họp tuần** | 7 liên kết: công nợ khách theo tuổi nợ + tóm tắt, công nợ NCC theo tuổi nợ + tóm tắt, số dư công nợ khách / NCC theo kỳ, sổ thanh toán (`payment_ledger`) | Accounts User / Manager / giám đốc; kinh doanh, quản đốc, thủ kho **không** thấy |
| **CKKLT Họp tháng** | 5 thẻ số (khách còn nợ, nợ nhà cung cấp, tiền thu trong tháng, tiền chi trong tháng, giá trị hàng tồn) + 5 liên kết (Tiền mặt thu chi theo kỳ, tồn kho…) + Dashboard "CKKLT Tháng" | Kế toán, giám đốc; thủ kho không thấy |
| **CKKLT Tổng kết quý** | 5 thẻ (doanh thu bán trong quý, số đơn bán trong quý, lệnh sản xuất đang chạy, yêu cầu bảo hành đang mở, chi phí sửa máy trong quý) + 24 liên kết gom báo cáo K1–K7 và K8 | Giám đốc thấy đủ 24; quản đốc thấy 14 (đúng báo cáo của vai quản đốc); thêm mua hàng, kinh doanh trưởng |

Tổng cấu hình (K8 mục 2.1): 12 báo cáo (10 Custom Report, 1 Query Report `CKKLT NCC giao trễ`, 1 Report Builder `CKKLT Bảo hành`) · 10 Number Card · 2 Dashboard Chart · 2 Dashboard · 3 Workspace · 1 dòng Custom DocPerm (`Warranty Claim` cho `Sales Manager`).

**Cùng một nguồn số.** Thẻ số **không** có số riêng: mỗi thẻ đọc tổng từ chứng từ (thẻ doanh thu quý đọc `Sales Invoice`, không phải `Sales Order`), và được nghiệm thu bằng một phép cộng độc lập từ `GL Entry`, hóa đơn, phiếu thu… (K8 mục 1; `LUONG-TRON.md` bước 70–80).

**Mức xây.** Cấu hình (không viết mã Python) + 1 Query Report SQL.

**Số nghiệm thu: 65/65** (K8 mục 3). Ví dụ họp tuần 23/11: Đại lý E còn nợ **92.163.456** (= 42.710.976 + 49.452.480, cộng tay hai hóa đơn); Trường THPT B 154.539.000; Bệnh viện D −59.342.976 (cọc chưa trừ vào hóa đơn); tổng phải trả 36.400.420. Họp tháng (09/12): khách còn nợ 230.630.400 · nợ NCC 51.900.420 · thu tháng 401.801.400 · giá trị tồn 1.512.781.414. Trong luồng trọn đơn demo (10/12): số đơn bán trong quý 15; doanh thu quý **913.880.160** gồm hóa đơn của đơn demo; lệnh sản xuất đang chạy 16 (3 lệnh của đơn demo đã Completed nên không tính); công nợ Bệnh viện D 138.466.944 (nợ 70% của Đơn 3 cũ) — hóa đơn của đơn demo đã thu đủ nên không góp nợ (`LUONG-TRON.md` bước 70–80).
(Hai lần chạy cho hai số quý khác nhau — 14 đơn / 689.096.160 ngày 09/12 và 15 đơn / 913.880.160 ngày 10/12 — vì giữa hai ngày đã thêm đơn demo; mốc "quý này" tính theo ngày xem, K8 chỗ còn nghi 8.)

**Đổi nghiệp vụ thì sửa ở đâu:**

| Muốn đổi | Sửa ở |
|---|---|
| Thêm một báo cáo vào cuộc họp tuần | Desk → Workspace "CKKLT Họp tuần" → Edit → thêm Link |
| Ai thấy Workspace nào | Desk → Workspace → mục vai trò (Roles); thẻ số/Dashboard còn tuân theo quyền đọc DocType của từng người (K8 chỗ còn nghi 7) |
| Đổi mốc tuổi nợ (30-60-90-120) | Desk → báo cáo lưu sẵn "CKKLT Công nợ khách theo tuổi nợ" → bộ lọc lưu |
| Thêm thẻ số mới | Desk → Number Card → chọn DocType + hàm (Count / Sum) + bộ lọc |

**Hạn chế đã thừa nhận** (K8 mục 1 chỗ còn nghi): báo cáo dòng tiền có sẵn `cash_flow` cho số sai nghĩa (−166.125.084 trong khi tiền mặt thật −18.059.404) nên thay bằng sổ cái lọc tài khoản tiền mặt; tiền mặt cuối tháng ra âm vì chưa nhập số dư đầu kỳ từ MISA (việc của kế toán, chưa làm). Lương, bảo hiểm chưa trả, nhân sự, VAT quý giữ "Trình bày", không dựng. Workspace phải để **trống module** vì gắn module "CKKLT" thì mọi user mẫu bị 403 (K8 L7).

**Màn hình demo** (K8 mục 4; `LUONG-TRON.md` mục 8): `ketoan@` mở "CKKLT Họp tuần" (7 ô liên kết) → "Khách nợ theo tuổi nợ", Report Date = 23/11/2026; `giamdoc@` mở "CKKLT Tổng kết quý" → 5 thẻ số + 24 liên kết; `kinhdoanh@` mở thanh bên: **không** có "Họp tuần", "Họp tháng", mở thử báo cáo công nợ bị báo không có quyền.

[Slide: ba cột tuần / tháng / quý — mỗi cột ai thấy + 1 con số; ảnh ba Workspace ở ba user.]

---

## 8.8 K10 (RAG): kiến trúc

### RAG là gì, từ đầu

**RAG** (Retrieval-Augmented Generation — sinh câu trả lời có tăng cường truy hồi): trước khi mô hình ngôn ngữ lớn (LLM, ví dụ Gemini của Google) trả lời, hệ thống **tự tìm các đoạn tài liệu liên quan nhất, đưa vào ngữ cảnh và yêu cầu mô hình chỉ trả lời dựa trên đó** (Nguồn: `rag/HUONG-DAN.md` mục 2, trích giáo trình HTTTDN mục 10.4.1). Lý do: mô hình tự trả lời có thể **bịa** (hallucination); ép nó chỉ dùng đoạn tài liệu và nêu nguồn thì thợ kiểm lại được.

Ví dụ ở xưởng: thợ hỏi "Hàn MIG cần trang bị bảo hộ gì?" → hệ thống tìm đoạn trong QCVN hàn điện → mô hình trả lời kèm "nguồn `ATLD_Han_QCVN-03-2011.pdf`, trang …" (`HUONG-DAN.md` mục 1).

Hai giai đoạn (giáo trình 10.4.2–10.4.3, qua `HUONG-DAN.md` mục 2, 3):

```
NẠP (khi thêm / sửa tài liệu)
  tệp (PDF, Word) → trích chữ theo trang → chia đoạn → embedding (đổi thành vector) → lưu kho đoạn
TRUY VẤN (mỗi câu hỏi)
  câu hỏi + vai trò người hỏi → embedding câu hỏi → lọc đoạn theo vai trò → tìm đoạn gần nghĩa nhất
  → ghép vào prompt → LLM → trả lời + nguồn
```

Giải nghĩa các từ: **chia đoạn (chunking)** = cắt tài liệu thành các đoạn ngắn (ở đây 200 từ, chồng lấn 40 từ). **Embedding / vector** = biến một đoạn chữ thành một dãy số (ở đây 768 số) sao cho đoạn **gần nghĩa** thì dãy số **gần nhau**. **Cosine** = cách đo độ gần của hai dãy số. **Truy hồi (retrieval)** = chọn k đoạn gần nhất với câu hỏi. **Xếp hạng lại (re-ranking)** = bước thứ hai chấm lại các đoạn đã chọn. **Prompt** = lời nhắn gửi mô hình.

### Đối chiếu sơ đồ RAG chuẩn

(Nguồn: `docs/3-module/K10-tai-lieu-rag/thiet-ke.md` mục 7, giáo trình mục 10.4.2–10.4.3 trang 63–64, Hình 10.3, 10.4. Hình 10.4 **không vẽ** xếp hạng lại; chữ mục 10.4.3 mới nhắc.)

| Khối trong sơ đồ RAG chuẩn | Có / không | Nằm ở file nào | Lý do (nguồn) |
|---|---|---|---|
| Thu nạp kèm siêu dữ liệu (vai trò được xem, khâu, ngày ban hành) | **Có** | DocType `Tai Lieu Xuong`; `apps/ckklt/ckklt/rag_nap.py` | Siêu dữ liệu quyền là yêu cầu cứng |
| Làm sạch | **Một phần** | `rag/rag_core/trich.py` | Chỉ trích chữ và báo trang rỗng; không bỏ đầu trang / số trang, không OCR |
| Chia đoạn | **Có** | `rag/rag_core/chia_doan.py` (200 từ, chồng 40; SOP chia theo mục) | Chốt sau phân tích 6 câu lệch nguồn |
| Mô hình embedding | **Có** | `rag/rag_core/gemini.py` (`gemini-embedding-001`, 768 chiều) | `rag/QUYET-DINH.md` |
| Vector + siêu dữ liệu trong CSDL vector | **Một phần** | `Doan Tai Lieu.vector_json`; cosine ở `truy_hoi.py`; ma trận trong cache Redis (`rag_api._doc_kho_doan`) | Không dùng CSDL vector thật: 648 đoạn, so bằng numpy chỉ vài mili giây |
| Vector hóa câu hỏi bằng đúng model đã nạp | **Có** | `truy_hoi.py` (`vector_cau_hoi`) | Theo 10.4.3 |
| Lọc quyền trước khi truy hồi | **Có** (ngoài sơ đồ chuẩn) | `truy_hoi.loc_theo_vai_tro`; `rag_api._doc_kho_doan` (lọc lần hai) | Đoạn ngoài quyền không bao giờ đến tay mô hình |
| Truy hồi k đoạn gần nghĩa | **Có** | `truy_hoi.py`: lấy 20 đoạn theo cosine | Theo 10.4.3 |
| Tìm kiếm lai (từ khóa + ngữ nghĩa) | **Không** | — | Hai câu truy hồi còn sai có đoạn đúng đã nằm trong 20 ứng viên đầu (hạng 8 và 9) nên không phải kiểu "ngữ nghĩa bỏ lỡ từ khóa"; thêm BM25 là thêm một thành phần phải bảo trì. Hướng phát triển |
| Xếp hạng lại | **Có từ 11/12** | `truy_hoi.py` (`xep_hang_lai`, `chon_sau_xep_hang`); dùng chung máy và ERPNext | Sửa lỗi câu 117; lỗi / hết hạn mức thì lùi về thứ tự cosine. Xem 8.10: **không** làm tổng điểm tăng |
| Ghép prompt + chỉ dẫn hệ thống | **Có** | `rag_core/hoi.py` (`SYSTEM_PROMPT`: chỉ trả lời theo đoạn, "KHÔNG TÌM THẤY" khi không có) | 10.4.4 |
| LLM sinh câu trả lời kèm trích dẫn nguồn | **Có** | `rag_core/hoi.py`; `rag_api.hoi_tai_lieu` | 10.4.3 |
| Đánh giá trên bộ câu hỏi kiểm định | **Có** | `rag/danh_gia/` (122 câu) | 10.4.5 |
| Mở rộng câu hỏi (Query Augmentation) | **Không** | — | Xem 8.10 |

Đường đi của một câu hỏi trong ERPNext (K10 `thiet-ke.md` mục 3, C4): người dùng mở trang **Tra cứu tài liệu xưởng** (Page `tra-cuu-tai-lieu`) → API `ckklt.rag_api.hoi_tai_lieu` → lọc đoạn theo vai trò → truy hồi → xếp hạng lại → Gemini → trả lời + nguồn; bấm tên nguồn mở tệp qua `ckklt.rag_api.tai_tep` (có kiểm quyền). Không có thông tin thì trả "KHÔNG TÌM THẤY".

Ba quyết định thiết kế nền (`HUONG-DAN.md` mục 3): (1) không dùng CSDL vector riêng; (2) lọc quyền **trước** truy hồi, không lọc sau khi mô hình đã đọc; (3) thư viện tối thiểu, không LangChain/LlamaIndex (vì mã chạy trong môi trường Python của ERPNext, phụ thuộc nặng dễ xung đột). Gọi Gemini bằng `requests` thay SDK vì SDK làm lệch `google-auth` mà Frappe ghim (K10 L3).

[Slide: sơ đồ nạp/truy vấn; bảng "khối chuẩn → có/không" rút gọn 5 dòng đáng nói (lọc quyền, xếp hạng lại, tìm kiếm lai, mở rộng câu hỏi, CSDL vector).]

---

## 8.9 K10: dữ liệu và quyền

**Số tài liệu, số đoạn** (Nguồn: `rag/THAY-DOI-2026-12-10.md` mục 11.1, 11.9; K10 `trien-khai.md` mục 7.4):
- **648 đoạn** trong kho cục bộ (sau khi giảm từ 1.035 bằng cách chỉ nhúng các trang cần; mục tiêu ≤ 500 chưa đạt). Tối 10/12 21:15–21:27: **44/44 tài liệu chữ nạp xong, 648 đoạn** trong DocType `Doan Tai Lieu` (số bản ghi `Tai Lieu Xuong` ghi 45 lúc 17:25, trong đó có 1 ảnh).
- Thành phần tài liệu (bộ đầu, `trien-khai.md` mục 1): 3 QCVN · 10 SOP · 3 SDS (phiếu an toàn hóa chất: tẩy dầu, phosphat, bột sơn) · 3 manual (chấn, cắt, hàn MIG) · bản vẽ + thông số. Sau đó bổ sung văn bản pháp quy (Bộ luật Lao động, Luật ATVSLĐ, NĐ 39, NĐ 44, TT 25, TT 36…) theo kịch bản câu hỏi (`rag/danh_gia/KICH-BAN-CAU-HOI.md`: "có câu hỏi trước rồi mới đi tìm tài liệu"). Thiếu: manual đột CNC; SDS bột sơn là polyester, SDS tẩy dầu tiếng Pháp 2015 (ghi ở `ghi_chu`).
- **Nguồn thật và giả định**: văn bản pháp quy, SDS, manual là bản gốc tải về; SOP, thông số, bảng lỗi là **giả định** của nhóm (cột `nguon` ghi "Giả định — nhóm soạn"); manual và hóa chất là bản "tương đương", không phải thứ xưởng thật dùng (K10 `thiet-ke.md` mục 6). Khi đối chiếu văn bản gốc đã sửa sai ngày của QCVN 07 và QCVN 09 trong danh mục cũ (`trien-khai.md` mục 1).

**Quyền và lọc vai trò trước truy hồi.**
- Mỗi tài liệu có cột `vai_tro_duoc_xem` = tên vai trò **thật** trên site (cách nhau `;`) hoặc `Tat ca`. Dùng `Manufacturing Manager` (quản đốc), `CKKLT Tổ trưởng`, `Manufacturing User`; xưởng chưa có vai trò "thợ chấn / thợ đột" riêng (K10 L2, việc "tách vai trò" chưa làm). `Tai Lieu Xuong.validate` chặn tên vai trò không tồn tại.
- Lọc **trước** truy hồi: đo trên bộ 526 đoạn (sáng 10/12): `Sales User` 170 đoạn (ATLĐ chung, SDS, SOP chung), `Manufacturing User` 517, `CKKLT Tổ trưởng` 526 (K10 mục 1). Khi chạy thật 274 đoạn, `Sales User` còn 166 đoạn (`THAY-DOI` mục 11.5).
- Quyền DocType: `Tai Lieu Xuong`, `Doan Tai Lieu` **không còn vai trò All**; `kinhdoanh@`, `totruong@` đọc trực tiếp hai DocType này = **403**; `quandoc@` đọc `Tai Lieu Xuong` = 200, `Doan Tai Lieu` = 403. Người dùng chỉ đi qua hai hàm API có kiểm quyền (`hoi_tai_lieu`, `tai_tep`).
- Mở tệp nguồn theo quyền: `totruong@` mở manual chấn = 200; `kinhdoanh@` mở manual chấn = **403**; `kinhdoanh@` mở SDS dạng `Tat ca` = 200; khách chưa đăng nhập = 403 (K10 mục 1, 3).
- Khóa Gemini không lộ: chỉ ở `site_config.json` hoặc `rag/.env` (gitignore); thiếu khóa thì báo "Chưa cấu hình khóa Gemini…"; khóa đi trong header chứ không nằm ở URL (K10 mục 1). *(Báo cáo này không ghi khóa.)*

**Nạp chạy nền trong ERPNext.** (Nguồn: K10 `trien-khai.md` mục 7.1; `HUONG-DAN.md` mục 9.) Lưu hoặc sửa một bản ghi `Tai Lieu Xuong` (đổi tệp, trang nạp, vai trò…) → `ckklt.rag_nap.yeu_cau_nap` → `frappe.enqueue` (hàng đợi `long`) → trích chữ + chia đoạn → vector lấy từ **bộ đệm** `Doan Tai Lieu.khoa_cache` (đoạn không đổi thì **không gọi Gemini lại**), thiếu mới gọi → chỉ khi đủ vector mới ghi `Doan Tai Lieu`, xóa cache Redis, báo trạng thái Xong. Hết hạn mức Gemini giữa chừng → trạng thái Lỗi, **đoạn cũ còn nguyên**; từ 11/12 ghi bộ đệm sau từng lô 20 đoạn nên không mất vector đã nhúng. Kiểm: bỏ 1 trang khỏi `trang_nap` của SH-12010 → 19 → 16 đoạn, "16 đoạn: 0 gọi Gemini, 16 lấy từ bộ đệm"; nạp lại SH-12010 chỉ gọi Gemini cho 3 đoạn mới.

**DocType là nguồn chuẩn.** `Tai Lieu Xuong` (danh mục tài liệu: tệp, loại, khâu, vai trò được xem, trạng thái nạp…) và `Doan Tai Lieu` (từng đoạn: văn bản, vector, trang) là **DocType của app `ckklt`** (không qua fixtures). Tệp `kho_doan.json` và `rag_core.nap` chạy tay chỉ còn để chấm điểm ngoài hệ thống (`HUONG-DAN.md` mục 9). Cũng nhờ đó, K10 đúng với nguyên tắc ⑦: dữ liệu tài liệu **một chỗ**, hệ thống tự cập nhật khi tài liệu đổi.

**Cache Redis.** Ma trận vector giữ trong cache Redis của Frappe (`rag_api._doc_kho_doan`), chỉ dựng lại khi `Doan Tai Lieu` / `Tai Lieu Xuong` đổi. Đo trong bench, 274 đoạn: lần 1 **1,054 giây**, lần 2 **0,002 giây**, lần 3 **0,001 giây** (K10 mục 7.3). Chưa đo hai lần hỏi REST liên tiếp.

**MariaDB có kiểu `VECTOR`** (kiểm 10/12): MariaDB 11.8.10 trong container có `VECTOR(3)`, `VECTOR INDEX`, `VEC_DISTANCE_COSINE` chạy được. Chưa dùng; Frappe Cloud dùng bản MariaDB nào thì **chưa kiểm** (K10 mục 7.5).

[Slide: ảnh trang "Tra cứu tài liệu xưởng"; bảng quyền 3 vai trò × 3 hành động (hỏi, mở tệp, đọc DocType) với 403/200.]

---

## 8.10 K10: đánh giá trung thực

**Cách chấm** (`rag/danh_gia/cham.py`, `THAY-DOI-2026-12-10.md` mục 4): bộ **122 câu** (106 câu có thông tin, 12 câu không có trong tài liệu phải từ chối, 4 câu hỏi ngoài quyền). Mỗi câu có trích nguyên văn đúng trang (kiểm máy `kiem_dap_an.py`: **0 lỗi**). Bốn thước đo theo giáo trình 10.4.5: truy hồi đúng (đúng tài liệu **và** đúng trang nằm trong k đoạn), có căn cứ (có trích dẫn và mọi trích dẫn nằm trong đoạn đã truy hồi), chính xác (chứa từ khóa đáp án — "thước thô", câu sai phải đọc lại), từ chối đúng / chặn ngoài quyền.

**Kết quả — số mới nhất** (Nguồn: `trien-khai.md` mục 8.3, chạy 11/12 trên kho đủ 648 đoạn; chạy thật bằng Gemini):

| Lần | Truy hồi đúng | Có căn cứ | Chính xác | Từ chối | Chặn ngoài quyền | Giây/câu (trung vị) |
|---|---|---|---|---|---|---|
| 10/12 `sau` (mã cũ) | 104/106 | 105/106 | 104/106 | 12/12 | 4/4 | không đo |
| 11/12 `truoc-rerank` (tắt xếp hạng lại) | 104/106 | 106/106 | 105/106 | 12/12 | 4/4 | 3,4 (2,0) |
| 11/12 `rerank` (tối đa 3 đoạn/tài liệu) | 105/106 | 105/106 | 105/106 | 12/12 | 4/4 | 9,1 (4,2) |
| 11/12 `rerank-trang` (**bản đang dùng**) | **106/106** | 103/106 | 105/106 | **12/12** | **4/4** | 9,7 (3,9) |

Đạt trọn câu (đủ các tiêu chí liên quan): `truoc-rerank` **120/122** · `rerank` 120/122 · **`rerank-trang` 119/122** (121/122 câu có xếp hạng lại, 1 câu lùi về cosine vì Gemini báo quá tải 503). Nghiệm thu ERPNext 11/12 tối: **23/23 đạt** (quyền, mở tệp, hỏi có nguồn, chặn ngoài quyền, nạp lại chỉ gọi Gemini cho đoạn đổi).

**Điều phải nói thẳng — xếp hạng lại không làm chính xác hơn.** Tổng điểm đi từ 120 xuống 119 trên 122 câu; chênh 1–2 câu **nằm trong dao động của mô hình** (mỗi lượt hỏng những câu khác nhau; câu 21 hỏi lại 3 lần đều đạt). Nguyên văn kết luận của tài liệu: *"không được nói xếp hạng lại làm hệ thống chính xác hơn"*. Chỉ nói được: nó **sửa đúng hai câu truy hồi sai đã biết** (22 và 117); đổi lại mỗi câu tốn thêm một lượt gọi Gemini và **chậm hơn khoảng 2 giây** (trung vị 2,0 → ~4 giây: `truoc-rerank` 2,0; `rerank` 4,2; `rerank-trang` 3,9). Nếu slide cần một câu: "Xếp hạng lại sửa được các câu truy hồi sai đã biết nhưng tổng điểm không tăng; đánh đổi là chậm gấp đôi."

**Ba câu sai về cách tin cậy** (trích `trien-khai.md` mục 8.2): câu 22, 30, 107 ban đầu tưởng là lỗi hệ thống, mở đúng trang kiểm lại thì (22) đáp án mẫu đúng, lỗi ở truy hồi; (30) hệ thống trả lời **đúng**, lỗi ở **biểu thức chính quy nhận trích dẫn** chỉ hiểu "trang N" không hiểu "tr.9, tr.27" — đã sửa; (107) đáp án mẫu đúng nhưng thiếu nguồn thứ hai (SOP) → bổ sung từ khóa, **có căn cứ nguyên văn, không phải nới để lên điểm**. Bài học cho slide: điểm thấp có thể do **cách chấm sai**, phải mở nguồn đọc lại.

**Thừa nhận thiết kế ban đầu lệch chuẩn.** (Nguồn: `thiet-ke.md` mục 7, nguyên văn mở đầu: *"Thẳng thắn: thiết kế K10 ban đầu (09/12) không đối chiếu với sơ đồ RAG chuẩn của giáo trình… Đó là lỗi của khâu thiết kế, không phải của người viết mã."*) Hậu quả đo được, không phải lý thuyết:

| Chỗ lệch | Hậu quả | Đã sửa chưa |
|---|---|---|
| Thiếu xếp hạng lại | Câu 117 sai: đoạn đúng đứng hạng 9 theo cosine, không vào top 6 | Thêm 11/12; câu 22, 117 đạt; **tổng điểm không tăng** |
| Mỗi câu hỏi đọc lại toàn bộ vector từ CSDL | 1,05 giây/câu chỉ để dựng kho | Sửa 10/12: cache Redis 0,002 giây |
| Nạp là script ngoài hệ thống | Tài liệu mới phải chạy tay, mất đồng bộ với ERPNext | Sửa 10/12: job nền, `Tai Lieu Xuong` là nguồn chuẩn |
| Nạp dở hết hạn mức thì mất vector | Tốn lại lượt Gemini | Sửa 11/12: ghi bộ đệm theo lô |
| Không có tìm kiếm lai | Chưa đo ảnh hưởng | **Còn** — hướng phát triển |
| Không có Query Augmentation | Chưa đo ảnh hưởng | **Còn**, cố ý không làm |
| Vector lưu chuỗi JSON, không dùng CSDL vector | Đủ cho 648 đoạn, không mở rộng đến hàng trăm nghìn | **Còn**; MariaDB 11.8 dev có `VECTOR`, chưa dùng |
| PDF ảnh quét không OCR | Không nạp được (chỉ làm tệp đính kèm) | **Còn** |

Kết quả cũ để so (nguồn thật, `rag/danh_gia/KET-QUA-PR3.md`): bản của nhóm trước khi sửa: truy hồi đúng **tên tài liệu** 14/20, chặn bịa / ngoài quyền 9/10. **Hai bộ câu hỏi khác nhau nên không so thẳng được** (K10 `thiet-ke.md` mục 5; cách chấm cũ không so trang, nhiều đáp án sai trang).

**Query Augmentation (mở rộng / viết lại câu hỏi) là hướng phát triển, cố ý chưa làm.** Lý do nguyên văn tóm tắt (`thiet-ke.md` mục 8): (1) tốn thêm một lượt gọi Gemini **mỗi** câu hỏi; (2) hai câu truy hồi sai (22, 117) có đoạn đúng ở hạng 8 và 9 theo cosine, tức câu hỏi đã đủ gần tài liệu — chỗ sai là **thứ tự**, việc của xếp hạng lại; (3) chưa có phép đo nào cho thấy cách diễn đạt câu hỏi làm truy hồi bỏ sót. Khi nào làm: nếu bộ câu hỏi thật của thợ (câu cụt, tiếng lóng) cho thấy truy hồi sai kiểu đó, rồi đo trước/sau trên cùng 122 câu. Ghi chú trung thực của tài liệu: khái niệm này **không tìm thấy trong giáo trình trang 63–64** (chữ và hình), do Lập nêu ngày 10/12, nguồn đó chưa mở.

**Các hạn chế còn lại** (Nguồn: `trien-khai.md` mục 1, 7, 8.4): (a) bộ câu hỏi do Claude suy ra từ kịch bản, không phỏng vấn thợ thật; (b) tài liệu hóa chất và manual là bản "tương đương", thiếu manual đột CNC; (c) hạn mức gói miễn phí Gemini **500 lượt sinh/ngày**, một lượt chấm 122 câu tốn ~244 → không chấm lại trong 24 giờ trước demo; (d) ba câu sai còn lại đều là nội dung đúng nhưng ghi nguồn sai khuôn hoặc từ chối nhầm (21, 87, 119) — mô hình dao động; (e) chưa chạy nhiều lượt để tách dao động của mô hình khỏi tác dụng thật của từng thay đổi; (f) kiểm bằng REST, chưa bấm giao diện.

**Màn hình demo** (K10 `trien-khai.md` mục 4): `totruong@` hỏi "Vành chắn bảo vệ của máy mài có bắt buộc phải lắp không?" → có nguồn SOP mài; `kinhdoanh@` hỏi "Theo manual máy chấn BP-3305CNC có được đặt tay vào vùng khuôn không?" → "KHÔNG TÌM THẤY", không nguồn (cùng câu `totruong@` hỏi thì có đáp án); `kinhdoanh@` gõ `/app/doan-tai-lieu` → báo không có quyền. Không chấm lại 122 câu và không hỏi liên tiếp nhiều câu khi demo (hết hạn mức → trang báo "Dịch vụ AI đang bận hoặc hết hạn mức").

[Slide: bảng 4 lần chấm rút còn 2 dòng (tắt / bật xếp hạng lại) + câu "tổng điểm không tăng, chậm gấp đôi"; ô riêng "Thừa nhận: thiết kế ban đầu không đối chiếu sơ đồ chuẩn".]

---

## Chỗ còn nghi (phần ⑦⑧)

1. **Đề bài nói CSV, thực tế không có.** `TaiLieu_MRP_Locker/07_MasterData` rỗng (0 tệp; `MucLuc_TaiLieu_ChungTu.md` dòng 22 cũng ghi "còn trống"). Dữ liệu nền nạp từ `scripts/1_ERPNext/du_lieu_xuong.py`. 7.5 viết theo thực tế. Nếu nhóm muốn nói "nạp từ CSV" thì phải tự tạo CSV; hiện không có.
2. **Fixtures K8 có thể thiếu.** K8 `trien-khai.md` ghi Workspace / Number Card / Dashboard / Dashboard Chart là "fixture", nhưng `hooks.py` chỉ khai 10 loại (không có bốn loại này) và `apps/ckklt/ckklt/fixtures/` không có tệp tương ứng. K8 cũng ghi mục 2.1 "Workspace lọc theo tên (`CKKLT %`)… khi xuất fixtures" tức việc **chưa làm**. Dựng lại từ máy sạch có thể mất 3 Workspace.
3. **Các `trien-khai.md` cũ hơn kết quả sau.** K1–K9 viết 09–10/12 nhiều chỗ ghi "chờ Claude chính xuất fixtures"; trên đĩa nay đã có `custom_field.json` (56) … nhưng tôi không so từng dòng. K9: 46/46 (sáng) → 58/58 (chiều 10/12), còn `LUONG-TRON.md` mục 7 ghi 46/46 + 13/13 (viết trước sửa chiều); tôi ghi cả hai, ưu tiên 58/58 có ghi ngày. Con số tổng **526/528** là theo bản `LUONG-TRON.md` (K9 = 46 + 13) nên khi K9 là 58 thì tổng sẽ là 538 trên 540 `[suy luận, phép cộng 526 + 12 = 538 và 528 + 12 = 540 — chưa có tài liệu nào nêu]`.
4. **K10:** (a) `trien-khai.md` mục 1, 3, 7.4 là bản cũ (44 câu, 526 đoạn; 104/106 truy hồi; chặn 3/4); số mới nhất là mục 8.3 (106/106, 4/4, đạt trọn 119/122). Một số câu trong `thiet-ke.md` còn "chờ khóa Gemini" (đầu file) là lỗi thời. (b) `HUONG-DAN.md` mục 3 còn câu "MariaDB… chưa có kiểu vector" đã bị kiểm 10/12 bác bỏ cho bản dev. (c) Hạn mức Gemini: `thiet-ke.md` mục 7 ghi "hạn mức ngày 1.000", `trien-khai.md` mục 8.3 ghi "500 lượt sinh/ngày"; tôi dùng 500 (bản 11/12) nhưng chưa tự kiểm. (d) Số tài liệu: 44 tài liệu chữ nạp xong (21:15 10/12) vs 45 bản ghi `Tai Lieu Xuong` (17:25) — tôi giữ cả hai kèm giờ.
5. **Tất cả nghiệm thu đo bằng REST với user mẫu, chưa bấm giao diện** (mọi `trien-khai.md` đều nêu). Bố cục màn hình, nút hiện/ẩn theo Workflow, ô tự điền khi nhập form là **chưa chụp**.
6. **Giả định chưa chốt**: cách chia phụ phí cho 5 mẫu mới (K7 L1: 6V ra lỗ nhẹ −12.496 đ/tủ với cách chia theo tổng phút); 76.000 đ/giờ tăng ca (Giả định K8); cột MISA ↔ cột Excel (G-K9-1), mã MISA thử (G-K9-3); giảm theo kênh −4% / −16% / −10% (G3); phút công đoạn 5 mẫu mới (G41–G49).
7. **`03-anh-xa-doctype.md` hàng 12 (file `ckklt/kho.py`, hằng `NHOM_BAN_THANH_PHAM`) có thể lỗi thời**: K2 `trien-khai.md` mục 2 ghi hook gắn dự án đã bỏ và `kho.py` xóa; trên đĩa `apps/ckklt/ckklt/` không còn `kho.py`. Tôi chỉ nêu ở 8.2, không dùng làm chỉ dẫn.
8. **Tên Activity Type tăng ca**: `03-anh-xa-doctype.md` hàng 15 ghi "Tăng ca xưởng"; K7 dùng "Tăng ca xưởng 76k (K7 thử)"; K6 dùng "Tăng ca đơn hàng". Ở 8.2, 8.4 tôi ghi theo K6 cho luồng trọn nhưng chưa xác nhận trên site.
9. **Phân loại 4 loại dữ liệu ở 7.3** là cách đọc của tôi (không có tài liệu nào liệt kê từng DocType vào từng loại); ranh giới "kế hoạch / chứng từ" mờ.
10. Kiến thức nền ở 7.0 là kiến thức CSDL chung, chưa đối chiếu giáo trình môn.
11. Chưa kiểm: hàm `Tạo →` của từng cặp chứng từ trong 7.4 (ví dụ `Material Request → Purchase Order`) có phải nút "Tạo →" hay do script gọi hàm tương đương. `LUONG-TRON.md` chạy bằng REST (script gọi API), nên mũi tên trong mermaid là **quan hệ chứng từ**, không chắc từng cái là nút bấm; chỉ `Sales Order → Delivery Note` có chứng cứ nút trong Sổ tay 1.7, `Purchase Order` có chứng cứ nút trong K4 mục 4 hàng 3.
12. **8.0b (thêm 12/12):** thứ tự 8 tầng xây là cách kể theo phụ thuộc (suy luận từ thứ tự lệnh trong script cấu hình), nhóm thực tế dựng theo khối; "Frappe tự tạo bảng, tự thêm cột khi có Custom Field" là kiến thức Frappe chung, chưa mở bảng MariaDB để xem. Hai chỗ hở bàn giao ở H1 (báo giá chờ giám đốc, đơn bán mới cho quản đốc) **chưa vá**: chưa có Notification.

## Tự kiểm (phần ⑦⑧)

**Đã đọc (toàn văn, ngay trước khi viết mục tương ứng):** `docs/tham-khao/frappe/BaoCao_KienTruc_Frappe_3SoDo.md`; `ca-nhan/SoTay_HieuHeThong.md`; ảnh `Frappe_1_TongThe_2x.png`, `Frappe_3_DocType_2x.png`; `docs/4-trien-khai/03-anh-xa-doctype.md`; `LUONG-TRON.md`; `BAO-CAO-MoiTruong-DuLieuNen-04-12.md`; `docs/3-module/README.md`; `trien-khai.md` của K1, K2, K5, K6, K7, K8, K9, K10; `K10/thiet-ke.md`; `rag/HUONG-DAN.md`; `rag/danh_gia/KICH-BAN-CAU-HOI.md`; `dev/README.md`; `docs/5-trinh-bay/MoTa_Slide_NotebookLM.md`; `apps/ckklt/ckklt/hooks.py`, `bao_gia.py`, `du_an.py`, `tang_ca.py`.
**Đọc một phần / bằng lệnh:** `rag/THAY-DOI-2026-12-10.md` (các dòng khớp từ khóa + mục 11.6–11.9); `docs/tham-khao/NguonDuLieu_MasterData.md` (80 dòng đầu); `nap_du_lieu.py` (60 dòng đầu); danh sách tệp `apps/ckklt` (đếm tệp, đọc JSON fixtures bằng Python để đếm số bản ghi và liệt kê tên Workflow / Report / Notification / Server Script / Role / Property Setter).
**Không đọc:** `thiet-ke.md` của K1–K9 (chỉ dựa vào `trien-khai.md` và `03-anh-xa-doctype.md`); `KICH-BAN-DEMO.md`; `BAO-CAO-LuongMVP.md`; `rag_api.py`, `rag_nap.py`, `lãi_đơn.py` và các Server Script (nội dung); `du_lieu_xuong.py`; `kiem_dap_an.py`; không bật Docker, không gọi ERPNext.
**Số chưa kiểm được độc lập:** mọi số "máy ra" của K1–K10 chép từ tài liệu nghiệm thu, tôi không chạy lại. Hai phép tính tôi tự làm đã ghi rõ: 680 ÷ 11.772 = 5,78% (số của K5), 526 + 12 = 538 (suy luận ở "Chỗ còn nghi" 3). Giá trị minh họa trong hình bảng ở 7.2 (mã khách, cột dòng con) là minh họa, đã nhãn.
**Không có mật khẩu, khóa API, chuỗi kết nối trong tệp này.**
