
Viết ngày 12/12/2026 cho Lập, Kim, Tuấn Anh đọc và làm nguồn cho slide (không nộp). Chỉ dùng tài liệu có trong `Project/docs`; không bật Docker, không gọi ERPNext.

**Quy ước nhãn.** `(Nguồn: …)` = đoạn lấy từ file đó. `[suy luận]` = Claude tự nối ý, không có nguyên văn trong tài liệu. Số mang nhãn **Giả định** trong nguồn (ví dụ Giả định G33 là số đặt ra cho mô hình xưởng, chưa đo thật) thì giữ nhãn. Số **đo thật** là số máy ERPNext ra khi nghiệm thu, đọc từ `trien-khai.md`.

**Mã khối.** K1 Bán hàng & công nợ khách · K2 Kế hoạch & sản xuất · K3 Kho & giao hàng · K4 Mua hàng & công nợ nhà cung cấp · K5 Máy & bảo trì · K6 Nhân sự – chấm công – lương · K7 Sản phẩm, giá thành & lãi đơn · K8 Báo cáo · K9 Đồng bộ kế toán (MISA) · K10 Tài liệu & tra cứu (RAG). Mã `K4.C3` đọc là "việc con số 3 (C3) của khối K4".

**Một điều dễ nhầm, đọc trước.** Đơn Bệnh viện D xuất hiện ở hai bộ số. Kịch bản tháng 11 gốc: **80 tủ** `LOCKER-6N` (gọi là "Đơn 3", hồ sơ lãi đơn `PROJ-0002`). Đơn demo trên hệ thống: **100 tủ** `LOCKER-6N`, hồ sơ lãi đơn `PROJ-0016`; tăng ca 40 giờ-người và xe thuê 6.000.000 giữ nguyên số kịch bản dù đơn lớn hơn 25% (Giả định) (Nguồn: docs/4-trien-khai/LUONG-TRON.md mục 6 số 2). Báo cáo này ghi rõ số nào thuộc bộ nào.

---

# ⑤ PHÂN RÃ VÀ CHỌN VIỆC TRỌNG TÂM

## 5.1 Từ 10 khối ra 67 việc con

### Vì sao phải phân rã

Một hệ thống thông tin cho cả xưởng quá lớn để thiết kế một lần. Nhóm chia theo hai tầng: **khối** (một mảng nghiệp vụ, ví dụ "Kho & giao hàng") rồi **việc con** (một việc nhỏ trong khối, ví dụ "Nhập kho thành phẩm"). Nguyên tắc dừng chia: *"mỗi chức năng là một việc, một vai trò làm, ra một kết quả rõ"* (Nguồn: docs/3-module/K7-san-pham-gia-thanh-lai/thiet-ke.md mục 1.1).

Ví dụ trong xưởng locker: "Tính giá thành chuẩn" (kế toán làm, ra giá vốn một tủ) và "Đặt giá bán theo kênh" (giám đốc làm, ra bảng giá) bị tách thành hai việc con vì *"khác người, khác kết quả (chi phí ≠ giá bán; kế toán ≠ giám đốc)"* (Nguồn: cùng file, mục 1.1, dòng "Kiểm phép thử"). Nếu gộp, không biết ai chịu trách nhiệm số nào và không kiểm được "xong chưa".

Khung lý thuyết của nhóm: 2 tầng (khối / việc con) × 2 loại quy trình (nghiệp vụ / tin học hóa), làm theo thứ tự ① luồng tổng quát khối → ② từng bước một việc → ③ từng bước trên hệ thống (chính là đặc tả cấu hình) → ④ luồng chứng từ của khối (Nguồn: docs/3-module/README.md, đoạn đầu). Chuỗi 9 bước đầy đủ:

| # | Bước | Ra cái gì |
|---|---|---|
| 1 | ① Phân rã khối | Bảng việc con mỗi khối: ai làm, giấy tờ, yêu cầu con |
| 2 | Fit-gap thô | Bảng "module ERPNext nào dùng, bỏ" (mục 5.2) |
| 3 | Tiêu chí chấp nhận | Mỗi khối 1–3 kịch bản lấy từ kịch bản tháng 11, có số tính tay |
| 4 | ② Quy trình nghiệp vụ | Bảng bước từng việc con |
| 5 | ③ Tin học hóa + fit-gap tinh | Bảng bước trên hệ thống: DocType, mức xây |
| 6 | ④ Luồng chứng từ + vai trò chung | Sơ đồ chứng từ, chỗ nối khối khác |
| 7 | Dựng | Cấu hình trong ERPNext |
| 8 | Nghiệm thu | Chạy kịch bản, số máy ra so số tính tay |
| 9 | Học, ôn, slide | — |

(Nguồn: docs/3-module/README.md mục 1.) Thêm một quy tắc "sát thực tế, demo được": mỗi việc con neo vào **một ngày cụ thể** của kịch bản tháng 11 và được đánh dấu **Demo** (chạy trên giao diện) hoặc **Trình bày** (chỉ nói) (Nguồn: cùng file).

Bốn khái niệm hay dùng, giải nghĩa một lần:

| Khái niệm | Nghĩa | Ví dụ xưởng locker |
|---|---|---|
| Giấy tờ | Một loại giấy / file / tin nhắn có thật ở xưởng, trong bộ chứng từ của hồ sơ doanh nghiệp | Báo giá; phiếu lĩnh vật tư; sổ giao ca |
| Nhu cầu | Cái xưởng cần mà hiện đang vướng (5 nhu cầu, mục 5.3) | "Hứa ngày giao có căn cứ" |
| Yêu cầu con | Một việc hệ thống **phải làm được** để thỏa nhu cầu, kiểm lại bằng kịch bản tháng 11 | 1.2 "Kế hoạch tuần một bản chung" |
| Việc con | Một việc nhỏ trong khối, có người làm và kết quả rõ; mỗi việc con ghi giấy tờ nó dùng và yêu cầu con nó đáp ứng | K2.C1 "Lập kế hoạch sản xuất tuần" |

(Nguồn: docs/1-ho-so-doanh-nghiep/NhuCau.md mục 2 đoạn mở đầu: *"Mỗi yêu cầu con là một việc hệ thống phải làm được"*; cột của bảng ① ở docs/3-module/README.md mục 3.)

### Bảng 10 khối → 67 việc con

Số việc con: 11 + 7 + 10 + 6 + 5 + 10 + 5 + 4 + 5 + 4 = **67** (phép cộng từ bảng bên dưới; khớp con số 67 mà báo cáo thiết kế ghi: "67 việc con, Lập duyệt 09/12", docs/3-module/BAO-CAO-THIET-KE-09-12.md).

| Khối | Tên | Người phụ trách (chia việc nhóm) | Vai trò thật làm các việc con | Số việc con |
|---|---|---|---|---|
| K1 | Bán hàng & công nợ khách | Lập | Kinh doanh, Giám đốc, Kế toán | 11 |
| K2 | Kế hoạch & sản xuất | Lập | Quản đốc, Tổ trưởng, Thợ, Thủ kho | 7 |
| K3 | Kho & giao hàng | Lập | Thủ kho, Quản đốc | 10 |
| K4 | Mua hàng & công nợ nhà cung cấp | Lập | Kế toán kiêm mua hàng, Thủ kho, Giám đốc, Kế toán | 6 |
| K5 | Máy & bảo trì | Tuấn Anh | Kỹ thuật, Kế toán, Bảo trì, Thợ | 5 |
| K6 | Nhân sự – chấm công – lương | Tuấn Anh | Hành chính – nhân sự, Quản đốc, Kế toán | 10 |
| K7 | Sản phẩm, giá thành & lãi đơn | Lập | Kỹ thuật, Kế toán, Giám đốc, Kinh doanh | 5 |
| K8 | Báo cáo | Kim | Kế toán, Giám đốc | 4 |
| K9 | Đồng bộ kế toán (MISA) | Kim | Kế toán | 5 |
| K10 | Tài liệu & tra cứu (RAG) | Kim | Kỹ thuật, Quản đốc, Thợ | 4 |

(Nguồn: cột "Ai làm" trong mục ① Phân rã của từng `docs/3-module/K*/thiet-ke.md`; người phụ trách: đề bài chia việc nhóm.)

Tên từng việc con, chép đúng từ mục ① (Nguồn: mục "1. ① Phân rã" của `thiet-ke.md` mỗi khối; riêng K7 là mục 1.1):

- **K1 Bán hàng & công nợ khách (11):** C1 Giữ danh mục khách hàng (nhóm, kênh, hạn mức, điều kiện thanh toán) · C2 Ghi yêu cầu của khách · C3 Lập báo giá, hứa ngày giao dự kiến (hứa lần 1) · C4 Duyệt báo giá đơn gấp · C5 Chốt đơn, hứa ngày chốt, giữ hàng / chỗ (hứa lần 2) · C6 Yêu cầu xuất hàng cho đơn · C7 Xác nhận điều kiện thanh toán trước khi cho xuất · C8 Lập hóa đơn bán · C9 Ghi tiền khách trả · C10 Đối chiếu công nợ khách, đại lý · C11 Tiếp nhận yêu cầu bảo hành.
- **K2 Kế hoạch & sản xuất (7):** C1 Lập kế hoạch sản xuất tuần (làm sẵn + theo đơn, so năng lực) · C2 Ra lệnh sản xuất tuần · C3 Giao việc ngày theo trạm · C4 Ghi sản lượng từng công đoạn · C5 Ghi sổ giao ca · C6 Đề nghị lĩnh vật tư theo lệnh · C7 Báo hỏng, làm lại (cả sửa bảo hành).
- **K3 Kho & giao hàng (10):** C1 Giữ danh mục vật tư, kho · C2 Nhập kho vật tư mua · C3 Kiểm nghiệm vật tư · C4 Xuất vật tư theo phiếu lĩnh (ghi lệnh, đơn) · C5 Nhập kho thành phẩm · C6 Theo dõi tồn, tồn khả dụng · C7 Kiểm kê · C8 Lập lịch chuyến xe · C9 Xuất kho giao khách, biên bản giao nhận · C10 Ghi chuyến thực, thuê xe ngoài, phí vận chuyển.
- **K4 Mua hàng & công nợ nhà cung cấp (6):** C1 Giữ danh mục nhà cung cấp · C2 Lập đề nghị mua · C3 Lập đơn mua · C4 Duyệt đơn mua · C5 Nhận hóa đơn mua, khớp 3 giấy · C6 Trả tiền NCC, theo dõi công nợ NCC.
- **K5 Máy & bảo trì (5):** C1 Giữ danh sách máy, trạm và năng lực · C2 Giữ chi phí giờ trạm theo từng khoản (đầu quý) · C3 Bảo trì định kỳ · C4 Báo máy hỏng · C5 Sửa máy, ghi giờ dừng.
- **K6 Nhân sự – chấm công – lương (10):** C1 Giữ hồ sơ nhân viên, hợp đồng · C2 Tuyển dụng · C3 Nhận dữ liệu chấm công · C4 Duyệt nghỉ phép · C5 Đề nghị tăng ca · C6 Theo dõi tăng ca lũy kế, cảnh báo trần · C7 Lập bảng công tháng · C8 Lập bảng lương, phiếu lương · C9 Xử lý nghỉ việc · C10 Đánh giá cuối năm.
- **K7 Sản phẩm, giá thành & lãi đơn (5):** C1 Giữ định mức 7 mẫu có sẵn (nạp một lần, sửa nhỏ; quản đốc chốt) · C2 Tính giá thành chuẩn (giám đốc xem) · C3 Đặt giá bán theo kênh · C4 Tính lãi dự kiến, phụ phí đơn lớn/gấp (giám đốc duyệt ở K1.C4) · C5 Tính lãi thực từng đơn (giám đốc đọc).
- **K8 Báo cáo (4):** C1 Báo cáo công nợ tuần (phải thu, phải trả, tuổi nợ) · C2 Báo cáo tháng (dòng tiền, tồn, nợ) · C3 Báo cáo tổng kết quý · C4 Lấy số cho kế hoạch năm.
- **K9 Đồng bộ kế toán (MISA) (5):** C1 Xuất tổng hợp xuất vật tư tháng sang MISA · C2 Phát hành hóa đơn điện tử ở MISA, chép số về · C3 Xuất bảng lương sang MISA · C4 Xuất hóa đơn mua sang MISA · C5 Nhận chi phí chung, sổ sách từ MISA.
- **K10 Tài liệu & tra cứu (RAG) (4):** C1 Giữ tài liệu kỹ thuật (bản vẽ, chương trình CNC) · C2 Viết, duyệt quy trình vận hành và an toàn · C3 Nạp tài liệu vào kho tra cứu · C4 Tra cứu tại máy.

Ghi chú nhỏ: K8 và K9 có mục ② ghi "Không có quy trình nghiệp vụ mới" (K9: *"kế toán vẫn làm sổ sách ở MISA như hiện trạng; chỉ đổi cách đưa số sang"*), K10 ghi "Không có (khối hỗ trợ)" (Nguồn: mục 2 của K8, K9, K10 `thiet-ke.md`). Vì vậy phần (b) "nghiệp vụ hiện tại" của các việc con thuộc ba khối này ở mục 6 phải dựng lại từ hiện trạng trong hồ sơ doanh nghiệp, và được đánh dấu rõ.

### Kiểm truy vết: 73 giấy tờ, 14 yêu cầu con

Phân rã xong phải chứng minh **không sót**. Script `scripts/5_KiemTra/kiem_truy_vet.py` đối chiếu và sinh `docs/3-module/TRUY-VET.md`; kết quả: *"0 lỗi, 0 cảnh báo"*, 10 khối đã phân rã, 73 giấy tờ, 14 yêu cầu con, 987 DocType trong mã nguồn (Nguồn: docs/3-module/TRUY-VET.md, đầu file).

| Kiểm | Kết quả | Nguồn |
|---|---|---|
| Mỗi giấy tờ thuộc một việc con (hoặc ghi "ngoài phạm vi") | 73 giấy tờ = 69 có việc con nhận + 4 ngoài phạm vi | BAO-CAO-THIET-KE-09-12.md; TRUY-VET.md mục 1 |
| Mỗi yêu cầu con có ít nhất một việc con | 14/14 | TRUY-VET.md mục 2 |
| Mỗi tên DocType ở mục ③ có thật trong mã nguồn ERPNext v16.35.0 hoặc app `ckklt` | có; DocType của nhóm tự tạo là `Tai Lieu Xuong`, `Doan Tai Lieu` (K10) | TRUY-VET.md mục 3 |
| Tên trường, cột "Mức" đúng 4 giá trị, mỗi việc con có dòng `Neo:` + Demo/Trình bày, chỗ nối khối khớp hai đầu | có (mỗi kiểm đã thử bằng lỗi gài, bắt được) | docs/3-module/README.md mục 2 |

Bốn giấy tờ ngoài phạm vi (Lập chốt 27/10): bảo hiểm xã hội tăng/giảm, nộp bảo hiểm xã hội (hành chính khai tay trên cổng, chuyển sang hướng phát triển H6); huấn luyện an toàn cấp bảo hộ, tai nạn lao động (hướng phát triển H5) (Nguồn: docs/3-module/README.md mục 5).

Số giấy tờ theo nhóm, **phép đếm của Claude** từ bảng TRUY-VET mục 1: BH 14 + KHO 8 + KT 9 + MUA 7 + ND 6 + NS 15 + QL 4 + SX 10 = 73 (nhóm: BH bán hàng, KHO kho, KT kế toán, MUA mua hàng, ND nền dữ liệu, NS nhân sự, QL quản lý, SX sản xuất).

Máy **không** kiểm được: phép tính số liệu và việc quy tắc có hợp lý không; phần này kiểm tay ngẫu nhiên và nhờ một lượt phản biện độc lập cuối giai đoạn, lượt đó "tính lại mọi phép tính ở mục 5 các khối — không sai số nào" (Nguồn: README.md mục 2; BAO-CAO-THIET-KE-09-12.md).

**[Slide: một bảng 10 khối × số việc con (11, 7, 10, 6, 5, 10, 5, 4, 5, 4 = 67) + dòng "73 giấy tờ → 69 + 4; 14/14 yêu cầu con; 0 lỗi".]**

---

## 5.2 Fit-gap: ERPNext có sẵn gì, thiếu gì

### Fit-gap là gì

**Fit-gap** (đối chiếu "vừa" và "thiếu") là bước lấy danh sách việc xưởng cần làm đặt cạnh những gì phần mềm có sẵn: chỗ nào phần mềm đã làm được thì **dùng** (fit), chỗ nào chưa có thì phải **thêm** (gap). Ví dụ: xưởng cần "báo giá" và ERPNext có sẵn `Quotation` (báo giá) → fit, dùng thẳng; xưởng cần "trần tăng ca 40 giờ/tháng, 200 giờ/năm" mà Frappe HR chỉ có trần theo ngày → gap, phải thêm mã kiểm.

Lý do làm sớm: thầy dặn *"liệt kê tất cả module lõi của ERPNext, cái nào có thì dùng, không có thì tính cách tạo hoặc đi thuê"* (ghi chú 10/11, tin 80–90%) (Nguồn: docs/2-kien-truc-tong-the/FIT-GAP.md, đoạn đầu). Phương pháp triển khai ERP chuẩn cũng đặt "fit-to-standard" trước khi dựng (SAP Activate), và quy trình đối tác Frappe có kiểm thử chấp nhận trước khi vận hành (Nguồn: docs/3-module/README.md mục 1, đoạn đầu).

### Ba chữ dễ lẫn: App, Module, Workspace

| Chữ | Là gì | Ví dụ |
|---|---|---|
| **App** (gói phần mềm cài vào site) | Gói mã cài vào một site | `frappe`, `erpnext`, `hrms` (Frappe HR) |
| **Module** (nhóm DocType) | Nhóm **DocType** theo mã nguồn; **DocType** (loại chứng từ / loại bản ghi) là "khuôn" của một giấy tờ trong hệ thống | `Item` thuộc module Stock; `BOM` thuộc Manufacturing; `Employee` thuộc Setup |
| **Workspace** (màn hình làm việc) | Màn hình người dùng thấy, gom theo việc, không trùng 1-1 với module | ERPNext có 24 biểu tượng, nhiều cái lấy DocType của module Accounts |

(Nguồn: docs/2-kien-truc-tong-the/ERPNext_ModuleLoi.md mục 1.) "Module lõi" trong fit-gap = module theo mã nguồn.

### 21 module ERPNext: dùng hay bỏ

ERPNext v16.35.0 có **21 module, 529 DocType, 184 báo cáo** (trong 529 DocType có 250 loại là "bảng con" — dòng chi tiết bên trong một chứng từ) (Nguồn: ERPNext_ModuleLoi.md mục 2). Kết quả fit-gap thô (Claude làm 09/12/2026):

| Module | Quyết định | Dùng cho | Vì sao (tóm từ nguồn) |
|---|---|---|---|
| Selling — Bán hàng | **Dùng** | K1 | Khách, báo giá, đơn bán đúng luồng bán của xưởng |
| Buying — Mua hàng | **Dùng một phần** | K4 | Dùng nhà cung cấp, đơn mua. Bỏ hỏi giá nhà cung cấp (`Request for Quotation`, `Supplier Quotation`): xưởng có 4 nhà cung cấp quen, hỏi giá qua Zalo — thêm bước là "cấn" |
| Stock — Kho | **Dùng** | K3, K4 (đề nghị mua), K7 (mẫu tủ, bảng giá) | Mọi nhập / xuất / tồn / kiểm kê / kiểm nghiệm / xuất giao / chuyến xe |
| Manufacturing — Sản xuất | **Dùng** | K2, K5 (trạm, giờ dừng), K7 (định mức) | Định mức 3 cấp, kế hoạch, lệnh, phiếu công đoạn |
| Accounts — Kế toán | **Dùng một phần** | K1, K4 (hóa đơn, thu / trả, công nợ) | Cần hóa đơn và phiếu thu chi để có công nợ theo khách / nhà cung cấp. **Không** làm sổ sách thuế: ERPNext không có hệ thống tài khoản và hóa đơn điện tử Việt Nam (module Regional chỉ có Nam Phi, UAE) → MISA giữ bản chính |
| Projects — Dự án | **Dùng một phần** | K7.C5 lãi thực | `Project` gắn vào đơn bán để gom chi phí của đơn; việc (`Task`) và bảng giờ (`Timesheet`) chờ kiểm ở câu tăng ca |
| Assets — Tài sản | **Dùng** (chờ kiểm chi tiết lúc làm fit-gap) | K5 | Bảo trì, sửa máy; khấu hao chính thức vẫn ở MISA |
| Support — Hỗ trợ khách | **Dùng một phần** | K1.C11, K2.C7 | Chỉ yêu cầu bảo hành (`Warranty Claim`); bỏ phiếu hỗ trợ, SLA |
| CRM — Quan hệ khách hàng | **Bỏ** | — | Yêu cầu khách (~6/ngày, qua Zalo) ghi thẳng thành báo giá nháp; khách tiềm năng, cơ hội là thêm màn hình mà kinh doanh thật không làm |
| Quality Management — Quản lý chất lượng | **Bỏ** | — | `Quality Inspection` của Stock đủ; xưởng không có hệ thống ISO |
| Maintenance — Bảo trì | **Bỏ** | — | Là bảo trì **cho khách** (có trường `customer`); máy xưởng dùng Assets |
| Subcontracting — Gia công ngoài | **Bỏ** | — | Hồ sơ không có khâu thuê ngoài gia công |
| Setup — Thiết lập | **Dùng** | mọi khối | Công ty, đơn vị tính, nhóm khách / hàng, `Employee`, xe `Vehicle`, lái xe `Driver` |
| Utilities, Portal, Communication, Telephony, Bulk Transaction, EDI, ERPNext Integrations | **Bỏ** (7 module) | — | Công cụ phụ / tích hợp nước ngoài (Plaid Mỹ, tổng đài) |
| Regional — Thuế riêng từng nước | **Bỏ** | — | Chỉ thuế Nam Phi, UAE |
| Frappe HR (app `hrms`: HR, Payroll) | **Dùng** (chờ kiểm cài được cạnh ERPNext 16.35.0) | K6 | Chấm công, ca, phép, tăng ca, lương — ERPNext lõi chỉ có `Employee` |

