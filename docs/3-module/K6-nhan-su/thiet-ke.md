# K6 — Nhân sự – chấm công – lương

| Bước | Trạng thái |
|---|---|
| ① Phân rã | Claude làm 09/12 — **chờ Lập duyệt** |
| Tiêu chí chấp nhận · ② · ③ · ④ | Claude làm 09/12 — **chờ Claude rà, rồi Lập duyệt** (mục 6: M1–M3, Đ1–Đ10) |
| Triển khai · nghiệm thu | Dựng và nghiệm thu 10/12 (K6 76/76 mục khớp): `trien-khai.md`; **sửa thiết kế 10/12** ghi ở cuối mục 6 |

Nguồn: `../../2-kien-truc-tong-the/KienTruc_TongThe.md` mục 3.3 (khâu Nhân sự), mục 4 (dòng K6) · `../../1-ho-so-doanh-nghiep/BoChungTu/BoChungTu.md` mục 2.1, 2.6 · `NhuCau.md` (3.1, 4.1, 4.3).

## 0. Vai trò trong hệ thống

Giờ công theo từng người: chấm công, phép, tăng ca (trần 40 giờ/tháng, 200 giờ/năm), lương. Chủ quản danh mục **nhân viên, ca**; số tự tính **giờ công, tăng ca lũy kế, bảng công, bảng lương**.
Phạm vi đã bỏ (Lập 27/10): bảo hiểm xã hội (NS7, NS11 → H6), huấn luyện an toàn, tai nạn (NS14, NS15 → H5).

| Chiều | Khối | Dữ liệu |
|---|---|---|
| Nhận | Máy chấm công (bên ngoài) | File quét vào / ra |
| Nhận | K2 Sản xuất | Kế hoạch tuần cần tăng ca (quên quét: quản đốc xác nhận bằng lời ở C3 — sửa 09/12) |
| Giao | K2 Sản xuất | Tăng ca được duyệt (năng lực thêm) |
| Giao | K7 Giá thành | Lương theo trạm; tăng ca thực theo đơn (lãi thực) |
| Giao | K8 Báo cáo | Vào / ra, tăng ca lũy kế so trần, nghỉ phép |
| Giao | K9 MISA | Bảng lương |

## 1. ① Phân rã

| Mã | Việc con | Ai làm | Giấy tờ | Yêu cầu con | Kết quả rõ |
|---|---|---|---|---|---|
| C1 | Giữ hồ sơ nhân viên, hợp đồng | Hành chính – nhân sự | NS1, ND6 | 4.1, 4.3 | Mỗi người một mã: bộ phận, ca, mức lương, mã chấm công, hạn hợp đồng |
| C2 | Tuyển dụng | Hành chính – nhân sự | NS10 | — | Hồ sơ ứng viên → nhân viên mới |
| C3 | Nhận dữ liệu chấm công | Hành chính – nhân sự | NS2 | 4.1 | Giờ vào / ra từng ngày từng người |
| C4 | Duyệt nghỉ phép | Quản đốc | NS4 | 3.1 | Đơn phép được duyệt, trừ ngày phép |
| C5 | Đề nghị tăng ca | Quản đốc | NS5 | 4.1, 2.1 | Đề nghị tăng ca theo người, gắn đơn gấp nếu có |
| C6 | Theo dõi tăng ca lũy kế, cảnh báo trần | Hành chính – nhân sự | NS6 | 4.1 | Giờ tăng ca lũy kế tháng / năm từng người; cảnh báo trước khi vượt |
| C7 | Lập bảng công tháng | Hành chính – nhân sự | NS3 | 3.1 | Bảng công từ chấm công + phép + tăng ca |
| C8 | Lập bảng lương, phiếu lương | Kế toán | NS8, NS9 | 3.1 | Bảng lương kỳ; phiếu lương từng người |
| C9 | Xử lý nghỉ việc | Hành chính – nhân sự | NS13 | 4.3 | Hồ sơ nghỉ việc; nhắc hạn báo trước |
| C10 | Đánh giá cuối năm | Quản đốc | NS12 | — | Phiếu đánh giá, đề xuất mức lương mới |

Luồng: C2 → C1 → C3 · C4 · C5 → (giám đốc duyệt) → C6 → C7 → C8 · C9 khi nghỉ · C10 hằng năm.

## 2. ② Quy trình nghiệp vụ từng việc con (làm cái gì — không phụ thuộc máy tính)

Số liệu lấy từ `KichBan_Thang11.md` và `NguonLuc_ChiTiet.md` mục 3, 4; mọi con số của mô hình doanh nghiệp là **Giả định** (G13 lương, G30 số ví dụ, K8 giờ tăng ca 76.000 đ) kèm phép tính; ngày giờ, số giấy là ví dụ. Bối cảnh: **47 người** (29 trực tiếp + 18 gián tiếp), ca 1 07:30–16:30, ca 2 16:30–22:00, 25 ngày làm trong tháng 11/2026.
Khi bảo vệ, **Demo** chạy hai chuỗi: *tăng ca Đơn 3* (C5 → C6, ngày ⑦ 17–21/11) và *bảng công → lương tháng 11* (C3 → C7 → C8, ngày ⑧ 01–05/12); **Trình bày** chỉ nói.

### C1 — Giữ hồ sơ nhân viên, hợp đồng

**Neo:** ngày ⑩ 16/11 (ký hợp đồng NV-048, người thay NV-041) · dữ liệu nền ND6 · **Trình bày** (việc làm khi có người vào / ra; dữ liệu vào hệ thống được dùng lại ở mọi việc con khác)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Hành chính – nhân sự | Người mới được nhận: lập hồ sơ — mã NV, họ tên, bộ phận, ca, ngày vào, **mã vân tay trên máy**, hạn hợp đồng | NS10 | NS1 | Mã NV và mã vân tay ghi cùng một người (file máy ghi cả hai, ví dụ vân tay 014 = NV-014). Hiện Excel HCNS |
| 2 | Giám đốc | Ký hợp đồng lao động; **duyệt mức lương** | NS1 | NS1 (đã ký), ND6 | "Giám đốc duyệt lương" (ND6). Lương ví dụ: thợ CNC 11,5 tr, thợ hàn 420.000 đ/ngày, lao động phổ thông 7,5 tr (Giả định G13) |
| 3 | Hành chính – nhân sự | Cập nhật danh sách nhân viên; báo kế toán (lương), nhập vân tay vào máy | ND6 | ND6 | Ghi **số giờ tăng ca đã làm từ 01/01 đến ngày bắt đầu dùng hệ thống** của từng người (cột "cộng dồn năm trước" của NS6) |
| 4 | Hành chính – nhân sự | Theo dõi hạn hợp đồng, nhắc trước khi hết hạn | NS1 | — | Nhắc trước **30 ngày** (Giả định; nguồn không nêu số) để giám đốc quyết tái ký hay không |

### C2 — Tuyển dụng

**Neo:** ngày ⑩ 02/11 đăng tin → 09/11 phỏng vấn → 16/11 vào làm (thay NV-041) · **Trình bày**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Hành chính – nhân sự | Đăng tin tuyển vào nhóm Zalo việc làm địa phương; ghi từng người nộp hồ sơ | — | NS10 | Hiện Zalo + Excel. Huấn luyện an toàn, cấp đồ bảo hộ: **ngoài phạm vi** (NS14, Lập 27/10) |
| 2 | Quản đốc | Cùng hành chính phỏng vấn, chọn 1 người (09/11) | NS10 | NS10 (đã chọn) | Quản đốc chọn theo yêu cầu tay nghề |
| 3 | Giám đốc | Nhận hồ sơ người được chọn, đồng ý | NS10 | — | Sau đó làm NS1 ở C1 |

### C3 — Nhận dữ liệu chấm công

