# Hướng dẫn nhóm: cài đặt, bật hệ thống và demo

Bản 12/12/2026 · Người đọc: Kim, Tuấn Anh (Lập dùng chung). Mục 1 là phần chung, ai cũng làm. Mục 2 là phần riêng từng người.
Không ghi mật khẩu, khóa API vào file này hay vào repo (repo công khai).

---

## 0. Cần có trước khi bắt đầu

| Thứ | Lấy ở đâu | Ghi chú |
|---|---|---|
| Mã nguồn hệ thống | `git clone https://github.com/ThaddeusLap226214/ckklt-erpnext.git` | Nhánh `main` |
| File dữ liệu demo `ckklt-demo-database.sql.gz` (~5 MB) | **Lập gửi riêng** (Zalo / Drive), không có trên GitHub | Có đơn demo 100 tủ, các báo cáo, khu làm việc K8 |
| 2 mật khẩu: `ADMIN_PASSWORD`, `USER_MAU_PASSWORD` | **Lập nhắn riêng** | Dùng để đăng nhập sau khi nạp dữ liệu demo |
| Docker Desktop, Git, Python 3 | Tự tải: docker.com, git-scm.com, python.org | Docker cần bật WSL2 |
| (Chỉ Kim) Khóa Gemini | Tự tạo ở Google AI Studio (aistudio.google.com → Get API key) | Cho trợ lý tra cứu tài liệu (K10) |
| Slide + lời nói | Lập gửi link Canva; lời nói: `docs/5-trinh-bay/slide-cuoi-ky/LoiNoi_Slide_CuoiKy.md` | Mỗi đoạn lời nói ghi tên người nói |

---

## 1. Phần chung (ai cũng làm)

### 1.1 Yêu cầu máy

- Windows 10/11, **Docker Desktop** (WSL2), trong Docker Settings → Resources cấp **≥ 6 GB RAM**.
- Khoảng **12 GB** ổ đĩa trống, mạng ổn định (lần đầu tải khoảng 1 GB).
- PowerShell 5.1 trở lên (có sẵn trên Windows).

### 1.2 Cài lần đầu (15–30 phút)

```powershell
git clone https://github.com/ThaddeusLap226214/ckklt-erpnext.git
cd ckklt-erpnext\dev
powershell -ExecutionPolicy Bypass -File .\setup.ps1
```

`setup.ps1` tự làm: tạo `dev\.env` (mật khẩu riêng của máy bạn), bật Docker, cài Frappe + ERPNext v16.35.0 + Frappe HR v16.49.0 + app `ckklt`, tạo site `ckklt.localhost`, nạp dữ liệu nền. Chạy lại an toàn nếu bị ngắt giữa chừng.

**Xong khi:** mở được http://localhost:8100 và thấy trang đăng nhập.

### 1.3 Nạp dữ liệu demo (bắt buộc)

`setup.ps1` chỉ có dữ liệu nền (vật tư, định mức, khách…), **chưa có** đơn demo, báo cáo đã chạy và khu làm việc K8. Phải nạp file dữ liệu demo Lập gửi.

> **Lưu ý:** lệnh này **ghi đè toàn bộ dữ liệu** trên site của máy bạn (máy người khác không ảnh hưởng). Cách này **chưa thử trên máy nào ngoài máy Lập**: một người làm trước, lỗi thì chụp màn hình gửi Lập. Dự phòng: demo hết trên máy Lập.

1. Chép file `ckklt-demo-database.sql.gz` vào thư mục `ckklt-erpnext\dev`.
2. Mở `dev\.env` bằng Notepad, xem dòng `DB_ROOT_PASSWORD=...` (mật khẩu MariaDB **của máy bạn**, không phải của Lập).
3. Trong PowerShell, đứng ở thư mục `dev`:

```powershell
docker compose cp .\ckklt-demo-database.sql.gz frappe:/tmp/demo.sql.gz
docker compose exec frappe bash -lc "cd /home/frappe/bench-vol/frappe-bench && bench --site ckklt.localhost restore /tmp/demo.sql.gz --db-root-password 'DÁN_DB_ROOT_PASSWORD_CỦA_MÁY_BẠN'"
docker compose exec frappe bash -lc "cd /home/frappe/bench-vol/frappe-bench && bench --site ckklt.localhost migrate"
docker compose restart frappe
```

