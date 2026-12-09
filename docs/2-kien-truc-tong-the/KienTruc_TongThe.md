# Bước 3 — Từ vấn đề đến kiến trúc tổng thể của CKKLT (bắt đầu 27/10/2026)

**Một nguồn chuẩn duy nhất** cho bước 3. Đầu vào: `../1-ho-so-doanh-nghiep/NhuCau.md` (5 nhu cầu, 15 yêu cầu con, ngân sách, ràng buộc R1–R6).
Quyết định duyệt: [GhiChu_Duyet.md](GhiChu_Duyet.md). Nhãn số: `Nguồn [n]` hoặc `Giả định Gn` như bức tranh.

**Mạch đi (Lập chốt 27/10):**

```
① Vấn đề gốc + 5 vấn đề
    → ② Nhận định: doanh nghiệp cần một hệ thống thông tin tập trung dữ liệu
        → ③ Áp vào những khâu nào: khâu nào hệ thống chạm, khâu nào giữ nguyên
            → ④ Hệ thống gồm khối gì: gom các khâu cùng trách nhiệm thành một khối
                → ⑤ Sơ đồ kiến trúc tổng thể (8 bước, `../0_KienThucNen/GHI-CHU-KTHT-MSTeams.md` mục 11)
```

---

## 1. Vấn đề (✅ Lập duyệt 27/10)

```
VẤN ĐỀ GỐC: Dữ liệu nằm rải rác nhiều nơi, không tự nối với nhau
  │
  ├─ N1 Hứa giao theo cảm tính       ← tồn kho ở Excel máy kho, kế hoạch ở máy quản đốc, lịch xe ở bảng trắng
  ├─ N2 Không biết lời hay lỗ        ← vật tư xuất không ghi thuộc đơn nào; giá thành ở Excel giám đốc, chi phí thật ở MISA
  ├─ N3 Nhập nhiều lần               ← Excel từng bộ phận và MISA không nối, phải nhập lại
  ├─ N4 Hạn không ai nhắc            ← giờ chấm công ở 12 file tháng; phiếu tăng ca, sổ huấn luyện là giấy
  └─ N5 Thông tin ở máy một người    ← chỉ người giữ máy mới mở được
```

Vấn đề gốc **không phải nhu cầu thứ sáu**: nó không có chỗ vướng, con số riêng — bằng chứng của nó là bằng chứng của 5 vấn đề con.
Nó trùng kết luận của giám đốc ở bước 1: *"xưởng không thiếu năng lực — thiếu thông tin kịp lúc"*.

| # | Vấn đề | Nói gọn | Ví dụ tháng 11 | Nhu cầu |
|---|---|---|---|---|
| N1 | **Hứa giao hàng theo cảm tính** | Kinh doanh không tự biết còn hàng, còn chỗ trong kế hoạch, còn xe → phải hỏi rồi chờ, hoặc hứa đại | Hỏi 14:00, gần 18 giờ sau quản đốc mới trả lời | Hứa ngày giao |
| N2 | **Nhận đơn mà không biết lời hay lỗ** | Đơn gấp, đơn lớn báo giá theo kinh nghiệm; giao xong vẫn không biết lãi thật | Đơn bệnh viện không phụ phí → lỗ 3,8 tr | Lãi từng đơn |
| N3 | **Một số liệu nhập nhiều lần** | Mỗi bộ phận một file Excel, kế toán nhập lại sang MISA → chậm, lệch | Công nợ Đại lý E lệch 3,4 tr | Nhập một lần |
| N4 | **Hạn của từng người không ai nhắc** | Trần tăng ca, hạn huấn luyện an toàn, hạn thanh toán khi nghỉ việc tính tay → dễ vượt, trễ, phạm luật | Giám đốc duyệt tăng ca trước, hành chính kiểm trần sau | Hạn theo người |
| N5 | **Thông tin nằm ở máy, trong đầu một người** | Người giữ vắng thì người khác chờ; thợ mới không biết tra ở đâu | Kế hoạch tuần bản gốc chỉ ở máy quản đốc | Tri thức dùng chung |

**Ý nghĩa cho kiến trúc:** vấn đề gốc là lý do sơ đồ có **một cơ sở dữ liệu chung ở giữa**; 5 vấn đề con quyết định các khối gắn quanh nó.
---

## 2. Nhận định (✅ Lập duyệt 27/10)

> CKKLT cần **một hệ thống thông tin dùng chung**: số liệu nhập **một lần, tại nơi phát sinh**, lưu ở **một chỗ**, **tự nối với nhau**,
> để ai cần thì **tự xem được đúng lúc** — không phải hỏi rồi chờ.
> Hệ thống **chỉ thay ở những chỗ đang vướng** (13 chỗ), **giữ nguyên 18 khâu đang ổn**, giữ MISA cho sổ sách – thuế,
> và vừa ngân sách giám đốc đặt: **≤ 190 tr lần đầu, ≤ 9,5 tr/tháng**.

Vế giới hạn (chỉ chỗ vướng, giữ MISA, vừa ngân sách) là cố ý: thiếu nó, mục sau dễ vẽ ra ERP đầy đủ mà doanh nghiệp lãi mỏng không gánh nổi (lỗi bản 20/10).

## 3. Áp vào những khâu nào (✅ bản 2, Lập duyệt 27/10)

**Lập sửa 27/10 (bản 1 bị bác):** bản 1 xếp khâu theo "có vướng không" (đổi / giữ, ghi vào / giữ nguyên ngoài hệ thống) → 11 khâu bị để ngoài.
Sai vì: bài toán là **tập trung dữ liệu để quản lý, kiểm soát, theo dõi**, không chỉ làm khâu vướng chạy mượt; đổi cách làm kéo theo đổi cách lưu;
các khâu **tồn tại cùng lúc, móc dữ liệu vào nhau** — không xét độc lập. Trục đúng: **dữ liệu của khâu lưu ở đâu, nối với gì.**

