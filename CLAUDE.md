# Đồ án Cơ sở Hệ thống thông tin — Chủ đề 3: Smart Manufacturing & MRP trên ERPNext

Mô phỏng một **xưởng gia công cơ khí kim loại tấm** trên ERPNext, sản phẩm chủ lực là
**tủ locker sắt 6 ngăn — mã `LOCKER-6N`** (Đại học Bách khoa Đà Nẵng, học kỳ 1 năm 4).

- **Giữa kỳ (nghiên cứu & mô phỏng):** hiểu repo ERPNext, dựng dữ liệu xưởng (kho, vật tư,
  BOM 3 cấp, máy, công đoạn), chạy trọn vòng đời MRP từ đơn hàng đến thành phẩm, và phân
  tích một kịch bản quá tải năng lực.
  **Chỉ đạo của giảng viên:** các tuần tới mục tiêu là **tìm hiểu và nắm vững repo hiện có**,
  **chưa triển khai thêm** (chưa viết custom app, chưa làm chatbot).
- **Cuối kỳ (ERP + AI):** chatbot RAG nằm **trong** phân hệ Manufacturing, để thợ đứng máy
  hỏi bằng giọng nói, tra quy trình vận hành, bản vẽ, quy chuẩn an toàn — trả lời kèm trích
  dẫn nguồn và tôn trọng phân quyền.

---

## ⛔ QUY TẮC CỨNG — ĐỌC TRƯỚC KHI LÀM BẤT CỨ VIỆC GÌ

Những điều dưới đây áp dụng cho **mọi phiên làm việc**, không có ngoại lệ, không cần hỏi lại
để xác nhận. Nếu một yêu cầu va chạm với các điều này, hãy dừng lại và nói rõ thay vì làm theo.

1. **Không sửa mã nguồn gốc (core) của ERPNext/Frappe.** `repo/erpnext` và `repo/frappe` là
   bản clone từ GitHub của Frappe, **chỉ để đọc hiểu**. Mọi mở rộng (cuối kỳ) phải nằm trong
   custom app riêng tạo bằng `bench new-app`, móc vào qua `hooks.py`, Custom Field, Client/Server
   Script. Sửa core là mất hết khi cập nhật — và là câu giảng viên hay hỏi nhất.
2. **Git (sửa 04/12/2026):** thư mục `Project` là repo nhóm `github.com/ThaddeusLap226214/ckklt-erpnext`
   (công khai đọc, chỉ người được mời mới sửa). Làm trên nhánh `feat/...`, vào `main` qua Pull Request;
   commit nguyên khối theo Conventional Commits; không `push --force`, `reset --hard`, `rebase` trên nhánh chung.
   Các bản clone trong `repo/` (erpnext, frappe, frappe_docker, hrms) **vẫn chỉ đọc**: chỉ `clone`, `fetch`,
   `switch --detach <tag>`; `repo/` không đưa lên repo nhóm.
3. **Không chạy lệnh có thể mất dữ liệu:** `docker compose down -v` (cờ `-v` xóa luôn volume —
   nơi chứa database), xóa container/volume, `bench --site ... reinstall`, `bench drop-site`.
   Cần làm thì dừng lại, giải thích hậu quả, người dùng quyết định.
   Từ 2026-09-22 Claude được tự chạy lệnh Docker thông thường (`up -d`, `logs`, `ps`, `exec`,
   `restart`) và ghi dữ liệu vào ERPNext qua giao diện lập trình (REST API) — **mọi thao tác
   phải ghi vào `docs/NhatKy_ThucHien.md`** (xem mục 8).
4. **Không bịa tài liệu nguồn và không bịa số liệu không có căn cứ.**
   - QCVN, manual máy, MSDS trong kho tri thức phải là **bản gốc tải về**, có số hiệu và ngày
     ban hành. Không tự viết lại rồi gọi là tài liệu gốc.
   - SOP (quy trình thao tác chuẩn) do nhóm tự soạn là hợp lệ, nhưng **cuối mỗi SOP phải ghi
     rõ tham chiếu** (manual nào, QCVN mục nào).
   - Định mức vật tư, thời gian công đoạn, chi phí giờ máy là số tự ước → luôn ghi kèm
     **giả định và căn cứ** để đưa vào báo cáo.