4. Chờ 1–2 phút, mở http://localhost:8100. Từ đây đăng nhập bằng **2 mật khẩu Lập gửi** (mật khẩu trong `.env` của máy bạn không còn đúng cho tài khoản trên site).

**Xong khi:** đăng nhập `giamdoc@ckklt.local` thấy báo cáo "Lãi đơn" có dòng `PROJ-0016`.

### 1.4 Bật, tắt hằng ngày

| Việc | Cách |
|---|---|
| Bật | Bấm đúp `dev\BAT-DEMO.cmd`: tự mở Docker, bật hệ thống, chờ web lên rồi mở trình duyệt (1–3 phút) |
| Tắt (giữ dữ liệu) | Bấm đúp `dev\TAT.cmd` |
| **Không bao giờ chạy** | `docker compose down -v` (cờ `-v` xóa sạch dữ liệu) |

### 1.5 Tài khoản demo

Mỗi người dùng mở **một cửa sổ trình duyệt riêng** (cửa sổ ẩn danh hoặc profile Chrome khác) để đăng nhập song song.

| Tài khoản | Vai trò | Mật khẩu |
|---|---|---|
| `Administrator` | Quản trị | `ADMIN_PASSWORD` (Lập nhắn) |
| `kinhdoanh@ckklt.local` | Kinh doanh | `USER_MAU_PASSWORD` (Lập nhắn), dùng chung cho mọi tài khoản mẫu |
| `giamdoc@ckklt.local` | Giám đốc | như trên |
| `ketoan@ckklt.local` | Kế toán (kiêm mua hàng) | như trên |
| `quandoc@ckklt.local` | Quản đốc | như trên |
| `totruong@ckklt.local` | Tổ trưởng | như trên |
| `kho@ckklt.local` | Thủ kho | như trên |
| `hanhchinh@ckklt.local` | Hành chính – nhân sự | như trên |

### 1.6 Demo chung: Phần A (~10 phút)

Kịch bản chi tiết từng cú bấm: `docs/4-trien-khai/KICH-BAN-DEMO.md` **Phần A**. Ai bấm bước nào:

| Bước | Nội dung | Người bấm | Tài khoản |
|---|---|---|---|
| 1 | Kinh doanh lập báo giá đơn gấp, máy tính lãi và hòa vốn | Lập | `kinhdoanh@` |
| 2 | Giám đốc nhập phụ phí; dưới hòa vốn thì bị chặn | Lập | `giamdoc@` |
| 3 | Đơn bán → hồ sơ lãi đơn → báo cáo Lãi đơn | Lập | `giamdoc@` |
| 4 | Kế toán xuất Excel sang MISA, chạy lại thì 0 dòng | **Kim** | `ketoan@` |

Trước giờ demo 2 phút: làm theo `KICH-BAN-DEMO.md` mục **0.2 Kiểm nhanh**.

### 1.7 Sự cố hay gặp

| Hiện tượng | Xử lý |
|---|---|
| Không mở được localhost:8100 | Chờ thêm 1–2 phút (đang dựng giao diện). Xem log: `docker compose logs -f frappe` trong thư mục `dev` |
| Báo cáo "Lãi đơn" không thấy cột Lãi thực | Cột nằm bên phải, cuộn ngang |
| Script bị chặn chạy | `powershell -ExecutionPolicy Bypass -File .\bat.ps1` |
| Đăng nhập sai mật khẩu sau khi nạp dữ liệu demo | Dùng mật khẩu Lập nhắn, không dùng mật khẩu trong `.env` của máy mình |
| Demo trục trặc giữa chừng | Chuyển sang slide ảnh kết quả (slide 49–58) hoặc ảnh dự phòng ở phụ lục PL-31 → PL-40 |

---

## 2. Phần riêng từng người

Chia việc (Lập chốt 12/12): mỗi người tự nói và tự demo phần mình khi thầy hỏi.

### 2.1 Lập: luồng ghi nhận giao dịch của đơn gấp (K1, K2, K3, K4, K7)

