# Demo: nhập file máy chấm công → ngày công (K6)

File mẫu `cham-cong-mau-01-11-12.csv`: 55 lượt quét, 3 người ca 1 (NV-014, NV-022, NV-031), các ngày làm việc 01–11/12/2026.
NV-031 ngày 03/12 chỉ quét vào (quên quét ra). Số giờ là **giả lập**, không khớp sản xuất; chỉ để thấy hệ thống chạy.
Đã chạy thử 12/12/2026: nhập 55/55 → 28 ngày công (27 Present, 1 Absent đúng NV-031 03/12) → đã dọn về như cũ.

| Bước | User | Bấm | Thấy / nói |
|---|---|---|---|
| 1 | `Administrator` | Ô tìm kiếm gõ **Data Import** → **+ Add Data Import** → Document Type = `Employee Checkin`, Import Type = `Insert New Records` → **Save** → **Attach** file CSV → **Start Import** | "Success", 55 bản ghi. Nói: *hành chính xuất file từ máy chấm công, nhập một lần vào hệ thống* |
| 2 | `hanhchinh@` | Danh sách **Employee Checkin**, lọc Time ≥ 01-12-2026 | 55 lượt quét mới, mỗi dòng một lượt vào / ra |
| 3 | `hanhchinh@` | Mở **Shift Type** `Ca 1` → ô **Last Sync of Checkin** = 11-12-2026 23:59:00 → Save → nút **Mark Attendance** | Hệ thống gộp lượt quét thành ngày công |
| 4 | `hanhchinh@` | Danh sách **Attendance**, lọc Attendance Date 01–11/12, Shift = Ca 1 | 28 dòng: 27 **Present**, 1 **Absent** (NV-031 ngày 03/12, giờ làm 0 vì quên quét ra). Nói: *hành chính hủy bản Absent, tạo Present và ghi ai xác nhận* |

**Vì sao bước 1 dùng Administrator:** `Data Import` mặc định chỉ cho vai trò System Manager. Muốn hành chính tự nhập thì cấp quyền
`Data Import` cho vai trò HR User (Custom DocPerm, thêm tên vào `apps/ckklt/ckklt/quyen_fixtures.py`). Chưa làm.

**Dọn sau demo để demo lại được:**
`python -X utf8 scripts/1_ERPNext/trien_khai/k6_demo_cham_cong.py don`, rồi xóa bản ghi Data Import vừa tạo. Kiểm thử lại toàn bộ:
`… k6_demo_cham_cong.py thu`.
