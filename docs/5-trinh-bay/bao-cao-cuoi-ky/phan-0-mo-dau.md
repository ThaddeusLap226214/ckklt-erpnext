# Báo cáo cuối kỳ — Hệ thống thông tin xưởng tủ locker CKKLT trên ERPNext

**Bản nháp 1 — 12/12/2026 · Nhóm 8: Nguyễn Thành Lập · Trà Văn Kim · Nguyễn Phan Tuấn Anh**

> **Tài liệu này để làm gì.** Đây là báo cáo nội bộ cho cả nhóm đọc, **không đem nộp**. Nó có hai việc:
> (1) giúp mỗi người hiểu hệ thống, nhất là phần mình nhận, đủ để tự nói và tự demo khi thầy hỏi;
> (2) làm nguồn để rút ra slide. Slide sẽ là bản chắt lọc của báo cáo này, nối tiếp sau slide 1–9 đã trình bày 27/10.
> Báo cáo viết dài, có nhiều ví dụ, để dễ hình dung. Lên slide thì chỉ lấy ý chính.

## Cách đọc

- **Nguồn.** Mỗi đoạn có ghi `(Nguồn: …)` để biết lấy từ file nào trong `Project/docs`. Những chỗ ghi `[suy luận]` là ý tự nối,
  không có nguyên văn trong tài liệu. Khi trình bày, nói những chỗ này thận trọng hơn.
- **Hai loại số.** **Đo thật** là số ERPNext ra khi nghiệm thu, có file ghi lại. **Giả định** là số nhóm tự đặt cho mô hình xưởng,
  luôn có mã đi kèm (ví dụ Giả định G29).
- **Gợi ý slide.** Cuối nhiều mục có một dòng `[Slide: …]`, ghi ý nào nên đưa lên slide và chỗ nào để dán ảnh.
- **Chỗ còn nghi.** Cuối mỗi phần có mục "Chỗ còn nghi": những điểm tài liệu chưa thống nhất hoặc chưa kiểm được. Nên đọc mục này
  trước khi đi thuyết trình.

## Bài đã trình bày tới đâu (slide 1–9, 27/10)

```
⓪ Bìa
① Doanh nghiệp CKKLT: 47 người, 19 máy, 7 mẫu tủ; ngành lãi mỏng (lãi sau thuế ~2,8% doanh thu)
② Vấn đề: dữ liệu phân tán, không tự liên kết → 5 vấn đề → 5 nhu cầu
③ Giải pháp: một hệ thống dùng chung (nhập một lần, lưu một chỗ, tự liên kết); giữ MISA; ERPNext + Frappe HR + phần tự xây
④ Sơ đồ kiến trúc tổng thể: 10 khối K1–K10
```

Báo cáo này viết tiếp từ ⑤:

| Phần | Nội dung | Trả lời câu hỏi |
|---|---|---|
| ⑤ | Phân rã 10 khối thành 67 việc con · fit-gap · chọn 12 việc trọng tâm | Hệ thống gồm những việc gì, ERPNext có sẵn gì, ta tập trung vào đâu? |
| ⑥ | Quy trình nghiệp vụ và tin học hóa của 12 việc trọng tâm | Xưởng làm việc đó thế nào, lên hệ thống thì ai bấm gì? |
| ⑦ | Dữ liệu tập trung trên ERPNext: DocType, bảng, liên kết, cách đưa dữ liệu lên | Dữ liệu doanh nghiệp nằm ở đâu và nối nhau thế nào? |
| ⑧ | Triển khai các module mẫu và RAG (tra cứu tài liệu bằng AI) | Đã cấu hình gì, ở mức nào, đổi nghiệp vụ thì sửa ở đâu? |
| ⑨ | Kết quả theo 5 nhu cầu, kèm ảnh màn hình thật | Dựng xong thì doanh nghiệp được gì? |
| ⑩ | Hạn chế, hướng phát triển | Chưa làm được gì, vì sao? |

## Mỗi người nắm phần nào

Chia theo ranh giới quy trình và ranh giới app, không chia đều 10 khối. Khi thầy hỏi, mỗi người nói và demo phần mình.

| Người | Phần việc | Khối | Việc trọng tâm (mục ở phần ⑥) |
|---|---|---|---|
| **Lập** | **Ghi nhận giao dịch** theo luồng đơn gấp: báo giá, lãi dự kiến → chốt đơn → sản xuất → mua → kho, giao → lãi thực. Trình bày luồng chính | K1, K2, K3, K4, K7 | 6.1 báo giá đơn gấp · 6.2 chốt đơn, giữ hàng · 6.3 kế hoạch → lệnh → phiếu công đoạn · 6.4 mua vật tư thiếu · 6.5 giao hàng 3 bước duyệt · 6.6 lãi thực |
| **Tuấn Anh** | **Nguồn lực xưởng**: người (chấm công, tăng ca có trần, lương; app Frappe HR riêng) và máy (máy hỏng làm giảm năng lực) | K5, K6 | 6.7 tăng ca có trần · 6.8 máy hỏng · 6.9 bảng công → bảng lương |
| **Kim** | **Khai thác dữ liệu** (chỉ đọc chứng từ đã có): báo cáo theo nhịp họp của giám đốc, đẩy số sang MISA, tra cứu tài liệu bằng AI | K8, K9, K10 | 6.10 báo cáo theo nhịp họp · 6.11 xuất Excel sang MISA · 6.12 tra cứu tài liệu |

**Chỗ nối giữa ba người** (thầy hay hỏi "khối của em nhận gì, đưa gì cho ai"):
- Tăng ca đã duyệt (Tuấn Anh) → chi phí tăng ca của đơn, 40 giờ = 3.040.000 → báo cáo Lãi đơn (Lập).
- Trạm máy và giờ dừng máy (Tuấn Anh) → phiếu công đoạn, năng lực còn trống (Lập).
- Bảng lương (Tuấn Anh) → xuất Excel bảng lương sang MISA (Kim).
- Hóa đơn bán, phiếu xuất vật tư (Lập) → xuất Excel sang MISA (Kim).
- Báo cáo Lãi đơn (Lập) → liên kết trong khu Tổng kết quý (Kim).

---
