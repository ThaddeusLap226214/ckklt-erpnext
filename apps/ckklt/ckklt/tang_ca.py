"""K6: tiền tăng ca chia cho 8 giờ làm bình thường (khớp bảng lương xưởng NS8).

Frappe HR lấy giờ chuẩn của ngày = giờ kết thúc ca - giờ bắt đầu ca = 9 giờ (ca 07:30-16:30 gồm 1 giờ nghỉ), nên đơn giá giờ ra thấp hơn
bảng lương xưởng (lương ngày chia 8). Ca vẫn giữ giờ thật; ở phiếu tăng ca (Overtime Slip) đặt lại giờ chuẩn mỗi dòng = 8.
Giả định G-K6-1: giờ làm bình thường 8 giờ/ngày (Bộ luật Lao động 2019 điều 105, theo hiểu biết, chưa mở văn bản).
"""

GIO_CHUAN_NGAY = 8


def dat_gio_chuan(doc, method=None):
    for dong in doc.get("overtime_details") or []:
        dong.standard_working_hours = GIO_CHUAN_NGAY