### 3.1. Nguyên tắc

- **Mọi khâu ghi dữ liệu vào một hệ thống chung.** Không khâu nào để dữ liệu ngoài.
- Cái được giữ là **kênh trao đổi** (Zalo, điện thoại, bảng trắng để nhìn, giấy để ký) — kênh để báo nhau, ký nhận; **không phải chỗ lưu**. Giấy ký thì chụp đính kèm vào hệ thống.
- Nơi lưu **bản chính thức theo luật** ở hệ thống bên ngoài (MISA: sổ sách, thuế, hóa đơn điện tử; ngân hàng; cổng bảo hiểm xã hội) → hệ thống chung **giữ số và trạng thái** (đã xuất hóa đơn số mấy, tiền đã về chưa), đẩy chứng từ sang và nhận lại.

Cách ghi: **✍ người ghi tại nơi phát sinh** · **⚙ tự ghi / tự tính** (máy chấm công đồng bộ, tồn kho, báo cáo, lãi) · **📒 bản chính ở MISA / bên ngoài, hệ thống giữ số và trạng thái**.

### 3.2. Dữ liệu: bốn loại (sửa 27/10 — thay "bốn đối tượng" Đơn hàng / Vật tư / Máy / Người, quá thô)

Lập góp ý 27/10: kế hoạch phải ghi kiểu khác đơn hàng; giao hàng cần xe, người, phí; công nợ theo khách chứ không chỉ theo đơn;
chấm công – lương không thể là một bản ghi người; danh mục sản phẩm (giá thành) phải có trước đơn hàng.

| Loại | Đặc điểm | Gồm |
|---|---|---|
| **A. Danh mục** | Có **trước** giao dịch, ít đổi; giao dịch nào cũng trỏ vào | **Sản phẩm (mẫu tủ)**: cấu tạo, định mức vật tư, **giá thành chuẩn**, giá bán theo kênh (lẻ / đại lý / dự án) · vật tư · **khách hàng**: nhóm, hạn mức công nợ, điều kiện thanh toán · nhà cung cấp · máy / trạm: năng lực · **xe, lái xe**: tải mỗi chuyến, chi phí chuyến; hãng xe thuê · **nhân viên**: hồ sơ, hợp đồng, bộ phận, mức lương, mã chấm công · ca làm việc · tài liệu |
| **B. Kế hoạch** | Ghi **theo kỳ × năng lực**, không theo từng đơn; đơn chỉ **giữ chỗ** trong đó | **Kế hoạch sản xuất tuần**: tuần × mẫu × số lượng, phần làm sẵn / phần dự án, tải từng trạm so năng lực → **phần còn trống** · **lịch chuyến xe**: ngày × xe × chuyến → **chuyến còn trống** · phân ca · lịch bảo trì định kỳ |
| **C. Chứng từ phát sinh** | Mỗi lần xảy ra một bản ghi, trỏ vào danh mục và kế hoạch | Báo giá · đơn / hợp đồng · yêu cầu xuất · phiếu xuất, biên bản · bảo hành · lệnh, việc ngày, sản lượng, làm lại · máy hỏng, sửa · phiếu nhập, kiểm nghiệm, phiếu lĩnh (ghi đơn), nhập thành phẩm, kiểm kê · đề nghị mua, đơn mua, hóa đơn mua · **chuyến xe thực** (xe, lái xe, đơn trên chuyến, phí — xe công ty hoặc thuê) · **chấm công từng ngày** · phép · tăng ca · nghỉ việc · hóa đơn bán (số từ MISA), tiền về, đã trả |
| **D. Số tự tính** | Không ai gõ; tính từ A + B + C | Tồn kho, tồn khả dụng theo mẫu · **công nợ theo từng khách / từng NCC** (so hạn mức) · **giờ công, tăng ca lũy kế theo từng người** (tháng, năm) · **bảng công, bảng lương theo kỳ lương** · giờ dừng theo máy · **lãi dự kiến** (giá thành chuẩn + phát sinh) · **lãi thực từng đơn** · báo cáo |

```
A. Danh mục (có trước)
   ↓ được trỏ tới bởi
B. Kế hoạch (theo kỳ) ←── giữ chỗ ── C. Chứng từ (mỗi lần phát sinh)
   ↓                                   ↓
   └────────────── D. Số tự tính (tồn, công nợ, giờ công, lương, lãi, báo cáo)
```

Ví dụ các loại móc vào nhau: máy hỏng (C) → năng lực trạm giảm → phần trống kế hoạch tuần (B) giảm → ngày hứa giao đổi → tăng ca (C) → giờ tăng ca lũy kế (D) → lãi đơn (D).

### 3.3. Toàn bộ khâu

