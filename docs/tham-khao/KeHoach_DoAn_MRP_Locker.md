# KẾ HOẠCH ĐỒ ÁN — Chủ đề 3: Smart Manufacturing & MRP trên ERPNext

**Xưởng mô phỏng:** Xưởng gia công cơ khí kim loại tấm
**Sản phẩm:** Tủ locker sắt 6 ngăn — mã `LOCKER-6N`
**Repo:** https://github.com/frappe/erpnext

**Nguyên tắc xuyên suốt:** làm trước, tra sau. Mỗi bước bắt tay vào việc ngay, chỉ đọc đúng trang tài liệu cần cho bước đó.

Đơn vị tính: **buổi tự học** (~2–3 tiếng).

---

## MỤC LỤC

- [Bước 0 — Dựng kho tài liệu](#bước-0--dựng-kho-tài-liệu-1-buổi)
- [PHẦN 1 — MRP, BOM, hoạch định năng lực (giữa kỳ)](#phần-1--mrp-bom-hoạch-định-năng-lực-giữa-kỳ)
- [PHẦN 2 — Chatbot RAG (cuối kỳ)](#phần-2--chatbot-rag-cuối-kỳ)
- [Ba thói quen giữ cho khỏi mất thời gian](#ba-thói-quen-giữ-cho-khỏi-mất-thời-gian)
- [Nhật ký tiến độ](#nhật-ký-tiến-độ)

---

# BƯỚC 0 — Dựng kho tài liệu (1 buổi)

Làm đúng một lần, dùng cho cả hai phần. Quan trọng nhất là **đặt tên file theo quy ước ngay từ đầu**, vì cuối kỳ chính những file này sẽ được nạp vào RAG và tên file sẽ thành siêu dữ liệu.

## Cấu trúc thư mục

```
DoAn_MRP_Locker/
├── 01_TaiLieu_ERPNext/      (bookmark là đủ, không cần tải)
├── 02_SanPham/              catalogue, kích thước, bản vẽ
├── 03_MayMoc/               manual máy, thông số
├── 04_AnToan/               QCVN
├── 05_HoaChat/              MSDS
├── 06_SOP/                  quy trình tự soạn
├── 07_MasterData/           file Excel để import
└── 08_BaoCao/               ảnh chụp màn hình, báo cáo
```

## Quy ước tên file

`[Loại]_[Máy hoặc công đoạn]_[Tên ngắn].pdf`

Ví dụ:
- `ATLD_Han_QCVN-03-2011.pdf`
- `SOP_ChanGap_CaiDatGocChan.docx`
- `BanVe_CanhCua_KhaiTrien.pdf`
- `Manual_MayDotCNC_Durma.pdf`

## Danh sách tải

| ☐ | Cần gì | Tìm ở đâu | Ghi chú |
|---|---|---|---|
| ☐ | QCVN 03:2011/BLĐTBXH — an toàn máy hàn điện | thuvienphapluat.vn, kiemdinhisc.com | Quan trọng nhất, xưởng có hàn MIG |
| ☐ | QCVN 09:2012/BLĐTBXH — dụng cụ điện cầm tay | như trên | Cho máy mài |
| ☐ | QCVN 07:2012/BLĐTBXH — thiết bị nâng | như trên | Cho pa lăng, xe nâng |
| ☐ | QCVN về gia công cơ khí | như trên | Bao quát chung |
| ☐ | Catalogue tủ locker sắt | Website Hòa Phát, Xuân Hòa | Lấy kích thước, độ dày thép tấm, loại khóa thật |
| ☐ | Bảng tra trọng lượng thép tấm | Tìm "bảng tra trọng lượng thép tấm" | Để tính định mức theo kg |
| ☐ | Manual máy chấn CNC | Website Durma / Yawei / Amada, mục Download | Bản tiếng Anh cũng được |
| ☐ | Manual máy đột CNC | như trên | |
| ☐ | Manual máy hàn MIG | Website hãng máy hàn | |
| ☐ | MSDS bột sơn tĩnh điện | Website nhà cung cấp sơn tĩnh điện VN | Tìm "MSDS bột sơn tĩnh điện" |

**Nguồn tải QCVN:**
- https://kiemdinhisc.com/van-ban-phap-luat/danh-muc-van-ban-an-toan
- https://antoanmiennam.com/tong-hop-quy-chuan-ky-thuat-an-toan-qcvn
- https://thuvienphapluat.vn/chinh-sach-phap-luat-moi/vn/ho-tro-phap-luat/tu-van-phap-luat/61217/tong-hop-quy-chuan-ky-thuat-quoc-gia-qcvn-ve-an-toan-lao-dong

> Tải **bản PDF gốc kèm số hiệu và ngày ban hành**, đừng lấy bài tóm tắt của các công ty dịch vụ. Chatbot cần trích dẫn được "QCVN 03:2011/BLĐTBXH, mục 2.3".

Tải được 8–12 file là đủ để bắt đầu. SOP tự soạn để sau, ở Bước 2.1.

---

# PHẦN 1 — MRP, BOM, hoạch định năng lực (giữa kỳ)

**Kết quả cuối Phần 1:** hệ thống chạy được, có dữ liệu xưởng locker đầy đủ, chạy trọn vòng từ đơn hàng đến thành phẩm, và một kịch bản quá tải năng lực được phân tích.

**Tổng: ~9–10 buổi.**

---

## ☐ Bước 1.1 — Cài đặt (1 buổi)

**Làm:** Cài ERPNext bằng `frappe_docker`. Tạo site, chạy setup wizard.

**Tra:** README repo `frappe/frappe_docker` trên GitHub, phần hướng dẫn cài nhanh.

**Xong có:** Đăng nhập được vào giao diện.

> **Chốt chặn thời gian:** hết buổi thứ hai vẫn chưa lên thì dừng, đăng ký bản dùng thử miễn phí trên frappecloud.com. Docker để gỡ sau — dù sao cũng phải dùng nó cho môn Kiến trúc hướng dịch vụ.

---

## ☐ Bước 1.2 — Công ty, đơn vị tính, cây kho (1 buổi)

**Làm theo đúng thứ tự:**

1. ☐ Company: "Cơ khí Kim loại tấm", tiền tệ VND, năm tài chính
2. ☐ UOM: kg, tấm, m², cái, bộ — khai quy đổi tấm thép 1220×2440×0,8mm ra kg
3. ☐ Warehouse (cây kho):
   - Kho nguyên vật liệu
   - Kho bán thành phẩm
   - Kho WIP tại xưởng
   - Kho thành phẩm
   - Kho phế phẩm

**Tra:** `docs.frappe.io/erpnext` — các trang Company Setup, UOM, Warehouse. Chỉ đọc đúng trang đang làm.

**Xong có:** Khung tổ chức để nhập vật tư.

---

## ☐ Bước 1.3 — Danh mục vật tư (1 buổi)

**Làm:** Tạo ~30–35 Item, chia nhóm:

- ☐ Thép tấm cán nguội SPCC 0,7mm và 0,8mm
- ☐ Vật tư hàn: dây hàn MIG, khí CO₂
- ☐ Sơn: bột sơn tĩnh điện, dung dịch tẩy dầu
- ☐ Phụ kiện: bản lề, khóa chốt, chân đế nhựa, lưới thông gió
- ☐ Bao bì: thùng carton, xốp chèn
- ☐ Bán thành phẩm: `THAN-01` (cụm thân), `CANH-01` (cánh cửa), các tấm chi tiết
- ☐ Thành phẩm: `LOCKER-6N`

Mỗi Item đặt: nhóm hàng, UOM, có tồn kho hay không, mua hay sản xuất, thời gian chờ mua (lead time), mức tồn tối thiểu (reorder level) cho vật tư chính.

**Mẹo tiết kiệm:** dùng **Data Import** — tải file mẫu, điền Excel, nạp lên. Nhanh hơn gõ tay gấp nhiều lần, và giữ được file Excel trong `07_MasterData/` để cài lại khi cần.

**Tra:** `docs.frappe.io/erpnext` — trang Item; trang Data Import bên Framework.

**Xong có:** Danh mục vật tư đầy đủ + file Excel gốc.

---

## ☐ Bước 1.4 — Máy và công đoạn (nửa buổi)

**Làm:**

1. ☐ **Workstation** — 7 trạm, mỗi trạm khai giờ làm việc và chi phí/giờ:
   - Máy đột CNC
   - Máy chấn CNC
   - Trạm hàn MIG
   - Trạm mài
   - Bể tẩy dầu / phosphat
   - Buồng sơn tĩnh điện + lò sấy
   - Bàn lắp ráp & đóng gói
2. ☐ **Operation** — 7 công đoạn, mỗi cái gắn trạm mặc định
3. ☐ **Holiday List** và giờ làm việc công ty

**Tra:** `docs.frappe.io/erpnext/operation` và trang Workstation. Hai trang này ngắn, ~10 phút.

**Xong có:** Bộ máy móc để gắn vào BOM.

---

## ☐ Bước 1.5 — BOM 3 cấp (1,5 buổi)

Trái tim của Phần 1. **Làm từ dưới lên**, không làm ngược.

### Cây BOM mục tiêu

```
LOCKER-6N  Tủ locker 6 ngăn                 ← thành phẩm
├── THAN-01   Cụm thân tủ        × 1        ← bán thành phẩm
│   ├── Tấm hông (SPCC 0,8mm)      × 2
│   ├── Tấm lưng                   × 1
│   ├── Vách ngăn                  × 5
│   └── Dây hàn MIG            0,4 kg
├── CANH-01   Cánh cửa ngăn      × 6        ← bán thành phẩm
│   ├── Tấm cánh (SPCC 0,7mm)      × 1
│   ├── Bản lề                     × 2
│   ├── Khóa chốt                  × 1
│   └── Lưới thông gió dập lỗ      × 1
├── Chân đế nhựa              × 4
├── Bột sơn tĩnh điện       1,2 kg
└── Thùng carton + xốp chèn   × 1
```

### Thứ tự làm

1. ☐ BOM `THAN-01` — gắn công đoạn: đột → chấn → hàn → mài
2. ☐ BOM `CANH-01` — gắn công đoạn: đột → chấn
3. ☐ BOM `LOCKER-6N` — gắn công đoạn: tẩy dầu → sơn + sấy → lắp ráp → đóng gói

Mỗi công đoạn **nhớ điền thời gian theo phút cho một đơn vị**. Con số tự ước, ghi lại căn cứ vào báo cáo.

**Tra:** `docs.frappe.io/erpnext/bill-of-materials` và trang Managing Multi-level BOM. Đọc kỹ trang thứ hai — chỗ hay sai nhất.

**Kiểm tra:** mở **BOM Explorer**, nhập 100 tủ, phải ra 600 cánh cửa. Ra sai là BOM sai.

---

## ☐ Bước 1.6 — Chạy vòng đời MRP lần đầu (1 buổi)

**Kịch bản thuận lợi:** đơn 100 tủ, giao sau 45 ngày.

| ☐ | Bước | Chứng từ |
|---|---|---|
| ☐ | Nhận đơn khách | Sales Order |
| ☐ | Chạy MRP, xem bảng thiếu hụt | **Production Plan** |
| ☐ | Sinh yêu cầu mua | Material Request |
| ☐ | Đặt nhà cung cấp | Purchase Order |
| ☐ | Nhận hàng | Purchase Receipt |
| ☐ | Lệnh sản xuất từng cấp BOM | Work Order × 3 |
| ☐ | Bấm start/stop từng công đoạn | Job Card |
| ☐ | Xuất NVL ra xưởng | Stock Entry — Material Transfer for Manufacture |
| ☐ | Nhập thành phẩm | Stock Entry — Manufacture |
| ☐ | Giao hàng | Delivery Note |
| ☐ | Xuất hóa đơn | Sales Invoice |

☐ Mở các báo cáo: BOM Stock Report, Production Planning Report, Work Order Summary, Production Analytics — giải thích được từng con số.

> **Chụp màn hình ngay lúc làm**, bỏ vào `08_BaoCao/`. Đừng đợi làm xong rồi chạy lại để chụp.

**Tra:** `docs.frappe.io/erpnext` — các trang Production Plan, Work Order, Job Card, Stock Entry. Mỗi lần kẹt mở đúng một trang.

---

## ☐ Bước 1.7 — Kịch bản quá tải năng lực (1 buổi)

**Đây là điểm nhấn của bài giữa kỳ.**

**Làm:** Vẫn đơn 100 tủ nhưng giao sau 15 ngày. Hệ thống sẽ không xếp được lịch máy và báo lỗi năng lực.

Rồi phân tích:

1. ☐ Trạm nào là nút thắt cổ chai? Tính tay: `600 cánh × thời gian chấn ÷ 8 giờ/ngày = ? ngày`
2. ☐ Ba phương án xử lý:
   - Tăng ca (sửa giờ làm việc của Workstation)
   - Thêm máy (tạo Workstation thứ hai)
   - Lùi hạn giao
3. ☐ Thử một phương án, chạy lại, chụp kết quả
4. ☐ Nghịch tham số `Capacity Planning For (Days)` trong Manufacturing Settings để hiểu nó làm gì

**Tra:** `docs.frappe.io/erpnext` — trang Manufacturing Settings và Capacity Planning.

**Xong có:** Phần chứng minh hiểu bản chất, không chỉ bấm nút.

---

## ☐ Bước 1.8 — Giờ mới đọc code (1–2 buổi)

Đến đây mọi thứ trong code đều có đối chiếu trong đầu.

**Làm:** Mở `erpnext/manufacturing/doctype/`, đọc 4 file, mỗi file chỉ cần trả lời một câu hỏi:

| ☐ | File | Câu hỏi cần trả lời |
|---|---|---|
| ☐ | `bom/bom.py` | Nó nổ định mức đa cấp bằng hàm nào? |
| ☐ | `production_plan/production_plan.py` | Nó tính ra con số thiếu hụt ở đâu? |
| ☐ | `work_order/work_order.py` | Nó sinh Job Card và xếp lịch máy ở hàm nào? |
| ☐ | `job_card/job_card.py` | Nó ghi nhận thời gian thực tế thế nào? |

☐ Song song nắm 3 khái niệm khung: **DocType** là gì, **`hooks.py`** để làm gì, **background job** chạy ở đâu.

**Tra:** `docs.frappe.io/framework` — phần DocType, Hooks, Background Jobs. Chỉ đọc tổng quan.

**Xong có:** **Bảng ánh xạ "thao tác trên giao diện ↔ file/hàm trong repo"**. Ngắn thôi, nhưng là thứ gây ấn tượng nhất khi bảo vệ.

---

## ☐ Bước 1.9 — Báo cáo giữa kỳ (1 buổi)

**Cấu trúc — viết theo đúng thứ tự đã làm:**

1. ☐ Doanh nghiệp mô phỏng và bài toán
2. ☐ Kiến trúc ERPNext + sơ đồ DocType + bảng ánh xạ
3. ☐ Mô hình hóa nghiệp vụ (cây kho, BOM 3 cấp, routing) — **ghi rõ giả định và căn cứ**
4. ☐ Hai kịch bản và kết quả
5. ☐ Phân tích nút thắt năng lực
6. ☐ Hạn chế hiện tại và hướng cuối kỳ

**Tra:** Giáo trình Chương 8, mục 8.2 — dùng định nghĩa ERP và các phân hệ của chính giáo trình để trích dẫn phần mở đầu.

☐ **Quay video demo dự phòng** phòng khi máy trở chứng lúc bảo vệ.

---

# PHẦN 2 — Chatbot RAG (cuối kỳ)

**Kết quả cuối Phần 2:** chatbot nằm trong ERPNext, thợ hỏi bằng giọng nói, trả lời kèm trích dẫn nguồn, tôn trọng phân quyền.

**Tổng: ~9 buổi.**

---

## ☐ Bước 2.1 — Gom tài liệu và soạn SOP (1,5 buổi)

**Làm ngay sau giữa kỳ, không trì hoãn.** Đây là nguyên liệu của mọi thứ phía sau.

1. ☐ Hoàn thiện thư mục từ Bước 0, nâng lên ~30–40 tài liệu
2. ☐ **Tự soạn 8–12 SOP** dựa trên manual máy + QCVN đã tải
   > Đây không phải bịa: trong thực tế SOP của xưởng chính là do kỹ thuật viết ra từ hai nguồn đó. Ghi rõ tham chiếu ở cuối mỗi SOP.
3. ☐ Tự vẽ 5–8 bản vẽ kỹ thuật (AutoCAD): khai triển tấm hông, cánh cửa, bản vẽ lắp
4. ☐ **Soạn ngay 30 câu hỏi kiểm định kèm đáp án chuẩn**, kiểu câu hỏi thật của thợ:
   - "Máy chấn cài góc bao nhiêu cho thép tấm 0,8 ly?"
   - "Hàn MIG phải đeo đồ bảo hộ gì?"
   - "Khoảng cách lỗ lưới thông gió cánh cửa là bao nhiêu?"

> Bước 4 làm **ngay lúc này**, không phải lúc cuối — nếu để cuối, bạn sẽ vô thức soạn câu hỏi theo những gì chatbot trả lời được.

---

## ☐ Bước 2.2 — RAG tối giản, chạy ngoài ERPNext (1,5 buổi)

Làm chatbot chạy được trước, tích hợp sau. Nếu vướng khâu tích hợp thì vẫn còn thứ để demo.

**Giai đoạn nạp dữ liệu:**
- ☐ Đọc file (chỉ 5 file thôi)
- ☐ Chia đoạn (chunking)
- ☐ Tạo embedding
- ☐ Lưu vào CSDL vector

**Giai đoạn truy vấn:**
- ☐ Câu hỏi → embedding
- ☐ Truy hồi k đoạn gần nghĩa nhất
- ☐ Ghép prompt
- ☐ LLM sinh câu trả lời **kèm trích dẫn nguồn**

☐ Viết **system prompt chống bịa**: chỉ trả lời theo tài liệu; không có thì nói không có và đề nghị hỏi tổ trưởng; luôn ghi tên tài liệu và số trang.

**Tra:**
- Giáo trình mục **10.4.2 và 10.4.3** (tr. 63–64) — sơ đồ chuẩn, làm theo đúng nó
- Giáo trình mục **10.4.4** (tr. 65) — mẫu system prompt, sửa lại cho xưởng cơ khí
- Docs LangChain hoặc LlamaIndex; docs Chroma hoặc Qdrant

---

## ☐ Bước 2.3 — Nạp đủ tài liệu (nửa buổi)

- ☐ Mở rộng từ 5 file lên toàn bộ 30–40 file
- ☐ Gắn siêu dữ liệu cho mỗi tài liệu: thuộc máy nào, công đoạn nào, loại gì, ai được xem
- ☐ Chỉnh kích thước đoạn chia nếu truy hồi kém

**Tra:** Giáo trình mục 10.4.2, phần siêu dữ liệu đi kèm tài liệu.

---

## ☐ Bước 2.4 — Đưa vào ERPNext (2 buổi)

1. ☐ Tạo custom app riêng bằng `bench new-app` — **tuyệt đối không sửa vào thư mục `erpnext/`**
2. ☐ Tạo DocType riêng lưu chỉ mục tài liệu và log hội thoại
3. ☐ Viết whitelisted API cho giao diện gọi vào
4. ☐ Làm giao diện chat đơn giản, mở được trên tablet

**Tra:** `docs.frappe.io/framework` — App Development, Server Script, REST API, Custom DocType.

---

## ☐ Bước 2.5 — Ngữ cảnh và phân quyền (1 buổi)

**Bước ăn điểm cao nhất, đừng bỏ.**

- ☐ Gắn tài liệu với Item / Workstation / Operation trong ERPNext
- ☐ Khi thợ mở Job Card của mình, chatbot biết anh ta đang làm công đoạn nào trên máy nào → ưu tiên tài liệu của đúng máy đó
- ☐ Phân quyền: thợ đứng máy không thấy bản vẽ đầy đủ, không thấy giá thành

**Tra:**
- Giáo trình mục **8.2.5** (tr. 51) — phần SAP Joule và Copilot. Trích vào báo cáo để giải thích vì sao "trợ lý nhúng trong ERP" khác "chatbot rời"
- `docs.frappe.io/framework` — phần Permissions

---

## ☐ Bước 2.6 — Giọng nói (1 buổi)

- ☐ Chuyển giọng nói thành chữ ở đầu vào (STT)
- ☐ Đọc câu trả lời ở đầu ra (TTS)
- ☐ Lập danh sách từ chuyên ngành hay bị nghe nhầm để hiệu chỉnh: "chấn gấp", "phosphat", "mũi đột", "thép 0,8 ly"

**Tra:** Docs Whisper hoặc mô hình nhận dạng tiếng Việt đã chọn.

> **Dự phòng:** nếu nhận dạng tiếng Việt cho kết quả tệ, demo bằng gõ chữ và trình bày phần giọng nói như hạn chế đã biết. Đừng để nó chặn cả bài.

---

## ☐ Bước 2.7 — Đánh giá (nửa buổi)

☐ Chấm chatbot trên bộ 30 câu hỏi từ Bước 2.1, theo **ba tiêu chí của giáo trình (mục 10.4.5, tr. 65)**:

| Tiêu chí | Đo cái gì |
|---|---|
| Độ chính xác câu trả lời | So với đáp án chuẩn |
| Tính có căn cứ (groundedness) | Có thực sự dựa trên tài liệu truy hồi được, hay tự bịa |
| Chất lượng truy hồi | Các đoạn tìm về có chứa thông tin cần thiết không |

☐ Kiểm riêng vài câu **không có trong tài liệu** — xem nó chịu nói "không biết" hay vẫn bịa.

**Xong có:** Bảng số liệu đánh giá. Rất ít sinh viên làm bước này.

---

## ☐ Bước 2.8 — Báo cáo cuối kỳ (1 buổi)

Viết tiếp từ báo cáo giữa kỳ, **không viết lại**. Thêm:

- ☐ Kiến trúc RAG (vẽ lại hai pipeline)
- ☐ Thiết kế tích hợp vào ERPNext
- ☐ Kết quả đánh giá
- ☐ Hạn chế và hướng phát triển (ví dụ: mở rộng sang AI Agent — Chương 11 giáo trình)

---

# BA THÓI QUEN GIỮ CHO KHỎI MẤT THỜI GIAN

1. **Chụp màn hình ngay lúc làm.** Mỗi bước xong chụp liền, bỏ vào `08_BaoCao/`. Để cuối kỳ làm lại để chụp là mất 3 buổi.
2. **Giữ file Excel master data.** Sẽ phải cài lại hệ thống ít nhất một lần. Có Excel thì nạp lại 15 phút thay vì gõ lại 3 buổi.
3. **Ghi nhật ký một dòng mỗi buổi.** Hôm nay làm gì, kẹt ở đâu, tra trang nào. Cuối kỳ nó thành phần "quá trình thực hiện" trong báo cáo, viết không mất công.

## Cạm bẫy cần tránh

- **Phình phạm vi.** Sẽ có lúc nảy ra ý thêm dự báo nhu cầu bằng học máy, thêm IoT, thêm dashboard BI. Ghi hết vào mục "hướng phát triển" và **không làm**.
- **Để dồn tài liệu đến cuối.** Nếu đến sát hạn mới gom QCVN và soạn SOP thì chatbot sẽ chạy trên 5 file rời rạc, người chấm nhìn ra ngay.
- **Sửa thẳng vào `erpnext/`.** Mất hết khi cập nhật, và là lỗi giảng viên hay hỏi nhất.

---

# NHẬT KÝ TIẾN ĐỘ

| Ngày | Bước | Làm được gì | Kẹt ở đâu | Tra trang nào |
|---|---|---|---|---|
| 21/09/2026 | Bước 1.1 · T0.1 | Cài WSL2 bằng `wsl --install --no-distribution` (không kèm Ubuntu): WSL 2.7.14.0, kernel 6.18.33.2-2, `Default Version: 2` | Lệnh không nhắc khởi động lại nhưng vẫn phải restart; `wsl --status` báo "WSL1 is not supported" — vô hại, không dùng WSL1 | aka.ms/wslinstall |
| 22/09/2026 | Bước 1.1 · T0.2 (dở) + tìm dữ liệu | Clone frappe_docker (ERPNext v16.35.0); chuyển repo/erpnext về tag v16.35.0 và xác minh lại bảng ánh xạ; tra dữ liệu thật cho xưởng (mẫu Hòa Phát TU986, giá thép, phụ kiện, điện, lương, lịch nghỉ 2026) → docs/tham-khao/NguonDuLieu_MasterData.md | Cài Docker bằng winget quá chậm do mạng ~0,2 MB/giây — đã dừng, chờ đổi mạng hoặc dùng Frappe Cloud | hoaphat.net, thuvienphapluat.vn, luatvietnam.vn, yawei.vn |
| 27/09/2026 | Bước 1.1 – 1.6 | Cài Docker; dựng ERPNext v16.35.0 (11 container); thiết lập công ty CKKLT; nạp dữ liệu nền từ số liệu thật; chạy trọn vòng đời MRP đơn 100 tủ → 100 tủ vào kho thành phẩm, giá vốn 1.337.717 đ/tủ | 3 lỗi: PATH thiếu docker-credential; phiếu công đoạn chồng giờ trên cùng máy; ERPNext nhân đôi chi phí giờ máy (bom.py) — đã xử lý cả ba | erpnext v16.35.0: production_plan.py, work_order.py, bom.py |
| 05–06/10/2026 | Sơ đồ kiến trúc tổng thể · Bước 0 | Xong Bước 0 (đầu vào): dựng hồ sơ doanh nghiệp khách hàng (doanh nghiệp nhỏ ~40 người, chỉ locker, 1 cơ sở, 1 ca, 11 trạm); chốt bên tham gia, nhóm chức năng, quy mô, độ ổn định (lõi sập vài giờ + sao lưu), bảo mật (4 lớp) → docs/KienTrucHeThong/ | Lệch hướng sang nghiệp vụ MRP, phải tách ra NghiepVu_DeDanh.md; bản đầu ~120 người không khả thi về lương → chuyển doanh nghiệp nhỏ | Giáo trình 2.2–2.3, 8.1.4, 8.2.2–8.2.4, 13.3; Nghị định 80/2021; Bộ luật Lao động 2019 Đ.105, 107 |
| 06/10/2026 | Sơ đồ kiến trúc tổng thể · Bước 1–8 (bản đầu) | Chốt 5 quyết định (ERPNext lấp chỗ trống, giữ MISA; Frappe Cloud; 4 hệ thống ngoài; chatbot LLM ngoài + vector trong ERPNext; 8 khối mở rộng); viết đặc tả và vẽ sơ đồ 3 tầng (SVG, PNG, draw.io) | Đã kiểm trên repo: bảo trì của ERPNext là bảo trì cho khách → dùng phân hệ Tài sản; Frappe HR thiếu giới hạn tăng ca tháng/năm; Frappe Cloud chạy MariaDB 10.6 chưa có vector | repo erpnext v16.35.0 (hooks.py, company.json); docs.frappe.io/hr; frappe.io/cloud |
| 11–13/10/2026 | Sơ đồ triển khai + slide trình bày 13/10 | Sơ đồ triển khai (Internet cáp quang + 4G, MISA đám mây); slide 3 phần ghép từ Gemini + sơ đồ thật | Yêu cầu gửi Gemini quá nặng làm slide mãi chưa xong → rút còn nội dung chính | (bản cũ: `KienTrucHeThong/_cu/3_KienTruc_06-20-10/`) |
| 19–20/10/2026 | Quy mô + câu 1 nhu cầu + slide 20/10 | Mô hình quy mô bằng script; nhu cầu bản đầu; slide 20/10 | **Nhảy cóc**: chốt quy mô xong bỏ qua bộ chứng từ, làm vội kiến trúc và slide → phải đi lại đúng mạch hiện trạng → nhu cầu → hệ thống | Niên giám TCTK, báo cáo tài chính Xuân Hòa |
| 26–27/10/2026 | Kiến trúc · Bước 1 hiện trạng ✅ | Bức tranh doanh nghiệp 7 phần (7 mẫu tủ 1 cột, 52,5 tủ/ngày, 47 người, 19 máy); bộ chứng từ 73 giấy, kịch bản tháng 11 theo 11 loại ngày, 13 chỗ vướng; mọi số gắn nhãn Nguồn / Giả định | Hiện trạng từng bị dựng gượng ép cho có lỗi → chỉ giữ vướng do giới hạn công cụ; 20 DocType nhân sự thuộc Frappe HR → quyết định cài thêm | repo erpnext/frappe v16 (thư mục doctype/); giá Hòa Phát, Xuân Hòa |
| 27/10/2026 | Kiến trúc · Bước 2 nhu cầu ✅ | 5 nhu cầu, 15 yêu cầu con (khi nào · ai cần · ảnh hưởng · xong khi); ngân sách giám đốc: lần đầu ≤ 190 tr, mỗi tháng ≤ 9,5 tr; bổ sung hiện trạng công nghệ thông tin; chạy lại mô hình (lãi 73,0 tr/tháng); gom bản cũ về một `_cu/` | Bước 1 bỏ sót thiết bị công nghệ thông tin; "IT thuê ngoài" là giả định sai — doanh nghiệp không có IT | meinvoice.vn (giá hóa đơn điện tử), đại lý chữ ký số Viettel CA |
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |

---

# THAM CHIẾU NHANH

**Giáo trình HTTT Doanh nghiệp (TS. Trịnh Công Duy, ĐHBK Đà Nẵng, 2026):**

| Nội dung | Vị trí |
|---|---|
| TPS và ERP, các phân hệ | Chương 8, tr. 48–52 |
| Trợ lý AI nhúng trong ERP (Joule, Copilot) | Mục 8.2.5, tr. 51 |
| Embedding và vector database | Mục 3.5, tr. 23 |
| Pipeline RAG — nạp dữ liệu | Mục 10.4.2, tr. 63 |
| Pipeline RAG — truy vấn | Mục 10.4.3, tr. 64 |
| Prompt engineering, system prompt | Mục 10.4.4, tr. 65 |
| Đánh giá chất lượng RAG | Mục 10.4.5, tr. 65 |
| AI Agent (hướng phát triển) | Chương 11 |

**Tài liệu kỹ thuật:**

| Nội dung | Địa chỉ |
|---|---|
| ERPNext Manufacturing | docs.frappe.io/erpnext/manufacturing |
| Bill of Materials | docs.frappe.io/erpnext/bill-of-materials |
| Operation / Workstation | docs.frappe.io/erpnext/operation |
| Frappe Framework | docs.frappe.io/framework |
| Cài đặt bằng Docker | github.com/frappe/frappe_docker |
| Mã nguồn | github.com/frappe/erpnext |