**Neo:** ngày ① 03/11 (file máy: Thợ A 07:24–16:35; NV-031 quên quét ra) và ngày ⑧ 01–03/12 (xuất file tháng) · **Demo** (nhập file máy vào hệ thống, sửa ngày quên quét)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Máy chấm công | Mỗi người quét vân tay / khuôn mặt vào và ra (07:30; 16:25–22:00 với ca 2) | — | NS2 (dữ liệu máy) | 47 người × ~2 lượt/ngày; 3% quên quét (Giả định G29) |
| 2 | Hành chính – nhân sự | Cuối tháng (hoặc khi cần) xuất file từ phần mềm máy, gộp vào hệ thống | NS2 | NS2 (đã nhập) | Mã NV trong file phải khớp hồ sơ ở C1 |
| 3 | Quản đốc | Xác nhận giờ ra của ngày quên quét, nói với hành chính | NS2 | — | Hiện hành chính hỏi quản đốc **đầu tháng sau** (NV-031 ngày 03/11); kế toán không kiểm lại |
| 4 | Hành chính – nhân sự | Sửa ngày quên quét thành có mặt | NS2 | NS2 (đã sửa) | Ghi ai xác nhận |

### C4 — Duyệt nghỉ phép

**Neo:** ngày ⑩ 16/11 10:00 (thợ lắp E / NV-031 nộp đơn nghỉ 23–24/11, quản đốc duyệt) · **Demo** (một đơn nghỉ, duyệt, thấy ngày công)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Người lao động | Viết đơn xin nghỉ: ngày nghỉ, lý do | — | NS4 | Nghỉ phép có lương hoặc nghỉ ốm (nguồn chỉ ghi "nghỉ phép / nghỉ ốm", chưa có số ngày phép năm) |
| 2 | Quản đốc | Duyệt đơn (hoặc từ chối) | NS4 | NS4 (đã duyệt) | Duyệt trước ngày nghỉ (16/11 cho 23–24/11) |
| 3 | Hành chính – nhân sự | Ghi sổ phép, trừ ngày phép của người đó | NS4 | Sổ phép | Ngày phép được trả như ngày công: NV-031 25 ngày công = 23 làm + 2 phép (NS8) |

### C5 — Đề nghị tăng ca

**Neo:** ngày ⑦ 17–18/11 (Đơn 3: dồn 40 tủ, tăng ca 18 tủ; phiếu `TC-26/1118-01` lập 18/11 10:00, giám đốc duyệt 11:30) · **Demo** (chuỗi Đơn 3: C5 → C6 → số giờ vào hồ sơ lãi đơn)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Quản đốc | Tính thiếu bao nhiêu trên K1 và bảng tồn (58 − 40 = 18 tủ), chỉnh kế hoạch tuần trước, rồi lập phiếu tăng ca: ai, ngày nào, bao nhiêu giờ | SX1, BH3 | NS5 | Dồn trước, tăng ca sau. 18 tủ ÷ 7,29 tủ/giờ = 2,47 giờ → **ca 4 giờ × 10 người** (nhóm hàn – mài 6 người tối 19/11; nhóm lắp 4 người tối 20/11), 16:30–20:30; 8 giờ thường + 4 làm thêm = 12 ≤ 12 (BLLĐ 2019 điều 107, Nguồn [50]) |
| 2 | Người lao động | Ký đồng ý trên phiếu | NS5 | NS5 (đã ký) | Điều 107: phải có đồng ý bằng văn bản / chữ ký |
| 3 | Giám đốc | Duyệt số giờ, số người (11:30); nộp hành chính 12:00 | NS5 | NS5 (đã duyệt) | Đơn 3 = 10 người × 4 giờ = **40 giờ-người**; phiếu ghi đơn nào (HĐ-26/130/BVD) |
| 4 | Tổ trưởng | Báo nhóm tăng ca; thợ làm tối 19, 20/11 | NS5 | SX4 (K2) | Xem K2.C4 bước 4 |

### C6 — Theo dõi tăng ca lũy kế, cảnh báo trần

**Neo:** ngày ⑦ 18/11 14:00 (kiểm trần cho phiếu `TC-26/1118-01`) · tối 19, 20/11 (tăng ca thực tế) · **Demo** (cùng chuỗi với C5)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Hành chính – nhân sự | Mở các file tháng đã xuất từ máy chấm công, gộp giờ làm thêm đã có của từng người; kiểm giờ dự kiến trong phiếu so **trần 4 giờ/ngày, 40 giờ/tháng, 200 giờ/năm** | NS5, NS2 | NS6 | Hiện: gộp từ nhiều file tháng, **không ai kiểm chéo** (V4). Ví dụ NV-025: 40 giờ đã có trong năm + 4 = 44 ≤ 200; còn trong tháng 40 − 4 = 36 |
| 2 | Hành chính – nhân sự | Báo quản đốc kết quả kiểm trần lúc 14:00 | NS6 | — | Vượt trần thì phiếu **quay lại sửa** (bớt người hoặc giờ) trước khi tăng ca |
| 3 | Hành chính – nhân sự | Sau tăng ca, ghi giờ **thực tế** (máy ghi quét ra tối 19, 20/11) vào sổ cộng dồn | NS2 | NS6 | Giờ thực do máy ghi, hành chính chỉ tổng hợp |
| 4 | Kế toán | Cộng giờ tăng ca của **đơn** vào chi phí riêng của đơn (lãi thực) | NS6 | — | Đơn 3: 40 giờ-người × 76.000 đ = **3.040.000 đ** (Giả định K8) — K7 dùng số này; tiền thật trả người đi theo lương (C8), không cộng hai lần |

### C7 — Lập bảng công tháng

**Neo:** ngày ⑧ T3 01/12 → T5 03/12 (bảng công tháng 11 của 47 người, 25 ngày làm; quản đốc xác nhận quên quét) · **Demo** (chuỗi bảng công → lương: C7 → C8)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Hành chính – nhân sự | Xuất file máy cuối tháng; tổng hợp ngày công 47 người từ chấm công, phép, tăng ca | NS2, NS4, NS6, SX5 | NS3 | Mẫu 01a-LĐTL (Nguồn [88]). Ví dụ NV-031: 23 ngày công + 2 phép + 1 ngày quên quét (03/11) + 4 giờ tăng ca |
| 2 | Quản đốc | Xác nhận các ngày quên quét | NS3 | NS3 (đã xác nhận) | Hiện hỏi muộn, đầu tháng sau (V4) |
| 3 | Giám đốc | Duyệt bảng công | NS3 | NS3 (đã duyệt) | Người lập: hành chính; người chấm công: quản đốc / tổ trưởng; người duyệt: giám đốc |
| 4 | Hành chính – nhân sự | Chuyển kế toán | NS3 | — | Kế toán **không kiểm lại** giờ vào / ra |

### C8 — Lập bảng lương, phiếu lương

**Neo:** ngày ⑧ T5 03/12 → T7 05/12 (kế toán lập bảng lương) · T3 15/12 (giám đốc ký, chuyển khoản; gửi phiếu lương) · **Demo** (bảng lương 3 người của tháng 11)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Kế toán | Chuẩn hóa bảng công theo mẫu, tính lương từng người: lương theo công + tăng ca + phụ cấp + ăn ca − bảo hiểm NLĐ 10,5% | NS3, NS6, ND6 | NS8 | Lương theo công = lương tháng ÷ 26 × số ngày công (NV-014: 11.500.000 ÷ 26 × 25 = 11.057.692); ăn ca 25.000 đ × số ngày làm. Bảo hiểm: chỉ khấu trừ trên bảng lương; **khai báo, nộp bảo hiểm ngoài phạm vi** (NS7, NS11) |
| 2 | Giám đốc | Kiểm **tổng** bảng lương, ký | NS8 | NS8 (đã ký) | Kiểm tổng, không kiểm từng người (hiện trạng) |
| 3 | Giám đốc | Chuyển khoản lương (T3 15/12) | NS8 | — | Lương tháng 11 trả ngày 15 tháng sau (K20) |
| 4 | Hành chính – nhân sự | Gửi phiếu lương từng người (Zalo / giấy) | NS8 | NS9 | Hiện không ai kiểm phiếu với bảng |
| 5 | Kế toán | Chuyển số liệu lương sang MISA | NS8 | — | Xem K9.C3 |