| Bộ phận | Khâu (giấy tờ) | Cách ghi | Nối với | Yêu cầu con |
|---|---|---|---|---|
| Dữ liệu nền | Danh mục mẫu tủ, vật tư, khách, NCC, nhân viên, máy (ND1–ND6) | ✍ | mọi khâu dùng **một bộ mã** | 3.1 |
| | Định mức, bản vẽ, chương trình CNC (ND3) | ✍ | mẫu tủ, lệnh, chatbot | 5.1 |
| | Tài liệu quy trình vận hành, an toàn (viết mới) | ✍ | máy, mẫu tủ, huấn luyện an toàn | 5.2 |
| Bán hàng | Yêu cầu khách, hỏi giá (BH1) — kênh Zalo giữ | ✍ | khách (nay không ai kiểm trùng khách), báo giá | — |
| | Báo giá mọi đơn (BH2) | ✍ | bảng giá thành, tồn khả dụng, kế hoạch; đơn gấp thêm lãi dự kiến | 2.1 |
| | Hứa ngày giao (BH4) — **hai lần**: lúc báo giá (ngày dự kiến, chỉ xem) · lúc ký hợp đồng (ngày chốt, **giữ** hàng / chỗ trong kế hoạch / chuyến) | ⚙ | tồn, kế hoạch tuần, lịch chuyến | 1.1, 1.2, 1.3 |
| | Chốt đơn, hợp đồng (BH3) — giấy ký, đính kèm | ✍ | báo giá, kế hoạch, xuất kho, hóa đơn, tiền về, lãi | 1.1 |
| | Yêu cầu xuất hàng (BH14) — vẫn báo Zalo | ✍ | đơn, điều kiện thanh toán, phiếu xuất, chuyến xe | 3.3 |
| | Công nợ **theo từng khách**, đối chiếu (BH8, BH9) | ⚙ | khách (nhóm, hạn mức), đơn, phiếu xuất, hóa đơn, tiền về | 3.2 |
| | Bảo hành (BH10) | ✍ | hóa đơn, mẫu tủ; chi phí → lãi | — |
| Giao hàng | Lịch chuyến xe, chuyến thực, thuê xe (BH12, BH13) | ✍ | xe, lái xe; đơn, phiếu xuất; **phí vận chuyển** (xe công ty, xe thuê) → lãi đơn | 1.3 |
| | Phiếu xuất, biên bản giao nhận (BH5, BH6) — biên bản ký, đính kèm | ✍ | đơn, tồn, hóa đơn, công nợ | 1.1, 3.1 |
| | Hóa đơn điện tử (BH7) | 📒 | đơn, phiếu xuất; số + ngày hóa đơn về lại → công nợ (V6 lệch chính vì thời điểm hóa đơn) | 3.2 |
| Sản xuất | Kế hoạch tuần (SX1) | ✍ | đơn, tồn, năng lực máy, tăng ca | 1.2 |
| | Lệnh tuần, việc ngày theo trạm (SX2, SX10) — bảng trắng giữ để nhìn | ✍ | kế hoạch, lĩnh vật tư, sản lượng | 1.2 |
| | Sản lượng ngày, phiếu công đoạn, sổ giao ca (SX4, SX5) | ✍ | lệnh, nhập kho thành phẩm; "sắp làm xong" | 1.1, 5.1, 3.4 |
| | Lĩnh vật tư hằng ngày (SX3, KHO2) | ✍ | lệnh, đơn, tồn | 2.2 |
| | Nhập kho thành phẩm (SX9) | ✍ | lệnh, đơn, tồn | 1.1, 5.1 |
| | Báo hỏng, làm lại (SX6) | ✍ | lệnh, vật tư thêm → lãi đơn | 2.3, 3.4 |
| | Máy hỏng, sửa, bảo trì định kỳ (SX7, SX8) | ✍ | máy, kế hoạch tuần (năng lực giảm), giờ dừng | 1.2, 3.4 |
| Kho | Nhập kho vật tư mua (KHO1, MUA3 đính kèm) | ✍ | đơn mua, hóa đơn mua, tồn | 3.1 |
| | Tồn kho, ảnh tồn cuối ngày, chốt tồn tuần (KHO3, KHO4, KHO8) | ⚙ | mọi phiếu nhập/xuất | 1.1, 5.1 |
| | Kiểm kê (KHO5) | ✍ | tồn; chênh lệch → kế toán | 3.1 |
| | Kiểm nghiệm vật tư (KHO6) | ✍ | phiếu nhập, NCC; trừ tiền hóa đơn mua | 3.4 |
| | Tổng hợp xuất tháng (KHO7) | ⚙ → 📒 | phiếu xuất → MISA | 3.1 |
| Mua hàng | Đề nghị mua, đơn mua (MUA1, MUA2) — giám đốc "ok" qua Zalo giữ | ✍ | tồn, xuất tuần trước, NCC | 3.3 |
| | Hóa đơn mua, khớp 3 giấy, đề nghị thanh toán (MUA4, MUA5) | ✍ / 📒 | đơn mua, phiếu nhập | 3.3 |
| | Trả tiền, công nợ **theo từng NCC** (MUA6, MUA7) — ủy nhiệm chi ở ngân hàng | 📒 | hóa đơn mua; công nợ phải trả (báo cáo tuần) | 3.2 |
| Nhân sự | Hồ sơ nhân viên, hợp đồng, tuyển dụng (NS1, NS10) | ✍ | mọi khâu nhân sự | 4.1–4.3 |
| | Chấm công (NS2) | ⚙ | ca, phép, tăng ca, bảng công | 4.1 |
| | Nghỉ phép (NS4) | ✍ | bảng công | 3.1 |
| | Tăng ca (NS5, NS6) | ✍ + ⚙ cảnh báo trần | chấm công, kế hoạch tuần; chi phí → lãi đơn gấp | 4.1, 2.1 |
| | Bảng công → lương → phiếu lương (NS3, NS8, NS9) | ⚙ → 📒 | chấm công, phép, tăng ca → MISA | 3.1 |
| | ~~Huấn luyện an toàn, cấp bảo hộ (NS14)~~ | — | **Bỏ khỏi phạm vi (Lập 27/10, cho đơn giản)** → hướng phát triển H5 | ~~4.2~~ |
| | ~~Tai nạn lao động (NS15)~~ | — | **Bỏ khỏi phạm vi (Lập 27/10, chi tiết quá)** → H5 | — |
| | ~~Bảo hiểm xã hội tăng/giảm, nộp (NS7, NS11)~~ | — | **Bỏ khỏi phạm vi (Lập 27/10)** → H6; hành chính vẫn khai tay trên cổng | — |
| | Nghỉ việc (NS13) | ✍ + ⚙ nhắc hạn | hồ sơ, bảng công, lương, bảo hiểm | 4.3 |
| | Đánh giá cuối năm (NS12) | ✍ | chấm công, phép, tăng ca, làm lại | — |
| Kế toán, quản lý | Thu, chi, tiền về (KT1–KT3) | 📒 | đơn, công nợ (trạng thái tiền về) | 3.2 |
| | Sổ sách, thuế, khấu hao, giá thành quý, báo cáo tài chính (KT4–KT9) | 📒 | nhận chứng từ từ hệ thống; chi phí chung trả về cho lãi đơn | 2.3 |
| | Lãi thực từng đơn (khâu mới) | ⚙ | vật tư lĩnh, tăng ca, xe thuê, làm lại, bảo hành, chi phí chung | 2.3 |
| | Báo cáo công nợ tuần, tháng, quý (QL1–QL3) | ⚙ | toàn bộ | 3.2, 3.4 |
| | Kế hoạch năm (QL4) | ✍ | dùng số ⚙ | — |

