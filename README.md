# CKKLT — Hệ thống thông tin cho xưởng tủ locker trên ERPNext

Đồ án môn Cơ sở Hệ thống thông tin (ĐHBK Đà Nẵng, HK1 2026–2027). Xưởng gia công kim loại tấm **CKKLT** làm tủ locker
(chủ lực `LOCKER-6N`, 6 ngăn); dữ liệu nằm rải ở Excel từng bộ phận, sổ giấy, MISA → **không ai biết kịp lúc còn hàng không, có kịp giao không, đơn này lời hay lỗ**.
Giải pháp: một hệ thống thông tin dùng chung trên **ERPNext v16.35.0** (giữ MISA cho sổ sách – thuế), cùng trợ lý tra tài liệu xưởng cho thợ (RAG).

```
            Kinh doanh · Giám đốc · Kế toán · Kho · Quản đốc · Thợ (máy tính bảng)
                                       │  trình duyệt
                                       ▼
   ┌──────────────────────── ERPNext (Frappe) + app riêng ckklt ────────────────────────┐
   │ K1 Bán hàng & công nợ · K2 Kế hoạch & sản xuất · K3 Kho & giao hàng · K4 Mua hàng  │
   │ K5 Máy & bảo trì · K6 Nhân sự · K7 Sản phẩm, giá thành & lãi đơn · K8 Báo cáo      │
   │ K9 Đồng bộ MISA (xuất Excel) · K10 Tài liệu & tra cứu (RAG)                         │
   └───────────────────────────────────────┬─────────────────────────────────────────────┘
                                           ▼
                        MariaDB — một CSDL chung · kho tệp tài liệu
```

## Chạy nhanh

Cần Docker Desktop (≥ 6 GB RAM cho Docker), Git, Python 3.

```powershell
git clone https://github.com/ThaddeusLap226214/ckklt-erpnext.git
cd ckklt-erpnext\dev
powershell -ExecutionPolicy Bypass -File .\setup.ps1
```

Lần đầu 15–30 phút. Mở **http://localhost:8100**, đăng nhập `Administrator`, mật khẩu ở dòng `ADMIN_PASSWORD` trong `dev\.env`.
Bật / tắt, lỗi hay gặp: [dev/README.md](dev/README.md).

## Cần gì → mở đâu

| Cần | Mở |
|---|---|
| Cài, bật, tắt hệ thống | [dev/README.md](dev/README.md) |
| Doanh nghiệp, vấn đề, nhu cầu, kiến trúc 10 khối | [docs/README.md](docs/README.md) |
| Thiết kế một module: nghiệp vụ → tin học hóa → DocType | [docs/3-module/](docs/3-module/) |
| Dữ liệu nền đã nạp, giá thành 6N đo được | [docs/4-trien-khai/BAO-CAO-MoiTruong-DuLieuNen-04-12.md](docs/4-trien-khai/BAO-CAO-MoiTruong-DuLieuNen-04-12.md) |
| Luồng MVP đơn gấp 100 tủ 6N: kết quả, số lãi dự kiến / thực | [docs/4-trien-khai/BAO-CAO-LuongMVP.md](docs/4-trien-khai/BAO-CAO-LuongMVP.md) |
| Nghiệp vụ → DocType → cấu hình → đổi nghiệp vụ thì sửa ở đâu | [docs/4-trien-khai/03-anh-xa-doctype.md](docs/4-trien-khai/03-anh-xa-doctype.md) |
| Kịch bản bấm demo ~10 phút | [docs/4-trien-khai/KICH-BAN-DEMO.md](docs/4-trien-khai/KICH-BAN-DEMO.md) |
| Từng thao tác đã chạy trên ERPNext | [docs/4-trien-khai/NhatKy_ThucHien.md](docs/4-trien-khai/NhatKy_ThucHien.md) |
| Phân hệ tra cứu tài liệu (K10 — RAG) | [rag/HUONG-DAN.md](rag/HUONG-DAN.md) |
| Script nạp dữ liệu, mô hình số liệu, vẽ sơ đồ | [scripts/README.md](scripts/README.md) |
| Quy tắc chung của nhóm | [CLAUDE.md](CLAUDE.md) |

## Cấu trúc

```
ckklt-erpnext/
├── apps/ckklt/          app riêng cắm vào ERPNext — mọi tùy biến nằm đây (không sửa mã gốc ERPNext)
├── dev/                 môi trường Docker: compose, setup.ps1, bat.ps1, tat.ps1
├── docs/                thiết kế (KienTrucHeThong/), báo cáo, nhật ký
├── rag/                 trợ lý tra cứu tài liệu (K10)
├── scripts/             nạp dữ liệu nền, mô hình số liệu, vẽ sơ đồ
└── TaiLieu_MRP_Locker/  tài liệu xưởng (SOP, QCVN, MSDS, bản vẽ) + CSV dữ liệu nền
```

## Làm việc chung

- `main` được bảo vệ: tạo nhánh `feat/<việc>` → commit → push → mở Pull Request → người khác duyệt → merge.
- Không commit `.env`, khóa API, mật khẩu.
- Mỗi tùy biến ERPNext làm trên giao diện xong thì xuất ra file: xem `dev/README.md` mục "Làm việc hằng ngày" (`export-fixtures`).