### C9 — Xử lý nghỉ việc

**Neo:** ngày ⑩ T4 14/10 (NV-041 nộp đơn) → T7 14/11 16:30 (bàn giao, chấm dứt hợp đồng) → T2 30/11 (thanh toán thôi việc) · **Trình bày**

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Người lao động | Nộp đơn xin nghỉ việc (14/10) | — | NS13 (đơn) | Hợp đồng 12 tháng → báo trước 30 ngày (BLLĐ 2019 điều 35 — theo hiểu biết, chưa mở văn bản) |
| 2 | Quản đốc | Ghi ý kiến, đồng ý; giám đốc ký nhận | NS13 | NS13 | Tổ trưởng ghi ý kiến trước |
| 3 | Hành chính – nhân sự | Kiểm **thời hạn báo trước**: 14/10 + 30 ngày = 13/11; nghỉ từ 14/11 hợp lệ | NS1, NS3 | — | Hiện hành chính nhớ tay |
| 4 | Hành chính – nhân sự | Ngày cuối (14/11): nhận bàn giao đồ bảo hộ, thẻ tủ đồ; **xóa vân tay**; giám đốc ký quyết định chấm dứt hợp đồng | NS13 | NS13 (quyết định, biên bản) | Lương tháng chỉ tính đến ngày nghỉ (NV-041: 12 công, NS3) |
| 5 | Kế toán | Thanh toán thôi việc trong 14 ngày làm việc (30/11) | NS13 | UNC (K4) | BLLĐ 2019 điều 48 — chưa mở văn bản; giám đốc ký UNC |

### C10 — Đánh giá cuối năm

**Neo:** ngày ⑨b 12/2026 → 01/2027 (mô tả, không có ngày cụ thể trong tháng 11) · **Trình bày** (việc hằng năm)

| # | Ai | Làm gì | Giấy vào | Giấy ra | Quy tắc / ngoại lệ |
|---|---|---|---|---|---|
| 1 | Quản đốc | Đánh giá thợ (tổ trưởng cùng làm); giám đốc đánh giá nhân viên gián tiếp | NS3, NS4, NS6, SX6 | NS12 | Hành chính tổng hợp ngày công, phép, tăng ca làm số liệu |
| 2 | Giám đốc | Duyệt mức lương mới | NS12 | NS12 (đã duyệt) | Người đánh giá tự ghi nhận xét, không ai kiểm |
| 3 | Kế toán | Cập nhật danh sách nhân viên (mức lương mới) | NS12 | ND6 | Lương mới hiệu lực kỳ sau (nguồn không nêu ngày) |

## 3. ③ Tin học hóa + fit-gap tinh

Đi đúng luồng màn hình có sẵn (nút **Tạo →**, nhập file bằng `Data Import`), không thêm bước người thật không làm. `Mức` ghi mức cao nhất mà bước đó cần (Có sẵn → Thêm trường → Cấu hình → Code).
Bằng chứng: `E/` = `ma-nguon-doc/erpnext/erpnext/` (v16.35.0) · `H/` = `ma-nguon-doc/hrms/hrms/` (đọc ở bản 16.52.0; **site cài tag `v16.49.0`**, xem mục 6 "Sửa 10/12") · `F/` = `ma-nguon-doc/frappe/frappe/` (nhánh develop — chỉ để hiểu cơ chế). Mọi dòng đều **[mới]** (chưa dựng).
Quyết định gốc: **tăng ca không có chứng từ "đề nghị" riêng trong Frappe HR** — nó là một **ca làm (`Shift Type`) có bật tăng ca**, gán cho người trong ngày được duyệt; giờ thực tính từ máy (`H/hr/doctype/employee_checkin/employee_checkin.py:328-352`: giờ làm − (giờ kết thúc ca − giờ bắt đầu ca)). Vì vậy phiếu NS5 trên hệ thống = một nhóm `Shift Assignment` (mỗi người, mỗi ngày một dòng).