**Đếm:** 43 khâu (huấn luyện an toàn, tai nạn bỏ khỏi phạm vi 27/10), **0 khâu để dữ liệu ngoài**. Đủ 14/14 yêu cầu con (4.2 → H5).

### 3.4. 11 khâu bản 1 để ngoài — vì sao phải vào

| Khâu | Nối với gì (lý do) |
|---|---|
| Hỏi giá qua Zalo | Yêu cầu, khách là đầu của đơn; danh mục khách nay không ai kiểm trùng |
| Báo giá đơn thường | Dùng tồn khả dụng, kế hoạch như đơn gấp — một công cụ, một chỗ |
| Bảo hành | Chi phí bảo hành vào lãi; báo cáo quý có mục bảo hành |
| Hóa đơn điện tử | Công nợ lệch (V6) chính vì thời điểm hóa đơn — số, ngày hóa đơn phải về hệ thống |
| Lệnh tuần, bảng trắng, phiếu công đoạn, sổ giao ca | Sản lượng thực so kế hoạch (nay không ai tổng hợp); "sắp làm xong" của 1.1; 5.1 cần "Đơn 2 xong bao nhiêu" — **bản 1 tự mâu thuẫn** |
| Báo hỏng, bảo trì máy | Báo cáo quý 3.4 đòi đúng số sự cố, giờ dừng — **bản 1 tự mâu thuẫn**; máy dừng làm giảm năng lực kế hoạch tuần; làm lại tốn vật tư → lãi đơn |
| Kiểm nghiệm vật tư | NCC giao lỗi (báo cáo quý), trừ tiền hóa đơn mua |
| Nhận hàng, khớp 3 giấy, trả tiền | Công nợ phải trả trong báo cáo tuần — cùng bài toán 3.2 |
| Tuyển dụng | Một hồ sơ người. (Tai nạn → H5, bảo hiểm xã hội → H6, bỏ 27/10) |
| Sổ sách, thuế ở MISA | Bản chính vẫn ở MISA, nhưng nhận chứng từ đẩy sang và trả chi phí về cho lãi đơn — không "ngoài" |
| Báo cáo tháng | Tự ra từ dữ liệu chung |

## 4. Hệ thống gồm khối gì (✅ bản 2, Lập duyệt 27/10)

Gom các khâu mục 3.3 thành khối: **mỗi khối một trách nhiệm**, chủ quản một phần danh mục (A), kế hoạch (B), chứng từ (C) ở mục 3.2.
Đây là **khối logic** — chưa gắn sản phẩm (ERPNext, Frappe HR, tự xây, mượn ngoài); ghép sản phẩm là bước sau.