5. **Không đưa thông tin bí mật vào tài liệu hay repo:** mật khẩu Administrator của site,
   mật khẩu MariaDB, API key của dịch vụ LLM / embedding / STT. Dùng file `.env` hoặc
   `site_config.json` và không chép nội dung ra ngoài.
6. **Không phình phạm vi.** Ý tưởng thêm (dự báo nhu cầu bằng học máy, IoT, dashboard BI…)
   ghi vào mục "Hướng phát triển" của báo cáo, **không làm**. Bám đúng `KeHoach_DoAn_MRP_Locker.md`.
   Quy tắc này chỉ áp dụng cho việc **triển khai**, không áp dụng cho **bản thiết kế kiến trúc
   tổng thể** (sơ đồ được phép có sao lưu, mạng, giám sát… dù kế hoạch chưa nhắc tới).

Cách làm việc với người dùng (trình độ, ngôn ngữ, cách giao task, tiến độ hiện tại) nằm ở
`CLAUDE.local.md` cùng thư mục — **đọc cả hai file trước khi bắt đầu.**

## 1. Cấu trúc thư mục làm việc

```
D:\N4-HK1\Cơ sở Hệ thống thông tin\Project\
├── CLAUDE.md                  ← file này — quy ước chung của đồ án
├── CLAUDE.local.md            ← ghi chú cá nhân + tiến độ
├── DeTai_CSHTTT.pdf           ← danh sách 15 chủ đề của môn (đề tài nhóm là Chủ đề 3)
├── docs\
│   ├── KeHoach_DoAn_MRP_Locker.md   ← kế hoạch toàn đồ án (Bước 0 → 2.8)
│   ├── KienTrucHeThong\            ← kiến trúc hệ thống (hiện trạng → nhu cầu → sơ đồ) — đọc README.md trong đó
│   ├── BAO-CAO-ChayHeThong-27-09.md ← báo cáo chạy ERPNext giữa kỳ
│   ├── _cu\                        ← bản cũ: lộ trình học repo, các bài trình bày 21–29/09, nghiệp vụ để dành 12/10
│   ├── NhatKy_ThucHien.md           ← nhật ký từng thao tác Claude đã chạy (đọc để hiểu luồng)
│   ├── NguonDuLieu_MasterData.md    ← số liệu xưởng tra từ Internet, kèm URL / giả định
│   ├── Tài liệu môn học\GiaoTrinh_HTTTDN.pdf
│   └── Tìm hiểu đề tài\       ← giải thích đề, thuật ngữ, lý do chọn xưởng locker
├── repo\
│   ├── erpnext\               ← clone frappe/erpnext — ĐANG Ở TAG v16.35.0 — CHỈ ĐỌC
│   ├── frappe\                ← clone frappe/frappe — còn ở nhánh develop, chưa chuyển tag — CHỈ ĐỌC
│   └── frappe_docker\         ← clone frappe/frappe_docker (file pwd.yml để chạy ERPNext)
└── TaiLieu_MRP_Locker\        ← kho tài liệu xưởng = nguyên liệu cho RAG cuối kỳ
    ├── 01_TaiLieu_ERPNext\    (bookmark docs ERPNext)
    ├── 02_SanPham\            catalogue, kích thước, bản vẽ
    ├── 03_MayMoc\             manual máy, thông số
    ├── 04_AnToan\             QCVN
    ├── 05_HoaChat\            MSDS
    ├── 06_SOP\                quy trình tự soạn
    ├── 07_MasterData\         file Excel để Data Import vào ERPNext
    └── 08_BaoCao\             ảnh chụp màn hình, báo cáo
```