| Việc con | # | Bước trên hệ thống | DocType | Trường / kiểm tra | Trạng thái / duyệt | Vai trò | Mức |
|---|---|---|---|---|---|---|---|
| C1 | 1 | Hành chính tạo hồ sơ nhân viên: mã NV, bộ phận, chức danh, ngày vào, lịch nghỉ, mã vân tay, hạn hợp đồng, báo trước | `Employee` | `date_of_joining` (`E/setup/doctype/employee/employee.json:244`), `department`, `designation`, `holiday_list`, `attendance_device_id` (:702 — chính là mã vân tay; API máy chấm công dùng trường này), `contract_end_date` (:333), `notice_number_of_days` (:340); ca mặc định: trường Default Shift do hrms thêm (`H/setup.py:223`) | Active | HR User | Có sẵn |
| C1 | 2 | Ghi số giờ tăng ca đã làm từ 01/01 đến trước ngày dùng hệ thống (cột "cộng dồn năm trước" của NS6) | `Employee`, `Custom Field` | `ckklt_tang_ca_dau_nam` (Float, giờ) | — | HR User | Thêm trường |
| C1 | 3 | Gán cấu trúc lương và mức lương tháng chuẩn (26 công) | `Salary Structure Assignment` | `employee`, `salary_structure`, `from_date`, `base` (`H/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json:117`) | Nháp → Submit (giám đốc duyệt lương) | HR User lập · HR Manager Submit | Có sẵn |
| C1 | 4 | Nhắc hạn hợp đồng trước 30 ngày | `Notification` | `event` = Days Before, `date_changed` = `contract_end_date`, `days_in_advance` = 30 (`F/email/doctype/notification/notification.json:140,154,162`); người nhận HR User, giám đốc | — | HR User nhận | Cấu hình |
| C2 | 1 | Ghi người nộp hồ sơ | `Job Applicant` | `applicant_name`, `email_id`, `designation`, `status` (`H/hr/doctype/job_applicant/job_applicant.json:46,54,189,61`) | Open → Accepted | HR User | Có sẵn |
| C2 | 2 | Người được chọn: bấm **Tạo → Nhân viên** (điền sẵn tên, liên hệ), bổ sung tiếp ở C1 | `Job Applicant`, `Employee` | `make_employee` (`H/hr/doctype/job_applicant/job_applicant.py:120`; nút ở `job_applicant.js:12`) | Employee nháp | HR User | Có sẵn |
| C3 | 1 | Dựng 3 ca: Ca 1 (07:30–16:30), Ca 2 (16:30–22:00), **Ca 1 tăng ca** (07:30–16:30, bật tăng ca) | `Shift Type` | `start_time`, `end_time`, `enable_auto_attendance` = 1, `process_attendance_after` = ngày bắt đầu dùng, `determine_check_in_and_check_out` = Alternating entries (file máy không có cột vào / ra), `working_hours_calculation_based_on` = First Check-in and Last Check-out; **chỉ** Ca 1 tăng ca có `allow_overtime` = 1 và `overtime_type` (`H/hr/doctype/shift_type/shift_type.json:206,212`) | — | HR Manager | Có sẵn |
| C3 | 2 | Nhập file máy chấm công: mỗi dòng một lượt quét (mã NV, giờ) | `Data Import`, `Employee Checkin` | Cột `employee` (mã NV trong file máy), `time`, `device_id`; để trống `log_type`; `skip_auto_attendance` = 0. Máy → hệ thống tự động cần API `add_log_based_on_employee_field` (`H/hr/doctype/employee_checkin/employee_checkin.py:133`) — **cầu nối cho máy thật, ngoài phạm vi** | Insert | HR User | Có sẵn |
| C3 | 3 | Hệ thống tự gộp các lượt quét thành công ngày | `Attendance` | `status` (Present, Absent, On Leave…), `working_hours`, `in_time`, `out_time`, `attendance_date`, `shift` (`H/hr/doctype/attendance/attendance.json:91,83,200,207,128,158`); chỉ một lượt quét (quên quét ra) → giờ làm 0 | Đã Submit tự động | máy | Có sẵn |
| C3 | 4 | Quản đốc báo giờ ra; hành chính **hủy bản Absent, tạo lại Attendance Present** cho ngày quên quét | `Attendance` | `employee`, `attendance_date`, `status` = Present; ghi lý do và tên quản đốc ở phần ghi chú | Nháp → Submit | HR User | Có sẵn |
| C4 | 1 | Dựng loại phép: Phép năm (có lương) và nghỉ ốm | `Leave Type` | `leave_type_name`, `max_leaves_allowed`, `is_lwp` = 0 (`H/hr/doctype/leave_type/leave_type.json:48,58,95`); số ngày phép năm: **chưa có nguồn** (mục 6, Đ3) | — | HR Manager | Có sẵn |
| C4 | 2 | Cấp ngày phép đầu năm | `Leave Allocation` | `employee`, `leave_type`, `from_date`, `to_date`, `new_leaves_allocated` | Submit | HR User | Có sẵn |
| C4 | 3 | Người lao động (hoặc hành chính thay) tạo đơn nghỉ; quản đốc duyệt | `Leave Application` | `employee`, `leave_type`, `from_date`, `to_date`, `total_leave_days`, `leave_approver` = quản đốc, `status` (`H/hr/doctype/leave_application/leave_application.json:106,114,133,158,175`); duyệt xong tự tạo Attendance "On Leave" (`leave_application.py:319`) → ngày phép vào bảng công không nhập thêm | Open → Approved (Submit) | Employee / HR User lập · Leave Approver (quản đốc) duyệt | Có sẵn |
| C5 | 1 | Dựng loại tăng ca "Tăng ca ngày thường": trần giờ/ngày, hệ số, cách tính tiền | `Overtime Type` | `maximum_overtime_hours_allowed` = 4 (`H/hr/doctype/overtime_type/overtime_type.json:53`; **chỉ trần theo ngày**), `standard_multiplier` = 1,5 (Nguồn [51]), `overtime_calculation_method` = Salary Component Based, `applicable_salary_component` = Lương công, `overtime_salary_component` = Tiền tăng ca | — | HR Manager | Có sẵn |
| C5 | 2 | Hành chính nhập phiếu NS5: mỗi người một dòng (cùng ngày), từ bảng 10 dòng của phiếu (nhập file) | `Data Import`, `Shift Assignment`, `Custom Field` | `employee`, `shift_type` = Ca 1 tăng ca, `start_date` = `end_date` = ngày tăng ca, `status`; thêm `ckklt_gio_tang_ca_du_kien` (4) và `ckklt_project` (Link `Project`: đơn / dự án) | Nháp | HR User | Thêm trường |
| C5 | 3 | Gửi giám đốc duyệt; duyệt xong là được tăng ca | `Shift Assignment`, `Workflow` | Workflow "CKKLT Duyệt tăng ca": Nháp → Chờ giám đốc → Đã duyệt (docstatus 1; Submit được phép: `H/hr/doctype/shift_assignment/shift_assignment.json:150`). Chữ ký đồng ý của người lao động giữ trên phiếu giấy NS5 (điều 107) | Nháp → Chờ giám đốc → Đã duyệt | HR User gửi · HR Manager (giám đốc) duyệt | Cấu hình |
| C5 | 4 | K2 xem tăng ca đã duyệt để xếp năng lực thêm (M4 của K2) | `Shift Assignment`, `Custom DocPerm` | Danh sách lọc theo `start_date`, `shift_type` = Ca 1 tăng ca, đếm dòng × 4 giờ; K2 xếp tay | — | Manufacturing Manager (đọc) | Cấu hình |
| C6 | 1 | **Kiểm trần** lúc hành chính lưu phiếu (đặc tả Server Script bên dưới) | `Server Script`, `Shift Assignment` | Trần 4 giờ/ngày, 40 giờ/tháng, 200 giờ/năm từng người; vượt thì không lưu và báo "còn được thêm" | Chặn lưu khi vượt | máy | Cấu hình |
| C6 | 2 | Báo cáo **Tăng ca lũy kế** từng người: giờ tháng, giờ năm, còn lại; tô vàng từ 80% trần (32 giờ / 160 giờ — Giả định) | `Report`, `Attendance`, `Employee` | Truy vấn `actual_overtime_duration` theo `employee`, `attendance_date` cộng `ckklt_tang_ca_dau_nam`; K8 lấy lại (K8.C3 bước 8) | — | HR User | Cấu hình |
| C6 | 3 | Tăng ca xong: giờ thực tự có trên công ngày | `Attendance` | `overtime_type`, `actual_overtime_duration`, `standard_working_hours` (`H/hr/doctype/attendance/attendance.json:238,255`); cắt theo trần ngày của `Overtime Type` (`H/hr/doctype/overtime_slip/overtime_slip.py:110-140`) | Tự động | máy | Có sẵn |
| C6 | 4 | **H3 — một đường vào lãi đơn:** công ngày có tăng ca mà phiếu gắn đơn → tự tạo một phiếu chấm giờ gắn đơn (đặc tả Server Script bên dưới) | `Server Script`, `Attendance`, `Timesheet`, `Activity Type` | Dòng giờ của `Timesheet`: `employee`, `activity_type` = Tăng ca đơn hàng, `hours` = `actual_overtime_duration`, `project` = `ckklt_project`; `costing_rate` 76.000 từ `Activity Type` (Giả định K8); cộng vào `total_costing_amount` của `Project` (`E/projects/doctype/project/project.py:296`) | Submit tự động | máy | Cấu hình |
| C7 | 1 | Xem và đối chiếu công tháng 47 người | `Attendance` | Báo cáo Monthly Attendance Sheet (`H/hr/report/monthly_attendance_sheet`); lọc `status`, `attendance_date`; bảng công in theo mẫu 01a-LĐTL là phần trình bày | — | HR User | Có sẵn |
| C7 | 2 | Giám đốc duyệt bảng công: ký giấy 01a-LĐTL ngoài hệ thống; "chốt công" = Attendance đã Submit, hết sửa | — | Trình bày | — | HR Manager | Có sẵn |
| C8 | 1 | Dựng thành phần lương: Lương công (công thức), Ăn ca, Tiền tăng ca, Bảo hiểm NLĐ 10,5% (khấu trừ) | `Salary Component`, `Salary Structure` | `formula`, `amount_based_on_formula`, `depends_on_payment_days` = 0; Lương công = `base` ÷ 26 × `payment_days` (khớp NS8; `payment_days` có trong dữ liệu tính công thức: `H/payroll/doctype/salary_slip/salary_slip.py:1366-1379`); Ăn ca = 25.000 × `ckklt_ngay_co_mat`; `salary_slip_based_on_timesheet` = 0 (lương **không** theo Timesheet, để H3 không tính hai lần) | — | HR Manager | Cấu hình |
| C8 | 2 | Đếm số ngày có mặt trên phiếu lương (cho ăn ca) | `Server Script`, `Salary Slip`, `Custom Field` | `ckklt_ngay_co_mat` = số `Attendance` Present của người trong kỳ | — | máy | Cấu hình |
| C8 | 3 | Bật tự tạo phiếu tăng ca khi chạy lương | `Payroll Settings` | `create_overtime_slip` = 1 (`H/payroll/doctype/payroll_settings/payroll_settings.json:185`) | — | HR Manager | Có sẵn |
| C8 | 4 | Kế toán tạo bảng lương kỳ: chọn kỳ, các bước Tạo phiếu tăng ca → Submit → Tạo phiếu lương hàng loạt | `Payroll Entry`, `Overtime Slip`, `Additional Salary`, `Salary Slip`, `Custom DocPerm` | `start_date`, `end_date`, `payroll_frequency`, `overtime_step`, `salary_slips_created` (`H/payroll/doctype/payroll_entry/payroll_entry.py:1353-1415`); `total_overtime_duration`, `overtime_details` của phiếu tăng ca lấy từ Attendance (`overtime_slip.py:98-110`); Submit phiếu tăng ca tạo `Additional Salary` vào phiếu lương cùng kỳ (`overtime_slip.py:177-192`) | Nháp → Submit | Accounts Manager (thêm quyền trên Payroll Entry, Overtime Slip, Salary Slip) | Cấu hình |
| C8 | 5 | Giám đốc kiểm tổng bằng báo cáo Salary Register; Submit phiếu lương sau khi ký | `Salary Slip` | `gross_pay`, `net_pay`, `total_deduction`, `payment_days`, `leave_without_pay` (`H/payroll/doctype/salary_slip/salary_slip.json:335,351,415,269,262`) | Nháp → Submit | Accounts Manager · HR Manager (giám đốc) | Có sẵn |
| C8 | 6 | Phiếu lương gửi từng người: nút Email / In từ phiếu lương | `Salary Slip` | Mẫu in; người lao động chỉ thấy phiếu của mình (vai trò Employee) | — | HR User | Có sẵn |
| C9 | 1 | Lập hồ sơ nghỉ việc | `Employee Separation` | `employee`, `resignation_letter_date`, `boarding_status` (`H/hr/doctype/employee_separation/employee_separation.json:31,47,56`) | Pending → Completed | HR User | Có sẵn |
| C9 | 2 | Ghi ngày nộp đơn, ngày nghỉ; nhắc hành chính 7 ngày trước ngày nghỉ | `Employee`, `Notification` | `resignation_letter_date` (`E/setup/doctype/employee/employee.json:614`), `relieving_date` (:621), `notice_number_of_days`; Notification Days Before trên `relieving_date`. Kiểm "đủ 30 ngày báo trước" (14/10 + 30 ngày ≤ 14/11): hành chính tính tay, máy không chặn | — | HR User | Cấu hình |
| C9 | 3 | Đặt trạng thái nghỉ; kỳ lương sau không còn phiếu của người đó | `Employee` | `status` = Left (`E/setup/doctype/employee/employee.json:209`) | Left | HR User | Có sẵn |
| C10 | 1 | Lập kỳ đánh giá cuối năm và phiếu từng người | `Appraisal Cycle`, `Appraisal` | `start_date`, `end_date` (`H/hr/doctype/appraisal_cycle/appraisal_cycle.json:39,48`); `employee`, `appraisal_cycle`, `final_score` (`H/hr/doctype/appraisal/appraisal.json:60,114,291`). Mức lương mới: lập `Salary Structure Assignment` mới ở C1 bước 3 | Nháp → Submit | HR User · quản đốc, giám đốc đánh giá | Có sẵn |