| # | Khối | Danh mục chủ quản (A) | Kế hoạch (B) | Chứng từ (C) → số tự tính (D) | Yêu cầu con |
|---|---|---|---|---|---|
| K1 | **Bán hàng & công nợ khách** | khách hàng (nhóm, hạn mức) | — (đọc B của K2, K3) | yêu cầu khách, báo giá (**hứa lần 1**: ngày dự kiến, chỉ xem), đơn / hợp đồng (**hứa lần 2**: ngày chốt, giữ hàng / chỗ / chuyến), yêu cầu xuất, bảo hành → **công nợ theo khách** | 1.1, 1.2, 1.3, 3.2, 3.3 |
| K2 | **Kế hoạch & sản xuất** | — (dùng sản phẩm của K7, máy của K5) | **kế hoạch tuần** (tuần × mẫu × trạm → phần trống) | lệnh, việc ngày, sản lượng, làm lại → **sản lượng so kế hoạch**, "sắp làm xong" | 1.2, 5.1, 3.4 |
| K3 | **Kho & giao hàng** | vật tư; **xe, lái xe**, hãng xe thuê | **lịch chuyến** (ngày × xe → chuyến trống) | phiếu nhập, kiểm nghiệm, phiếu lĩnh (ghi đơn), nhập thành phẩm, phiếu xuất, kiểm kê, **chuyến thực + phí vận chuyển** → **tồn, tồn khả dụng** | 1.1, 1.3, 2.2, 3.1, 5.1 |
| K4 | **Mua hàng & công nợ NCC** | nhà cung cấp | — | đề nghị mua, đơn mua, hóa đơn mua, khớp 3 giấy, đề nghị thanh toán → **công nợ theo NCC** | 3.2, 3.3 |
| K5 | **Máy & bảo trì** | máy / trạm (năng lực) | lịch bảo trì định kỳ | báo hỏng, sửa → **giờ dừng theo máy**, năng lực thực cho K2 | 1.2, 3.4 |
| K6 | **Nhân sự – chấm công – lương** | nhân viên (hồ sơ, hợp đồng, mức lương, mã chấm công), ca | phân ca | **chấm công từng ngày** (từ máy chấm công), phép, tăng ca (**cảnh báo trần**), nghỉ việc (**nhắc hạn**), đánh giá → **giờ công, tăng ca lũy kế theo người; bảng công, bảng lương theo kỳ** | 3.1, 4.1, 4.3 |
| K7 | **Sản phẩm, giá thành & lãi đơn** | **sản phẩm (mẫu tủ)**: cấu tạo, định mức, **giá thành chuẩn**, giá bán theo kênh — **có trước đơn hàng** | — | **lãi dự kiến + phụ phí hòa vốn** (trước khi nhận: giá thành chuẩn + tăng ca, xe thuê, cước lô thép) · **lãi thực** (sau khi giao: vật tư lĩnh, tăng ca, phí vận chuyển, làm lại, bảo hành, chi phí chung) | 2.1, 2.3 |
| K8 | **Báo cáo** | — | — | chỉ đọc → công nợ tuần, báo cáo tháng, quý, số cho kế hoạch năm | 3.2, 3.4 |
| K9 | **Đồng bộ kế toán (MISA)** | — | — | đẩy sang MISA: phiếu nhập / xuất, tổng hợp xuất tháng, bảng lương, thông tin hóa đơn bán · nhận về: số + ngày hóa đơn, tiền về, đã trả NCC, chi phí chung | 3.1, 3.2, 2.3 |
| K10 | **Tài liệu & tra cứu** | tài liệu: bản vẽ, chương trình CNC, quy trình vận hành, an toàn (phân quyền) | — | thợ tra tại máy, trả lời kèm nguồn (chatbot) | 5.1, 5.2 |

**Bên ngoài hệ thống (nối vào):**

| Bên ngoài | Nối với | Ghi chú |
|---|---|---|
| MISA (sổ sách, thuế, hóa đơn điện tử) | K9 | Bản chính theo luật |
| Ngân hàng điện tử (tên ngân hàng: hồ sơ hiện trạng không ghi) | K9 (qua MISA) | Thanh toán ở ngoài; kế toán ghi vào MISA, MISA → Đồng bộ kế toán → CSDL chung |
| ~~Cổng bảo hiểm xã hội~~ | — | Bỏ 27/10 → H6 (hành chính khai tay, ngoài hệ thống) |
| **Máy chấm công → PC hành chính** (phần mềm máy, xuất file) | K6 | Hiện tại hành chính xuất file tay (`NguonLuc_ChiTiet.md` mục 2.3) |
| **Trang bán hàng trên mạng xã hội (Facebook) + Zalo** | K1 | Kênh khách tìm đến, quảng cáo; kinh doanh ghi yêu cầu khách vào K1. Tự trả lời khách = H4 (hướng phát triển) |
| Hãng xe thuê | K3 | Báo giá, hóa đơn chuyến thuê |

**Không phải khối nghiệp vụ** (mục 5, như hàng dịch vụ nền của Teams): đăng nhập – phân quyền, thông báo – nhắc hạn, sao lưu, nhật ký thao tác, giám sát.

**Thứ tự làm K7 (sửa 27/10 — bản trước nói "K7 làm sau cùng" là sai):** quan trọng nhất thì làm trước, nhưng tách theo dữ liệu nó cần:
- **Làm trước (đợt 1):** danh mục sản phẩm + giá thành chuẩn + cách tính lãi dự kiến, phụ phí hòa vốn (2.1) — chỉ cần danh mục, không chờ khối khác.
- **Lãi thực (2.3) dựng cùng lúc, nhưng chỉ ra số đúng** khi K3 (vật tư lĩnh theo đơn, phí vận chuyển) và K6 (tăng ca) đã ghi đủ cho đơn đó.

**Kiểm:** mọi khâu mục 3.3 có khối; 14/14 yêu cầu con có khối.

## 5. Sơ đồ kiến trúc tổng thể (✅ Lập duyệt 27/10 — bản 2; bỏ bước chạy thử kịch bản)

Thứ tự (Lập chốt 27/10): **tầng 2 dịch vụ + cơ sở dữ liệu trước** → tầng người dùng → dịch vụ nền, an toàn → hạ tầng → kiểm bằng kịch bản tháng 11.

### 5.1. Tầng 2 — mỗi khối chạy bằng gì (27/10 — Lập duyệt qua sơ đồ, mục 5.3)

Nguồn gốc (bước 3 "tự xây hay dùng lại", giáo trình 13.1): **🟦 có sẵn** ERPNext / Frappe (chỉ cấu hình) · **🟦+ cấu hình thêm** (thêm trường, báo cáo, thông báo — không viết app) · **🟧 tự xây** (app riêng cắm vào Frappe, không sửa core) · **🟩 bên ngoài**.
Cột "Đã kiểm": ✔ = thấy thư mục DocType trong `repo/erpnext` tag v16.35.0 (27/10) · ◐ = `repo/frappe` nhánh develop, chưa chuyển tag · ✘ = chưa kiểm được (Giả định).