(Nguồn: docs/2-kien-truc-tong-the/FIT-GAP.md mục A.) Số đếm 21 = 12 module nghiệp vụ + 9 module nền (ERPNext_ModuleLoi.md mục 2a, 2b). **Phép đếm của Claude** từ bảng trên: 5 module dùng hẳn (Selling, Stock, Manufacturing, Assets, Setup) + 4 dùng một phần (Buying, Accounts, Projects, Support) = 9 dùng; 12 bỏ (CRM, Quality Management, Maintenance, Subcontracting, 7 module công cụ phụ, Regional); 9 + 12 = 21. Frappe HR là app riêng nằm ngoài 21 module.

Frappe HR có hai module có DocType thật: HR 117 DocType và Payroll 43 DocType (Nguồn: ERPNext_ModuleLoi.md mục 3).

### Khối → module ERPNext → chỗ thiếu

| Khối | DocType chính của ERPNext được dùng | Mức (thô) | Chỗ không có sẵn (gap) |
|---|---|---|---|
| K1 | `Customer` (khách hàng), `Quotation` (báo giá), `Sales Order` (đơn bán), `Sales Invoice` (hóa đơn bán), `Payment Entry` (phiếu thu), `Warranty Claim` (yêu cầu bảo hành) | Có sẵn + Cấu hình | Giữ **hàng chưa làm** cho đơn; bảo hành không nối với hóa đơn (tủ không theo số serial) → thêm trường |
| K2 | `Production Plan` (kế hoạch sản xuất), `Work Order` (lệnh sản xuất), `Job Card` (phiếu công đoạn) | Có sẵn | Báo cáo "phần năng lực còn trống theo tuần" không có sẵn |
| K3 | `Item`, `Warehouse`, `Purchase Receipt`, `Stock Entry`, `Delivery Note`, `Delivery Trip` | Có sẵn | Phí chuyến xe không có trường |
| K4 | `Supplier`, `Material Request`, `Purchase Order`, `Purchase Invoice` | Có sẵn + Cấu hình | Quy tắc "đặt đúng lượng xuất tuần trước" không có (ERPNext chỉ có mức đặt lại cố định) |
| K5 | `Workstation`, `Asset`, `Asset Maintenance`, `Asset Repair`, `Downtime Entry` | Có sẵn | `Workstation` không nối được `Asset` → thêm trường |
| K6 | Frappe HR: `Employee`, `Employee Checkin`, `Leave Application`, `Overtime Slip`, `Attendance`, `Salary Slip`, `Payroll Entry` | Có sẵn + Cấu hình | **Trần 40 giờ/tháng, 200 giờ/năm không có** (chỉ có trần theo ngày) |
| K7 | `BOM`, `Price List`/`Item Price`, `Project` | Có sẵn + Thêm trường | Báo cáo "Lãi đơn" riêng vì lãi gộp có sẵn chưa trừ chi phí chung |
| K8 | Báo cáo có sẵn (phải thu, phải trả, tồn, sản xuất) + Report Builder | Có sẵn + Cấu hình | Báo cáo quý gộp |
| K9 | Xuất Excel từ báo cáo; ô số hóa đơn điện tử trên `Sales Invoice` | Thêm trường + Code nhỏ | MISA nhập Excel từng loại chứng từ: Giả định ban đầu, sau đó có tra nguồn (mục 6.11) |
| K10 | `Tai Lieu Xuong`, `Doan Tai Lieu` (DocType mới của nhóm) + trang tra cứu | Code + dịch vụ AI | — |

(Nguồn: FIT-GAP.md mục B, rút gọn.) Quyết định quan trọng về kế toán: ERPNext giữ số và trạng thái, **MISA giữ bản chính theo luật** (sổ sách, thuế, hóa đơn điện tử) (Nguồn: FIT-GAP.md mục A, dòng Accounts; K9 thiet-ke.md mục 0).

Kết luận số đếm của fit-gap thô: phần lớn `Có sẵn` / `Cấu hình`; `Thêm trường` 4 chỗ (bảo hành, phí xe công ty, máy ↔ trạm, số hóa đơn điện tử); `Code` ở K9 xuất Excel, K10 RAG, hook tự tạo `Project` khi chốt đơn, tiền tăng ca chia 8 giờ, Server Script trần tăng ca; **không chỗ nào phải sửa mã gốc ERPNext** (Nguồn: FIT-GAP.md, "Đếm"). Lúc dựng, vài chỗ ghi "Cấu hình" ở bản thô phải lên "Code" (ví dụ hai báo cáo của K2 thành Script Report) — xem mục 6.3.

### Bốn mức xây

Mức xây là thang đo "việc này tốn bao nhiêu công sức": ưu tiên dùng mức thấp trước, chỉ lên mức cao khi mức thấp không đủ (quy tắc cứng số 1 trong `Project/CLAUDE.md`, theo README) (Nguồn: docs/3-module/README.md mục 1, đoạn "Mức xây").

| Mức | Nghĩa | Ví dụ trong K1 |
|---|---|---|
| **Có sẵn** | DocType có sẵn, chỉ nhập dữ liệu / chọn tùy chọn | Bấm **Tạo → Đơn bán hàng** từ báo giá đã duyệt |
| **Thêm trường** | Thêm ô vào chứng từ có sẵn: `Custom Field` (trường tùy chỉnh), `Property Setter` (chỉnh thuộc tính ô có sẵn) | Ô "Đơn lớn/gấp" (`ckklt_don_gap`) trên `Quotation` |
| **Cấu hình** | `Workflow` (luồng duyệt), `Notification` (thông báo tự động), quyền, báo cáo, Client/Server Script (mã ngắn lưu trong CSDL) | Luồng "CKKLT Duyệt báo giá đơn gấp" |
| **Code** | Mã Python trong app riêng `ckklt` | Hàm tính lãi dự kiến, phụ phí hòa vốn khi lưu báo giá |

(Ví dụ lấy từ docs/3-module/K1-ban-hang/thiet-ke.md mục 3, dòng C4.) Mức ghi trong bảng ③ là **mức cao nhất mà bước đó cần**. Các thay đổi `Thêm trường` và `Cấu hình` được xuất thành `fixtures` (file mô tả cấu hình) lưu trong app `ckklt` để dựng lại được từ site sạch (Nguồn: FIT-GAP.md, đoạn đầu).

**[Slide: bảng 21 module tô hai màu "dùng / bỏ" + thang 4 mức xây kèm một ví dụ mỗi mức.]**

---

## 5.3 Chọn việc con trọng tâm

### Vì sao phải chọn

Có 67 việc con; thời gian bảo vệ chỉ đủ demo vài chuỗi. Nhóm chọn **12 việc trọng tâm**; mỗi việc là một **chuỗi việc con** mà demo đi qua (Lập chốt, bổ sung phiên chính 12/12; việc 12 trong danh sách cũ, nay là việc 2, được thêm sau cùng và các số đã đánh lại cho liền). Ba tiêu chí:

1. Nằm trên **luồng demo** (một đơn gấp đi từ báo giá đến lãi thực và sang MISA).
2. **Mỗi người có từ 2 việc trở lên.**
3. **Phủ đủ 5 nhu cầu.**

### Năm nhu cầu (Lập duyệt 27/10)

| # | Tên | Một câu | Ví dụ vướng hiện nay (kịch bản tháng 11) |
|---|---|---|---|
| N1 | Hứa ngày giao | Kinh doanh tự thấy còn hàng, còn chỗ trong kế hoạch, còn xe — hứa ngày có căn cứ, không phải hỏi rồi chờ | Hỏi 03/11 14:00, quản đốc trả 04/11 08:10 (~18 giờ) |
| N2 | Lãi từng đơn | Biết đơn lớn, đơn gấp lãi bao nhiêu trước khi nhận và sau khi giao | Hòa vốn 2,4% chưa có công thức; lãi thật chờ khóa sổ quý |
| N3 | Nhập một lần | Số liệu nhập một lần ở nơi phát sinh, sang MISA và báo cáo không phải chuẩn hóa, gộp lại | ~212 giờ/tháng nhập liệu của 4 người (Giả định G29); công nợ Đại lý E lệch 3.435.432 đ |
| N4 | Hạn theo người | Tự nhắc trần tăng ca, hạn nghỉ việc của từng người | 40 giờ-người tăng ca phải gộp nhiều file để kiểm trần |
| N5 | Tri thức dùng chung | Dữ liệu và cách làm không nằm ở máy / đầu một người; thợ tra được tại máy | Bản vẽ, chương trình CNC ở máy kỹ thuật; không máy chủ, không ổ chung |

(Nguồn: docs/1-ho-so-doanh-nghiep/NhuCau.md mục 1.)

### Bảng 12 việc trọng tâm

"Nhu cầu phủ" lấy từ cột "Yêu cầu con" ở mục ① của từng việc con (yêu cầu 1.x thuộc N1, 2.x thuộc N2, 3.x thuộc N3, 4.x thuộc N4, 5.x thuộc N5). "Kịch bản demo" là số kịch bản trong `KICH-BAN-DEMO.md` Phần B; **Phần A** là bản demo 10 phút duy nhất làm bây giờ (Nguồn: KICH-BAN-DEMO.md đầu file: *"Demo bây giờ: chỉ làm Phần A (~10 phút). Phần B để sau"*).

| # | Việc trọng tâm (chuỗi việc con) | Khối | Người | Nhu cầu phủ | Kịch bản demo (Phần B) | Trong Phần A? |
|---|---|---|---|---|---|---|
| 1 | Duyệt báo giá đơn gấp, tính lãi dự kiến: K1.C4 Duyệt báo giá đơn gấp + K7.C4 Tính lãi dự kiến, phụ phí đơn lớn/gấp | K1, K7 | Lập | N2 (yêu cầu 2.1) | Kịch bản 1 | Có (bước 1, 2) |
| 2 | Chốt đơn, hứa ngày chốt, giữ hàng (hứa lần 2): K1.C5 | K1 | Lập | N1 (1.1, 1.2, 1.3) | Kịch bản 2 | Một phần (bước 3.1–3.2) |
| 3 | Kế hoạch → lệnh → phiếu công đoạn: K2.C1 → C2 → C3 | K2 | Lập | N1 (1.2) | Kịch bản 3 | Một phần (bước 3.2–3.3 mở lệnh) |
| 4 | Mua vật tư thiếu: K4.C2 Lập đề nghị mua → C3 Lập đơn mua → C4 Duyệt đơn mua | K4 | Lập | N3 (3.3) | Kịch bản 4 | Không |
| 5 | Giao hàng 3 bước duyệt: K1.C6 Yêu cầu xuất hàng → K1.C7 Xác nhận điều kiện thanh toán → K3.C9 Xuất kho giao khách | K1, K3 | Lập | N1 (1.1, 1.3), N3 (3.1, 3.2, 3.3) | Kịch bản 6 | Không |
| 6 | Lãi thực của đơn: K7.C5 | K7 | Lập | N2 (2.3) | Kịch bản 8 | Có (bước 3.5) |
| 7 | Tăng ca có trần: K6.C5 Đề nghị tăng ca + K6.C6 Theo dõi tăng ca lũy kế, cảnh báo trần | K6 | Tuấn Anh | N4 (4.1), N2 (2.1) | Kịch bản 5 | Không |
| 8 | Máy hỏng làm giảm năng lực: K5.C4 Báo máy hỏng + K5.C5 Sửa máy, ghi giờ dừng | K5 | Tuấn Anh | N1 (1.2), N3 (3.4) | Kịch bản phụ P | Không |
| 9 | Bảng công tháng → bảng lương: K6.C7 Lập bảng công tháng → K6.C8 Lập bảng lương, phiếu lương (nối K9.C3 Xuất bảng lương sang MISA) | K6 (nối K9) | Tuấn Anh | N3 (3.1) | **Chưa có kịch bản trong KICH-BAN-DEMO.md** | Không |
| 10 | Báo cáo theo nhịp họp: K8.C1 Báo cáo công nợ tuần + K8.C3 Báo cáo tổng kết quý | K8 | Kim | N3 (3.2, 3.4) | Kịch bản 9 (chỉ phần quý) | Không |
| 11 | Xuất Excel sang MISA, chống xuất trùng: K9.C2 Phát hành hóa đơn điện tử ở MISA, chép số về | K9 | Kim | N3 (3.2) | Kịch bản 10 | Có (bước 4) |
| 12 | Tra cứu tài liệu: K10.C3 Nạp tài liệu vào kho tra cứu + K10.C4 Tra cứu tại máy | K10 | Kim | N5 (5.1, 5.2) | **Không có** (KICH-BAN-DEMO.md: *"K10 không nằm trong demo này"*) | Không |

(Nguồn: yêu cầu con = cột "Yêu cầu con" mục ① các `thiet-ke.md`; kịch bản demo = docs/4-trien-khai/KICH-BAN-DEMO.md mục B.1 và Phần A.)

**Kiểm tiêu chí** (phép đếm của Claude từ bảng):

- Số việc mỗi người: Lập 6 (việc 1–6), Tuấn Anh 3 (việc 7, 8, 9), Kim 3 (việc 10, 11, 12) → 6 + 3 + 3 = 12; ai cũng ≥ 2. ✔
- Phủ nhu cầu: N1 ← việc 2, 3, 5, 8 · N2 ← việc 1, 6, 7 · N3 ← việc 4, 5, 8, 9, 10, 11 · N4 ← việc 7 · N5 ← việc 12. Đủ 5/5. ✔ (N4 và N5 mỗi nhu cầu chỉ có **một** việc phủ — mong manh nếu bị cắt.)
- Nằm trên luồng demo: 10 trong 12 việc có kịch bản số trong Phần B; việc 9 chưa có kịch bản; việc 12 không nằm trong demo. Chỉ việc 1, 6, 11 nằm hẳn trong Phần A (việc 2 và 3 nằm một phần).

### Những chỗ khác với danh sách định trước ban đầu

Danh sách ban đầu có 10 mục; phiên chính bổ sung hai việc: bảng công → bảng lương (nay là việc 9) và chốt đơn K1.C5 (nay là việc 2), và đổi mã K8, K10. Chỗ không khớp một-một với "một việc con":