| Việc | Chi tiết |
|---|---|
| Demo | Phần A bước 1–3; Phần B kịch bản **1, 2, 3, 4, 6, 7, 8** (`KICH-BAN-DEMO.md` mục B.2) |
| Tài khoản | `kinhdoanh@`, `giamdoc@`, `ketoan@`, `kho@`, `quandoc@`, `totruong@` |
| Slide nói | 10–24, 27–43, 47–54, 56, 59–62 |
| Phụ lục khi thầy hỏi | PL-01, 02, 08–10, 18–20, 25–27, 31–38 |

### 2.2 Tuấn Anh: nguồn lực xưởng, người và máy (K5, K6)

| Việc | Chi tiết |
|---|---|
| Demo | Kịch bản **5** (tăng ca 5 giờ bị chặn, tăng ca vào chi phí đơn) và kịch bản phụ **P** (máy hỏng → năng lực giảm 680 phút), `KICH-BAN-DEMO.md` mục B.2 |
| Chấm công → bảng lương | Hướng dẫn bấm: `docs/3-module/K6-nhan-su/mau/HUONG-DAN-DEMO-CHAM-CONG.md` (file chấm công mẫu cùng thư mục) |
| Tài khoản | `hanhchinh@`, `quandoc@`, `giamdoc@`, `ketoan@` |
| Slide nói | 25, 26, 55 |
| Phụ lục khi thầy hỏi | PL-03, 04, 11, 12, 16, 17, 21, 22, 39 |
| Đọc thêm | Báo cáo cuối kỳ mục 6.7, 6.8, 6.9, 8.4, 8.5 (`docs/5-trinh-bay/bao-cao-cuoi-ky/BAO-CAO-CUOI-KY.pdf`) |

### 2.3 Kim: khai thác dữ liệu (K8, K9, K10)

| Việc | Chi tiết |
|---|---|
| Demo | Phần A **bước 4**; kịch bản **9** (Tổng kết quý), **10** (Excel MISA, chống xuất trùng) |
| Họp tuần (K8) | `ketoan@` mở khu "CKKLT Họp tuần" → "Khách nợ theo tuổi nợ", Report Date = 23/11/2026; `kinhdoanh@` mở thanh bên thì **không** có "Họp tuần" |
| Trợ lý tra cứu (K10) | `totruong@` hỏi "Vành chắn bảo vệ của máy mài có bắt buộc phải lắp không?" → có trả lời kèm nguồn SOP; `kinhdoanh@` hỏi "Theo manual máy chấn BP-3305CNC có được đặt tay vào vùng khuôn không?" → "KHÔNG TÌM THẤY"; `kinhdoanh@` gõ `/app/doan-tai-lieu` → không có quyền |
| Tài khoản | `ketoan@`, `giamdoc@`, `kinhdoanh@`, `totruong@` |
| Slide nói | 44, 45, 46, 57, 58 |
| Phụ lục khi thầy hỏi | PL-05–07, 13–15, 23, 24, 28–30, 40 |
| Đọc thêm | Báo cáo mục 6.10–6.12, 8.6–8.10; `docs/3-module/K10-tai-lieu-rag/trien-khai.md` mục 4, 8.3 |

**Cài khóa Gemini cho K10 (chỉ Kim, làm sau mục 1.3):**

1. Tạo file `rag\.env` (trong thư mục repo) với một dòng: `GEMINI_API_KEY=khóa_của_bạn`. File này không được commit.
2. Bật hệ thống, rồi trong PowerShell:
   ```powershell
   cd rag
   .\doi_khoa.ps1 1
   ```
   Thấy "Đang dùng GEMINI_API_KEY cho máy và ERPNext" là xong.
3. Gói miễn phí khoảng **500 lượt/ngày, mỗi câu hỏi tốn 2 lượt**: chỉ hỏi vài câu demo, **không** chạy lại bộ 122 câu. Hết lượt thì trang báo "Dịch vụ AI đang bận hoặc hết hạn mức"; khi đó demo K10 trên máy Lập.

Không có khóa Gemini thì K1–K9 vẫn chạy bình thường, chỉ trang tra cứu tài liệu không trả lời.
