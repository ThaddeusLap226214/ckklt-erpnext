# Đồ án Cơ sở Hệ thống thông tin — HTTT cho xưởng tủ locker CKKLT trên ERPNext

Nhóm 3 người (Lập, Kim, Tuấn Anh) · ĐHBK Đà Nẵng, HK1 năm 4 · **Nộp sản phẩm: 12/12/2026**.

Xưởng gia công kim loại tấm **CKKLT** ("Cơ khí Kim loại tấm"), sản phẩm chủ lực tủ locker 6 ngăn **`LOCKER-6N`**.
Sản phẩm cuối kỳ: hệ thống thông tin **chạy thật trên ERPNext** (ít nhất một luồng trọn — MVP) + slide + nói lại được phần mình làm;
có trợ lý tra cứu tài liệu xưởng (RAG) nằm trong ERPNext.

---

## ⛔ Quy tắc cứng

1. **Không sửa mã gốc ERPNext/Frappe.** Mọi mở rộng nằm trong app riêng `apps/ckklt`: Custom Field, Property Setter, Workflow, Notification,
   quyền, báo cáo (cấu hình trên giao diện rồi `export-fixtures`), Client/Server Script, mã Python trong app.
   Thứ tự ưu tiên: **có sẵn → thêm trường / sửa thuộc tính → cấu hình → code**.
2. **Không chạy lệnh mất dữ liệu:** `docker compose down -v`, xóa volume, `bench drop-site`, `bench --site … reinstall`.
3. **Không bịa nguồn, không bịa số.** QCVN, manual máy, MSDS phải là bản gốc tải về (có số hiệu, ngày ban hành). SOP tự soạn được nhưng
   cuối SOP ghi tham chiếu. Số tự ước (định mức, phút công đoạn, chi phí giờ máy) ghi kèm giả định + căn cứ (nhãn `Giả định Gn`).
4. **Không đưa bí mật lên repo** (repo công khai): mật khẩu site, MariaDB, khóa API dịch vụ AI → chỉ trong `dev/.env` hoặc `site_config.json`.
5. **Không phình phạm vi.** Ý tưởng thêm ghi vào "Hướng phát triển" của báo cáo, không làm.
6. **Git:** nhánh `main` được bảo vệ — làm trên nhánh `feat/...`, `fix/...`, `docs/...`, vào `main` qua Pull Request. Commit nguyên khối
   theo Conventional Commits (`feat(ckklt): …`). Không `push --force` lên nhánh chung.

## Cấu trúc repo

```
├── README.md                bản đồ: cần gì → mở đâu
├── apps/ckklt/              app riêng (module CKKLT): fixtures cấu hình, mã Python, sau này DocType của RAG
├── dev/                     môi trường chạy ERPNext bằng Docker (đọc dev/README.md)
├── scripts/1_ERPNext/       script nạp dữ liệu nền qua REST API
├── scripts/2_…, 3_…         mô hình số liệu doanh nghiệp, vẽ sơ đồ
├── rag/                     phần K10 — trợ lý tra cứu tài liệu (đọc rag/HUONG-DAN.md)
├── TaiLieu_MRP_Locker/      kho tài liệu xưởng = nguyên liệu cho RAG; 07_MasterData = CSV dữ liệu nền
├── scripts/5_KiemTra/       kiem_truy_vet.py — kiểm truy vết thiết kế module, sinh docs/3-module/TRUY-VET.md
└── docs/                    bản đồ: docs/README.md
    ├── 1-ho-so-doanh-nghiep/   hiện trạng, 73 giấy tờ, kịch bản tháng 11, nhu cầu
    ├── 2-kien-truc-tong-the/   43 khâu → 10 khối, sơ đồ, module lõi ERPNext, fit-gap
    ├── 3-module/               mỗi khối K1–K10: thiet-ke.md + trien-khai.md; README.md = quy trình + cổng kiểm
    ├── 4-trien-khai/           ánh xạ DocType, kịch bản demo, NhatKy_ThucHien.md, báo cáo chạy
    ├── 5-trinh-bay/            slide, báo cáo giai đoạn
    └── tham-khao/              kiến trúc Frappe, kế hoạch cũ
```

Quy ước tên file trong `TaiLieu_MRP_Locker/`: `[Loại]_[Máy hoặc công đoạn]_[Tên ngắn].[đuôi]` (ví dụ `ATLD_Han_QCVN-03-2011.pdf`).
Thư mục này chỉ chứa tài liệu của xưởng — nó sẽ được nạp vào RAG.

## Nền tảng

| Thành phần | Vai trò |
|---|---|
| Frappe Framework v16.35.0 (Python) | Bộ khung: mọi thứ là **DocType** (khai báo `.json` + logic `.py`/`.js`) → Frappe tự sinh bảng `tab<DocType>`, form, quyền, REST API |
| ERPNext v16.35.0 | Ứng dụng ERP trên Frappe (bán hàng, mua hàng, kho, sản xuất, kế toán) |
| MariaDB, Redis | CSDL; bộ nhớ đệm + hàng đợi việc nền |
| bench | Công cụ dòng lệnh: tạo site, cài app, migrate, export-fixtures |

Mã nguồn tham khảo (không nằm trong repo): `git clone --branch v16.35.0 https://github.com/frappe/erpnext`.
Tài liệu: `docs.frappe.io/erpnext`, `docs.frappe.io/framework`.

## Mô hình nghiệp vụ đã chốt (không tự đổi)

- Company "Cơ khí Kim loại tấm" (CKKLT), VND. Cây kho: NVL → Bán thành phẩm → WIP → Thành phẩm → Phế phẩm.
- BOM 3 cấp: `LOCKER-6N` ← `THAN-01` × 1 + `CANH-01` × 6 + phụ kiện. Kiểm: 100 tủ → 600 cánh cửa.
- 10 khối K1–K10: `docs/2-kien-truc-tong-the/KienTruc_TongThe.md` mục 4. Giữ MISA cho sổ sách, thuế, hóa đơn điện tử
  (ERPNext không có hệ thống tài khoản, hóa đơn điện tử Việt Nam).
- MVP (chốt 04/12): một luồng trọn **đơn gấp 100 tủ 6N**: báo giá có lãi dự kiến, giám đốc duyệt → đơn bán → kế hoạch, lệnh sản xuất, phiếu công đoạn
  → mua, nhập vật tư → lĩnh vật tư theo đơn → nhập thành phẩm → giao hàng → hóa đơn, thu tiền → **lãi thực của đơn** (`Project`) → xuất Excel cho MISA.
- Ghi mọi thao tác trên ERPNext vào `docs/4-trien-khai/NhatKy_ThucHien.md`: lệnh/API → thay đổi gì → dữ liệu ở đâu.

Ghi chú riêng của từng người: `CLAUDE.local.md` (không commit).