### Đặc tả Server Script "CKKLT Trần tăng ca" (C6 bước 1)

- **Gắn vào:** `Shift Assignment`, sự kiện **Before Save**; chỉ chạy khi `ckklt_gio_tang_ca_du_kien` > 0. Nguồn số: giờ thật từng ngày lấy từ `actual_overtime_duration` của `Attendance` đã Submit; ngày chưa có công thì lấy giờ dự kiến ở các `Shift Assignment` khác chưa hủy; dư đầu kỳ từ `ckklt_tang_ca_dau_nam` của `Employee`.
- **Công thức:** giờ(ngày) = giờ thực nếu có công ngày đó, nếu không thì giờ dự kiến. *Tháng sau* = Σ giờ(ngày) trong tháng của phiếu (không tính chính dòng đang lưu) + giờ dự kiến mới. *Năm sau* = `ckklt_tang_ca_dau_nam` + Σ giờ(ngày) từ ngày bắt đầu dùng hệ thống đến cuối năm + giờ mới.
- **Vi phạm khi:** giờ mới > 4 (trần ngày — NS6 "≤ 4 giờ/ngày") · tháng sau > 40 · năm sau > 200 (BLLĐ 2019 điều 107, Nguồn [50]). Vi phạm thì báo lỗi nêu tên người, giờ đã có, giờ còn được thêm, **không lưu**; sửa hoặc gỡ dòng rồi lưu lại.
- **Lý do cần mã:** `H/hr/doctype/overtime_type/overtime_type.json:53` chỉ có trần theo ngày, không có trần tháng / năm (FIT-GAP mục C). Mỗi dòng phiếu một ngày (`start_date` = `end_date`) — script từ chối dòng nhiều ngày.
- **Lúc kiểm:** khi hành chính lưu phiếu (trước khi gửi giám đốc duyệt) — sớm hơn hiện trạng (giám đốc duyệt giấy trước, hành chính kiểm lúc 14:00); phiếu giấy NS5 vẫn ký như cũ.

### Đặc tả Server Script "CKKLT Tăng ca vào đơn" (H3, C6 bước 4)

- **Gắn vào:** `Attendance`, sự kiện **After Submit**; chỉ chạy khi `actual_overtime_duration` > 0.
- **Làm gì:** tìm `Shift Assignment` đã duyệt của đúng người, đúng ngày; có `ckklt_project` thì tạo và Submit một `Timesheet` (một dòng giờ: `activity_type` = Tăng ca đơn hàng, `hours` = `actual_overtime_duration`, `project` = `ckklt_project`). Không có `ckklt_project` thì **không tạo** (tăng ca chung, không thuộc đơn nào).
- **Một đường duy nhất, không tính hai lần:** (1) giờ tăng ca vào **chi phí đơn** chỉ qua `Timesheet` → `total_costing_amount` của `Project` (K7.C5 bước 3); (2) tiền **trả người** đi qua `Overtime Slip` → `Additional Salary` → `Salary Slip` → MISA (K9.C3) và **không** vào `Project`; (3) lương thường theo trạm vào chi phí chuyển đổi (K7.C1) **không gồm tăng ca** (`NguonLuc_ChiTiet.md` mục 3.1: 686,7 tr/tháng không có tăng ca); (4) `salary_slip_based_on_timesheet` = 0 nên `Timesheet` không kéo vào lương. Chi phí của đơn là số theo `Activity Type` 76.000 đ/giờ-người (K8, trung bình) — khớp K7 kịch bản B (3.040.000), khác số trả thật từng người (mục 6, M1).

### Vai trò hệ thống rút ra từ K6

| Người thật | Vai trò hệ thống | Làm gì trong K6 |
|---|---|---|
| Hành chính – nhân sự | `HR User` | Hồ sơ, chấm công, phép, phiếu tăng ca, nghỉ việc |
| Giám đốc | `HR Manager` (duyệt tăng ca, lương, ca) | Duyệt |
| Quản đốc | `Leave Approver` (duyệt phép) · `Manufacturing Manager` (xem tăng ca đã duyệt) | Duyệt phép, lập phiếu trên giấy |
| Kế toán | `Accounts Manager` + quyền thêm trên Payroll Entry, Overtime Slip, Salary Slip | Bảng lương |
| Người lao động | `Employee` | Xem phiếu lương, đơn phép của mình |