| Khối | Chạy bằng | Nguồn | Thành phần chính (DocType) | Đã kiểm |
|---|---|---|---|---|
| K1 Bán hàng & công nợ khách | ERPNext — Bán hàng | 🟦 | `Customer` (khách: nhóm `customer_group`, hạn mức `credit_limits`, bảng giá theo kênh `default_price_list`) · `Quotation` (báo giá — hứa lần 1) · `Sales Order` (đơn) + `Stock Reservation Entry` (phiếu giữ hàng — hứa lần 2) · `Warranty Claim` (yêu cầu bảo hành) | ✔ |
| | Công nợ theo khách | 🟦 | `Sales Invoice` (hóa đơn) + `Payment Entry` (phiếu thu/chi) → báo cáo phải thu — **phụ thuộc quyết định hóa đơn lập ở đâu (câu hỏi 1)** | ✔ |
| | Hứa lần 2: giữ chỗ kế hoạch tuần + giữ chuyến — **không vẽ thành khối** (Lập 27/10: quá chi tiết; tính là việc của ERPNext, xử lý khi làm chi tiết) | 🟧 nhỏ | Kiểm phần trống K2, chuyến trống K3 trước khi xác nhận đơn | — |
| K2 Kế hoạch & sản xuất | ERPNext — Sản xuất | 🟦 | `Production Plan` (kế hoạch) · `Work Order` (lệnh — **có trường `sales_order`**, nối được đơn) · `Job Card` (phiếu công đoạn, sản lượng theo trạm) · `Workstation` (trạm) | ✔ |
| | Bảng "phần trống tuần × mẫu × trạm" — **không vẽ thành khối** (như trên) | 🟧 | Báo cáo tự xây — ERPNext lập lịch theo từng lệnh, chưa thấy bảng phần trống theo tuần (**chưa kiểm kỹ**) | ✘ |
| K3 Kho & giao hàng | ERPNext — Kho | 🟦 | `Item`, `Warehouse` · `Purchase Receipt` (nhập mua) · `Quality Inspection` (kiểm nghiệm) · `Stock Entry` (lĩnh theo `Work Order` → đơn; nhập thành phẩm) · `Stock Reconciliation` (kiểm kê) · `Delivery Note` (phiếu xuất) | ✔ |
| | Chuyến xe | 🟦+ | `Delivery Trip` (chuyến: xe, lái xe, các điểm giao) + `Vehicle`, `Driver` — **không có trường phí vận chuyển** → thêm trường, hoặc hóa đơn hãng xe gắn dự án của đơn | ✔ |
| K4 Mua hàng & công nợ NCC | ERPNext — Mua hàng | 🟦 | `Supplier` · `Material Request` (đề nghị mua) · `Purchase Order` (đơn mua) · `Purchase Invoice` (hóa đơn mua) · `Payment Entry` → báo cáo phải trả | ✔ |
| K5 Máy & bảo trì | ERPNext — Tài sản + Sản xuất | 🟦 | `Workstation` (năng lực) · `Asset` + `Asset Maintenance` (lịch bảo trì) + `Asset Repair` (sửa) · `Downtime Entry` (giờ dừng) | ✔ |
| K6 Nhân sự – chấm công – lương | **Frappe HR** (app riêng, mã nguồn mở) | 🟦 | `Employee` (có trong ERPNext ✔) · ca, chấm công từng lần quét, điểm danh, nghỉ phép, bảng lương (trong Frappe HR — **repo chưa clone**) | ◐ / ✘ |
| | Cảnh báo trần tăng ca 40 giờ/tháng, 200 giờ/năm | 🟧 | 06/10 thấy Frappe HR thiếu giới hạn tháng/năm — **kiểm lại** | ✘ |
| | Nhắc hạn nghỉ việc | 🟦+ | `Notification` của Frappe có sự kiện "Days Before / Days After" theo trường ngày | ◐ |
| K7 Sản phẩm, giá thành & lãi đơn | ERPNext | 🟦 | `Item` + `BOM` (định mức → giá thành chuẩn) · `Price List`, `Item Price` (giá theo kênh) · **`Project` gắn `sales_order`** có sẵn chi phí vật tư, chi phí mua, biên lợi nhuận (`gross_margin`) → nền cho **lãi thực** | ✔ |
| | Lãi dự kiến + phụ phí hòa vốn — **không vẽ thành khối** (như trên) | 🟧 | Mẫu tính: giá thành chuẩn + tăng ca + xe thuê + cước lô thép → hòa vốn | — |
| | Lãi thực: tăng ca, phí xe vào dự án | ✘ | Chi phí tăng ca (Frappe HR) có tự vào `Project` không — **chưa kiểm** | ✘ |
| K8 Báo cáo | Frappe | 🟦+ | Báo cáo có sẵn + tự tạo báo cáo bằng cấu hình; báo cáo quý gộp | ◐ |
| K9 Đồng bộ kế toán | App tự xây | 🟧 | Đẩy chứng từ sang MISA (nhập khẩu Excel hay API — **chưa kiểm**), nhận về số hóa đơn, tiền về | ✘ |
| K10 Tài liệu & tra cứu | Frappe + app tự xây | 🟦 + 🟧 | Tệp đính kèm có phân quyền (🟦) · **xử lý tài liệu (RAG)**: đọc tệp → tách đoạn → vector, chạy nền, **không phải chatbot** (Lập 27/10) (🟧) · chatbot hỏi – đáp (🟧) · dịch vụ AI (🟩) | ◐ |

**Cơ sở dữ liệu (hình trụ trên sơ đồ):**