| Mục | Ghi chú |
|---|---|
| "Kế hoạch → lệnh → phiếu công đoạn (K2)" | Là chuỗi 3 việc con K2.C1 → C2 → C3; "phiếu công đoạn" (`Job Card`) được *sinh tự động* khi nộp lệnh (C2) và được *chia lô theo ngày* ở C3 (Nguồn: K2 thiet-ke.md ③ dòng C2 #1, C3 #2) |
| "Mua vật tư thiếu (K4)" | Chuỗi K4.C2 → C3 → C4; "thiếu" nghĩa là thiếu so tồn, tính từ định mức nhân số tủ hoặc từ lượng đã xuất tuần trước |
| "Giao hàng 3 bước duyệt (K3)" | Việc con K3.C9 chỉ là **bước thứ ba**; hai bước đầu (kinh doanh gửi yêu cầu xuất, kế toán xác nhận) là K1.C6 và K1.C7. Cả ba dùng chung một luồng duyệt `Workflow` "CKKLT Xuất hàng" |
| "Lãi thực của đơn (K7)" | Đúng K7.C5 |
| "Báo cáo theo nhịp họp (K8)" | Chọn K8.C1 (họp tuần) và K8.C3 (họp quý). K8.C2 (báo cáo tháng) không nằm trong việc trọng tâm này; nhưng "họp tháng" vẫn có một Workspace dựng sẵn (mục 6.10). Demo chỉ có phần quý |
| "Xuất Excel sang MISA chống xuất trùng (K9)" | Chọn K9.C2 (hóa đơn bán). Cùng cơ chế chống trùng áp cho K9.C1, C3, C4 |
| "Tra cứu tài liệu (K10)" | Chọn K10.C3 + C4. **Không nằm trong demo**; giữ vì phủ nhu cầu N5 duy nhất |
| Việc 2 (mới) | Chỉ một việc con K1.C5; theo fit-gap có hai kiểu hứa: hàng có tồn thì giữ bằng phiếu giữ hàng, hàng chưa làm thì hứa theo ngày giao của đơn (Nguồn: FIT-GAP.md mục C) |
| Việc 9 (mới) | Chỗ nối: lương do K6 tạo, K9.C3 xuất sang MISA; chưa có kịch bản demo riêng |

Ba hành lang dùng để kể quá trình xây hệ thống ở **8.0b** được nối từ các việc trên: H1 = việc 1 + 2 · H2 = việc 3 + 4 · H3 = việc 7 → 6.

**[Slide: bảng 12 việc × người × nhu cầu (ma trận 5 nhu cầu), đánh dấu 3 việc nằm trong demo 10 phút.]**

---

# ⑥ QUY TRÌNH NGHIỆP VỤ VÀ TIN HỌC HÓA

## 6.0 Cách đọc

**Quy trình nghiệp vụ** trả lời: *làm cái gì, ai làm, dùng giấy gì* — không phụ thuộc có máy tính hay không. **Quy trình tin học hóa** trả lời: *bước đó lên hệ thống thế nào, ai bấm nút gì, chứng từ (DocType) nào, thuộc mức xây nào*.

Ví dụ ngắn (K1.C3, lập báo giá):

| | Nghiệp vụ (không phụ thuộc máy) | Tin học hóa (trên ERPNext) |
|---|---|---|
| Ai | Kinh doanh | Kinh doanh, tài khoản `kinhdoanh@` |
| Làm gì | Xem tồn khả dụng, lập báo giá theo bảng giá, hứa ngày giao | Mở `Quotation` (báo giá) mới, chọn khách, thêm dòng mẫu × số lượng; cột tồn khả dụng và giá tự hiện |
| Giấy | Báo giá (Excel + Zalo) | Chứng từ `Quotation`, mức **Có sẵn** + **Thêm trường** (ô ngày giao hứa) |

(Nguồn: docs/3-module/K1-ban-hang/thiet-ke.md mục 2 C3 và mục 3 C3.)

**Mỗi mục 6.1–6.12 có 5 phần cố định:** (a) bối cảnh: xảy ra khi nào trong kịch bản tháng 11, vấn đề hiện nay · (b) quy trình nghiệp vụ hiện tại (ai — làm gì — giấy tờ) · (c) quy trình trên hệ thống (ai — bấm gì — DocType — mức xây) · (d) khác biệt trước/sau và nhu cầu được đáp ứng · (e) chỗ nối với khối khác. Chỗ nào lúc dựng khác thiết kế thì viết theo cái **đã dựng** và ghi chú "Lệch".

**Từ cần biết** (giải nghĩa một lần, dùng suốt phần 6):

| Từ | Nghĩa |
|---|---|
| Draft / Submit | Nháp (còn sửa tự do) / nộp, ghi sổ (chứng từ khóa sửa, tồn kho, công nợ mới đổi). Trong ERPNext chỉ chứng từ đã Submit mới có hiệu lực |
| Nút **Tạo →** (Create) | Từ chứng từ này sinh chứng từ kế tiếp, máy tự chép dòng hàng, khách, giá (ví dụ báo giá → đơn bán) |
| `Workflow` | Luồng duyệt: chứng từ đi qua các trạng thái, mỗi bước chỉ vai trò được phép mới bấm |
| `Custom Field` / `Property Setter` | Ô thêm vào chứng từ có sẵn / chỉnh thuộc tính ô có sẵn |
| `Custom DocPerm` | Quyền thêm theo vai trò trên một DocType |
| `Server Script` | Mã ngắn chạy trên máy chủ, lưu trong CSDL |
| `Notification` | Thông báo tự động khi chứng từ đổi trạng thái |
| `Report` | Báo cáo: **Script Report** (viết bằng Python), **Query Report** (viết bằng câu SQL), **Report Builder / Custom Report** (cấu hình, dựa báo cáo có sẵn) |
| `Workspace`, `Number Card`, `Dashboard` | Màn hình làm việc; thẻ hiện một con số; bảng tổng quan |
| Tài khoản mẫu | `kinhdoanh@`, `giamdoc@`, `ketoan@`, `quandoc@`, `totruong@`, `kho@`, `hanhchinh@`, `baotri1@`: tài khoản thử mang đúng vai trò của kinh doanh, giám đốc, kế toán, quản đốc, tổ trưởng, thủ kho, hành chính, bảo trì (Nguồn: KICH-BAN-DEMO.md mục 0.1; K5 trien-khai.md) |
| Loại ngày ①–⑩ | Kịch bản tháng 11 chia ngày thành 10 loại. Báo cáo này chỉ nhắc: ① ngày thường · ② thứ Hai đầu tuần · ③ cuối tuần · ⑦ đơn gấp · ⑩ khi có sự cố (Nguồn: K2 thiet-ke.md mục 2; K5 thiet-ke.md mục 2) |

**Mức độ chắc chắn của số trên hệ thống.** Mọi số "máy ra" trong phần này đo bằng lệnh gọi REST (gọi hệ thống qua mạng) với đúng tài khoản vai trò; **chưa ai bấm bằng chuột** trên giao diện (mọi `trien-khai.md` đều ghi chỗ còn nghi này). Mọi số đầu vào của mô hình xưởng (giá, phút, tồn, giờ) là **Giả định** dù số tính ra khớp.

---

## 6.1 Duyệt báo giá đơn gấp và tính lãi dự kiến (K1.C4 + K7.C4) — Lập

### (a) Bối cảnh

Ngày loại ⑦ (đơn gấp), **17/11/2026**. Bệnh viện D gọi lúc 08:40: *"80 tủ locker 6 ngăn, khai trương 03/12, giao trước 02/12, có VAT"* (yêu cầu ghi ở K1.C2). 09:10 kinh doanh hỏi quản đốc; 11:30 quản đốc trả: *"thiếu 58 tủ = 80 − 22; dồn 40 tủ, tăng ca 18 tủ"* (K1.C3). 13:00–14:00 giám đốc cộng phụ phí khoảng 12%, kinh doanh gửi báo giá; khách đồng ý 17:30 (K1.C4). (Nguồn: K1 thiet-ke.md mục 2 C2, C3, C4.)

**Vấn đề hiện nay:** chi phí phát sinh (tăng ca, xe thuê, cước thép) bị sót vì tính tay — *"Đơn 2 tính tay sót cước lô thép, xe thuê"* (K7 thiet-ke.md mục 2 C4 bước 3); không có công thức phụ phí hòa vốn, giám đốc *"chọn theo kinh nghiệm"* (cùng file, bước 5); hòa vốn 2,4% *"chưa có công thức"* (NhuCau.md N2).

### (b) Quy trình nghiệp vụ hiện tại

| # | Ai | Làm gì | Giấy tờ |
|---|---|---|---|
| 1 | Kinh doanh | Xác định đơn gấp: **hạn < 3 tuần và số lượng vượt phần năng lực còn trống** (Lập chốt 09/11). Đơn 3: 17/11 → 02/12 = 15 ngày, thiếu 58 tủ → gấp | Yêu cầu của khách; phiếu hỏi tải / ngày giao |
| 2 | Kinh doanh (hỏi quản đốc, thủ kho) | Cộng mọi chi phí phát sinh lường trước theo **danh mục cố định**: tăng ca 40 giờ-người × 76.000 = **3.040.000** (Giả định K8); xe thuê 2 chuyến × 3.000.000 = **6.000.000** (Giả định K6); cước lô thép nhỏ | Báo giá (nháp) |
| 3 | Tính | Lãi theo bảng, lãi không phụ phí, phụ phí hòa vốn = lỗ ÷ doanh thu | Báo giá |
| 4 | Giám đốc | Chọn phụ phí ≥ hòa vốn rồi duyệt; chưa hợp lý thì trả lại. Đơn 3 chọn **12%** | Báo giá đã duyệt |
| 5 | Kinh doanh | Gửi báo giá đã duyệt; khách không nhận thì hạ phụ phí (không dưới hòa vốn) hoặc đổi hạn | Báo giá |

Số của kịch bản gốc (80 tủ): lãi không phụ phí −3.796.320, hòa vốn 2,4%, phụ phí 12% × 160.560.000 = 19.267.200 → lãi cuối +15.470.880 (8,6%) (Giả định G1, G7, G9, K6–K8). Số hiện hành theo giá thành đầy đủ 1.939.530 đ/tủ trong máy: **−3.642.400 · 2,27% · +15.624.800** (Nguồn: K1 thiet-ke.md C4 bước 3, 4; K7 thiet-ke.md "Cập nhật 09/12").

### (c) Quy trình trên hệ thống

| # | Ai | Bấm gì | DocType (nghĩa) | Chi tiết | Mức |
|---|---|---|---|---|---|
| 1 | Kinh doanh | Mở báo giá mới, chọn khách trước, thêm `LOCKER-6N` | `Quotation` (báo giá) | Chọn khách thì bảng giá và mức giảm kênh tự áp (`Customer Group`, `Pricing Rule` giảm dự án 10%) | Có sẵn |
| 2 | Kinh doanh | Tick **Đơn lớn/gấp**; nhập ngày giao hứa, tăng ca, xe thuê, cước thép | `Quotation` + `Custom Field` | `ckklt_don_gap`, `ckklt_ngay_giao_hua`, `ckklt_cp_tang_ca`, `ckklt_cp_xe_thue`, `ckklt_cp_cuoc_thep`. Máy chỉ **nhắc** khi ngày giao hứa cách ngày báo giá dưới 21 ngày mà chưa tick; việc tự xét "vượt phần trống" chưa làm, **tick tay** | Thêm trường |
| 3 | Máy | Khi lưu | `Quotation` (hook `tinh_lai_du_kien`) | Tính lãi theo bảng, lãi không phụ phí, phụ phí hòa vốn %; thêm một dòng mặt hàng dịch vụ `PHU-PHI-DON-GAP` | Code |
| 4 | Kinh doanh | Nút **Actions → CKKLT Gửi giám đốc duyệt** | `Workflow` "CKKLT Duyệt báo giá đơn gấp" | Điều kiện `doc.ckklt_don_gap == 1` đi qua giám đốc; đơn thường duyệt thẳng ("CKKLT Gửi khách") | Cấu hình |
| 5 | Giám đốc | Nhập **Phụ phí chọn (%)**, bấm **CKKLT Giám đốc duyệt** | `Quotation` | Chặn duyệt nếu phụ phí < hòa vốn mà không ghi `ckklt_ly_do_duoi_hoa_von` | Cấu hình |

(Nguồn: K1 thiet-ke.md mục 3 dòng C4 #1–#4; K1 trien-khai.md mục 2 dòng "C3 #4 (M4)".)

**Số đo thật khi nghiệm thu, đơn 80 tủ** (K1 trien-khai.md mục 3, kịch bản A, báo giá `SAL-QTN-2026-00004`):

| Mục | Số |
|---|---|
| Đơn giá sau giảm dự án | 2.007.000 |
| Tiền hàng | 160.560.000 |
| Lãi theo bảng | 5.397.560,4 (mong đợi 5.397.600; lệch 39,6 đ do làm tròn giá thành) |
| Lãi không phụ phí | −3.642.439,6 |
| Phụ phí hòa vốn | 2,27% |
| Phụ phí 0,5% (< hòa vốn, không lý do) | Duyệt bị chặn |
| Phụ phí 12% | 19.267.200 |
| Lãi dự kiến cuối | 15.624.760,4 |
| Tổng báo giá có VAT | 197.809.920 |

**Số trên đơn demo 100 tủ** (KICH-BAN-DEMO.md Phần A bước 1–2, báo giá `SAL-QTN-2026-00011`): giá thành đầy đủ 193.953.049,50 · lãi theo bảng 6.746.950,50 · lãi không phụ phí **−2.293.049,50** · phụ phí hòa vốn **1,14%** · gõ 0,5% thì bị chặn với thông báo *"Phụ phí 0.5% thấp hơn mức hòa vốn 1.14%…"* · đổi 12 → dòng phụ phí **24.084.000** · lãi dự kiến cuối **21.790.950,50** · tổng có VAT 247.262.400 (Nguồn: KICH-BAN-DEMO.md; LUONG-TRON.md mục 3 dòng 1–10).

**Lệch so với thiết kế.** (1) Workflow báo giá đơn thường đổi tên hành động thành "CKKLT Gửi khách", không thêm bước. (2) Trên form, ô đơn giá có thể còn hiện 2.230.000 trước khi lưu; **bấm Lưu mới thành 2.007.000** (ghi lệch 10/12). (3) Nếu chọn bảng giá sai ("Standard Selling") giá bị giảm hai lần (1.806.300): luôn chọn khách trước khi thêm hàng (KICH-BAN-DEMO.md mục 4).

### (d) Trước / sau

| Trước | Sau |
|---|---|
| Chi phí phát sinh tính tay, hay sót; phụ phí theo kinh nghiệm | Danh mục cố định nhập vào báo giá; máy tính lãi, hòa vốn; giám đốc **không thể vô tình duyệt đơn lỗ** (muốn duyệt dưới hòa vốn phải ghi lý do) |

Nhu cầu đáp ứng: **N2 Lãi từng đơn** (yêu cầu con 2.1: lãi dự kiến + phụ phí hòa vốn trước khi nhận).

### (e) Chỗ nối

| Hướng | Khối | Dữ liệu |
|---|---|---|
| Nhận | K7.C2, K7.C3 | Giá thành đầy đủ, bảng giá theo kênh |
| Nhận | K2.C1, K3.C8, K6, K4 | Phần trống kế hoạch (xét gấp), xe còn trống, tăng ca dự kiến, cước thép |
| Giao | K1.C5 | Báo giá đã duyệt → đơn bán |
| Giao | K7.C5 | `ckklt_lai_du_kien` để so với lãi thực |

(Nguồn: K1 thiet-ke.md mục 4 bảng "Điểm nối"; K7 thiet-ke.md mục 1.3.)

**[Slide: ảnh form báo giá với 3 ô −2.293.049,50 / 1,14% / thông báo chặn 0,5%; câu chốt "giám đốc không thể vô tình nhận đơn lỗ".]**

---

## 6.2 Chốt đơn, hứa ngày chốt, giữ hàng (K1.C5) — Lập

### (a) Bối cảnh

Khách đồng ý báo giá thì đơn được chốt. Kịch bản: ngày 05/11 (ký Đơn 1 sáng, Đơn 2 chiều, phiếu đặt hàng Đại lý E 09:00) và **18/11 08:30 ký Đơn 3** (Bệnh viện D) (Nguồn: K1 thiet-ke.md C5 "Neo"). Hiện đơn dự án ký bằng hợp đồng Word, đại lý gửi phiếu đặt hàng PDF, khách lẻ xác nhận bằng tin nhắn; điều khoản (giá, đợt giao, mốc thanh toán, mức phạt) nằm trên giấy. Hứa ngày lần 2 phải đúng với những gì kho và kế hoạch thực có: số tủ khả dụng của Đơn 3 là **22**, nên thiếu **58** tủ (21 tồn − 11 khách chờ = 10; cộng 104 làm sẵn trừ 92 bán thường = 22; 80 − 22 = 58) (Nguồn: K2 thiet-ke.md C1 #7).

### (b) Quy trình nghiệp vụ hiện tại

| # | Ai | Làm gì | Giấy tờ |
|---|---|---|---|
| 1 | Kinh doanh | Khách đồng ý → soạn hợp đồng (dự án, Word) / nhận phiếu đặt hàng (đại lý, PDF) / tin xác nhận (lẻ) | Báo giá → hợp đồng / đơn đặt hàng (bản nháp) |
| 2 | Giám đốc | Dự án: kiểm giá, mức giảm, cọc, mức phạt trễ rồi ký; khách ký đóng dấu gửi scan | Hợp đồng đã ký (giấy). Đơn 2: 200 × 1.548.000 = 309.600.000 + VAT 30.960.000 = 340.560.000. Đơn 3: 80 × 2.247.840 = 179.827.200 + VAT = 197.809.920 |
| 3 | Kinh doanh | **Số hóa điều khoản:** giá, số lượng, ngày giao từng đợt, mốc thanh toán, mức phạt | Hợp đồng. Cọc 30% + 70% sau nghiệm thu; phạt trễ 0,1%/ngày, tối đa 5% giá trị phần trễ (Giả định K14): Đơn 2 đợt 1 = 120 × 1.548.000 = 185.760.000 → 185.760 đ/ngày, trần 9.288.000 đ |
| 4 | Kinh doanh | Hứa ngày chốt = ngày giao từng đợt. Hàng có tồn thì **báo giữ tồn**; hàng chưa làm thì quản đốc xếp vào kế hoạch tuần | Hợp đồng; phiếu hỏi tải / ngày giao. Đơn 1: giao 11–12/11 lấy từ kho 6N, giữ tồn. Đơn 3: giao 01–02/12 (khai trương 03/12, mốc cứng) |
| 5 | Kinh doanh | Báo kế toán theo dõi cọc (30% trong 3 ngày; Đơn 1: 66.231.000), báo quản đốc xếp tải | — |

(Nguồn: K1 thiet-ke.md mục 2 C5.)

### (c) Quy trình trên hệ thống

| # | Ai | Bấm gì | DocType (nghĩa) | Chi tiết | Mức |
|---|---|---|---|---|---|
| 1 | Kinh doanh | Từ báo giá đã duyệt bấm **Tạo → Đơn bán hàng**; mỗi đợt giao một dòng hàng | `Sales Order` (đơn bán hàng) | `delivery_date` mỗi dòng = ngày hứa lần 2 (Đơn 2: 120 tủ → 28/11, 80 tủ → 03/12); `po_no` = số hợp đồng / phiếu đặt hàng của khách | Có sẵn |
| 2 | Kinh doanh | Đính kèm hợp đồng đã ký (scan) | `Sales Order` | Đính kèm có sẵn trên mọi chứng từ | Có sẵn |
| 3 | Kinh doanh | Điền mẫu thanh toán, mức phạt | `Sales Order` + `Custom Field` | `payment_terms_template` → lịch cọc 30% / 70%; hai trường mới `ckklt_phat_tre_pct_ngay` (0,1) và `ckklt_phat_tre_tran_pct` (5): **chỉ ghi số, chưa tự tính phạt** | Thêm trường |
| 4 | Máy | Khi **Submit** | `Sales Order` | **Kiểm hạn mức công nợ** của khách; vượt thì chặn, giám đốc (credit controller) Submit được | Có sẵn + đặt 1 cấu hình |
| 5 | Máy | Khi Submit, nếu bật giữ hàng | `Stock Reservation Entry` (phiếu giữ hàng), `Stock Settings` | Bật `enable_stock_reservation`, `auto_reserve_stock`, `allow_partial_reservation` → sinh phiếu giữ tồn. **Hàng chưa làm không giữ được**: ngày giao = `delivery_date`, K2 xếp lịch | Cấu hình |
| 6 | Máy | Khi Submit đơn dự án / đơn gấp | `Project` (dự án = **hồ sơ lãi đơn**) | Hook `Sales Order.on_submit` → `ckklt.du_an.tu_tao_project`: mở `Project` khi khách thuộc nhóm "Dự án" hoặc báo giá nguồn có `ckklt_don_gap`; không tạo trùng. Lưu `Project` thì máy ghi ngược `Sales Order.project` | Code |

(Nguồn: K1 thiet-ke.md mục 3 dòng C5 #1–#6; K1 trien-khai.md mục 2 dòng "C5 #3, #4, #5, #6".)

**Số đo thật** (K1 trien-khai.md mục 3 và mục 1):

| Mục | Mong đợi | Máy ra |
|---|---|---|
| Đơn 3: tổng đơn · cọc 30% · còn 70% | 197.809.920 · 59.342.976 · 138.466.944 | giống (`SAL-ORD-2026-00003`) |
| Đơn 1: tổng đơn · cọc | 220.770.000 · 66.231.000 | giống (`SAL-ORD-2026-00006`) |
| Đại lý E: dư nợ 92.163.456 ≤ hạn mức 100.000.000 | Submit qua | Qua (`SAL-ORD-2026-00004`) |
| Thử đơn thứ hai vượt hạn mức | `kinhdoanh@` bị chặn, `giamdoc@` qua | *"Credit limit has been crossed… (141615936.0/100000000.0)"*; giám đốc qua |
| Phiếu giữ hàng sinh tự động | có | 4 phiếu `MAT-SRE-2026-00001…00004` (80, 24, 24 rồi hủy, 100) |
| `Project` tự mở khi Submit | có cho đơn dự án / gấp, không cho đại lý | `PROJ-0002` (Bệnh viện D), `PROJ-0003` (Trường THPT B); Đại lý E không mở |

Con số "22 khả dụng, thiếu 58" đo ở K2: báo cáo **"CKKLT Tủ thiếu cho đơn"** (Script Report) ra khả dụng **22** và thiếu **58** cho Đơn 3, kinh doanh (`kinhdoanh@`) cũng chạy ra 58 (Nguồn: K2 trien-khai.md mục 1 và 3.1).

**Trên đơn demo** (KICH-BAN-DEMO.md kịch bản 2 và Phần A bước 3.1): đơn bán `SAL-ORD-2026-00027` (số hợp đồng `HĐ-26/140/BVD`), mẫu thanh toán *Cọc 30% – 70%*, ô **Project** = `PROJ-0016`, trạng thái Completed; phiếu thu cọc `ACC-PAY-2026-00007` = **74.178.720** (30% × 247.262.400 có VAT). Câu nói khi demo: *"bấm Submit đơn bán là hệ thống tự mở một hồ sơ để gom mọi chi phí của đơn này"*.

**Lệch so với thiết kế.** (1) Thiết kế ghi người duyệt vượt hạn mức mặc định là `Sales Master Manager`; thực tế nếu ô `credit_controller` trong `Accounts Settings` để trống thì **không ai** Submit vượt hạn mức được, kể cả giám đốc; đã đặt ô này = `Sales Master Manager`. (2) Hóa đơn dự án chia cọc theo tỷ lệ 30/70 các kỳ thay vì trừ hết vào kỳ cọc: tổng nợ đúng, chỉ tuổi nợ khác. (3) Máy chỉ kiểm hạn mức lúc Submit đơn, **không kiểm lại lúc xuất hàng**; kế toán xem tay (K1.C7). (Nguồn: K1 trien-khai.md mục 5 số 1, 5; mục 1 chỗ còn nghi 4.)

### (d) Trước / sau

| Trước | Sau |
|---|---|
| Điều khoản hợp đồng chỉ nằm trên giấy; hứa ngày dựa vào hỏi miệng; giữ hàng bằng tin Zalo | Đơn bán mang ngày giao từng đợt, mẫu thanh toán, phạt trễ (ghi số); hàng có tồn được giữ bằng phiếu giữ hàng; hết hạn mức thì máy chặn; hồ sơ lãi đơn tự mở |

Nhu cầu đáp ứng: **N1 Hứa ngày giao** (yêu cầu con 1.1 tồn khả dụng; theo bảng ① còn 1.2 kế hoạch tuần và 1.3 năng lực giao hàng).

### (e) Chỗ nối

| Hướng | Khối | Dữ liệu |
|---|---|---|
| Nhận | K1.C4 / K7.C4 | Báo giá đã duyệt |
| Nhận | K3.C6, K2.C1 | Tồn khả dụng để giữ hàng; phần trống để hứa ngày |
| Giao | K2 | Đơn đã chốt → kế hoạch tuần (`Production Plan` lấy từ `Sales Order`, lệnh mang `sales_order`) |
| Giao | K7.C5 | `Project` hồ sơ lãi đơn |
| Giao | K1.C6 | Đơn → phiếu giao từng đợt |

(Nguồn: K1 thiet-ke.md mục 4.)

**[Slide: sơ đồ "báo giá → đơn bán → (giữ hàng + hồ sơ lãi đơn + kế hoạch)"; ảnh form đơn bán ô Project = PROJ-0016.]**

---

## 6.3 Kế hoạch → lệnh → phiếu công đoạn (K2.C1 → C2 → C3) — Lập

### (a) Bối cảnh

Kịch bản: thứ Bảy **21/11 14:30** quản đốc lập kế hoạch tuần 48 (loại ③ cuối tuần); thứ Ba **17/11 15:00** chỉnh kế hoạch cho Đơn 3 (loại ⑦); thứ Hai **02/11 07:45** phát lệnh tuần 45 (loại ②); **02/11 07:50** viết bảng việc ngày (Nguồn: K2 thiet-ke.md mục 2).

**Vấn đề hiện nay:** kế hoạch tuần là Excel trên máy quản đốc, gửi nhóm Zalo thứ Bảy; kinh doanh hỏi quản đốc trước khi hứa ngày vì bản đang giữ có thể cũ; quản đốc trả lời đơn gấp sau **2 giờ 20 phút** (09:10 → 11:30); bảng trắng xưởng *"bị xóa viết lại hôm sau, không ai tổng hợp số thực làm so với bảng"*; tổ trưởng đối chiếu bảng trắng với lệnh *"bằng mắt (hiện không ai đối chiếu số)"* (Nguồn: K2 thiet-ke.md C1 #5–#6, C2 #5, C3 #3).

### (b) Quy trình nghiệp vụ hiện tại

| # | Ai | Làm gì | Giấy tờ |
|---|---|---|---|
| C1.1 | Thủ kho | Đếm tồn thành phẩm và vật tư, chốt tồn tuần (T7 13:00) | Bảng chốt tồn tuần |
| C1.3 | Quản đốc | Lập kế hoạch tuần: phần **làm sẵn** (mẫu × số lượng) + phần **dự án** (gắn đơn). Tuần 48: 6N 130 (110 + 20 dồn) · 4N 53 · 3N 34 · 6V 23 · 1T 12 = 252 làm sẵn, cộng dự án 2K 63 = **315** (Giả định G5, G28, K19) | Kế hoạch sản xuất tuần |
| C1.4 | Quản đốc | So tải từng trạm với năng lực → phần còn trống. Nút thắt: hàn MIG 92%, lắp 90%, hàn điểm 87% (Giả định G6) | Kế hoạch tuần |
| C1.7–9 | Quản đốc | Đơn gấp: tính **tủ thiếu** = 80 − 22 = **58**; bước 1 dồn 40 tủ 6N vào làm sẵn (bớt mẫu còn tồn nhiều); bước 2 tăng ca 18 tủ = 2,47 giờ → ca 4 giờ × 10 người; **không đụng phần dự án 2K** (Đơn 2 không được vỡ lịch) | Kế hoạch sửa; phiếu đề nghị tăng ca |
| C2.1–2 | Quản đốc | Phát lệnh tuần theo mẫu × số lượng (tuần 45: 6N 110 · 4N 60 · 3N 40 · 6V 27 · 1T 15 + dự án 63 = 315); kèm bảng kê phôi (6N 110 tủ: hông 225 · lưng 113 · khay 786 · cánh 674 = 1.798 cái, hao hụt ×1,02, Giả định G7) | Lệnh sản xuất tuần + bảng kê phôi |
| C2.4 | Quản đốc | Đơn lấy từ kho cần làm thêm: **không lập lệnh riêng**, ghi thêm dòng vào lệnh tuần đang chạy | Lệnh sửa |
| C3.1–2 | Quản đốc, tổ trưởng, thợ | Viết bảng việc ngày lên bảng trắng (mỗi trạm làm mẫu nào bao nhiêu); **họp đầu ngày 5 phút** giao việc từng máy. Tổng mỗi mẫu = lệnh tuần ÷ 6 ngày (252 ÷ 6 = 42) | Bảng trắng xưởng |

(Nguồn: K2 thiet-ke.md mục 2 C1, C2, C3; tổng 130 + 53 + 34 + 23 + 12 = 252 và 252 + 63 = 315 là phép cộng đơn giản của Claude, khớp số trong nguồn.)

### (c) Quy trình trên hệ thống

| # | Ai | Bấm gì | DocType (nghĩa) | Chi tiết | Mức |
|---|---|---|---|---|---|
| C1.1 | Quản đốc | Xem số bán tuần trước, tồn khả dụng | `Report` "Sales Analytics", `Bin` (số tồn theo kho × mặt hàng) | Có sẵn | Có sẵn |
| C1.2 | Quản đốc | Lập **hai loại** kế hoạch: "làm sẵn tuần n" (không đơn) và "theo đơn" (mỗi đơn một cái) | `Production Plan` (kế hoạch sản xuất) | Tách hai loại để kế hoạch làm sẵn không bị gắn nhầm dự án của đơn; tuần chưa tới để Draft | Có sẵn |
| C1.4 | Quản đốc, kinh doanh | Mở báo cáo **"CKKLT Tủ thiếu cho đơn"** | `Report` (Script Report) | Tính khả dụng tới hạn giao và số tủ thiếu | Code (thiết kế ghi Cấu hình, xem Lệch) |
| C1.5 | Quản đốc, kinh doanh | Mở **"CKKLT Năng lực còn trống theo tuần"** | `Report` (Script Report) | Theo trạm × tuần: khả dụng, đã xếp, chưa có lệnh, dừng máy, trống, quy ra tủ từng mẫu, giờ tăng ca cần | Code |
| C1.8 | Máy | Khi nộp kế hoạch | `Notification` | Thông báo kinh doanh, thủ kho, kế toán (thay gửi file Zalo) | Cấu hình |
| C2.1 | Quản đốc | Từ kế hoạch đã nộp bấm **Make Work Order** | `Work Order` (lệnh sản xuất) | Mỗi dòng mẫu thành một lệnh; cụm thân / cánh thành lệnh riêng; **nộp lệnh tự sinh `Job Card`** từng công đoạn | Có sẵn |
| C2.4 | Quản đốc | Cài đặt một lần | `Manufacturing Settings` | Lập lịch theo công suất 30 ngày, **tắt** tăng ca tự xếp | Cấu hình |
| C3.1 | Quản đốc, tổ trưởng | Mở màn hình "việc ngày theo trạm" | `Job Card` (phiếu công đoạn), `Report` | Báo cáo lưu sẵn "CKKLT Việc ngày theo trạm": `Job Card` có ngày bắt đầu hôm nay, nhóm theo trạm | Cấu hình |
| C3.2 | Quản đốc | Chia công đoạn thành **lô theo ngày** | `Operation` (công đoạn) + mã mixin | `create_job_card_based_on_batch_size` bật; lô: 6N 18, 4N 10, 3N 7, 6V 4, 1T 3 (Giả định K2-2) → lệnh 110 tủ 6N = 6 × 18 + 2 | Cấu hình + Code |

(Nguồn: K2 thiet-ke.md mục 3 dòng C1–C3; K2 trien-khai.md mục 2.)

**Số đo thật khi nghiệm thu** (K2 trien-khai.md mục 3.1, 3.2):

| Mục | Mong đợi | Máy ra |
|---|---|---|
| Khả dụng 6N tới 01/12 · tủ thiếu | 22 · 58 | 22 · 58 |
| Dồn làm sẵn 6N (tuần 47 +20, tuần 48 +20) · còn thiếu | 40 · 18 | 40 · 18 |
| Tải hàn MIG tăng do dồn (phút) | 216,9 | 216,9 |
| Giờ tăng ca hàn MIG, 18 tủ 6N | 2,47 | 2,47 |
| Đơn 2 không vỡ: 3 lệnh 2K tuần 47 | 63 / 63 / 126 | giống |
| Lô 6N của lệnh 110 | 6 thẻ × 18 + 1 thẻ × 2 | giống |
| Nhập kho 19 khi mới xong 18 | báo lỗi | báo lỗi `OperationsNotCompleteError` |

**Trên đơn demo** (KICH-BAN-DEMO.md kịch bản 3; LUONG-TRON.md mục 2): kế hoạch `MFG-PP-2026-00047` gắn đơn bán (1 dòng sản phẩm + 2 dòng bán thành phẩm thân, cánh); 3 lệnh `MFG-WO-2026-00045` (tủ, 100), `…00046` (thân `THAN-01`, 100), `…00047` (cánh `CANH-01`, **600**); tổng **78 phiếu công đoạn** (24 + 36 + 18), thân có 36 phiếu (6 công đoạn, chia lô), mỗi phiếu có ô **Workstation** (trạm máy, từ K5). Lời nói: *"1 tủ = 1 thân + 6 cánh, 100 tủ → 600 cánh"*.

**Lệch so với thiết kế (K2 trien-khai.md mục 5).**
- **L1** Báo cáo "Tủ thiếu" dựng bằng Script Report (Code), không phải Query Report (Cấu hình): cần loại chính đơn đang xét khỏi "khách chờ".
- **L2** Chia lô cần thêm ~12 dòng mã (`LenhSanXuatMixin`): ERPNext xếp lịch **mỗi** phiếu công đoạn theo thời gian của **cả lệnh**, dù phiếu chỉ làm một lô; ví dụ 63 tủ 2K bị xếp lùi tới 04/12.
- **L3** Khi bật chia lô, `time_in_mins` trong định mức là phút của **một lô**, không còn là phút mỗi tủ (K7 phải biết).
- **L4** Đổi trạm của phiếu nháp chỉ làm được ở công đoạn đầu; công đoạn sau bị chặn khi công đoạn trước chưa xong.
- **L9** Số tay "trống hàn MIG tuần 47–48 = 880 phút (6,4%)" **không** khớp máy 2.541 phút (18,5%): số tay dùng tải gộp 92%, máy cộng phút từng mẫu; phần **chênh** trước/sau dồn (216,9) khớp chính xác.
- Ghi sản lượng: thợ không nhập máy (xưởng chưa phủ wifi), **tổ trưởng nhập cuối ca** (Giả định K2-1). Thêm vai trò mới `CKKLT Tổ trưởng` (K2 trien-khai.md mục 2, dòng C4 #1). Phiếu công đoạn **chỉ ghi số lượng**, không ghi giờ (Lập chốt 09/12).

### (d) Trước / sau

| Trước | Sau |
|---|---|
| Kế hoạch Excel ở máy quản đốc; hỏi–đáp đơn gấp mất 2 giờ 20 phút; bảng trắng không ai đối chiếu | Một kế hoạch trong hệ thống, báo cáo "tủ thiếu" và "năng lực còn trống" mở được cho cả kinh doanh; lệnh và phiếu công đoạn sinh tự động từ kế hoạch |

Nhu cầu đáp ứng: **N1 Hứa ngày giao** (yêu cầu con 1.2: kế hoạch tuần một bản chung, thấy phần năng lực còn trống).

### (e) Chỗ nối

| Hướng | Khối | Dữ liệu |
|---|---|---|
| Nhận | K1 | Đơn đã chốt, hạn giao |
| Nhận | K7 | Định mức vật tư, công đoạn |
| Nhận | K5 | Trạm, năng lực, giờ dừng |
| Nhận | K3, K6 | Tồn thành phẩm / vật tư; tăng ca được duyệt |
| Giao | K1 | Phần trống tuần (để hứa ngày) |
| Giao | K3 | Đề nghị lĩnh vật tư theo lệnh; thành phẩm làm xong để nhập |
| Giao | K4, K6 | Nhu cầu vật tư (thép 58 tủ ≈ 1.316 kg theo kịch bản; máy ra 1.309,2 kg, xem mục 6.4); đề nghị tăng ca |

(Nguồn: K2 thiet-ke.md mục 0.)

**[Slide: sơ đồ "Kế hoạch → 3 lệnh → 78 phiếu công đoạn" với số 24 + 36 + 18; ảnh báo cáo "Tủ thiếu cho đơn" (22 / 58).]**

---

## 6.4 Mua vật tư thiếu (K4.C2 → C3 → C4) — Lập

### (a) Bối cảnh

Hai chuỗi trong kịch bản tháng 11: **thép tuần** (thứ Hai 02/11 09:30 lập đề nghị mua; 11:00–11:40 lập đơn mua; giám đốc "ok" qua Zalo sau 30 phút; hàng về thứ Sáu 06/11) và **thép bổ sung cho Đơn 3** (17/11 15:30 đề nghị; 16:30 đơn; 17:00 duyệt; về 21/11) (Nguồn: K4 thiet-ke.md mục 2).

**Vấn đề hiện nay:** đơn mua là một tin trong nhóm Zalo "Mua hàng – Kho"; *"tin Zalo trôi, tra lại phải lướt"*, số đơn `DH-26/1102-01` gõ tay không nối với dòng Excel hay hóa đơn (K4 thiet-ke.md C3 #4). Ví dụ lệch: hóa đơn 3.956 kg so với đơn ước 3.950 kg, lệch 137.400 đ, phải lướt nhóm tìm đơn (NhuCau.md 3.3).

### (b) Quy trình nghiệp vụ hiện tại

| # | Ai | Làm gì | Giấy tờ |
|---|---|---|---|
| C2.1–2 | Thủ kho; kế toán kiểm | Thứ Hai cộng thép **đã xuất tuần trước** từ sổ xuất. Tuần 44: phôi 6N 2.489 kg + phôi 4N, 3N, 6V, 1T 3.206 kg = **5.695 kg** (Giả định G28) | Sổ xuất kho |
| C2.3 | Thủ kho | Lập đề nghị mua = **đúng lượng đã xuất tuần trước** (chính sách tồn); cần về T6 06/11 | Đề nghị mua |
| C2.4–5 | Quản đốc; thủ kho + kế toán | Đơn lớn / gấp: quản đốc **chỉ báo nhu cầu, không duyệt**. Đơn 3: hông 119 · lưng 60 · khay 415 · cánh 355 = 949 cái ≈ **1.316 kg** | Kế hoạch tuần → đề nghị mua |
| C3.1–2 | Kế toán kiêm mua hàng | Hỏi giá nhà cung cấp qua Zalo, chốt **22.900 đ/kg** (Giả định G8: thép cuộn 21.000 + xả băng 600 + cắt 300 + chở 1.000); lập đơn: 5.695 × 22.900 = **130.415.500**; VAT 13.041.550; cộng **143.457.050**. Đơn 3: 1.316 × 22.900 = 30.136.400; VAT 3.013.640; cộng **33.150.040** | Đơn đặt hàng nhà cung cấp |
| C3.3–4, C4.1 | Kế toán; giám đốc | Đưa đơn giám đốc xem, giám đốc trả lời "ok" (người trả tiền nên người duyệt; **quản đốc không duyệt**); rồi gửi nhà cung cấp qua Zalo và gửi bản đơn vào nhóm "Mua hàng – Kho" | Đơn đặt hàng đã ok |
| C4.2 | Giám đốc | Không ok (giá cao, khối lượng lệch quy tắc): nhắn kế toán sửa hoặc hủy. **Chưa có ví dụ trong kịch bản** | — |

(Nguồn: K4 thiet-ke.md mục 2 C2, C3, C4.)

### (c) Quy trình trên hệ thống

| # | Ai | Bấm gì | DocType (nghĩa) | Chi tiết | Mức |
|---|---|---|---|---|---|
| C2.1 | Thủ kho | Mở báo cáo lượng đã xuất tuần trước | `Report` "Item Wise Consumption" (tiêu hao theo mặt hàng) | Có sẵn | Có sẵn |
| C2.2 | Thủ kho | Lập **Đề nghị mua** | `Material Request` (đề nghị vật tư) loại Purchase | `schedule_date` = ngày cần về. Không gắn dự án (Claude quyết 09/12: thép không gắn `project`, để tránh cộng hai lần vào lãi đơn) | Có sẵn |
| C3.1–2 | Kế toán | **Tạo → Đơn đặt mua** từ đề nghị; chọn nhà cung cấp | `Purchase Order` (đơn mua) | Đơn giá lấy từ bảng giá "Standard Buying" (22.900); mẫu thuế "CKKLT VAT 10% mua" đặt mặc định; hạn trả lấy từ nhà cung cấp | Có sẵn + dữ liệu |
| C3.3 | Máy | Số đơn tự sinh | `Purchase Order` + `Property Setter` | Dạng `DH-.YY.-.MM.DD.-.##`, nối với đề nghị | Thêm trường |
| C4.1 | Kế toán | **Gửi giám đốc duyệt đơn mua** | `Workflow` "CKKLT Duyệt đơn mua" + `Notification` | Nháp → Chờ giám đốc duyệt; giám đốc nhận thông báo (thay "ok" qua Zalo) | Cấu hình |
| C4.2 | Giám đốc | **Duyệt đơn mua** (Submit) hoặc **Trả lại** | `Purchase Order` | Chỉ giám đốc (`Purchase Manager`) bấm được | Cấu hình |
| C4.3 | Quản trị | Cài một lần | `Buying Settings` | `po_required` và `pr_required` = Yes: hóa đơn mua **không Submit được** nếu thiếu đơn mua hoặc phiếu nhập | Cấu hình |

(Nguồn: K4 thiet-ke.md mục 3 dòng C2–C4; K4 trien-khai.md mục 2 dòng C2–C4, 2.1.)

**Số đo thật** (K4 trien-khai.md mục 1): kịch bản A, chuỗi `MAT-MR-2026-00003` → `DH-26-1209-02` → `MAT-PRE-2026-00009` → `ACC-PINV-2026-00003` → `ACC-PAY-2026-00006`: đề nghị 5.695 kg, đơn 130.415.500 + VAT = 143.457.050, nhập 5.702 kg, hóa đơn 143.633.380, công nợ về 0 sau trả. Kịch bản B (thép Đơn 3): đề nghị 1.316 kg, đơn 33.150.040, nhập 1.318 kg, hóa đơn 33.200.420. Kế toán không tự duyệt, không tự Submit được (Submit qua REST bị chặn). Hóa đơn không nối đơn bị chặn *"Purchase Order Required"*. 59/59 mục khớp.

**Trên đơn demo 100 tủ** (KICH-BAN-DEMO.md kịch bản 4; LUONG-TRON.md mục 3 dòng 20–26): đề nghị `MAT-MR-2026-00005` có **12 dòng** (phụ kiện, bao bì, bột sơn), hệ thống tự tính từ định mức × 100 trừ tồn bằng nút "Get Raw Materials for Purchase" của kế hoạch sản xuất; **không có thép** vì tồn 13.027 kg ≥ nhu cầu 2.257 kg. Đơn mua `DH-26-1210-01` = **34.533.088**, qua giám đốc duyệt (kế toán chỉ có nút gửi duyệt); phiếu nhập `MAT-PRE-2026-00015`; hóa đơn mua `ACC-PINV-2026-00011` có ô Project **trống** (vật tư vào lãi đơn qua giá vốn xuất kho; gắn thêm là cộng hai lần).

**Lệch so với thiết kế (K4 trien-khai.md mục 5).**
- Thiết kế ghi Workflow "chỉ ẩn nút Submit" là **sai**: Workflow chỉ kiểm chuyển trạng thái, không chặn `PUT docstatus = 1` qua REST. Đã thêm `Custom DocPerm` tắt `submit` của kế toán trên đơn mua.
- Số đơn lấy ngày **lập thật**, không phải ngày lùi trong kịch bản: đơn lập 09/12 mang số `DH-26-1209-02`, bỏ dấu `/`.
- Thủ kho không đọc được `Account`, `Cost Center`, mẫu thuế nên lập phiếu nhập từ đơn có VAT báo `PermissionError`; thêm 3 quyền đọc.
- Báo cáo K2 "nhu cầu thép 58 tủ" ra 1.309,2 kg so với 1.316 kg tính tay của kịch bản B (chênh 6,8 kg, 0,5%); kịch bản B làm theo kịch bản (thủ kho lập đề nghị 1.316 kg bằng tay).
- Đơn demo không lặp "thép bổ sung" của kịch bản B vì tồn thép đủ (LUONG-TRON.md mục 6 số 3).
- Quy tắc "đặt đúng lượng xuất tuần trước" **không tự động hóa**: thủ kho đọc báo cáo rồi lập đề nghị, đúng việc thật đang làm (FIT-GAP.md mục C).

### (d) Trước / sau

| Trước | Sau |
|---|---|
| Đơn mua = tin Zalo, "ok" bằng lời, số đơn gõ tay, khớp 3 giấy bằng mắt | Đề nghị → đơn → duyệt → nhập → hóa đơn là một chuỗi chứng từ nối nhau, có số tự sinh, giám đốc duyệt bằng nút, máy **chặn hóa đơn thiếu đơn / phiếu nhập** |

Nhu cầu đáp ứng: **N3 Nhập một lần** (yêu cầu con 3.3: đơn mua, yêu cầu xuất có số phiếu, tra lại được, nối với hóa đơn).

### (e) Chỗ nối

| Hướng | Khối | Dữ liệu |
|---|---|---|
| Nhận | K3 | Tồn, xuất tuần trước; phiếu nhập; kết quả kiểm nghiệm |
| Nhận | K2 | Nhu cầu vật tư theo kế hoạch, đơn dự án lớn |
| Giao | K3 | Đơn mua (để nhập, đối chiếu số lượng) |
| Giao | K7 | Giá mua gần nhất (đã gồm tiền chở thép, Giả định G8) |
| Giao | K9 | Hóa đơn mua → xuất Excel MISA |
| Giao | K8 | Công nợ phải trả theo nhà cung cấp |

(Nguồn: K4 thiet-ke.md mục 0 và mục 4.)

**[Slide: sơ đồ 5 chứng từ nối nhau (Đề nghị → Đơn mua → Phiếu nhập → Hóa đơn → Thanh toán), tô đậm nút "giám đốc duyệt".]**

---

## 6.5 Giao hàng 3 bước duyệt (K1.C6 → K1.C7 → K3.C9) — Lập

### (a) Bối cảnh

Kịch bản: **10/11** 08:30 quản đốc xác nhận hàng đủ, 09:00 kinh doanh yêu cầu xuất 72 tủ cho Đơn 1, 09:30 kế toán xác nhận cọc; thủ kho xuất **11/11 07:45** (Đơn 1: 72 tủ 3 chuyến, 12/11 thêm 28 tủ 2 chuyến); Đại lý E 06/11 07:30 kiểm hạn mức; Đơn 3 giao 01/12 (48 tủ, 2 xe công ty) và 02/12 (32 tủ, 2 xe thuê) (Nguồn: K1 thiet-ke.md C6, C7; K3 thiet-ke.md C9).

**Vấn đề hiện nay:** yêu cầu xuất là tin Zalo, *"cả nhóm thấy cùng một tin … Hiện tin Zalo trôi, không số phiếu nối với dòng Excel / hóa đơn"* (K1 C6 #4). Thủ kho **chỉ soạn khi kế toán đã "ok"** trong nhóm; vượt hạn mức hoặc giao trước cọc thì giám đốc duyệt (K3 C9 #2).

### (b) Quy trình nghiệp vụ hiện tại

| # | Ai | Làm gì | Giấy tờ |
|---|---|---|---|
| K1.C6.1 | Quản đốc | Xác nhận hàng làm theo đơn **đã đủ** trước khi kinh doanh hẹn ngày | Báo tồn |
| K1.C6.2 | Kinh doanh | Yêu cầu xuất mỗi đợt: khách / số hợp đồng, hàng, ngày giao, số chuyến, người nhận. Đơn 1: 11/11 72 tủ 3 chuyến (24 tủ/chuyến, Giả định K6) | Tin báo xuất hàng (Zalo) |
| K1.C7.1–2 | Kế toán | Kiểm điều kiện: dự án — cọc đúng hợp đồng đã về; đại lý — dư nợ + đơn mới ≤ hạn mức; lẻ — đã chuyển khoản hoặc thu khi giao. Đủ thì trả lời "ok". Ví dụ Đại lý E: 42.710.976 + 49.452.480 = **92.163.456 ≤ 100.000.000**; Đơn 1 cọc 66.231.000 | Tin báo xuất (đã xác nhận) |
| K1.C7.3 | Giám đốc | Vượt hạn mức hoặc giao trước cọc → duyệt. **Chưa xảy ra** trong kịch bản tháng 11 (4 lần đều không cần) | — |
| K3.C9.3–4 | Thủ kho | Soạn hàng, so với yêu cầu bằng mắt; lập phiếu xuất 02-VT (3 liên) | Phiếu xuất kho |
| K3.C9.5–6 | Lái xe + thủ kho | Giao hàng; khách kiểm và **ký biên bản mỗi chuyến**; lái xe mang bản gốc về kế toán | Biên bản giao nhận. Đơn 1: nghiệm thu 13/11 100/100, hiệu trưởng ký |

(Nguồn: K1 thiet-ke.md mục 2 C6, C7; K3 thiet-ke.md mục 2 C9. 02-VT: mẫu phiếu xuất kho, Nguồn [86] của hồ sơ.)

### (c) Quy trình trên hệ thống: một luồng duyệt, ba người bấm

Cả ba bước nằm trên **một chứng từ** `Delivery Note` (phiếu giao hàng) và **một luồng duyệt** `Workflow` "CKKLT Xuất hàng":

| Trạng thái | Hành động đi tới | Ai bấm (vai trò) |
|---|---|---|
| CKKLT Phiếu nháp | "Gửi yêu cầu xuất" → Chờ kế toán xác nhận | Kinh doanh (`Sales User`) |
| CKKLT Chờ kế toán xác nhận | "Xác nhận đủ điều kiện xuất" → Đã xác nhận xuất | Kế toán (`Accounts User`) |
| | "Giám đốc duyệt xuất ngoại lệ" → Đã xác nhận xuất | Giám đốc (`Sales Manager`) |
| | "Chưa đủ điều kiện, trả kinh doanh" → Phiếu nháp | Kế toán |
| CKKLT Đã xác nhận xuất | "Ghi xuất kho" → Đã ghi xuất (Submit, trừ tồn) | Thủ kho (`Stock User`) |

(Nguồn: K1 trien-khai.md mục 2.1: 4 trạng thái, 5 hành động.)

| # | Bước | DocType (nghĩa) | Chi tiết | Mức |
|---|---|---|---|---|
| 1 | Kinh doanh kiểm hàng đủ, bấm **Tạo → Giao hàng** từ đơn; mỗi đợt một phiếu | `Delivery Note` (phiếu giao) | Phiếu nháp = tin báo xuất; số phiếu tự sinh, nối với đơn (hết "tin trôi") | Có sẵn |
| 2 | Kinh doanh **Gửi yêu cầu xuất** | `Workflow` + `Notification` | Thông báo kế toán, thủ kho (thay nhóm Zalo "Kho – Giao hàng") | Cấu hình |
| 3 | Kế toán xem điều kiện, bấm **Xác nhận** | `Customer`, `Sales Order`, `Custom DocPerm` | Xem `advance_paid` (cọc đã về) và dư nợ so hạn mức. Máy **không tự chặn** theo cọc; kế toán xem và quyết. Cần quyền ghi trên phiếu giao cho kế toán | Có sẵn + Cấu hình |
| 4 | Thủ kho soạn, sửa số thực xuất nếu lệch, bấm **Ghi xuất kho** | `Delivery Note` | Máy Submit: trừ tồn kho thành phẩm, `per_delivered` của đơn tăng; hiện "To Bill" cho K1.C8 | Cấu hình |
| 5 | In phiếu xuất 02-VT 3 liên | `Print Format` | Mẫu in tùy chỉnh | Cấu hình |
| 6 | Xe đi | `Delivery Trip` (chuyến giao), `Vehicle`, `Driver` | Máy chặn Submit chuyến khi còn phiếu nháp hoặc chưa có lái xe; tick từng điểm đã giao → Completed | Có sẵn |
| 7 | Đính kèm biên bản khách ký | `Delivery Note` | Tệp đính kèm có sẵn; chữ ký khách vẫn là giấy / scan | Có sẵn |

(Nguồn: K1 thiet-ke.md mục 3 dòng C6 #1–2, C7 #1–3; K3 thiet-ke.md mục 3 dòng C9 #1–6.)

**Số đo thật.** K1 (kịch bản C, Đơn 1 Trường THPT B): hai phiếu giao 72 + 28 = 100 qua đủ chuỗi bằng ba tài khoản khác nhau. K3 KB-1 (50/50 mục khớp): 5 chuyến nháp lập trước ngày giao; thủ kho `kho@` ghi xuất 72 tủ → trạng thái "CKKLT Đã ghi xuất", tồn 6N kho thử 98 − 72 = 26; chuyến Đơn 1: 24 + 24 + 24 + 24 + 4 = 100; `per_delivered` của đơn = 100; kinh doanh tự Submit phiếu giao qua REST bị chặn.

**Trên đơn demo** (KICH-BAN-DEMO.md kịch bản 6; LUONG-TRON.md dòng 49–52): phiếu giao `MAT-DN-2026-00014` (60 tủ + dòng phụ phí) và `MAT-DN-2026-00015` (40 tủ), đều "CKKLT Đã ghi xuất"; mỗi phiếu đi **kinh doanh Gửi → kế toán Xác nhận → thủ kho Ghi xuất kho**; tổng 100 tủ; đơn bán về Completed. Nói: *"kế toán kiểm tiền cọc rồi kho mới được xuất"*. Dòng phụ phí `PHU-PHI-DON-GAP` phải **để nguyên ở phiếu đợt 1** (số lượng 1, không ra kho); xóa dòng này thì đơn bán kẹt "To Deliver" 99%.

**Lệch so với thiết kế.**
- **Workflow không phải "cửa duy nhất"** (K3 trien-khai.md mục 5 số 1): Workflow không chặn Submit qua REST; lần chạy đầu `kinhdoanh@` Submit được phiếu giao. Xử lý: `Custom DocPerm` tắt `submit` của `Sales User` trên phiếu giao, bỏ `Stock User` khỏi `kinhdoanh@`. **Rủi ro còn lại:** `Stock User` vẫn Submit được ngoài Workflow (chính Workflow cần quyền này); khóa hẳn là việc mức Code, chưa làm.
- Thêm trạng thái cuối **"Đã ghi xuất"** (docstatus 1): khi Workflow bật, Submit chỉ hợp lệ qua một hành động có `doc_status` 1 (K1 trien-khai.md mục 5 số 4).
- Chuyến xe chỉ lập được khi phiếu ở "Đã xác nhận xuất", không phải "nháp" như thiết kế (K3 mục 5 số 2).
- Hai nhánh **"giám đốc duyệt xuất ngoại lệ"** và **"trả kinh doanh"** đã khai nhưng **chưa chạy thử** vì cả ba kịch bản đều đủ điều kiện (K1 trien-khai.md mục 1 chỗ nghi 3).
- Máy chỉ kiểm hạn mức lúc Submit đơn; lúc xuất hàng kế toán xem tay.
- Thông báo gửi cả 5 tài khoản mẫu vì tài khoản nào cũng có vai `Stock User`; chưa thu hẹp.

### (d) Trước / sau

| Trước | Sau |
|---|---|
| Tin Zalo không số phiếu; "ok" bằng lời; không nối với đơn / hóa đơn | Phiếu giao có số, ba bước bấm có tên người và giờ; thủ kho **không ghi xuất được khi kế toán chưa xác nhận**; phiếu nối ngược về đơn bán |

Nhu cầu đáp ứng: **N1** (yêu cầu con 1.1 tồn khả dụng, 1.3 năng lực giao hàng) và **N3** (3.1 nhập một lần, 3.2 công nợ một sổ, 3.3 yêu cầu xuất có số phiếu).

### (e) Chỗ nối

| Hướng | Khối | Dữ liệu |
|---|---|---|
| Nhận (K1) | K2 | Hàng theo đơn đã làm đủ |
| Nhận (K1) | K3 | Tồn, phiếu xuất đã ghi |
| Giao (K3) | K1 | Phiếu giao "To Bill" → hóa đơn bán (K1.C8) |
| Giao (K3) | K7 | Giá vốn xuất kho của phiếu giao (lãi thực) |
| Giao (K3) | K9 | Phiếu xuất → xuất Excel MISA |

(Nguồn: K3 thiet-ke.md mục 0; K1 thiet-ke.md mục 4.)

**[Slide: ảnh sơ đồ trạng thái Workflow "CKKLT Xuất hàng" (Menu → Workflow) kèm 3 người: kinh doanh – kế toán – thủ kho.]**

---

## 6.6 Lãi thực của đơn (K7.C5) — Lập

### (a) Bối cảnh

Sau khi giao Đơn 3 (01–02/12), kế toán đọc lãi thực trong họp tháng ngày ⑧ (30/11 → 15/12) (Nguồn: K7 thiet-ke.md C5 "Neo"). **Vấn đề hiện nay:** báo cáo tháng *"có dòng tiền, không có lãi/lỗ"*; lãi thật *"chờ MISA khóa sổ quý (quý IV → cuối 01/2027), không tách theo đơn"* (NhuCau.md 2.3). Phiếu lĩnh vật tư ghi theo lệnh tuần, không theo đơn nên không biết một đơn thực tốn bao nhiêu thép.

**Vì sao vẫn cần sau khi đã tính lãi dự kiến (K7.C4):** C4 dùng số **dự kiến** để *quyết định nhận đơn*; C5 dùng số **thật** để bắt phần **không lường trước** (máy hỏng làm lại, tăng ca thực nhiều hơn, xe phát sinh, bảo hành) và kiểm xem ước có đúng không (Nguồn: K7 thiet-ke.md C5 đoạn đầu).

### (b) Quy trình nghiệp vụ (cách tính hiện hành, thay bản 09/11 từ 09/12)

| # | Ai | Làm gì | Giấy tờ |
|---|---|---|---|
| 1 | Kế toán | Lấy doanh thu và **giá vốn xuất kho** của đơn từ báo cáo lãi gộp có sẵn nhóm theo dự án. Giá vốn tủ = giá tồn lúc xuất ở phiếu giao (vật tư + chuyển đổi); **không cộng vật tư lĩnh lần nữa** | Hóa đơn bán, phiếu giao |
| 2 | Kế toán | Trừ chi phí phát sinh **riêng của đơn**: xe thuê (hóa đơn mua gắn dự án), tăng ca (từ K6), làm lại, bảo hành. **Mỗi chi phí đúng một đường** | Hóa đơn xe, bảng giờ, phiếu xuất làm lại |
| 3 | Kế toán | Trừ chi phí ngoài sản xuất và công suất chưa dùng: 248.357 + 203.629 đ/tủ × số tủ (số **chuẩn**, không phải chi phí thật của tháng) | Giá thành đầy đủ (K7.C2) |
| 4 | Giám đốc | So lãi thực với lãi dự kiến; chênh = phần không lường trước (xe thêm, tăng ca thêm, làm lại, bảo hành); chỉnh phụ phí lần sau | Báo cáo |

(Nguồn: K7 thiet-ke.md C5, bảng "Thay bởi (Lập/Claude 09/12)".)

### (c) Quy trình trên hệ thống

| # | Ai / máy | Việc | DocType (nghĩa) | Chi tiết | Mức |
|---|---|---|---|---|---|
| 1 | Máy | Chốt đơn dự án / gấp → **tự tạo hồ sơ lãi đơn** | `Project` (dự án = hồ sơ lãi đơn), `Sales Order` | Hook `tu_tao_project` (xem 6.2) | Code |
| 2 | Kế toán | Hóa đơn xe thuê, gắn dự án của đơn | `Purchase Invoice Item` | Ô `project` → cộng vào tổng chi phí mua của dự án. Thép mua **không** gắn dự án | Có sẵn |
| 3 | Máy | Tăng ca thực của đơn | `Timesheet` (bảng chấm giờ), `Activity Type` | 76.000 đ/giờ (Giả định K8) → tổng chi phí giờ công của dự án (xem 6.7) | Có sẵn (nguồn từ K6) |
| 4 | Thủ kho | Vật tư làm lại / bảo hành | `Stock Entry` (phiếu kho) loại Material Issue | Ô `project` có sẵn trên phiếu | Có sẵn |
| 5 | Kế toán | Doanh thu của đơn | `Sales Invoice` | Hóa đơn bán từ đơn, dòng hàng mang dự án | Có sẵn |
| 6 | Kế toán | Giá vốn xuất kho thật | báo cáo `Gross Profit` | Lấy từ phiếu giao | Có sẵn |
| 7 | Giám đốc, kế toán | Mở báo cáo **"Lãi đơn"** | `Report` (Script Report, 14 cột) | Gọi chính báo cáo `Gross Profit` rồi cộng xe thuê, tăng ca, làm lại, 2 phụ phí chuẩn; so với lãi dự kiến của báo giá nguồn; cột Chênh | Code |

(Nguồn: K7 thiet-ke.md mục 3 dòng C5 #1–#7; K7 trien-khai.md mục 5 dòng L4.)

**Số trên đơn demo 100 tủ, hồ sơ `PROJ-0016`** (LUONG-TRON.md mục 4; KICH-BAN-DEMO.md kịch bản 8):

| Khoản | Lãi dự kiến (báo giá `SAL-QTN-2026-00011`) | Lãi thực (báo cáo "Lãi đơn") |
|---|---|---|
| Doanh thu chưa VAT (200.700.000 + phụ phí 24.084.000) | 224.784.000 | 224.784.000 (`ACC-SINV-2026-00008`) |
| Giá vốn xuất kho | 148.754.449 (100 × giá thành BOM 1.487.544,5) | 148.754.393,77 trong sổ kho (báo cáo ghi 148.754.396,01) |
| Xe thuê | 6.000.000 | 6.000.000 (`ACC-PINV-2026-00012`) |
| Tăng ca | 3.040.000 (40 giờ × 76.000) | 3.040.000 (10 `Timesheet`) |
| Phụ phí ngoài sản xuất (100 × 248.357) | 24.835.700 | 24.835.700 |
| Phụ phí công suất (100 × 203.629) | 20.362.900 | 20.362.900 |
| **Lãi** | **21.790.950,50** | **21.791.003,99** (9,69% doanh thu) |
| Chênh | | **+53,49** |

Phép kiểm của Claude (phép trừ): 224.784.000 − 148.754.396,01 − 6.000.000 − 3.040.000 − 24.835.700 − 20.362.900 = 21.791.003,99, khớp.

**Đọc đúng ý nghĩa** (LUONG-TRON.md mục 4): chênh +53,49 đ **không chứa phát sinh thật nào** (do FIFO làm tròn từng lớp tồn và `Gross Profit` làm tròn từng dòng). Lãi thực bằng lãi dự kiến vì báo giá đã nhập đúng Giả định tăng ca và xe thuê và thực hiện đúng bấy nhiêu. Khi xe hay tăng ca vượt, cột Chênh lớn lên đúng bằng phần vượt. Ví dụ minh họa (Giả định) trên đơn 80 tủ `PROJ-0002`: thêm hóa đơn xe 3.000.000 và 8 giờ × 76.000 = 608.000 → lãi thực 15.624.800 − 3.000.000 − 608.000 = **12.016.800**, chênh **−3.607.960,03** (K7 trien-khai.md mục B, B2).

Nếu thầy hỏi "sao không dùng lãi gộp có sẵn của ERPNext": `Project` có ô lãi gộp (`gross_margin`) khoảng 29% nhưng **chưa trừ chi phí chung** (hai phụ phí, 45,2 triệu), nên phải có báo cáo riêng (KICH-BAN-DEMO.md kịch bản 8). Quyền: `kinhdoanh@` mở "Lãi đơn" bị chặn; chỉ giám đốc, kế toán xem.

**Lệch so với thiết kế (K7 trien-khai.md mục 5).** Bản MVP cũ lấy vật tư và chuyển đổi từ `Project`; nay đổi sang **giá vốn xuất kho**. "Lãi đơn" là Script Report gọi `Gross Profit` bên trong (L4). Phiếu giao có dòng phụ phí phải **giữ** dòng đó (đảo ngược lọc ở L7, quyết 10/12). Giá thành chuẩn tính theo bảng giá mua "Standard Buying", không theo giá tồn (L13). Chia phụ phí cho 5 mẫu mới làm 6V lỗ nhẹ (−12.496 đ/tủ ở giá bán bình quân): **chờ Lập / Claude chính chốt cách chia** (L1); không ảnh hưởng số đơn 6N ở trên.

### (d) Trước / sau

| Trước | Sau |
|---|---|
| Lãi thật chỉ biết khi MISA khóa sổ quý, không tách theo đơn | Lãi thực **từng đơn** có ngay sau giao, từ chứng từ thật (tiền xe từ hóa đơn xe, tăng ca từ máy chấm công), so với lãi dự kiến |

Nhu cầu đáp ứng: **N2 Lãi từng đơn** (yêu cầu con 2.3: lãi thực sau khi giao, so với dự kiến).

### (e) Chỗ nối

| Hướng | Khối | Dữ liệu |
|---|---|---|
| Nhận | K1 | Doanh thu (hóa đơn bán), đơn đã ký, chi phí bảo hành |
| Nhận | K3 | Giá vốn xuất kho của phiếu giao; chuyến xe thuê |
| Nhận | K6 | Tăng ca thực theo đơn (`Timesheet`) |
| Nhận | K4 | Hóa đơn xe thuê gắn dự án |
| Nhận | K2 | Vật tư làm lại gắn đơn |
| Giao | K8 | "Lãi đơn" gom vào báo cáo quý |

(Nguồn: K7 thiet-ke.md mục 1.2, 1.3, 4.)

**[Slide: bảng 8 dòng lãi dự kiến vs lãi thực của `PROJ-0016`, nhấn "+53,49 chỉ là làm tròn"; câu chốt "lãi thật lấy từ chứng từ thật".]**

---

## 6.7 Tăng ca có trần (K6.C5 + K6.C6) — Tuấn Anh

### (a) Bối cảnh

Ngày loại ⑦, **18/11**: phiếu đề nghị tăng ca lập 10:00; giám đốc duyệt 11:30; hành chính kiểm trần lúc 14:00. Tăng ca thực tối 19/11 (nhóm hàn – mài 6 người) và 20/11 (nhóm lắp 4 người), 16:30–20:30: **10 người × 4 giờ = 40 giờ-người** cho Đơn 3 (Nguồn: K6 thiet-ke.md C5, C6 "Neo").

**Vấn đề hiện nay:** *"duyệt trước, kiểm trần sau"* — hành chính mở các file tháng của máy chấm công, gộp giờ của từng người, **không ai kiểm chéo**; trần năm gộp 12 file. Trần theo luật: **4 giờ/ngày, 40 giờ/tháng, 200 giờ/năm** (Bộ luật Lao động 2019 điều 107, Nguồn [50]); vượt là vi phạm (NhuCau.md 4.1; K6 thiet-ke.md C6 #1).

### (b) Quy trình nghiệp vụ hiện tại

| # | Ai | Làm gì | Giấy tờ |
|---|---|---|---|
| C5.1 | Quản đốc | Tính thiếu 18 tủ, chỉnh kế hoạch rồi lập phiếu tăng ca: ai, ngày nào, bao nhiêu giờ. 18 ÷ 7,29 tủ/giờ = 2,47 giờ → **ca 4 giờ × 10 người**; 8 giờ thường + 4 làm thêm = 12 ≤ 12 | Phiếu đề nghị tăng ca |
| C5.2 | Người lao động | Ký đồng ý trên phiếu (điều 107 đòi đồng ý bằng văn bản / chữ ký) | Phiếu đã ký |
| C5.3 | Giám đốc | Duyệt số giờ, số người (11:30); phiếu ghi đơn nào (`HĐ-26/130/BVD`) | Phiếu đã duyệt |
| C5.4 | Tổ trưởng | Báo nhóm tăng ca; thợ làm tối 19, 20/11 | — |
| C6.1–2 | Hành chính – nhân sự | Gộp giờ đã có của từng người từ các file tháng; kiểm giờ dự kiến so trần. Ví dụ NV-025: 40 giờ đã có trong năm + 4 = 44 ≤ 200; còn trong tháng 40 − 4 = 36. Vượt trần thì phiếu **quay lại sửa** | Sổ cộng dồn giờ làm thêm |
| C6.3 | Hành chính | Sau tăng ca ghi giờ **thực tế** (máy ghi quét ra) vào sổ cộng dồn | Sổ cộng dồn |
| C6.4 | Kế toán | Cộng giờ tăng ca của **đơn** vào chi phí riêng của đơn: 40 × 76.000 = **3.040.000** (Giả định K8). Tiền thật trả người đi theo lương, **không cộng hai lần** | — |

(Nguồn: K6 thiet-ke.md mục 2 C5, C6.)

### (c) Quy trình trên hệ thống

Điểm gốc: **Frappe HR không có chứng từ "đề nghị tăng ca" riêng**; tăng ca là một **ca làm** (`Shift Type`) bật tăng ca, gán cho người trong ngày được duyệt. Phiếu giấy = một nhóm `Shift Assignment` (mỗi người một dòng) (Nguồn: K6 thiet-ke.md mục 3 đoạn đầu).

| # | Ai | Bấm gì | DocType (nghĩa) | Chi tiết | Mức |
|---|---|---|---|---|---|
| 1 | Hành chính | Dựng loại tăng ca một lần | `Overtime Type` (loại tăng ca) | Trần **4 giờ/ngày** (có sẵn), hệ số 1,5 | Có sẵn |
| 2 | Hành chính | Nhập phiếu: mỗi người một dòng (cùng ngày) | `Shift Assignment` (phân ca), `Shift Type` "Ca 1 tăng ca" | Thêm 2 ô `ckklt_gio_tang_ca_du_kien` (4) và `ckklt_project` (đơn / dự án) | Thêm trường |
| 3 | Máy | **Khi lưu**: kiểm trần | `Server Script` "CKKLT Trần tăng ca" | Trần 4 giờ/ngày, 40 giờ/tháng, 200 giờ/năm; vượt thì **không lưu** và báo "còn được thêm" | Cấu hình |
| 4 | Hành chính → Giám đốc | **Gửi giám đốc** → **Duyệt tăng ca** | `Workflow` "CKKLT Duyệt tăng ca" | Nháp → Chờ giám đốc → Đã duyệt; hành chính không tự duyệt được | Cấu hình |
| 5 | Máy | Tối tăng ca: máy chấm công → | `Employee Checkin` → `Attendance` | Giờ tăng ca thực = giờ làm − giờ chuẩn của ca (13 − 9 = 4) | Có sẵn |
| 6 | Máy | Sau khi công ngày được Submit | `Server Script` "CKKLT Tăng ca vào đơn" → `Timesheet` → `Project` | Chỉ khi phiếu có `ckklt_project`; 4 giờ × 76.000 = 304.000/người | Cấu hình |
| 7 | Hành chính | Xem cộng dồn | `Report` "CKKLT Tăng ca lũy kế" | Giờ tháng, còn tháng, giờ năm, còn năm; cột "Cảnh báo" khi từ 80% trần | Code |

(Nguồn: K6 thiet-ke.md mục 3 dòng C5 #1–#3, C6 #1–#4 và hai đặc tả Server Script; K6 trien-khai.md mục 2.)

**Số đo thật** (K6 trien-khai.md mục 1 và 3, 76/76 mục khớp): 5 giờ → chặn "vượt trần 4 giờ/ngày"; NV-014 cộng dồn 198 + 4 = 202 → chặn, *"còn được thêm 2 giờ"*; 9 dòng nháp × 4 giờ = 36 rồi dòng 10 (40) lưu được, dòng 11 (44) bị chặn; phiếu nhiều ngày bị từ chối. `hanhchinh@` tự Duyệt bị chặn, `giamdoc@` Duyệt → 10 dòng. Giờ thực NV-022 ngày 19/11: 13 giờ làm, 9 giờ chuẩn, **4,0** giờ tăng ca. `Timesheet`: 4 × 76.000 = 304.000/người, 10 người = **3.040.000**. Báo cáo lũy kế: giờ năm sau phiếu **35, 28, 22, 44, 16, 26, 19, 13, 40, 24**; còn trong năm 165, 172, 178, 156, 184, 174, 181, 187, 160, 176. Phiếu không gắn đơn thì `Attendance` có 4 giờ nhưng **không** sinh `Timesheet`.

**Trên demo** (KICH-BAN-DEMO.md kịch bản 5): `hanhchinh@` thêm một dòng phân ca "Ca 1 tăng ca" với giờ dự kiến **5** → bị chặn *"giờ tăng ca 5 vượt trần 4 giờ/ngày"*. Xem **10 phiếu** "CKKLT Tăng ca đã duyệt" của `PROJ-0016` (6 người 08/12, 4 người 09/12, mỗi người 4 giờ) và tổng chi phí tăng ca **3.040.000** = 40 giờ × 76.000 từ 10 `Timesheet`. Demo chỉ bấm trần **ngày**; trần tháng / năm đã kiểm ở nghiệm thu, không bấm trong demo.

**Một đường duy nhất, không tính hai lần.** (1) Giờ tăng ca vào **chi phí đơn** chỉ qua `Timesheet`. (2) Tiền **trả người** đi qua `Overtime Slip` → `Additional Salary` → `Salary Slip` → MISA, **không** vào dự án. (3) Lương thường theo trạm (K7) không gồm tăng ca. (4) Lương không tính theo `Timesheet` (`salary_slip_based_on_timesheet` = 0). Chi phí đơn là số theo `Activity Type` 76.000 đ/giờ-người (bình quân, Giả định K8), khác số trả thật từng người (NV-022: 10.500.000 ÷ 25 ÷ 8 × 1,5 × 4 = 315.000) (Nguồn: K6 thiet-ke.md "Đặc tả Server Script… Tăng ca vào đơn").

**Lệch so với thiết kế (K6 trien-khai.md mục 5).**
- Kiểm trần diễn ra **sớm hơn** hiện trạng: lúc hành chính **lưu phiếu**, trước khi giám đốc duyệt; phiếu giấy ký đồng ý vẫn giữ.
- Dựng bằng `hrms` bản `v16.49.0` (file ghi 16.20.1), không phải 16.52.0 như thiết kế (16.52.0 đòi `frappe ≥ 16.50.0`, site là 16.35.0).
- Cột cảnh báo là chữ, không tô vàng (Query Report không tô màu).
- Quản đốc **không mở được** báo cáo lũy kế (cần quyền đọc công); quản đốc xem `Shift Assignment` ở K2. K8 lấy qua `giamdoc@`; Claude chính chưa chốt.
- Nghiệm thu gắn vào dự án thử `PROJ-0015`, không phải `PROJ-0002`, để tránh cộng đôi với `TS-2026-00002` K7 đã tạo; chạy lại trên `PROJ-0016` trong luồng trọn thì khớp.
- Tăng ca đã Submit rồi hủy công **không** tự hủy `Timesheet` (làm tay).
- `Server Script` chỉ chạy khi `server_script_enabled` bật; máy mới thiếu cờ này thì trần và đường vào lãi đơn **im lặng không chạy**.

### (d) Trước / sau

| Trước | Sau |
|---|---|
| Giám đốc duyệt trước, hành chính gộp file kiểm sau (14:00); trần năm gộp 12 file | Máy **chặn lúc lập phiếu** khi vượt 4/40/200; báo cáo lũy kế từng người; giờ thực đi thẳng vào chi phí đơn |

Nhu cầu đáp ứng: **N4 Hạn theo người** (yêu cầu con 4.1: giờ tăng ca lũy kế, cảnh báo trước khi duyệt) và một phần **N2** (2.1: tăng ca là một khoản chi phí phát sinh lường trước).

### (e) Chỗ nối

| Hướng | Khối | Dữ liệu |
|---|---|---|
| Nhận | Máy chấm công | File quét vào / ra → `Employee Checkin` |
| Nhận | K2 | Kế hoạch tuần cần tăng ca (quản đốc lập phiếu từ số tủ thiếu) |
| Giao | K2 | Danh sách `Shift Assignment` đã duyệt → năng lực thêm (K2 xếp tay) |
| Giao | K7 | `Timesheet` gắn `Project` → lãi thực |
| Giao | K8 | Báo cáo tăng ca lũy kế |
| Giao | K9 | `Salary Slip` (tiền tăng ca nằm trong lương) |

(Nguồn: K6 thiet-ke.md mục 4.)

**[Slide: ảnh hộp báo đỏ "vượt trần 4 giờ/ngày"; sơ đồ "phiếu → duyệt → máy chấm công → Timesheet → hồ sơ lãi đơn".]**

---

## 6.8 Máy hỏng làm giảm năng lực (K5.C4 + K5.C5) — Tuấn Anh

### (a) Bối cảnh

Ngày loại ⑩ (khi có sự cố), **thứ Năm 12/11 14:10**: máy chấn 30 t số 2, mã `MC-CH30-02`, rò dầu thủy lực ở xi lanh, kêu khi gập nếp dài. Trước đó, sổ giao ca 03/11 đã ghi "kêu bất thường" và bảo trì thứ Bảy 07/11 ghi "kêu nhẹ khi gập nếp dài", hẹn kiểm kỹ lần sau. Sửa xong, giao máy **13/11 11:00**. Trạm Chấn có 3 máy, giờ làm 07:30–22:00 (Giả định G5, G6) (Nguồn: K5 thiet-ke.md C3, C4, C5 "Neo" và mục 5 kịch bản B).

**Vấn đề hiện nay:** yêu cầu sửa nằm trên Zalo / điện thoại, nhật ký sửa nằm trong sổ tay; *"muốn cộng giờ dừng phải lật sổ"*; không ai tổng hợp (K5 thiet-ke.md C4 #2, C5 #4). Kế hoạch (K2) vì thế không thấy năng lực trạm giảm.

### (b) Quy trình nghiệp vụ hiện tại

| # | Ai | Làm gì | Giấy tờ |
|---|---|---|---|
| C4.1 | Thợ đứng máy | Dừng máy, gọi bảo trì, nhắn nhóm Zalo xưởng | Phiếu báo máy hỏng (tin Zalo) |
| C4.2 | Quản đốc | Ghi yêu cầu sửa: máy, lúc hỏng, hiện tượng, mức ảnh hưởng (dồn việc chấn sang chấn 110 t và chấn 30 t số 1) | Phiếu báo máy hỏng |
| C4.3 | Quản đốc | Chuyển việc chấn còn lại sang máy khác, ghi bảng trắng 14:30 (thuộc K2) | Bảng trắng |
| C4.4 | Bảo trì | Nhận việc, đến xem máy. Ca 2 không có bảo trì cơ–điện: hỏng sau 16:30 thì chờ sáng hôm sau | — |
| C5.1–2 | Bảo trì | Tháo xi lanh: hỏng phớt; mua bộ phớt + dầu, hóa đơn **3.200.000** (tạm ứng 3.500.000, hoàn ứng 300.000 — việc của kế toán, ngoài K5) | Hóa đơn mua vào |
| C5.3–4 | Bảo trì | Thay phớt, châm dầu, chạy thử, giao máy 13/11 11:00; ghi nhật ký sửa | Nhật ký bảo trì máy (sổ tay) |
| C5.5 | Quản đốc | Nhận máy; ghi giờ máy không chạy được **trong giờ làm của trạm**: 12/11 từ 14:10 đến 22:00; 13/11 từ 07:30 đến 11:00; đêm không tính | Nhật ký |

(Nguồn: K5 thiet-ke.md mục 2 C4, C5.)

### (c) Quy trình trên hệ thống

| # | Ai | Bấm gì | DocType (nghĩa) | Chi tiết | Mức |
|---|---|---|---|---|---|
| C4.1 | Quản đốc | Mở **Yêu cầu sửa mới**: máy, lúc hỏng, mô tả; lưu nháp = tin báo máy hỏng | `Asset Repair` (phiếu sửa tài sản) | `asset` = `MC-CH30-02`, `failure_date` 12/11 14:10; máy tự đặt tài sản sang "Out of Order" | Có sẵn |
| C4.2 | Quản đốc | **Assign to** bảo trì | `ToDo` (việc cần làm) | Người bảo trì thấy việc ở trang mình (vẫn gọi điện khi gấp) | Có sẵn |
| C5.1 | Bảo trì | Ghi việc đã làm và **giờ giao máy** | `Asset Repair` | `actions_performed`, `completion_date` 13/11 11:00 → máy tự tính ô giờ dừng liền | Có sẵn |
| C5.2 | **Kế toán** | Lập hóa đơn phụ tùng 3.200.000 (mặt hàng dịch vụ "Phụ tùng sửa máy", không kho) rồi chọn vào yêu cầu sửa | `Purchase Invoice` (hóa đơn mua), `Asset Repair` | Hóa đơn phải đã Submit; `repair_cost` = tổng | Có sẵn |
| C5.4 | Quản đốc | Ghi giờ dừng theo giờ làm của trạm: **một dòng mỗi ngày làm việc bị dừng** | `Downtime Entry` (phiếu giờ dừng máy) | Trạm Chấn, lý do "Machine malfunction", mã máy ghi ở `remarks`. 12/11: 470 phút; 13/11: 210 phút | Có sẵn |
| C5.5 | Kế toán | Đổi **Completed**, Submit; **không vốn hóa** chi phí | `Asset Repair` | `capitalize_repair_cost` giữ 0 (vốn hóa là việc của MISA) | Có sẵn |
| K2 | Quản đốc, kinh doanh | Mở báo cáo **"CKKLT Năng lực còn trống theo tuần"** | `Report` (K2) | Cột **Dừng máy** trừ vào khả dụng của trạm | Code |

(Nguồn: K5 thiet-ke.md mục 3 dòng C4 #1–#3, C5 #1–#6; K5 trien-khai.md mục 2.)

Ghi chú nền: `Asset` ở đây **chỉ để bảo trì, không để khấu hao** (`calculate_depreciation` = 0); khấu hao, sổ tài sản ở MISA. 15 máy M01–M15 có nguyên giá tổng 6.543.400.000 (Giả định G10, G11), mỗi máy gắn một trạm qua trường thêm `ckklt_tram` (Nguồn: K5 trien-khai.md mục 1, 2).

**Số đo thật** (K5 trien-khai.md mục 3, kịch bản B; 56/56 mục khớp), yêu cầu sửa `ACC-ASR-2026-00001`, hóa đơn `ACC-PINV-2026-00010`, giờ dừng `DT-00001`, `DT-00002`:

| Mục | Phép tính | Số |
|---|---|---|
| Giờ dừng liền (ô `downtime`) | 12/11 14:10 → 13/11 11:00 | **20,83 giờ** ("20 giờ 50"; kịch bản ghi "≈ 21 giờ") |
| Phút mất trong giờ làm | 470 + 210 | **680 phút** |
| Đối chiếu | 1.250 phút liền − đêm 570 | 680 |
| Khả dụng trạm Chấn tuần 46 | 6 ngày × 654 phút × 3 máy | **11.772** phút-máy |
| Sau khi trừ dừng máy | 11.772 − 680 | **11.092** |
| Năng lực trạm giảm | 680 ÷ 11.772 | **5,78%** |
| Quy ra tủ 6N ở chấn | 680 ÷ 24 | **≈ 28,3 tủ** (năng lực mất, chưa phải sản lượng mất) |
| Chi phí sửa | 1 hóa đơn | **3.200.000** (bút toán sổ cái từ yêu cầu sửa: 0; nguyên giá máy vẫn 450.000.000) |

**Trên demo** (KICH-BAN-DEMO.md kịch bản phụ P): `ACC-ASR-2026-00001`, máy `MC-CH30-02`, hỏng 12/11 14:10, giao 13/11 11:00, dừng **20,83 giờ**, phụ tùng 3.200.000; báo cáo "Năng lực còn trống theo tuần", trạm Chấn CNC, 09/11 → 15/11/2026 cột **Dừng máy 680** phút.

**Lệch so với thiết kế (K5 trien-khai.md mục 5).**
- **L2** Thiết kế cho **bảo trì** chọn hóa đơn vào yêu cầu sửa; thực tế **kế toán** chọn, đổi Completed và Submit; bảo trì chỉ ghi việc đã làm và giờ giao máy. Lý do: mã ERPNext đòi quyền đọc `Purchase Invoice` mỗi lần lưu, bảo trì không có (và không nên lộ hóa đơn nhà cung cấp).
- **L3** Thiết kế ghi khả dụng 15.660 và giảm 4,34% (theo giờ treo tường 14,5 giờ); đã tính lại theo **giờ hiệu dụng** của K2: 11.772 và **5,78%**. Số 680 phút treo tường được trừ vào năng lực hiệu dụng: trừ nhẹ hơn thực tế một chút (chỗ còn nghi).
- **L4** K2 đã dựng sẵn hai dòng giờ dừng; K5 **nhận lại**, chỉ sửa `remarks`; ghi thêm hai dòng thì K2 trừ **hai lần** (1.360 phút).
- **L1** Bảo trì tuần: ERPNext chỉ giữ **một** bản ghi chờ làm mỗi lần; con số "13/13 thứ Bảy" chỉ đo được bằng phép đếm lịch (Quý IV có 13 thứ Bảy: 5 + 4 + 4).
- Hóa đơn phụ tùng tạo bằng REST không có thuế; trên form thật mẫu thuế mua mặc định sẽ làm hóa đơn thành 3.520.000 nếu giữ đơn giá 3.200.000. **Chưa chốt** hóa đơn thật 3.200.000 đã gồm VAT chưa (Giả định của kịch bản).
- Chưa có tài khoản cho thợ; thợ báo miệng / Zalo cho quản đốc, quản đốc lập yêu cầu.
- Hook tự sinh giờ dừng khi nộp yêu cầu sửa đã **hoãn**: hiện nhập hai nơi (yêu cầu sửa + giờ dừng).

### (d) Trước / sau

| Trước | Sau |
|---|---|
| Báo hỏng trên Zalo; giờ dừng nằm sổ tay; kế hoạch không thấy năng lực giảm | Một yêu cầu sửa có số, giờ dừng tự tính, giờ dừng trong giờ làm **trừ thẳng vào năng lực trạm** trong báo cáo kế hoạch; chi phí sửa theo từng máy / quý |

Nhu cầu đáp ứng: **N1 Hứa ngày giao** (yêu cầu con 1.2: kế hoạch thấy phần trống thật) và **N3** (3.4: báo cáo tự tổng hợp sự cố, giờ dừng, chi phí).

### (e) Chỗ nối

| Hướng | Khối | Dữ liệu |
|---|---|---|
| Nhận | K4 | Hóa đơn phụ tùng (`Purchase Invoice`) vào yêu cầu sửa |
| Nhận | K9 | Chi phí chung (khấu hao, điện, thuê) vào chi phí giờ trạm (K5.C2) |
| Giao | K2 | `Workstation` (số máy, giờ làm), `Downtime Entry` → năng lực thực |
| Giao | K8 | Giờ dừng, sự cố, chi phí sửa (báo cáo quý) |
| Giao | K7 | Giá giờ trạm (`hour_rate`); chi phí sửa thật **không** cộng vào giờ trạm |

(Nguồn: K5 thiet-ke.md mục 0 và mục 4.)

**[Slide: dòng thời gian 12/11 14:10 → 13/11 11:00 (20,83 giờ); bảng "680 phút → −5,78% năng lực trạm Chấn ≈ 28,3 tủ".]**

---

## 6.9 Bảng công tháng → bảng lương, phiếu lương (K6.C7 → K6.C8; nối K9.C3) — Tuấn Anh

> Việc này được **Lập thêm 12/12**; chưa có kịch bản riêng trong `KICH-BAN-DEMO.md`. Nội dung dưới đây lấy từ thiết kế và nghiệm thu của K6 và K9.

### (a) Bối cảnh

Kịch bản ngày ⑧: **thứ Ba 01/12 → thứ Năm 03/12** lập bảng công tháng 11 của 47 người (25 ngày làm; quản đốc xác nhận ngày quên quét); **03/12 → 05/12** kế toán lập bảng lương; **thứ Ba 15/12** giám đốc ký, chuyển khoản (lương tháng 11 trả ngày 15 tháng sau, K20) và gửi phiếu lương (Nguồn: K6 thiet-ke.md C7, C8 "Neo").

**Vấn đề hiện nay:** quản đốc xác nhận quên quét *"hỏi muộn, đầu tháng sau"*; kế toán *"không kiểm lại giờ vào / ra"*; giám đốc *"kiểm tổng, không kiểm từng người"*; *"hiện không ai kiểm phiếu [lương] với bảng"*; hành chính gửi phiếu lương bằng Zalo / giấy (K6 thiet-ke.md C7 #2, #4; C8 #2, #4). Mỗi bộ phận một kiểu Excel; nhập bảng công đầu tháng (03–05) tốn công (NhuCau.md 3.1).

### (b) Quy trình nghiệp vụ hiện tại

| # | Ai | Làm gì | Giấy tờ |
|---|---|---|---|
| C7.1 | Hành chính – nhân sự | Xuất file máy chấm công cuối tháng; tổng hợp ngày công từ chấm công, phép, tăng ca. Ví dụ NV-031: 23 ngày công + 2 phép + 1 ngày quên quét (03/11) + 4 giờ tăng ca | Bảng công (mẫu 01a-LĐTL, Nguồn [88]) |
| C7.2 | Quản đốc | Xác nhận các ngày quên quét | Bảng công (đã xác nhận) |
| C7.3 | Giám đốc | Duyệt bảng công (người lập: hành chính; người chấm công: quản đốc / tổ trưởng) | Bảng công (đã duyệt) |
| C7.4 | Hành chính | Chuyển kế toán | — |
| C8.1 | Kế toán | Tính lương từng người: lương theo công + tăng ca + phụ cấp + ăn ca − bảo hiểm người lao động 10,5%. **Lương theo công = lương tháng ÷ 26 × số ngày công** (NV-014: 11.500.000 ÷ 26 × 25 = 11.057.692); ăn ca 25.000 đ × số ngày làm | Bảng lương |
| C8.2–3 | Giám đốc | Kiểm **tổng** bảng lương, ký; chuyển khoản 15/12 | Bảng lương đã ký |
| C8.4 | Hành chính | Gửi phiếu lương từng người (Zalo / giấy) | Phiếu lương |
| C8.5 | Kế toán | Chuyển số liệu lương sang MISA (xem K9.C3) | — |

(Nguồn: K6 thiet-ke.md mục 2 C7, C8. Bảo hiểm: chỉ **khấu trừ trên bảng lương**; khai báo, nộp bảo hiểm nằm **ngoài phạm vi**.)

### (c) Quy trình trên hệ thống

| # | Ai | Bấm gì | DocType (nghĩa) | Chi tiết | Mức |
|---|---|---|---|---|---|
| 0 | Hành chính | Dựng 3 ca, nhập lượt quét từ file máy chấm công | `Shift Type` (ca), `Employee Checkin` (lượt quét) | Máy tự gộp lượt quét thành công ngày | Có sẵn |
| C3.3 | Máy | Gộp công ngày | `Attendance` (chấm công ngày) | Quên quét ra → giờ làm 0, thành "Absent" | Có sẵn |
| C3.4 | Hành chính | **Hủy** bản Absent, tạo lại `Attendance` Present, ghi ai xác nhận | `Attendance` | Bản cũ docstatus 2 (hủy, không xóa) | Có sẵn |
| C7.1 | Hành chính | Mở báo cáo **Monthly Attendance Sheet** (bảng chấm công tháng), đối chiếu công | `Report` có sẵn của Frappe HR | Phép nghỉ có lương tự thành `Attendance` "On Leave" | Có sẵn |
| C7.2 | Giám đốc | "Chốt công" = các `Attendance` đã Submit | — | Ký giấy 01a-LĐTL ngoài hệ thống | Có sẵn |
| C8.1 | Kế toán | Dựng một lần: 4 thành phần lương (Lương công, Ăn ca, Tiền tăng ca, Bảo hiểm NLĐ 10,5%) và cấu trúc "CKKLT Lương theo công" | `Salary Component`, `Salary Structure` | Lương công = `round(base / 26 * payment_days)`; Ăn ca = `25000 * ckklt_ngay_co_mat`; Bảo hiểm = `round(base * 0.105)`; lương **không** theo `Timesheet` | Cấu hình |
| C8.2 | Máy | Đếm ngày có mặt trên phiếu lương | `Server Script` "CKKLT Đếm ngày có mặt", `Custom Field` | `ckklt_ngay_co_mat` | Cấu hình |
| C8.4 | Kế toán | Tạo **bảng lương kỳ**: chọn kỳ → *Tạo phiếu tăng ca* → Submit → *Tạo phiếu lương hàng loạt* | `Payroll Entry` (chạy lương), `Overtime Slip` (phiếu tăng ca), `Additional Salary` (khoản lương thêm), `Salary Slip` (phiếu lương) | Submit phiếu tăng ca sinh `Additional Salary` vào phiếu lương cùng kỳ. Mã nhỏ `ckklt.tang_ca.dat_gio_chuan` đặt giờ chuẩn mỗi dòng phiếu tăng ca = **8 giờ** | Cấu hình + Code |
| C8.5 | Giám đốc | Kiểm tổng bằng báo cáo **Salary Register**, Submit phiếu lương | `Salary Slip` | Người lao động chỉ thấy phiếu của mình | Có sẵn |
| K9.C3 | Kế toán (Accounts Manager) | Mở báo cáo **"CKKLT Xuất Excel cho MISA - Bảng lương"**, chọn kỳ, Export Excel | `Report` (Query Report), `Salary Slip` | 9 cột: ngày hạch toán, số phiếu, mã NV, họ tên, bộ phận, lương gộp, khấu trừ, thực lĩnh, diễn giải. Điền ô `ckklt_da_xuat_misa` sau khi nhập MISA → báo cáo không liệt kê lần nữa | Code + Thêm trường |

(Nguồn: K6 thiet-ke.md mục 3 dòng C3, C7, C8; K6 trien-khai.md mục 2; K9 trien-khai.md mục 2 dòng "C3 #1, #2".)

**Số đo thật khi nghiệm thu** (K6 trien-khai.md mục 3 kịch bản B; 76/76 mục khớp; ba người: NV-014, NV-022, NV-031; tháng 11/2026 có 25 ngày làm). Chứng từ: `Payroll Entry` `HR-PRUN-2026-00001`; phiếu lương `Sal Slip/NV-014/00001`, `…/NV-022/00001`, `…/NV-031/00001`.

| Mã NV | Lương công (= base ÷ 26 × 25) | Tiền tăng ca | Ăn ca | Bảo hiểm 10,5% | Thực lĩnh (tính tay) | Máy ra |
|---|---|---|---|---|---|---|
| NV-014 | 11.057.692 | 0 | 625.000 | 1.207.500 | 10.475.192 | 10.475.192 |
| NV-022 | 10.500.000 | 315.000 | 625.000 | 1.146.600 | 10.293.400 | 10.293.400 |
| NV-031 | 9.134.615 | 274.038 | 575.000 | 997.500 | 8.986.153 | 8.986.153,45 |
| Cộng | | | | | 29.754.745 | 29.754.745,45 |

(Phép cộng thực lĩnh 10.475.192 + 10.293.400 + 8.986.153 = 29.754.745 là của Claude, khớp nguồn. NV-031 có 23 công + 2 ngày phép có lương nên ăn ca tính 23 ngày.) Bảng công: Present 25 · 25 · 23 và giờ tăng ca 0 · 4 · 4. `payment_days` = 25 cho cả ba.

**Chỗ nối sang K9.C3** (K9 trien-khai.md mục 3.1, 13/13 mục khớp): báo cáo xuất 3 phiếu lương; Σ lương gộp **33.106.345,45**; Σ khấu trừ **3.351.600** (1.207.500 + 1.146.600 + 997.500); Σ thực lĩnh **29.754.745,45**; mỗi dòng lương gộp − khấu trừ = thực lĩnh; điền ô đã xuất → 0 dòng, "Gồm cả phiếu lương đã xuất" → 3 dòng; `kinhdoanh@` và `hanhchinh@` mở báo cáo bị chặn (số lương nhạy cảm).

**Lệch so với thiết kế.**
- `hrms` bản `v16.49.0`; Frappe HR cài **sau** ERPNext và **trước** app `ckklt` (thứ tự cài quan trọng vì Custom Field nằm trên DocType của `hrms`) (K6 trien-khai.md mục 5 L1 và chỗ nghi 10).
- **Làm tròn đồng:** máy giữ 2 số lẻ ở tiền tăng ca (NV-031: 274.038,45) nên thực lĩnh 8.986.153,45 và Σ 29.754.745,45 so 29.754.745 của bảng tay; nghiệm thu dùng dung sai 1 đ; **chưa chốt** có làm tròn đồng khi xuất MISA không (K9.C3 xuất đúng số máy ra).
- Giờ chuẩn tăng ca = **8 giờ** (không phải 9 giờ của ca), nhờ mã nhỏ trong app: tiền tăng ca NV-022 = 10.500.000 ÷ 25 ÷ 8 × 1,5 × 4 = 315.000.
- Chỉ **11 nhân viên**, không phải 47 (những người kịch bản dùng); lương chỉ gán cho 3 người; NV-041 (nghỉ việc) và NV-048 (vào làm) **không tạo** vì bảo hiểm của hai người "chưa kiểm chứng" ở nguồn.
- Nhập file máy bằng `Data Import` **chưa chạy**: script tạo `Employee Checkin` từng dòng bằng REST (cùng DocType, cùng cột). Cầu nối máy chấm công thật ngoài phạm vi.
- `Payroll Payable - CKKLT` phải đổi loại sang Payable chỉ để `Payroll Entry` cho Submit; sổ sách thật ở MISA.
- **Bảng lương tháng 12 chưa chạy** nên tăng ca của đơn demo `PROJ-0016` chưa nằm trong Excel lương gửi MISA lúc này; chi phí tăng ca của **lãi đơn** lấy từ `Timesheet`, không từ phiếu lương (LUONG-TRON.md mục 6 số 4).
- **K9.C3:** MISA SME 2026 không có mẫu nhập bảng lương riêng, nên bảng lương đi qua "Chứng từ NVK" (**Giả định G-K9-2**); file không có cột tài khoản Nợ / Có, kế toán chọn khi ghép cột; **chưa thử nhập MISA thật**.

### (d) Trước / sau

| Trước | Sau |
|---|---|
| Gộp công, tính lương bằng Excel, kế toán không kiểm lại giờ; giám đốc chỉ kiểm tổng; lương gõ lại sang MISA | Công ngày do máy gộp từ lượt quét, ngày quên quét có người xác nhận ghi chú; phiếu lương sinh từ công + phép + tăng ca theo công thức cố định; bảng lương sang MISA bằng một file Excel, **không gõ lại**, không xuất trùng |

Nhu cầu đáp ứng: **N3 Nhập một lần** (yêu cầu con 3.1: bảng công nhập một lần, tự sang MISA đúng mẫu nhập khẩu).

### (e) Chỗ nối

| Hướng | Khối | Dữ liệu |
|---|---|---|
| Nhận | Máy chấm công | File quét vào / ra |
| Nhận | K6.C4, K6.C5–C6 | Phép đã duyệt, tăng ca đã duyệt và giờ thực → công ngày |
| Nhận | K2 | Xác nhận quên quét: **lời quản đốc** (sổ giao ca K2.C5 không ghi quên quét, nên chỗ nối này là bằng lời) |
| Giao | K9.C3 | `Salary Slip` đã Submit (`gross_pay`, `total_deduction`, `net_pay`) → Excel MISA |
| Giao | K7 | Lương theo trạm (không gồm tăng ca) |
| Giao | K8 | Bảng công, tăng ca lũy kế, nghỉ phép |

(Nguồn: K6 thiet-ke.md mục 0 và mục 4; K9 thiet-ke.md mục 0.)

**[Slide: bảng 3 người × 6 cột lương (số ở trên); sơ đồ "máy chấm công → công ngày → phiếu lương → Excel MISA". Ghi chú "chưa có kịch bản demo riêng".]**

---

## 6.10 Báo cáo theo nhịp họp (K8.C1 + K8.C3) — Kim

### (a) Bối cảnh

Giám đốc họp theo ba nhịp: **tuần** (thứ Hai: công nợ phải thu, phải trả), **tháng** (báo cáo tháng làm thứ Sáu đầu tháng sau, họp thứ Bảy), **quý** (Chủ nhật ngay sau họp tháng cuối quý) (Nguồn: K8 thiet-ke.md mục 3 đoạn đầu; NhuCau.md 3.2, 3.4). Kịch bản chấp nhận: họp tuần **T2 23/11**.

**Vấn đề hiện nay:** công nợ lệch hai sổ — kinh doanh ghi Excel lúc giao, kế toán ghi MISA lúc xuất hóa đơn → 30/11 Đại lý E lệch **3,44 triệu** (NhuCau.md 3.2); báo cáo quý *"gộp file của 5 người × 3 tháng, đếm tay sự cố, giờ dừng, giao đúng hạn, tăng ca lũy kế ≈ 1 ngày công kế toán/quý"* (NhuCau.md 3.4).

### (b) Quy trình nghiệp vụ hiện tại

K8 thiết kế ghi rõ: *"Không có (khối hỗ trợ — báo cáo không tạo nghiệp vụ mới; nghiệp vụ họp tuần / tháng / quý giữ như hiện trạng)"*. Bảng dưới là **hiện trạng lấy từ hồ sơ**, không phải quy trình mới:

| Nhịp | Ai lập → ai đọc | Giấy tờ (hiện trạng) | Nội dung |
|---|---|---|---|
| Tuần (T2) | Kế toán → giám đốc | Báo cáo công nợ hằng tuần: phải thu (Excel; email / Zalo); sổ công nợ nhà cung cấp (Excel; MISA) | Số dư đầu tuần, phát sinh, đã thu / đã trả, số dư cuối; tuổi nợ |
| Tháng | Kế toán → giám đốc | Báo cáo tháng (Excel) | Dòng tiền, tồn, nợ; **không có lãi/lỗ** (hồ sơ nói rõ) |
| Quý | Kế toán → giám đốc, quản đốc | Báo cáo tổng kết quý (Excel) | Đơn hàng, sản xuất, nhân sự, bảo trì, mua, bảo hành, tài chính; sheet "Kết luận" là chữ do kế toán gõ |

(Nguồn: K8 thiet-ke.md mục 1, mục 2, mục 3 dòng C3 #10; MucLuc_TaiLieu_ChungTu.md dòng QL1–QL3, MUA7, BH8; NhuCau.md 3.2, 3.4. Việc ghép bảng này từ các nguồn là của Claude.)

### (c) Quy trình trên hệ thống

K8 **chỉ đọc**, không ghi chứng từ. Nguyên tắc: dùng báo cáo có sẵn của ERPNext, gom lại, không dựng lại báo cáo của khối khác.

| # | Ai | Mở gì | DocType / báo cáo (nghĩa) | Chi tiết | Mức |
|---|---|---|---|---|---|
| C1.1–2 | Kế toán | Workspace **"CKKLT Họp tuần"** → "Khách nợ theo tuổi nợ" (và bản tóm tắt) | `Report` phải thu theo tuổi nợ (`accounts_receivable`) | Cột còn nợ, hạn thanh toán, các khoảng tuổi nợ; bộ lọc lưu sẵn (Due Date, Age as on = Report Date, 30-60-90-120) | Cấu hình |
| C1.3 | Kế toán | "Phải trả NCC theo tuổi nợ" | `Report` (`accounts_payable`) | Như trên, cho nhà cung cấp | Cấu hình |
| C1.4 | Kế toán | "Số dư công nợ khách theo kỳ" | `Report` (`trial_balance_for_party`) | Chọn Từ ngày – Đến ngày = tuần: đầu kỳ, phát sinh nợ / có, cuối kỳ từng khách | Cấu hình |
| C3.1 | Giám đốc | Workspace **"CKKLT Tổng kết quý"** (24 liên kết + 5 thẻ số) | `Workspace`, `Number Card` | Doanh thu theo mẫu tủ, theo kênh; giao hàng trễ hẹn; "Lãi đơn"; sản xuất; dừng máy; "NCC giao trễ"; bảo hành; tồn chậm; công nợ | Cấu hình |
| C3.6 | Giám đốc | "CKKLT NCC giao trễ" | `Report` (Query Report) | Ngày nhận so ngày cần hàng của dòng đơn mua (ERPNext không có cột trễ theo nhà cung cấp) | Code |
| C3.10 | Giám đốc | Dashboard **"CKKLT Tổng kết quý"** | `Dashboard`, `Dashboard Chart` | 5 thẻ + biểu đồ cột doanh thu theo tháng | Cấu hình |

(Nguồn: K8 thiet-ke.md mục 3 dòng C1–C3; K8 trien-khai.md mục 2.) Cũng dựng sẵn Workspace **"CKKLT Họp tháng"** (5 thẻ: khách còn nợ, nợ nhà cung cấp, tiền thu, tiền chi, giá trị tồn) cho họp tháng.

**Số đo thật** (K8 trien-khai.md mục 1 và 3, 65/65 mục khớp, đọc ngày 09/12):

| Mục | Mong đợi | Máy ra |
|---|---|---|
| Còn nợ Đại lý E ngày 23/11 | 92.163.456 (= 42.710.976 + 49.452.480) | 92.163.456 (khớp số kịch bản K1) |
| Còn nợ Trường THPT B | 154.539.000 | 154.539.000 |
| Còn nợ Bệnh viện D (cọc chưa trừ) | −59.342.976 | −59.342.976 |
| Tổng phải trả 23/11 | 36.400.420 (3.200.000 + 33.200.420) | 36.400.420 |
| Tuần 16–22/11, Bệnh viện D: đầu · có · cuối | 0 · 59.342.976 · −59.342.976 | giống |
| Thẻ số quý (09/12): đơn bán · doanh thu · lệnh đang chạy · bảo hành mở · chi phí sửa máy | 14 · 689.096.160 · 16 · 1 · 3.200.000 | giống |
| Doanh thu quý 4 theo mẫu tủ · theo kênh · cả năm | 2.055.758.400 (cả ba) | giống |

**Trên demo** (KICH-BAN-DEMO.md kịch bản 9, sau khi đơn `PROJ-0016` chạy xong): trang **"CKKLT Tổng kết quý"** của `giamdoc@`: đơn bán trong quý **15**, doanh thu quý **913.880.160** (gồm 224.784.000 của đơn demo), lệnh đang chạy **16** (3 lệnh của đơn đã xong nên không tính); bấm liên kết **Lãi đơn** về đúng báo cáo của mục 6.6. Hai số 15 và 913.880.160 so với 14 và 689.096.160 lúc nghiệm thu 09/12: chênh một đơn và đúng **224.784.000** (689.096.160 + 224.784.000 = 913.880.160, phép cộng của Claude). `kinhdoanh@` không thấy "Họp tuần", "Họp tháng".

**Lệch so với thiết kế (K8 trien-khai.md mục 5).**
- **L1** Phải thu theo tuổi nợ **không có** cột đầu tuần / phát sinh; dùng `trial_balance_for_party`.
- **L2** Báo cáo dòng tiền có sẵn (`cash_flow`) tính gián tiếp từ lãi lỗ và tồn kho: tháng 11 ra **−166.125.084** trong khi tiền mặt thật là **−18.059.404**. Thay bằng sổ cái lọc tài khoản `Cash - CKKLT`. Tiền mặt cuối tháng ra **âm** vì ERPNext chưa có số dư tiền đầu kỳ: kế toán phải nhập số dư đầu từ MISA (chưa làm).
- **L3** Bộ lọc "Age as on" mặc định là **hôm nay**: phải lưu sẵn "Report Date" thì tuổi nợ tính từ ngày báo cáo.
- **L5** Doanh thu theo mẫu và theo kênh là **hai** báo cáo, không có bảng chéo mẫu × kênh.
- **L7** Workspace phải **để trống module**: gắn module CKKLT thì mọi người dùng mẫu bị lỗi 403 vì module này không có DocType nào để đọc.
- **L9** Báo cáo bảo trì chuẩn chỉ mở cho `System Manager` nên **không gom**; dùng hai báo cáo của K5.
- "Khớp sổ MISA (V6)": **không đo được** (sổ MISA ngoài ERPNext), chỉ đối chiếu sổ cái ERPNext.
- Lương, bảo hiểm chưa trả, nhân sự, VAT quý, kết luận quý nằm ngoài ERPNext lõi: giữ **Trình bày**; báo cáo tháng ghi "chưa gồm chi nhỏ tiền mặt (ở MISA)".

### (d) Trước / sau

| Trước | Sau |
|---|---|
| Công nợ ở hai sổ lệch nhau; báo cáo quý gộp tay ≈ 1 ngày công kế toán | **Một nguồn số**; báo cáo tuần / tháng / quý là màn hình mở ra là có, theo vai trò; quý có một chỗ xem thay file Excel gộp |

Nhu cầu đáp ứng: **N3 Nhập một lần** (yêu cầu con 3.2 công nợ khách một sổ; 3.4 báo cáo tự tổng hợp từ dữ liệu đã nhập).

### (e) Chỗ nối

| Hướng | Khối | Dữ liệu |
|---|---|---|
| Nhận | K1 | `Sales Invoice`, `Payment Entry` → công nợ khách |
| Nhận | K4 | `Purchase Invoice` → công nợ nhà cung cấp |
| Nhận | K2, K3, K5, K6, K7, K9 | Báo cáo sản xuất, tồn, giờ dừng, tăng ca, "Lãi đơn", số kế toán |
| Giao | Giám đốc, quản đốc | Báo cáo tuần, tháng, quý |

(Nguồn: K8 thiet-ke.md mục 0 và mục 4.)

**[Slide: ảnh Workspace "CKKLT Tổng kết quý" (5 thẻ số); ba cột "tuần – tháng – quý" với báo cáo tương ứng.]**

---

## 6.11 Xuất Excel sang MISA, chống xuất trùng (K9.C2) — Kim

### (a) Bối cảnh

MISA SME (cài ở máy kế toán) giữ **bản chính theo luật**: sổ sách, thuế, hóa đơn điện tử. Lập chốt 23/11: **không kết nối tự động**; hóa đơn bán lập trong ERPNext, kế toán xuất Excel nhập MISA, phát hành hóa đơn điện tử ở MISA rồi **chép số + ngày hóa đơn về ERPNext** (Nguồn: K9 thiet-ke.md mục 0; K1 thiet-ke.md C8 #3). Kịch bản: hóa đơn Đơn 1 lập 13/11 sau nghiệm thu; Đại lý E 06/11 sau giao.

**Vấn đề hiện nay:** công nợ lệch vì thời điểm lập hóa đơn khác nhau giữa hai sổ; *"mỗi bộ phận một kiểu Excel, kế toán chuẩn hóa rồi nhập khẩu"*; khoảng **212 giờ/tháng** nhập liệu của 4 người (Giả định G29) (NhuCau.md 3.1, N3). Thêm một ràng buộc từ MISA: chứng từ nhập từ Excel **chỉ "Thêm mới"**, không ghi đè, nên nhập trùng thì phải xóa rồi nhập lại (xem (c)).

### (b) Quy trình nghiệp vụ hiện tại

K9 thiết kế ghi: *"Không có quy trình nghiệp vụ mới (kế toán vẫn làm sổ sách ở MISA như hiện trạng); chỉ đổi cách đưa số sang."* Hiện trạng từ K1.C8:

| # | Ai | Làm gì | Giấy tờ |
|---|---|---|---|
| 1 | Kế toán | Nhận biên bản giao nhận / nghiệm thu, kiểm chữ ký khách và số lượng khớp phiếu xuất | Biên bản giao nhận, phiếu xuất kho |
| 2 | Kế toán | Lập hóa đơn bán: dự án **sau nghiệm thu**, lẻ và đại lý cuối ngày sau giao. Đơn 1 13/11: 200.700.000 + 20.070.000 = **220.770.000**; Đại lý E 06/11: 44.956.800 + 4.495.680 = **49.452.480**, hạn 06/12 | Hóa đơn điện tử bán ra (ở MISA) |
| 3 | Kế toán | Gửi khách (email); ghi dòng công nợ | Sổ công nợ khách (Excel kinh doanh) |

(Nguồn: K1 thiet-ke.md mục 2 C8.) Thời điểm lập hóa đơn cho đơn dự án còn *"một chỗ nghi pháp lý"* (ghi ở hồ sơ chứng từ mục 7, dòng 4; chưa mở văn bản).

### (c) Quy trình trên hệ thống

| # | Ai | Bấm gì | DocType (nghĩa) | Chi tiết | Mức |
|---|---|---|---|---|---|
| 1 | Kế toán | **Tạo → Hóa đơn bán hàng** từ phiếu giao (lẻ, đại lý) hoặc từ đơn (dự án sau nghiệm thu); **cọc tự trừ** | `Sales Invoice` (hóa đơn bán), `Property Setter` | `allocate_advances_automatically` = 1 để dòng "Advances" tự điền | Thêm trường |
| 2 | Kế toán | Mở báo cáo **"CKKLT Xuất Excel cho MISA - Hóa đơn bán"**, chọn kỳ | `Report` (Query Report) | Lọc ngày hóa đơn, đã Submit, **chưa có số hóa đơn MISA**; cột: mã khách hàng, mã hàng MISA, % thuế GTGT, tiền thuế (chia theo tỷ lệ thành tiền dòng)… | Cấu hình |
| 3 | Kế toán | Menu **⋯ → Export → Excel** | — | Cần quyền `export` trên `Sales Invoice` (cấp thêm) | Cấu hình |
| 4 | Kế toán | Trong MISA: Tệp → Nhập khẩu từ Excel, ghép cột, kiểm tra, thực hiện; phát hành hóa đơn điện tử | (ngoài ERPNext) | Chứng từ nhập xong ở trạng thái **chưa ghi sổ**, kế toán duyệt lần cuối | — |
| 5 | Kế toán | Mở hóa đơn bán, **chép số + ngày hóa đơn MISA** về, Lưu | `Sales Invoice` + 2 `Custom Field` | `ckklt_so_hoa_don_misa`, `ckklt_ngay_hoa_don_misa`; lưu được **dù hóa đơn đã Submit** | Thêm trường |
| 6 | Máy | Chạy lại báo cáo cùng kỳ | `Report` | Hóa đơn đã có số → **0 dòng** (chống xuất trùng). Chọn "Gồm cả hóa đơn đã có số" thì hiện lại, mang số | Cấu hình |

(Nguồn: K9 thiet-ke.md mục 3 dòng C2 #1–#2; K9 trien-khai.md mục 2; K1 thiet-ke.md C8 #2.)

**Cơ chế chống trùng.** MISA không chặn nhập trùng vì chỉ "Thêm mới" (nguyên văn nguồn MISA: chứng từ chỉ "Thêm mới", "chưa hỗ trợ hình thức Cập nhật hoặc Ghi đè"; sửa thì "xóa chứng từ đã nhập khẩu trước đó" rồi nhập lại) nên **chống trùng phải làm ở phía ERPNext** (K9 trien-khai.md mục 6.1). Với hóa đơn bán, chính ô số hóa đơn MISA là ô đánh dấu (*"số trống thì báo cáo lần sau vẫn liệt kê (nhắc việc, không cần ô đánh dấu riêng)"*). Với phiếu kho, hóa đơn mua, phiếu lương dùng ô riêng `ckklt_da_xuat_misa` (cùng cơ chế, mục 6.9 và K9.C1, C4).

**Số đo thật** (K9 trien-khai.md mục 3, kịch bản B; 58/58 sau sửa chiều 10/12): hóa đơn `ACC-SINV-2026-00007` (Đơn 3, 80 tủ) ra 2 dòng (6N × 80 = 160.560.000; `PHU-PHI-DON-GAP` 19.267.200); Σ thành tiền 179.827.200 = `net_total`; Σ thuế **17.982.720**; lưu số `K9-THU-0001` sau Submit → báo cáo hết dòng; `kinhdoanh@` mở báo cáo bị chặn.

**Trên demo** (KICH-BAN-DEMO.md Phần A bước 4 và kịch bản 10): `ketoan@` mở báo cáo, từ **07/12** đến **10/12/2026** → **2 dòng** (tủ, phụ phí) của `ACC-SINV-2026-00008`, Σ thành tiền **224.784.000**, tiền thuế GTGT **22.478.400**, % thuế GTGT 10, có Mã khách hàng (`KH-BENH-VIEN-D`) và Mã hàng MISA; Export Excel; điền **Số hóa đơn MISA** = `DEMO-0001` và Ngày → chạy lại báo cáo ra **0 dòng**. **Dọn sau demo (bắt buộc):** xóa hai ô vừa điền để lần sau demo lại được; thiếu bước này báo cáo ra 0 dòng ngay từ đầu.

**Lệch so với thiết kế và chỗ chưa chắc (K9 trien-khai.md mục 5, 6).**
- Frappe chỉ cho xuất báo cáo nếu có quyền `export` trên DocType gốc; Accounts User chuẩn không có → thêm `Custom DocPerm` (ngay cả báo cáo hóa đơn bán dựng 04/12 cũng chưa xuất được cho kế toán).
- Bộ lọc kiểu ô tích không chạy với Query Report SQL → dùng ô chọn có giá trị mặc định.
- **Tên cột MISA ↔ cột Excel là Giả định (G-K9-1):** chưa có tệp mẫu tải từ MISA; mã khách hàng và mã hàng đang là **mã thử** `KH-…` / `MS-…` (Giả định G-K9-3), kế toán phải ghi đè bằng mã MISA thật. Tài khoản Nợ / Có, hình thức thanh toán **không** thêm; kế toán chọn khi ghép cột.
- **Chưa thử nhập vào MISA thật** (khi bị hỏi "nhập được ngay chưa", trả lời đúng như vậy, KICH-BAN-DEMO.md Phần A bước 4).
- Hóa đơn bán lập từ **đơn**, không từ phiếu giao, nên cột "Phiếu giao" của Excel trống (tiền và giá vốn vẫn đúng).
- % thuế tính theo hóa đơn, không theo từng mặt hàng; hóa đơn không có dòng thuế ra 0 (không phân biệt "0%" với "không chịu thuế").

### (d) Trước / sau

| Trước | Sau |
|---|---|
| Kế toán gõ / chuẩn hóa lại từng hóa đơn vào MISA; số hóa đơn điện tử không về hệ thống nên công nợ lệch | Hóa đơn nhập **một lần** ở ERPNext, xuất thành file đúng cột; số hóa đơn điện tử chép về; hóa đơn đã chuyển **không xuất lần hai** |

Nhu cầu đáp ứng: **N3 Nhập một lần** (yêu cầu con 3.2: công nợ khách một sổ).

### (e) Chỗ nối

| Hướng | Khối | Dữ liệu |
|---|---|---|
| Nhận | K1.C8 | `Sales Invoice` đã Submit |
| Giao | K1 | Số + ngày hóa đơn điện tử (chép tay) |
| Giao | K8 | Một nguồn công nợ |
| Cùng cơ chế | K3, K4, K6 | Phiếu kho (K9.C1), hóa đơn mua (K9.C4), bảng lương (K9.C3, mục 6.9) |

Một chiều dữ liệu duy nhất ngược về ERPNext là số hóa đơn điện tử (chép tay) và số chi phí chung (nhập tay) (Nguồn: K9 thiet-ke.md mục 4).

**[Slide: sơ đồ "ERPNext → Export Excel → MISA → số hóa đơn về ERPNext → báo cáo hết dòng"; ghi chú "chưa thử trên MISA thật".]**

---

## 6.12 Tra cứu tài liệu (K10.C3 + K10.C4) — Kim

> Việc này **không nằm trong demo** (`KICH-BAN-DEMO.md`: *"K10 không nằm trong demo này: K1–K9 không đọc gì từ K10"*); giữ vì phủ nhu cầu N5. K10 do Kim và Tuấn Anh làm (PR #3 `feat/rag-k10`); Claude chỉ ghép thiết kế và dựng nạp tự động (Nguồn: K10 thiet-ke.md mục 3, mục 6).

### (a) Bối cảnh

Khi nào: thợ mới vào · quên cách làm mẫu ít làm (1K, 1T theo đơn) · **ca 2 không có quản đốc** · máy báo lỗi cần tra hướng dẫn hãng (NhuCau.md 5.2). **Vấn đề hiện nay:** thợ hỏi tổ trưởng, quản đốc, kỹ thuật; ca 2 gọi điện quản đốc; bản vẽ và chương trình CNC nằm ở máy kỹ thuật, chép USB; giám đốc tự nhận *"quản đốc, kỹ thuật nghỉ là chậm"*. Hồ sơ ghi trung thực: đây là **bằng chứng yếu nhất** trong 5 nhu cầu — *"kịch bản không có việc làm sai vì không tra được; lý do chính là đề tài bắt buộc chatbot; phần đắt là viết tài liệu, không phải phần mềm"* (NhuCau.md 5.2).

**RAG** (viết tắt của Retrieval-Augmented Generation, tạm dịch "tạo sinh có tăng cường truy hồi" — giải nghĩa chung của Claude, không trích từ tài liệu dự án): thay vì để mô hình AI trả lời từ trí nhớ, hệ thống **tìm** các đoạn tài liệu liên quan trong kho của xưởng rồi bắt mô hình **chỉ trả lời theo các đoạn đó, kèm tên nguồn**; không có thì nói "không tìm thấy". Ví dụ: thợ hỏi "vành chắn máy mài có bắt buộc phải lắp không?" → hệ thống tìm quy trình vận hành máy mài và trả lời kèm tên tài liệu và trang.

### (b) Quy trình nghiệp vụ hiện tại

K10 thiết kế ghi "Không có (khối hỗ trợ)". Hiện trạng từ hồ sơ (NhuCau.md 5.1, 5.2):

| # | Ai | Làm gì | Giấy tờ |
|---|---|---|---|
| 1 | Kỹ thuật | Giữ bản vẽ, chương trình CNC ở máy kỹ thuật; chép USB cho nơi cần | Mẫu tủ + định mức + bản vẽ |
| 2 | Quản đốc | [suy luận] Chưa có quy trình vận hành viết thành văn bản chung (hồ sơ không ghi giấy tờ SOP riêng; hiện thợ hỏi người) | — |
| 3 | Thợ | Cần tra thì hỏi tổ trưởng / quản đốc / kỹ thuật; ca 2 gọi điện quản đốc | Không có |

### (c) Quy trình trên hệ thống

| # | Ai | Bấm gì | DocType (nghĩa) | Chi tiết | Mức |
|---|---|---|---|---|---|
| C1 | Kỹ thuật | Tạo bản ghi tài liệu, đính kèm tệp, gắn mẫu tủ / trạm / công đoạn, chọn vai trò được xem | `Tai Lieu Xuong` (tài liệu xưởng, DocType tự tạo của nhóm) | `tieu_de`, `tep_tai_lieu`, `loai`, `vai_tro_duoc_xem`, `mau_tu` (Link `Item`), `tram_lam_viec` (Link `Workstation`)… | Code |
| C2 | Quản đốc | Viết SOP (quy trình vận hành) ngoài hệ thống (Word, theo mẫu), đưa kỹ thuật tải lên | `File` (tệp) | Có sẵn | Có sẵn |
| **C3** | Quản trị / máy | **Lưu hoặc sửa** `Tai Lieu Xuong` → máy tự nạp: trích chữ → chia đoạn → tạo vector (dãy số biểu diễn nghĩa) → ghi `Doan Tai Lieu` | `Doan Tai Lieu` (đoạn tài liệu, DocType tự tạo) | Chạy **job nền** trong ERPNext (từ 10/12); nút **Nạp lại**; đoạn không đổi thì lấy từ bộ đệm, không gọi lại dịch vụ AI | Code |
| **C4** | Thợ, tổ trưởng | Mở trang **"Tra cứu tài liệu xưởng"**, gõ câu hỏi | `Page` (trang) `tra-cuu-tai-lieu`, API `hoi_tai_lieu` | Lọc đoạn **theo vai trò người hỏi trước khi** tìm; lấy các đoạn gần nghĩa nhất; dịch vụ AI (Google Gemini) trả lời **kèm tên tài liệu nguồn**; bấm tên mở tệp (có kiểm quyền); không có thông tin thì trả "KHÔNG TÌM THẤY" | Code |

(Nguồn: K10 thiet-ke.md mục 3; K10 trien-khai.md mục 2, 7.1.) Dịch vụ AI: Google Gemini, embedding `gemini-embedding-001` 768 chiều, trả lời bằng model flash-lite, gọi bằng HTTP; khóa API chỉ ở `site_config.json` / `rag/.env`, không đưa vào mã (K10 thiet-ke.md mục 3, 6).

**Số đo thật** (K10 trien-khai.md mục 3, 7, 8; chấm 122 câu bằng Gemini thật 11/12; bản đang dùng là bản có xếp hạng lại):

| Tiêu chí | Kết quả |
|---|---|
| Truy hồi đúng tài liệu | 106/106 |
| Có căn cứ | 103/106 |
| Chính xác | 105/106 |
| Từ chối đúng (không có thông tin thì nói không có) | 12/12 |
| Chặn ngoài quyền | 4/4 |
| Thời gian | 9,7 giây/câu (trung vị 3,9) |
| Nghiệm thu ERPNext 11/12 | 23/23 đạt |
| Quyền | `kinhdoanh@` hỏi manual máy chấn → bị chặn / "KHÔNG TÌM THẤY"; mở tệp manual → 403; danh sách `Doan Tai Lieu` → 403 |

Trung thực về điểm số (K10 trien-khai.md mục 8.3): xếp hạng lại **không làm tổng điểm tăng**: đạt trọn câu 120/122 (không xếp hạng lại) so 119/122 (bản đang dùng); nó sửa đúng hai câu truy hồi sai đã biết (22 và 117) nhưng mỗi lượt chấm lại hỏng một vài câu khác do dao động của mô hình, nên **không được nói xếp hạng lại làm hệ thống chính xác hơn**.

**Trình diễn nếu cần** (K10 trien-khai.md mục 4): `totruong@` hỏi "Vành chắn bảo vệ của máy mài có bắt buộc phải lắp không?" → có câu trả lời và nguồn SOP; `kinhdoanh@` hỏi "Theo manual máy chấn BP-3305CNC có được đặt tay vào vùng khuôn không?" → "KHÔNG TÌM THẤY", không nguồn. Hạn mức gói miễn phí 500 lượt sinh/ngày, một lượt chấm 122 câu tốn khoảng 244: **không chấm lại trong 24 giờ trước demo**.

**Lệch so với thiết kế (đáng nói thật).** Thiết kế K10 ban đầu (09/12) **không đối chiếu với sơ đồ RAG chuẩn** của giáo trình (mục 10.4.2–10.4.3, trang 63–64); hồ sơ ghi đó là lỗi của khâu thiết kế (K10 thiet-ke.md mục 7). Đã sửa: thêm **xếp hạng lại** (11/12); nạp thành **job nền trong ERPNext** thay vì script ngoài; **bộ đệm** ma trận vector trong Redis (1,054 giây → 0,002 giây); ghi bộ đệm vector **sau từng lô** để hết hạn mức giữa chừng không mất vector đã tạo. **Còn thiếu:** tìm kiếm lai (từ khóa + ngữ nghĩa), mở rộng câu hỏi (cố ý không làm, có lý do trong hồ sơ), CSDL vector thật (hiện so cosine bằng numpy trong bộ nhớ, đủ cho 648 đoạn), OCR cho PDF ảnh quét. Vai trò: dùng `Manufacturing Manager`, `CKKLT Tổ trưởng`, `Manufacturing User` vì site chưa có vai trò thợ chấn / thợ đột riêng. Tài liệu hóa chất và manual là bản **"tương đương"**, không phải sản phẩm xưởng thật dùng; **thiếu manual máy đột CNC**. Lúc 10/12 tối còn nhiều tài liệu chưa nạp xong vì hết hạn mức embedding ngày (K10 trien-khai.md mục 7.4).

### (d) Trước / sau

| Trước | Sau |
|---|---|
| Tài liệu ở máy một người; thợ hỏi người; ca 2 gọi điện | Tài liệu một chỗ có phân quyền; thợ gõ câu hỏi tại máy, nhận trả lời **kèm nguồn**, hoặc "không có"; tài liệu ngoài quyền không bao giờ đến tay mô hình |

Nhu cầu đáp ứng: **N5 Tri thức dùng chung** (5.1 dữ liệu chính ở chỗ chung có phân quyền; 5.2 thợ tra tài liệu tại máy, trả lời có trích nguồn).

### (e) Chỗ nối

| Hướng | Khối | Dữ liệu |
|---|---|---|
| Nhận | K7 | Bản vẽ, thông số mẫu tủ (gắn `mau_tu`) |
| Nhận | K5 | Danh sách máy / trạm (gắn `tram_lam_viec`) |
| Giao | Thợ, tổ trưởng | Câu trả lời kèm nguồn |

Chỉ là liên kết để lọc tài liệu theo máy, **không ghi ngược** (K10 thiet-ke.md mục 4). K1–K9 không đọc gì từ K10 (KICH-BAN-DEMO.md).

**[Slide: sơ đồ "tài liệu → nạp (chia đoạn, vector) → kho → câu hỏi → lọc quyền → tìm → trả lời + nguồn"; bảng điểm 122 câu kèm câu "xếp hạng lại không làm tổng điểm tăng".]**

---

## Chỗ còn nghi (phần ⑤⑥)

Hai nguồn mâu thuẫn hoặc chưa chốt, **không tự chọn**:

1. **Hai bộ số cho đơn Bệnh viện D**: kịch bản gốc 80 tủ (`PROJ-0002`; phụ phí 12% = 19.267.200; lãi dự kiến cuối 15.624.800) và đơn demo 100 tủ (`PROJ-0016`; phụ phí 24.084.000; lãi 21.790.950,50). Tăng ca 40 giờ-người và xe 6.000.000 giữ nguyên ở cả hai (Giả định; LUONG-TRON.md mục 6 số 2).
2. **Hòa vốn của đơn gấp có ba số**: 2,4% (kịch bản gốc), 2,27% (giá thành trong máy, 80 tủ), 1,14% (đơn demo 100 tủ). Cả ba do giá thành và số tủ khác nhau; lãi dự kiến cuối là +15.470.880 / +15.624.800 / +21.790.950,50.
3. **15 hay 14 yêu cầu con?** `NhuCau.md` đầu mục 2 ghi "15 yêu cầu con"; bảng truy vết ghi 14. Yêu cầu 4.2 (nhắc hạn huấn luyện) bị gạch bỏ khỏi phạm vi 27/10; **[suy luận]** 15 − 1 = 14.
4. **Phiên bản Frappe HR**: FIT-GAP.md ghi cài `hrms` 16.52.0 / "chờ kiểm cài được"; `K6/trien-khai.md` ghi thực tế cài `v16.49.0` (file ghi 16.20.1) vì 16.52.0 đòi `frappe ≥ 16.50.0`, site là 16.35.0.
5. **K10 số đoạn lấy khi hỏi**: `thiet-ke.md` mục 3 (C4) ghi lấy **6** đoạn, mục 4 ghi **5** đoạn; `thiet-ke.md` mục 5 ghi "điểm bộ câu hỏi mới chưa chạy" trong khi `trien-khai.md` mục 8 đã chấm 122 câu. Phần 6.12 theo `trien-khai.md` (mới hơn).
6. **Thép mua cho đơn**: K2 báo cáo nhu cầu 58 tủ ra 1.309,2 kg, kịch bản tay 1.316 kg (chênh 0,5%) — chưa chốt số nào dùng.
7. **Kế hoạch 880 phút (6,4%) và 2.541 phút (18,5%) trống hàn MIG tuần 47–48** (K2 L9): số tay dùng tải gộp 92%, số máy cộng từng mẫu; chưa chốt số nào đưa lên slide. Số chênh 216,9 phút khớp.
8. **Thuế hóa đơn phụ tùng sửa máy**: 3.200.000 đã gồm VAT hay chưa (K5), chưa chốt.
9. **Làm tròn đồng tiền tăng ca / lương** khi xuất MISA (K6, 0,45 đ), chưa chốt.
10. **Chưa bấm trên giao diện**: mọi số "máy ra" là kết quả gọi REST với tài khoản vai trò; danh sách màn hình cần bấm và chụp nằm ở mục 4 mỗi `trien-khai.md`. `KICH-BAN-DEMO.md` ghi thêm: `kinhdoanh@` bấm thông báo kế hoạch sản xuất bị "Not permitted" (chưa sửa).
11. **Phần B của `KICH-BAN-DEMO.md` "để sau"**: demo hiện chỉ Phần A (K1, K7, K9). Cột "Kịch bản demo" ở mục 5.3 dẫn số kịch bản Phần B.
12. **Giả định MISA**: tên cột Excel ↔ MISA (G-K9-1), bảng lương qua Chứng từ NVK (G-K9-2), mã MISA thử (G-K9-3) đều chưa kiểm với MISA thật; chưa có tệp mẫu thật.
13. **Rủi ro còn lại của luồng duyệt**: `Stock User` vẫn Submit được phiếu giao ngoài Workflow (6.5); nhánh "duyệt ngoại lệ" và "trả kinh doanh" chưa chạy thử.
14. **Chia phụ phí 5 mẫu mới làm 6V lỗ nhẹ** (−12.496 đ/tủ); chờ chốt cách chia (K7 L1).
15. **Số "13/13 thứ Bảy"** của K5 chỉ là phép đếm lịch, không đo trên máy.
16. **Cột người phụ trách K10**: đề bài chia việc ghi Kim; K10 thiết kế ghi "Kim, Tuấn Anh" (PR #3).

## Tự kiểm (phần ⑤⑥)

**Đã đọc (toàn văn hoặc đúng đoạn dùng):**
- `docs/3-module/README.md`, `TRUY-VET.md`, `BAO-CAO-THIET-KE-09-12.md`.
- `docs/2-kien-truc-tong-the/FIT-GAP.md`, `ERPNext_ModuleLoi.md`.
- `docs/3-module/K1…K10/thiet-ke.md` (mục ①, ②, ③, ④, ⑤ của các việc con được chọn; riêng K10 gần như toàn bộ), `trien-khai.md` của K1, K2, K3, K4, K5, K6, K7, K8, K9, K10 (mục yêu cầu, ③ → đã dựng, nghiệm thu, "Lệch so với thiết kế").
- `docs/4-trien-khai/KICH-BAN-DEMO.md` (toàn bộ), `LUONG-TRON.md` (mục 1–6).
- `docs/1-ho-so-doanh-nghiep/NhuCau.md` (mục 1, 2, đoạn 3.x và 5.x), `MucLuc_TaiLieu_ChungTu.md` (tên giấy tờ).

**Chưa đọc / chưa đối chiếu:**
- `BoChungTu.md`, `KichBan_Thang11.md` (nguồn gốc số G/K), `KienTruc_TongThe.md`, `03-anh-xa-doctype.md`, các `NhatKy_ThucHien.md`: số G/K trong báo cáo này được **chép lại từ `thiet-ke.md` / `trien-khai.md`**, chưa truy về file gốc.
- K3 thiết kế mục ④ và K9 thiết kế mục ④ chỉ đọc lướt; K2 mục ④, K7 phần phụ lục mục 7 không đọc.
- `NhuCau.md`: ô "Hiện tại → ảnh hưởng" của vài dòng bị cắt khi đọc (dòng 2.3 và 3.1–3.4), chỉ trích phần đã đọc được.
- Điều luật (Bộ luật Lao động điều 105, 107, 113; Nguồn [50], [83], [86], [88], [90], [92], [93]) chỉ dẫn lại theo `thiet-ke.md`, không mở văn bản gốc; chính K6 cũng ghi "theo hiểu biết, chưa mở văn bản" cho điều 105, 113.

**Số chưa kiểm được:** mọi số "Giả định" (giá, phút, tồn, giờ, lương); số giờ dừng 20,83 giờ và các số trên đơn demo chỉ kiểm được bằng REST (chưa bấm giao diện); điểm 122 câu RAG phụ thuộc dao động của mô hình AI; hạn mức gói miễn phí 500 lượt/ngày lấy từ `trien-khai.md` K10; "các số tổng" (67, 252, 315, 1.798, 29.754.745, 913.880.160) đã tự cộng lại và khớp, đánh dấu "phép của Claude" ở chỗ đã làm.

**Số liệu vẫn có thể lỗi thời:** số thẻ K8 và số tài liệu K10 thay đổi theo ngày (đã ghi ngày đo).