**Quy ước tên file trong `TaiLieu_MRP_Locker\`:** `[Loại]_[Máy hoặc công đoạn]_[Tên ngắn].[đuôi]`
— ví dụ `ATLD_Han_QCVN-03-2011.pdf`, `SOP_ChanGap_CaiDatGocChan.docx`,
`Manual_MayDotCNC_Durma.pdf`. Tên file sẽ trở thành siêu dữ liệu (metadata) khi nạp vào RAG,
nên đặt đúng ngay từ đầu. Chỉ để **tài liệu của xưởng** trong thư mục này — file kế hoạch,
ghi chú học tập không được nằm đây, vì toàn bộ thư mục sẽ bị nạp vào chatbot.

## 2. Nền tảng kỹ thuật

| Thành phần | Vai trò |
|---|---|
| **Frappe Framework** (Python) | Bộ khung — giống quan hệ Laravel ↔ website viết bằng Laravel |
| **ERPNext** | Ứng dụng ERP chạy trên Frappe; phân hệ trọng tâm là `erpnext/manufacturing/` |
| **MariaDB** | Cơ sở dữ liệu chính |
| **Redis** | Bộ nhớ đệm + hàng đợi việc chạy nền (background job) |
| **bench** | Công cụ dòng lệnh quản lý Frappe: tạo site, cài app, migrate, chạy server |
| **frappe_docker** | Cách cài được chọn — dựng sẵn web + MariaDB + Redis + worker bằng Docker |

**Kiến trúc cần nắm (metadata-driven):** mọi thứ là **DocType** — một bản khai báo loại
chứng từ (file `.json`) kèm logic (file `.py`, `.js`). Từ khai báo đó Frappe tự sinh bảng
`tab<Tên DocType>` trong MariaDB, form, phân quyền, REST API.

**Vị trí code phân hệ sản xuất:** `repo/erpnext/erpnext/manufacturing/doctype/`
— trọng tâm là `bom/`, `production_plan/`, `work_order/`, `job_card/`, `workstation/`,
`operation/`, `routing/`, `manufacturing_settings/`.

**Lưu ý phiên bản:** `pwd.yml` của frappe_docker chạy **ERPNext v16.35.0**, và `repo/erpnext` đã
được chuyển về đúng tag này. Nhánh `develop` khác bản cài khá nhiều (có thư mục `services/`,
`scheduling/` mà v16.35.0 không có), nên **không đọc `develop`** để giải thích hệ thống.
`repo/frappe` chưa chuyển tag — cần đọc phiên bản Frappe đi kèm từ container
(`bench version`) rồi mới chuyển.

## 3. Mô hình nghiệp vụ đã chốt

Chi tiết từng bước ở `docs/KeHoach_DoAn_MRP_Locker.md`. Những thứ cố định, không tự đổi:

- **Company:** "Cơ khí Kim loại tấm", tiền tệ VND.
- **Cây kho:** NVL → Bán thành phẩm → WIP tại xưởng → Thành phẩm → Phế phẩm.
- **BOM 3 cấp:** `LOCKER-6N` ← `THAN-01` (cụm thân × 1) + `CANH-01` (cánh cửa × 6) + phụ kiện.
  Kiểm tra nhanh: BOM Explorer với 100 tủ phải ra **600 cánh cửa**.
- **7 Workstation / 7 Operation:** đột CNC, chấn CNC, hàn MIG, mài, tẩy dầu/phosphat,
  sơn tĩnh điện + sấy, lắp ráp & đóng gói.
- **Điểm đặc thù để phân tích:** công đoạn tính **theo cái** (đột, chấn, hàn) xung đột với
  công đoạn tính **theo mẻ** (sơn, sấy) khi hoạch định năng lực.
- **Hai kịch bản bắt buộc:** đơn 100 tủ giao sau 45 ngày (thuận lợi) và giao sau 15 ngày
  (quá tải năng lực).

Làm theo thứ tự **từ dưới lên**: master data (Company, UOM, kho, Item) → máy/công đoạn →
BOM cấp thấp → BOM cấp cao → chứng từ giao dịch. Làm ngược sẽ bị chặn vì thiếu dữ liệu nền.

## 4. Làm việc nhóm

- Đồ án làm **nhóm**; người dùng là **nhóm trưởng (lead)**, hiện đang tự thiết lập nền tảng
  ban đầu. Sprint và phân công sẽ tạo sau — **tạm thời bỏ qua yếu tố nhóm**, coi mọi bước là
  của người dùng. Khi có bảng phân công, ghi vào đây và bật lại quy tắc không làm lấn phần.
- Gợi ý chia việc khi lập sprint (từ tài liệu tìm hiểu đề): một người dựng môi trường Docker,
  một người dựng master data (phần tốn thời gian nhất), một người đọc code manufacturing.
- **Dữ liệu master là tài sản chung:** mọi thứ nhập vào ERPNext phải có file Excel gốc trong
  `TaiLieu_MRP_Locker/07_MasterData/` để cả nhóm cài lại được trong 15 phút.
- **Tài liệu:** `docs/KeHoach_DoAn_MRP_Locker.md` là **bản chuẩn duy nhất** của kế hoạch.
  Không giữ bản sao ở nơi khác (bản sao sẽ lạc hậu ngay khi có người sửa).

## 5. Tài liệu tham chiếu

**Giáo trình HTTT Doanh nghiệp** (TS. Trịnh Công Duy, ĐHBK Đà Nẵng, 2026) —
`docs/Tài liệu môn học/GiaoTrinh_HTTTDN.pdf`. Ưu tiên dùng định nghĩa và cách gọi tên của
giáo trình khi giải thích và khi viết báo cáo:

| Nội dung | Vị trí |
|---|---|
| TPS và ERP, các phân hệ | Chương 8, tr. 48–52 |
| Trợ lý AI nhúng trong ERP (Joule, Copilot) | Mục 8.2.5, tr. 51 |
| SCM — vì sao mua hàng gắn với sản xuất | Chương 9 |
| Embedding và vector database | Mục 3.5, tr. 23 |
| Pipeline RAG — nạp dữ liệu / truy vấn | Mục 10.4.2 – 10.4.3, tr. 63–64 |
| Prompt engineering, system prompt | Mục 10.4.4, tr. 65 |
| Đánh giá chất lượng RAG (3 tiêu chí) | Mục 10.4.5, tr. 65 |
| AI Agent (hướng phát triển) | Chương 11 |

**Tài liệu kỹ thuật:** `docs.frappe.io/erpnext` (nghiệp vụ), `docs.frappe.io/framework`
(DocType, Hooks, Background Jobs, Permissions, REST API), `github.com/frappe/frappe_docker`.
Nguyên tắc: **làm trước, tra sau** — mỗi lần kẹt chỉ mở đúng một trang cần cho bước đó.

## 6. Sản phẩm phải nộp

**Giữa kỳ:**
- Hệ thống chạy được với dữ liệu xưởng locker đầy đủ.
- Demo trọn vòng: Sales Order → Production Plan → Material Request → Purchase Order →
  Purchase Receipt → Work Order × 3 → Job Card → Stock Entry → Delivery Note → Sales Invoice.
- Kịch bản quá tải: chỉ ra nút thắt cổ chai, tính tay đối chiếu, thử ít nhất một phương án xử lý.
- **Bảng ánh xạ "thao tác trên giao diện ↔ file/hàm trong repo".**
- Báo cáo + video demo dự phòng.

**Cuối kỳ:** pipeline RAG có trích dẫn nguồn, custom app tích hợp vào ERPNext (DocType riêng,
whitelisted API, giao diện chat trên tablet), gắn tài liệu với Item/Workstation/Operation,
phân quyền, giọng nói (STT/TTS), **bảng đánh giá trên bộ 30 câu hỏi soạn trước**.

## 7. Ba thói quen bắt buộc

1. **Chụp màn hình ngay lúc làm**, bỏ vào `TaiLieu_MRP_Locker/08_BaoCao/`. Nhắc người dùng
   ở cuối mỗi bước có kết quả hiển thị trên giao diện.
2. **Giữ file Excel master data** — sẽ phải cài lại hệ thống ít nhất một lần.
3. **Ghi nhật ký một dòng mỗi buổi** vào bảng "Nhật ký tiến độ" cuối file kế hoạch — cuối kỳ
   nó thành phần "quá trình thực hiện" của báo cáo.

## 8. Cách làm việc từ 2026-09-22: Claude thực hiện, người dùng theo dõi

- Claude trực tiếp chạy lệnh và nạp dữ liệu; người dùng theo dõi để hiểu luồng. Trước mỗi khối
  việc lớn: trình bày kế hoạch, **chờ người dùng nhắn "ok"**.
- **`docs/NhatKy_ThucHien.md`** ghi theo đúng thứ tự từng thao tác: lệnh / API đã gọi → thay đổi
  gì → dữ liệu nằm ở đâu (bảng nào). Đây là thứ người dùng đọc để học, nên ghi ngay sau khi làm.
- Script nạp dữ liệu đặt ở `Project/scripts/`, dữ liệu gốc (CSV) ở
  `TaiLieu_MRP_Locker/07_MasterData/`, nguồn gốc số liệu ở `docs/NguonDuLieu_MasterData.md`.
- Bước cần người dùng thao tác (hộp thoại quyền quản trị UAC, khởi động lại, bấm chấp nhận
  điều khoản) phải báo trước.

## 9. ✅ TRẠNG THÁI — đọc mục này đầu tiên khi tiếp tục (cập nhật 2026-09-27)

**Hệ thống đã chạy được.** ERPNext v16.35.0 tại http://localhost:8080 (`Administrator` / `admin`),
công ty CKKLT, đã có dữ liệu thật và đã chạy trọn vòng đời MRP cho đơn 100 tủ.

Bật lại sau khi tắt máy: mở Docker Desktop, đợi "Engine running", rồi
`docker compose -f "<Project>
eporappe_docker\pwd.yml" up -d`.
Tắt: `... stop`. **Không bao giờ dùng `down -v`** (xóa sạch dữ liệu).