| Mã | Nơi lưu | Chứa | Nguồn |
|---|---|---|---|
| D1 | **CSDL chung** (MariaDB của Frappe) | Toàn bộ A danh mục · B kế hoạch · C chứng từ của K1–K8, K10; D số tự tính đọc ra từ đây | 🟦 |
| D2 | **Kho tệp** | Bản vẽ, chương trình CNC, quy trình, an toàn; hợp đồng, biên bản ký (ảnh chụp) | 🟦 |
| D3 | **Kho vector** (chatbot) | Đoạn tài liệu + vector | 🟧 — 06/10 thấy MariaDB trên Frappe Cloud chưa có kiểu vector — **kiểm lại** |
| — | Sổ MISA (bên ngoài) | Sổ sách, thuế, hóa đơn điện tử — bản chính theo luật | 🟩 |

**Đếm sơ bộ:** 🟦 phần lớn (K1–K5, K7 nền, K8) · 🟦+ 3 chỗ (phí xe, nhắc hạn, báo cáo) · 🟧 6 chỗ (giữ chỗ khi hứa lần 2, bảng phần trống, trần tăng ca, lãi dự kiến, đồng bộ MISA, chatbot).

### 5.2. Kết quả kiểm chứng (27/10)

| # | Điểm nghi | Kết quả | Căn cứ | Hệ quả cho sơ đồ |
|---|---|---|---|---|
| 1 | **Vì sao giữ MISA** (Lập nhắc: không phải vì quen) | ERPNext v16.35.0 **không có hệ thống tài khoản Việt Nam** (77 bản có sẵn, không có VN) · phần bản địa hóa chỉ có Úc, Ý, Nam Phi, Thổ Nhĩ Kỳ, UAE, Mỹ · chỗ kiểm hóa đơn điện tử `validate_einvoice_fields` là **hàm móc trống** (`pass`) chờ bản địa hóa → **không có hóa đơn điện tử Việt Nam** | `repo/erpnext/erpnext/accounts/doctype/account/chart_of_accounts/verified/` · `erpnext/regional/` · `controllers/accounts_controller.py:4472` | Giữ MISA là **ràng buộc pháp lý** (chế độ kế toán, hóa đơn điện tử), không phải thói quen → R2 đúng. Sổ sách, thuế, hóa đơn chính thức ở MISA |
| 2 | Frappe HR có trần tăng ca không | Có `Overtime Type` (loại tăng ca), `Overtime Slip` (phiếu tăng ca); trường giới hạn duy nhất là **"Maximum Overtime Hours Allowed Per Day"** — **không có trần tháng / năm** | `repo/hrms` nhánh version-16 (commit 5c72c06, 22/10/2026): `hr/doctype/overtime_type/overtime_type.json` | "+ Trần tăng ca 40 giờ/tháng, 200 giờ/năm" là **tự xây** ✔ |
| 3 | Chi phí tăng ca có tự vào dự án của đơn | `Overtime Slip` nối `salary_slip` (phiếu lương), **không có trường dự án** | như trên, `overtime_slip.json` | Lãi thực (K7) phải **gán tăng ca vào đơn** — thêm vào phần tự xây "lãi" |
| 4 | Máy chấm công nối Frappe HR | Có cửa nhận lượt quét `add_log_based_on_employee_field` | `hrms/hr/doctype/employee_checkin/employee_checkin.py:134` | PC hành chính chạy công cụ đẩy lượt quét lên (công cụ cụ thể theo hãng máy: **Giả định**) |
| 5 | Kiểu vector trên Frappe Cloud | Diễn đàn Frappe (yêu cầu tính năng): Frappe Cloud chạy **MariaDB 10.6**, chưa có kiểu vector; Frappe chưa có kiểu trường vector. Vector có từ MariaDB 11.6/11.8 | discuss.frappe.io/t/161088, /t/142438 (bài diễn đàn, không phải thông báo chính thức) | **Tự chốt:** D3 lưu vector **trong D1 dạng thường, tìm trong app** — tài liệu xưởng ít (vài trăm đoạn), không cần thuê kho vector riêng (ràng buộc chi phí). Dự phòng: kho vector riêng |
| 6 | MISA SME nhập hóa đơn bán từ Excel | **Chưa xác nhận cho SME.** AMIS Kế toán có "Nhập từ Excel" ở phân hệ Bán hàng; bài MISA SME 2022 R3 chỉ nhắc nhập Excel doanh thu nhận trước / chi phí trả trước | helpact.misa.vn/?p=73961 · sme.misa.vn/221500 | K9 = file Excel nhập khẩu (**Giả định**). Không được thì bước 5 xét chuyển AMIS hoặc kế toán nhập tay hóa đơn |
| 7 | Bảng phần trống tuần có sẵn không | 22 báo cáo sản xuất có sẵn (kế hoạch, lệnh, giờ dừng…) — **không có báo cáo năng lực còn trống theo tuần** | `repo/erpnext/erpnext/manufacturing/report/` | "+ Bảng phần trống tuần × mẫu × trạm" là **tự xây** (cách làm cụ thể: bước sau) |
| 6b | **Kiểm kỹ lại 27/10: MISA có cho hệ thống khác nối vào không** | **MISA SME:** không tìm thấy API công khai; trang SME chỉ quảng cáo "kết nối" với hệ sinh thái MISA (thuế, ngân hàng, meInvoice). Đưa Excel vào: có **dán từng cột** từ Excel vào chứng từ (SME.NET 2021, bài 02/12/2020); **nhập khẩu cả file chứng từ bán hàng — chưa có trang SME xác nhận**. **AMIS Kế toán:** có "Nhập từ Excel" ở Bán hàng (đơn đặt hàng, báo giá, hợp đồng, chứng từ bán hàng…) và tùy chọn **"Cho phép đẩy dữ liệu từ phần mềm khác qua kết nối API"** (chứng từ bán hàng; lập chứng từ Tiền mặt, Tiền gửi, Mua, Bán); điều kiện, key: phải liên hệ MISA. **meInvoice:** có **tài liệu API công khai** (RESTful, JSON, môi trường test), đã có phần mềm khác nối (Viindoo cho Odoo) | sme.misa.vn/tinh-nang · sme.misa.vn/216953 · helpact.misa.vn/?p=12579, ?p=73961 · doc.meinvoice.vn/about · viindoo.com (l10n_vn_viin_accounting_meinvoice) | Giữ SME → khối Đồng bộ kế toán chỉ làm được mức **xuất file Excel đúng mẫu, kế toán nhập vào MISA** (bán tự động). Tự động hoàn toàn cần **AMIS** (API) — chi phí, quyết định ở bước 5. Hóa đơn điện tử có thể gọi thẳng **meInvoice API**. Cần hỏi MISA: SME nhập file chứng từ được không |
| 8 | Frappe HR có chung CSDL với ERPNext | **Có.** `required_apps = ["frappe/erpnext"]`; bảng chấm công trỏ (Link) tới `Employee` của ERPNext — chỉ chạy khi chung một CSDL; mỗi site Frappe một CSDL (`site_config.json`), app cài vào site bằng `install-app` | `repo/hrms/hrms/hooks.py:7` · `employee_checkin.json` · `repo/frappe_docker/docs/getting-started.md` | Frappe HR dùng **CSDL chung** |
| 9 | MISA SME là SaaS? | **Không** — phần mềm **cài trên máy** (một PC làm máy chủ, dữ liệu SQL Server, máy khác nối qua mạng nội bộ). Chỉ meInvoice là SaaS | ketoanleanh.edu.vn (hướng dẫn cài MISA) · sme.misa.vn/download | Tầng 3: MISA SME ở **tại chỗ** (PC kế toán); Đồng bộ kế toán = kế toán tải file từ hệ thống, nhập vào MISA trên PC |