Tổng: **4 Custom Field** (`ckklt_gio_tang_ca_du_kien`, `ckklt_project` trên Shift Assignment · `ckklt_tang_ca_dau_nam` trên Employee · `ckklt_ngay_co_mat` trên Salary Slip), **3 Server Script** (trần tăng ca, tăng ca vào đơn, đếm ngày có mặt; bản 09/12 ghi 2 do bỏ sót cái thứ ba của C8 #2), 1 Workflow, 2 Notification, 1 báo cáo, **1 đoạn mã trong app** (`ckklt.tang_ca.dat_gio_chuan`, giờ chuẩn 8 giờ — M1); không DocType mới. K9.C3 thêm Custom Field `Salary Slip.ckklt_da_xuat_misa`.

## 4. ④ Luồng chứng từ của khối

```
[Employee] ── mã vân tay · ca · hạn hợp đồng · lương (Salary Structure Assignment) ────────────┐
  (C1; C2 ← Job Applicant)                                                                      │
                                                                                                ▼
[Máy chấm công] ──file──▶ Data Import ──▶ [Employee Checkin] ──tự gộp──▶ [Attendance]  (C3)
  (ngoài hệ thống)        (hoặc API)        quên quét: quản đốc nói → hành chính sửa     ▲   ▲
                                                                                         │   │
[Leave Application] ──Approved──▶ Attendance "On Leave"  (C4) ───────────────────────────┘   │
                                                                                             │ ca tăng ca tính giờ
K2: kế hoạch thiếu 18 tủ                                                                     │
   └─▶ quản đốc lập phiếu giấy NS5 ──▶ [Shift Assignment: Ca 1 tăng ca]  (C5) ───────────────┘
                                     │   Server Script: trần 4 / 40 / 200 giờ (C6) chặn lưu
                                     │   Workflow: giám đốc duyệt
                                     │
              K2 xem danh sách ◀─────┤            Attendance After Submit, có ckklt_project
              (năng lực thêm, xếp tay)└──────────▶ [Timesheet gắn Project] ──▶ K7 lãi thực (3.040.000)
                                                   (H3: một đường vào chi phí đơn)

[Payroll Entry]  (C8) ──▶ [Overtime Slip] ──Submit──▶ [Additional Salary] ─┐
        └───────────────▶ [Salary Slip] ◀── Salary Structure ───────────────┘
                              │  (Submit)
                              ├──▶ K9.C3  xuất MISA
                              └──▶ K7.C1  lương thường theo trạm (không gồm tăng ca)

[Attendance] ──▶ báo cáo Monthly Attendance Sheet (C7) ──▶ [Payroll Entry]
[Employee Separation]  (C9) ──▶ Employee.status = Left ──▶ kỳ lương sau không còn phiếu
[Appraisal]  (C10) ──▶ Salary Structure Assignment mới
báo cáo Tăng ca lũy kế (C6) ──▶ K8 Workspace nhân sự
```

**Chỗ người bấm:** hành chính nhập file máy, nhập phiếu tăng ca, Gửi giám đốc · giám đốc Duyệt · quản đốc Duyệt phép · kế toán tạo Payroll Entry (các bước Tạo phiếu tăng ca, Tạo phiếu lương) · giám đốc Submit bảng lương.

**Điểm nối với khối khác (khớp hai đầu với mục 0):**

| Khối | Chiều | Chứng từ / dữ liệu đi qua | Khớp mục 0 |
|---|---|---|---|
| Máy chấm công | Nhận | File quét vào / ra → `Employee Checkin` (nhập bằng `Data Import`; API `add_log_based_on_employee_field` cho máy thật) | Nhận: file quét vào / ra |
| K2 | Nhận | Kế hoạch tuần thiếu 18 tủ → quản đốc lập phiếu NS5 (K2.C1 bước 9) | Nhận: kế hoạch tuần (cần tăng ca) — khớp K2 dòng "Giao K6" |
| K2 | Nhận | Sổ giao ca SX5 để xác nhận quên quét | **Không khớp** — K2.C5 không ghi quên quét; xác nhận bằng lời quản đốc → mục 6, M2 |
| K2 | Giao | Danh sách `Shift Assignment` tăng ca đã duyệt → năng lực thêm, K2 xếp tay | Giao: tăng ca được duyệt — chốt cơ chế cho M4 của K2 |
| K7 | Giao | `Timesheet` gắn `Project` (tăng ca thực của đơn, H3); lương thường theo trạm từ `Salary Slip` | Giao: lương theo trạm, tăng ca thực theo đơn |
| K8 | Giao | Báo cáo Tăng ca lũy kế, Monthly Attendance Sheet, ngày phép | Giao: vào / ra, tăng ca lũy kế so trần, nghỉ phép |
| K9 | Giao | `Salary Slip` đã Submit (`gross_pay`, `total_deduction`, `net_pay`) → báo cáo Bảng lương tháng K9.C3 | Giao: bảng lương; K9.C3 ghi vai trò Accounts Manager → cần quyền đọc Salary Slip (mục 6, Đ6) |

---

## 5. Tiêu chí chấp nhận

Hai kịch bản lấy từ `KichBan_Thang11.md`. Mọi số đầu vào là **Giả định** (G13 lương, G30 số ví dụ cộng dồn, K8 76.000 đ/giờ); số **đo thật** chưa có (hrms chưa cài). Số tính tay dưới đây dựng **đúng công thức Frappe HR** đã đọc trong mã; chỗ lệch kịch bản gốc ghi rõ.

### Kịch bản A — Tăng ca Đơn 3, tuần 17–21/11 (ngày ⑦; C5 → C6, H3)

**Dữ liệu vào:** phiếu `TC-26/1118-01`: 10 người × 4 giờ (nhóm hàn – mài 6 người NV-022 … NV-027 tối 19/11; nhóm lắp 4 người NV-031 … NV-034 tối 20/11), 16:30–20:30, đơn Đơn 3 (hồ sơ `Project` gắn `HĐ-26/130/BVD`) · cộng dồn từ 01/01 đến 31/10 (Giả định G30): NV-022 31 · NV-023 24 · NV-024 18 · NV-025 40 · NV-026 12 · NV-027 22 · NV-031 15 · NV-032 9 · NV-033 36 · NV-034 20 · Ca 1 tăng ca 07:30–16:30 · máy ghi quét ra ~20:30.

**Các bước bấm:**
1. `hanhchinh@`: nhập 10 dòng `Shift Assignment` (nhập file), `ckklt_gio_tang_ca_du_kien` = 4, `ckklt_project` = hồ sơ Đơn 3 → Lưu (máy kiểm trần).
2. Bấm **Gửi giám đốc**; `giamdoc@` bấm **Duyệt**.
3. Nhập file máy tối 19–20/11 (`Employee Checkin`) → chờ gộp công → mở `Attendance` của NV-022 ngày 19/11.
4. Mở `Timesheet` của NV-022; mở hồ sơ lãi `Project` Đơn 3.
5. Thử vượt: đặt `ckklt_tang_ca_dau_nam` của NV-033 = 198 (số minh họa), nhập phiếu 4 giờ ngày 21/11 → Lưu.

**Mong đợi (tính tay):**

| Kiểm | Phép tính | Kết quả |
|---|---|---|
| Giờ ngày ≤ 4 | 4 | Đạt cả 10 người |
| Tháng 11 sau phiếu ≤ 40 | 0 + 4 | **4** mỗi người; còn trong tháng 40 − 4 = **36** (khớp NS6) |
| Năm sau phiếu ≤ 200 | 31+4, 24+4, 18+4, 40+4, 12+4, 22+4, 15+4, 9+4, 36+4, 20+4 | **35, 28, 22, 44, 16, 26, 19, 13, 40, 24**; còn **165, 172, 178, 156, 184, 174, 181, 187, 160, 176** (khớp NS6) |
| Tổng giờ-người | 10 × 4 | **40** (khớp NS5, K2) |
| Giờ thực `Attendance` NV-022 ngày 19/11 | 07:30 → 20:30 = 13 giờ; giờ chuẩn 16:30 − 07:30 = 9 giờ | `actual_overtime_duration` = **4** (nếu quét ra đúng 20:30) |
| `Timesheet` mỗi người | 4 × 76.000 | **304.000**; 10 người = **3.040.000** |
| Chi phí đơn Đơn 3 tăng thêm | 40 × 76.000 | **3.040.000** (khớp K7 kịch bản B "Trừ tăng ca") |
| Trả thật NV-022 tối 19/11 (NS8, giờ chuẩn 8 — mục 6 M1) | 10.500.000 ÷ 25 ÷ 8 × 1,5 × 4 | **315.000** |
| Thử vượt (minh họa) NV-033 | 198 + 4 | **202 > 200 → không lưu**, báo còn được thêm 2 giờ |

Không có `ckklt_project` → không có `Timesheet`: kiểm một lần bằng cách bỏ trường ở một dòng, mong đợi không có `Timesheet` cho người đó.

### Kịch bản B — Bảng công → lương tháng 11 (ngày ⑧ 01–05/12; C3 → C7 → C8)

**Dữ liệu vào:** 3 người (trích NS3, NS8): **NV-014** (thợ CNC, `base` 11.500.000, 25 công, không tăng ca) · **NV-022** (thợ hàn, 420.000 đ/ngày → `base` = 420.000 × 26 = 10.920.000, 25 công, 4 giờ tăng ca) · **NV-031** (thợ lắp, `base` 9.500.000, 23 công + 2 phép có lương 23–24/11, 4 giờ tăng ca, 03/11 quên quét ra đã sửa) · tháng 11/2026: 30 ngày, Chủ nhật 1, 8, 15, 22, 29 → **25 ngày làm** (khớp NS3) · ăn ca 25.000 đ/ngày làm · bảo hiểm NLĐ 10,5% × `base` (khớp NS8) · hệ số tăng ca 1,5 · giờ chuẩn của ca 9 giờ (07:30–16:30).

**Các bước bấm:** `hanhchinh@`: mở Monthly Attendance Sheet tháng 11, đối chiếu ngày công 3 người · `ketoan@`: Payroll Entry kỳ 01–30/11 → Tạo phiếu tăng ca → Submit → Tạo phiếu lương → mở `Salary Slip` của 3 người · `giamdoc@`: Salary Register, Submit.

**Mong đợi (tính tay, đồng):**

| Mã NV | Lương công = `base` ÷ 26 × 25 | Tăng ca (Frappe) | Ăn ca | Bảo hiểm 10,5% × `base` | Thực lĩnh |
|---|---|---|---|---|---|
| NV-014 | 11.500.000 ÷ 26 × 25 = **11.057.692** | 0 | 25 × 25.000 = **625.000** | 1.207.500 | 11.057.692 + 625.000 − 1.207.500 = **10.475.192** (khớp NS8) |
| NV-022 | 10.920.000 ÷ 26 × 25 = **10.500.000** | 10.500.000 ÷ 25 ÷ 8 × 1,5 × 4 = **315.000** | **625.000** | 1.146.600 | 10.500.000 + 315.000 + 625.000 − 1.146.600 = **10.293.400** (khớp NS8) |
| NV-031 | 9.500.000 ÷ 26 × 25 = **9.134.615** | 9.134.615 ÷ 25 ÷ 8 × 1,5 × 4 = **274.038** | 23 × 25.000 = **575.000** | 997.500 | 9.134.615 + 274.038 + 575.000 − 997.500 = **8.986.153** (khớp NS8) |
| Cộng 3 người | | | | | **29.754.745** (sửa 09/12: 29.689.297 + 35.000 + 30.448) |

Kiểm thêm: `payment_days` = 25 cho cả ba (25 ngày làm; phép có lương không bị trừ). NV-041 (nghỉ 14/11) và NV-048 (vào 16/11) **không** đưa vào nghiệm thu vì bảo hiểm của hai người này "chưa kiểm chứng" ở nguồn (NS8).
Số **đo thật** ghi vào `trien-khai.md` sau khi dựng; nếu máy ra khác số trên thì đọc lại công thức Lương công và `payment_days` trước (rủi ro ở mục 6, Đ4).

## 6. Chỗ hở, Claude quyết

- Claude quyết (09/12): giám đốc duyệt tăng ca là bước trong C5 (không tách việc) — duyệt theo đề nghị, không tạo kết quả riêng.
- Còn treo từ K7: **H3 tăng ca vào lãi thực** (chuyển sang K6 ngày 22/11) — xét ở bước ③ của K6.
- Fit-gap cần kiểm: Frappe HR (`hrms`) chưa cài trên site dev; trần tăng ca tháng / năm (06/10 thấy thiếu) — kiểm lại trong mã nguồn `ma-nguon-doc/hrms`.
- Claude quyết (09/12): **H3 chốt** — tăng ca vào lãi thực qua **một** đường: `Timesheet` gắn `Project` (Server Script "Tăng ca vào đơn"); tiền trả người đi đường `Overtime Slip` → `Salary Slip` riêng, không vào `Project`. Khớp K7 kịch bản B (3.040.000) và FIT-GAP mục C ("mỗi loại chi phí đúng một đường").
- Claude quyết (09/12): bảo hiểm — chỉ giữ **dòng khấu trừ 10,5%** trên bảng lương (có trong NS8, ảnh hưởng thực lĩnh); khai báo và nộp bảo hiểm (NS7, NS11) vẫn ngoài phạm vi.
- Claude quyết (09/12): kiểm trần tăng ca đặt **lúc lưu phiếu** (trước khi giám đốc duyệt), không chờ hành chính gộp file như hiện trạng — vì dữ liệu đã nằm một nơi.

**Mâu thuẫn / chỗ hở (Claude phát hiện 09/12, chờ Lập):**

- **M1. Công thức tiền tăng ca lệch NS8.** Frappe HR chia lương công cho `payment_days` rồi cho **giờ chuẩn của ca = giờ kết thúc − giờ bắt đầu = 9 giờ** (`H/hr/doctype/employee_checkin/employee_checkin.py:340-342`); kịch bản NS8 chia **8 giờ** (NV-022: 420.000 ÷ 8) và dùng lương tháng chuẩn ÷ 208 (NV-031). Hệ quả: NV-022 280.000 so 315.000; NV-031 243.590 so 274.038. Lựa chọn: (a) sửa NS8 theo công thức Frappe (ví dụ chỉ là Giả định); (b) đặt Ca 1 là 07:30–15:30 trong máy (sai giờ thật); (c) viết thêm mã tính theo 8 giờ (Mức Code). **Tạm quyết (a)** cho nghiệm thu; chưa sửa `KichBan_Thang11.md`.
- **M2. Điểm nối K2 → K6 (sổ giao ca xác nhận quên quét).** K6 mục 0 ghi nhận SX5, nhưng kịch bản nói **quản đốc xác nhận bằng lời / hành chính hỏi**; K2.C5 không ghi quên quét. Tạm quyết: K6 dùng lời quản đốc (C3 bước 3); đề nghị **bỏ dòng "Nhận K2 sổ giao ca" ở mục 0 K6** và xử lý M5 của K2, hoặc K2 thêm cột "quên quét" vào sổ giao ca.
- **M3. "4 giờ/ngày" lấy từ nhãn NS6**; BLLĐ 2019 điều 107 (Nguồn [50]) dẫn 12 giờ/ngày gồm giờ thường — hai số không mâu thuẫn (8 + 4), nhưng Frappe chỉ biết trần ngày của **giờ tăng ca** (4), không biết 12.

**Agent đề xuất (09/12) — chờ Claude rà** (đánh mã Đ để nhắc lại):

- **Đ1.** Tăng ca = `Shift Type` có `allow_overtime`, gán bằng `Shift Assignment` theo ngày được duyệt (hrms không có DocType "đề nghị tăng ca"). Hệ quả: giờ làm thêm tính bằng **giờ thực quét ra − giờ chuẩn** — thợ quét ra trễ vài phút ngày tăng ca vẫn ra số lẻ (ví dụ 4,1 giờ). Chấp nhận; trần ngày 4 giờ cắt ở `Overtime Type`.
- **Đ2.** Chỉ **ngày được duyệt** mới gán Ca 1 tăng ca, nên ngày thường không sinh tăng ca (ca mặc định tắt `allow_overtime`). Quên gán ca cho một người thì giờ làm thêm của họ không vào hệ thống — kiểm bằng báo cáo (C6) đối chiếu phiếu giấy.
- **Đ3.** Số ngày phép năm và quy tắc cộng dồn phép: **chưa có nguồn** trong tài liệu đã đọc (NS4 chỉ nêu đơn nghỉ). Đã dựng khung `Leave Type` / `Leave Allocation`; số ngày chờ Lập chọn (Giả định, gắn mã G sau khi chốt).
- **Đ4.** Lương công `base` ÷ 26 × `payment_days` dựa vào hai điều chưa chạy thử: công thức nhìn thấy `payment_days` (đọc ở `salary_slip.py:1366-1379`) và `payment_days` = 25 khi lịch nghỉ có 5 Chủ nhật, `include_holidays_in_total_working_days` tắt. **Kiểm khi dựng**; sai thì đổi cách tính ngày công.
- **Đ5.** Ăn ca theo ngày có mặt cần trường `ckklt_ngay_co_mat` (Server Script đếm `Attendance` Present): `Salary Slip` không có sẵn số ngày có mặt (chỉ `payment_days`, tính cả phép). Phương án nhẹ hơn: gộp ăn ca vào lương công — mất khớp NS8 (575.000 của NV-031).
- **Đ6.** `Salary Slip` mặc định chỉ có vai trò Employee, HR User, HR Manager (`salary_slip.json`); kế toán không có vai trò HR → thêm quyền cho Accounts Manager trên Payroll Entry, Overtime Slip, Salary Slip. Cũng là điều kiện để K9.C3 đọc bảng lương.
- **Đ7.** Phiếu giấy NS5 vẫn giữ (chữ ký người lao động theo điều 107); hệ thống chỉ lưu giờ và duyệt. Không scan phiếu vào hệ thống (Hướng phát triển: đính kèm).
- **Đ8.** Nhập máy chấm công bằng **file** qua `Data Import` (hiện hành chính đã xuất file tay); API cho máy thật cần cầu nối — ngoài phạm vi demo (FIT-GAP mục B).
- **Đ9.** Hai Server Script phải được bật cho site — kiểm khi dựng; Mức là **Cấu hình**, không phải mã trong app `ckklt`.
- **Đ10.** Hai điểm nối K2 mục 6 (M4, M5) xử lý ở đây: M4 = K2 xem danh sách `Shift Assignment` tăng ca đã duyệt, xếp tay (không tự nạp năng lực); M5 xem M2 ở trên.
- **Claude rà 09/12:** Đ1–Đ10 **đồng ý** (tăng ca = `Shift Type` cho phép làm thêm + `Shift Assignment`; Server Script trần 4 giờ/ngày, 40/tháng, 200/năm; nhập file chấm công bằng Data Import; **H3 chốt**: tăng ca vào chi phí đơn chỉ qua `Timesheet` gắn `Project`, tiền trả người qua lương — không tính hai lần, khớp K7 kịch bản B 3.040.000).
  - M1 → **quyết theo bảng lương xưởng (NS8) và luật:** giờ làm bình thường 8 giờ/ngày (BLLĐ 2019 điều 105 — theo hiểu biết, chưa mở văn bản; Nguồn [50] là bộ luật) → cấu hình ca có **8 giờ làm việc** (trừ 1 giờ nghỉ) để Frappe chia cho 8; nếu Frappe chỉ chia theo độ dài ca thì sửa bằng Server Script — kiểm khi dựng. Tiêu chí chấp nhận dùng số NS8 (thợ B 315.000, thợ lắp E 274.038).
  - M2 → quên quét: quản đốc xác nhận ở C3 bước 3 (bằng lời, hành chính ghi ai xác nhận); bỏ "sổ giao ca" khỏi chỗ nối K2 → K6 (đã sửa mục 0 hai khối).
  - Đ3 số ngày phép năm → 12 ngày làm việc/năm cho công việc bình thường (BLLĐ 2019 điều 113 — theo hiểu biết, chưa mở văn bản) — **Giả định** cho `Leave Type`.
- **Sửa sau phản biện 09/12 (thay dòng M1 "cấu hình ca 8 giờ" ở trên):** Frappe lấy giờ chuẩn = giờ kết thúc − giờ bắt đầu ca (`employee_checkin.py:340-342`) → không cấu hình được 8 giờ mà vẫn giữ ca 07:30–16:30. **Quyết:** giữ ca thật; tiền tăng ca chia cho 8 giờ bằng **mã nhỏ trong app `ckklt`** (tính lại đơn giá giờ khi lập `Overtime Slip`) — mức **Code**, kiểm khi dựng. Mục 5 đã đổi sang số NS8.
  - Thứ tự dựng: **cài `hrms` trước** mọi việc K6 (và trước K7 kịch bản B, vì tăng ca vào `Project` qua `Timesheet`). Giám đốc duyệt nhiều phiếu gán ca: duyệt hàng loạt ở màn hình danh sách.

**Sửa 10/12 sau khi dựng** (chi tiết lý do: `trien-khai.md` mục 5):
- **Phiên bản:** site cài `hrms` tag `v16.49.0` (file ghi 16.20.1), không phải 16.52.0 — bản 16.52.0 đòi `frappe >= 16.50.0`, site là 16.35.0. Đường dẫn mã tăng ca là `hrms/hr/doctype/overtime_slip` (không phải `payroll/`).
- **Lịch nghỉ** gán bằng `Holiday List Assignment` (công ty), không qua ô trên `Employee`; tên nhân viên = mã NV nhờ `HR Settings.emp_created_by` = "Employee Number".
- **M1 đã dựng:** hàm `ckklt.tang_ca.dat_gio_chuan` (hook `validate` của `Overtime Slip`) đặt giờ chuẩn mỗi dòng = 8: NV-022 315.000, NV-031 274.038 (máy ra 274.038,45 — máy giữ 2 số lẻ; mục 5 vẫn là số làm tròn đồng, nghiệm thu dung sai 1 đ).
- **Cột "Cảnh báo"** chữ thay cho "tô vàng"; báo cáo Tăng ca lũy kế mở cho HR User, HR Manager, Accounts Manager (quản đốc không xem công, chỉ xem `Shift Assignment`).
- **Thử vượt năm** (mục 5 kịch bản A) nên dùng người không có phiếu nào (NV-014), vì NV-033 còn dòng 20/11 đã tính: 198 + 4 (phiếu) + 4 = 206.
- **Tài khoản `Payroll Payable - CKKLT`** phải loại Payable để Payroll Entry Submit được.
- Dữ liệu mẫu 11 người (không 47); H3 nghiệm thu trên dự án thử `PROJ-0015` vì `PROJ-0002` đã có `Timesheet` thử của K7.