| Giai đoạn của kế hoạch | Trạng thái |
|---|---|
| A. Dựng hệ thống | ✅ Docker 4.91.0, 11 container, site `frontend`, Setup Wizard xong |
| B. Tìm dữ liệu thật | ◐ phần lớn xong — còn thiếu ở mục 7 của `docs/NguonDuLieu_MasterData.md` |
| C. Nạp dữ liệu nền | ✅ 10 vật tư, 3 BOM, 7 trạm máy, 7 công đoạn, 5 kho, lịch nghỉ 2026 |
| D. Chạy vòng đời MRP | ✅ 100 tủ vào kho thành phẩm, giá vốn 1.337.717 đ/tủ |
| E. Bàn giao | ✅ `docs/BAO-CAO-ChayHeThong-27-09.md` + `docs/NhatKy_ThucHien.md` |

**Người dùng đã đặt hàng cho lần sau:** trao đổi phần **giới thiệu Docker và cách dùng** —
Docker là gì, image / container / volume / compose, các lệnh hay dùng để bật tắt và xem ERPNext
đang chạy. Dạy theo mục 5 của `CLAUDE.md` chung: chia task nhỏ, mỗi task có dòng "Xong khi:".

**Việc tiếp theo có thể chọn:**
1. Kịch bản quá tải năng lực (Bước 1.7) — kiểm chứng phát hiện ở mục 5 bài trình bày.
2. Mở rộng dữ liệu lên đủ ~30 vật tư và tra nốt số liệu còn thiếu nguồn.
3. Chặng 1–2 của `docs/_cu/LoTrinh_HieuRepo.md` — xem DocType ở 4 nơi, bản đồ repo.
4. Delivery Note + Sales Invoice để khép vòng bán hàng.

**Ba phát hiện đã ghi trong báo cáo** (dùng được cho bài bảo vệ): hàm của nút bấm không tự lưu;
ERPNext chặn hai phiếu công đoạn chồng giờ trên cùng máy; lỗi nhân đôi chi phí giờ máy trong
`bom.py` khi phiếu công đoạn đã xác nhận.

**Cần sửa ở kế hoạch đồ án khi rảnh:**
- Bước 1.3 / 1.5: thép **0,6 mm** (không phải 0,7 / 0,8), bỏ "lưới thông gió", thêm tấm nóc + đáy.
- Bước 1.7: đơn giao 15 ngày **không tự báo lỗi năng lực** — ERPNext chỉ báo khi vượt
  `Capacity Planning For (Days)`.