**Hóa đơn lập ở đâu — Claude tự chốt (chưa duyệt):** hóa đơn **chính thức** chỉ ở MISA (điểm 1). Dữ liệu hóa đơn **nhập một lần** từ phiếu xuất trong ERPNext →
K9 xuất file nhập khẩu sang MISA → MISA phát hành hóa đơn điện tử → **số, ngày hóa đơn và tiền về trả lại ERPNext** để tính công nợ theo khách.
Bản ghi hóa đơn trong ERPNext chỉ dùng nội bộ (công nợ, lãi), không phải sổ kế toán chính thức.

### 5.3. Sơ đồ (bản 2, 27/10 — Lập duyệt trên sơ đồ, từng tầng)

**Tầng 1 ✅ (Lập duyệt 27/10, bản 2):** khách · NCC (nối vào khối "Kênh khách · NCC" có trang quảng cáo trên mạng xã hội, Zalo) · PC văn phòng + điện thoại (cùng là trình duyệt web) ·
máy tính bảng ở xưởng (**1–2 máy ở khu chung — bước 4**) · nhóm kỹ sư CNTT duy trì từ xa. Máy chấm công **chuyển xuống tầng 2** (nguồn đẩy dữ liệu cho K6).
Hạ tầng Frappe Cloud là **PaaS = thuê server kèm người quản lý** (thuê server trống là IaaS) — chọn vì doanh nghiệp không có IT.

**Tầng 2 — khối dữ liệu (27/10, hình ghi 2 ý: lưu gì · đặt ở đâu):**

| Khối | Lưu gì | Đặt ở đâu | Vì sao phải có | Không có thì sao |
|---|---|---|---|---|
| CSDL chung | Danh mục · kế hoạch · chứng từ · số tự tính (mục 3.2) | Frappe Cloud (MariaDB) | Giải vấn đề gốc: mọi khối đọc / ghi một chỗ, dữ liệu tự nối | Mỗi bộ phận giữ file riêng, lệch, gộp tay; ERPNext không chạy được |
| Kho tệp | Bản vẽ, chương trình CNC, quy trình, an toàn; ảnh hợp đồng, biên bản ký; hóa đơn mua | Frappe Cloud | Tệp gắn vào bản ghi, có phân quyền; người giữ file vắng vẫn tra được (5.1) | Bản vẽ, CNC ở máy kỹ thuật, chép USB; chatbot không có nguồn |
| Kho vector | Đoạn tài liệu + vector + nguồn + quyền xem | Trong CSDL chung (mục 5.2 điểm 5) | Chatbot tìm theo nghĩa, trả lời kèm nguồn | Chỉ tìm theo từ khóa; hoặc gửi cả tài liệu cho AI mỗi lần — tốn, chậm |

Hình: `hinh/SoDo_TongThe.png` (+ `.svg`, `.drawio` sửa tay). Script: `../../../scripts/3_VeHinh/ve_sodo_tongthe.py` (`python -X utf8 ve_sodo_tongthe.py`, chạy từ trong `scripts/3_VeHinh/`).

**Chỗ Claude tự chốt khi vẽ (chưa duyệt):**
1. Tầng người dùng: PC văn phòng (11 máy) · điện thoại (kinh doanh xem tồn, hứa ngày khi ở ngoài) · **máy tính bảng ở xưởng** (ghi sản lượng ngày + tra tài liệu) — số máy chọn ở bước 4 trong trần 190 tr · máy chấm công · nhóm kỹ sư duy trì từ xa.
2. Khách, nhà cung cấp **không vào hệ thống** — liên hệ qua kênh Facebook / Zalo, kinh doanh ghi vào K1.
3. D3 kho vector lưu trong D1 (điểm 5). Hóa đơn như đoạn trên.
4. Wifi xưởng là thiết bị mới (xưởng chưa phủ wifi).

