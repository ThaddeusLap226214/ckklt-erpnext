"""Ghép bộ slide trang chính: 9 slide cũ + 3 lượt NotebookLM, dán hình / ảnh vào khung, thêm lời nói vào ghi chú.

    python -X utf8 ghep_slide.py
Ra: CKKLT_CuoiKy_TrangChinh.pptx (cùng thư mục). Mỗi slide là một ảnh (như bản NotebookLM xuất).
"""

import io
import json
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation

GOC = Path(__file__).resolve().parent
MON = GOC.parents[3]                      # thư mục môn (chứa _luu-tru)
RA_NB = GOC / "notebooklm-ra"
HINH = GOC / "hinh"
ANH_KT = MON / "_luu-tru" / "kiem-giao-dien" / "anh"
ANH_BC = GOC.parent / "bao-cao-cuoi-ky" / "anh"
CU = GOC.parent / "CKKLT_TrinhBay_27-10_CoChuThich.pptx"
DICH = GOC / "CKKLT_CuoiKy_TrangChinh.pptx"
PHONG = 2                                  # phóng ảnh slide gốc 1344x756 lên gấp 2 trước khi dán

# lượt, số slide trong lượt → (số slide thật, hình dán)
LUOT = {
    1: {"so_dau": 10, "dan": {1: "H01", 2: "H02", 3: "H03", 4: "H04", 5: "H05", 6: "H06", 7: "H07", 8: "H08",
                              12: "H09", 13: "H10", 14: "H11", 15: "H12", 16: "H13", 17: "H14"}},
    2: {"so_dau": 27, "dan": {1: "H15", 2: "H16", 3: "H17", 5: "H18", 6: "H19", 7: "H20", 8: "H21", 10: "H22",
                              11: "H23", 13: "H24", 14: "H25", 16: "H26", 18: "H27", 19: "H28"}},
    3: {"so_dau": 47, "dan": {3: ANH_KT / "1-lai.png", 4: ANH_BC / "2-bi-chan.png", 5: ANH_KT / "3-don-ban.png",
                              6: ANH_KT / "B-MFG-PP-2026-00047-quandoc.png", 7: ANH_KT / "B-MFG-WO-2026-00046-totruong.png",
                              8: ANH_KT / "B-DH-26-1210-01-ketoan.png", 9: ANH_BC / "B-tang-ca-bi-chan.png",
                              10: ANH_BC / "3-lai-don.png", 11: ANH_BC / "4-misa-2-dong.png", 12: ANH_BC / "B-tong-ket-quy.png"}},
}
LUOT[6] = {"so_dau": 0, "dan": {i + 1: ANH_KT / f for i, f in enumerate([
    "B-SAL-QTN-2026-00011-kinhdoanh.png", "B-MAT-MR-2026-00005-kho.png", "B-MAT-PRE-2026-00015-kho.png",
    "B-ACC-PINV-2026-00011-ketoan.png", "B-MAT-STE-2026-00061-kho.png", "B-MAT-DN-2026-00014-kho.png",
    "B-ACC-PAY-2026-00008-ketoan.png", "B-PROJ-0016-ketoan.png", "B-ACC-ASR-2026-00001-quandoc.png", "4-misa-0-dong.png"])}}
DAY_DU = GOC / "CKKLT_CuoiKy_DayDu_CoPhuLuc.pptx"
# khung slide 11 (H02) bị thẻ "67" đè góc nên dò không ra: lấy theo slide 16 (cùng bố cục), giữ lại thẻ 67
KHUNG_TAY = {(1, 2): {"x": 0.3876, "y": 0.2606, "w": 0.5618, "h": 0.6429}}
GIU_LAI = {(1, 2): (0.812, 0.685, 0.962, 0.93)}
# nhãn "Kim" gắn nhầm ở slide 59–62
CHE = {(3, 13): (0.93, 0.0, 1.0, 0.085), (3, 14): (0.93, 0.0, 1.0, 0.085),
       (3, 15): (0.93, 0.0, 1.0, 0.085), (3, 16): (0.93, 0.0, 1.0, 0.085)}
PHAN_LUOT1 = [(10, 19, "5. Phân rã và chọn trọng tâm"), (20, 26, "6. Quy trình nghiệp vụ và tin học hóa")]


SO_DO = GOC.parents[1] / "tham-khao" / "frappe" / "hinh"
CHEN = {
    27: [("27a", SO_DO / "Frappe_1_TongThe_2x.png",
          "[Lập] Sơ đồ 1 là bản đầy đủ của slide trước: tổng thể Frappe. Khối giữa \"Nhiều khách thuê\" là bench, tức một bộ cài. "
          "Trong bench, thư mục apps là mã dùng chung: frappe màu đỏ, erpnext màu tím, app tự viết màu xanh; thư mục sites là dữ liệu riêng "
          "của từng site, màu cam. Hàng dưới là dịch vụ nền: MariaDB, Redis, nginx. Ở CKKLT chỉ có một site ckklt.localhost với bốn app "
          "frappe, erpnext, hrms và ckklt. Nhóm không sửa mã gốc, vì bản cập nhật ERPNext sẽ ghi đè; mọi phần thêm nằm trong app ckklt."),
         ("27b", SO_DO / "Frappe_2_Framework_2x.png",
          "[Lập] Sơ đồ 2 là Frappe khi vận hành, đọc theo đường đi của một yêu cầu từ trái sang phải. Trình duyệt gửi yêu cầu tới nginx, "
          "cổng vào trả thẳng tệp tĩnh và chuyển phần còn lại cho máy chủ ứng dụng Gunicorn. Gunicorn chạy mã Python của mọi app; lõi của nó "
          "là bộ máy DocType, đọc định nghĩa DocType, kiểm tra rồi ghi vào MariaDB, mỗi site một cơ sở dữ liệu. Redis là bộ đệm và hàng đợi, "
          "dữ liệu tạm, mất không ảnh hưởng dữ liệu nghiệp vụ. Worker và scheduler chạy việc nặng và việc định kỳ, ví dụ nạp tài liệu cho "
          "trợ lý tra cứu chạy nền. Tệp đính kèm như bản vẽ nằm trong kho tệp của site.")],
    29: [("29a", SO_DO / "Frappe_3_DocType_2x.png",
          "[Lập] Sơ đồ 3 là chi tiết của một DocType. Ô tím trên cùng là định nghĩa, gồm 8 thẻ: trường, quyền, cách đặt tên, thiết lập, "
          "hành động, liên kết, trạng thái và trang web. Từ định nghĩa, Frappe ghép thành bản mô tả hoàn chỉnh gọi là Meta, rồi từ Meta sinh "
          "ra biểu mẫu và danh sách, REST API và báo cáo. Ô cam ở giữa là lớp Document, chỗ đọc ghi dữ liệu và chạy các hàm kiểm tra khi lưu; "
          "ô bên phải là bảng thật trong cơ sở dữ liệu. Ví dụ trên hình là đơn mua: bảng tabPurchase Order và bảng con tabPurchase Order Item. "
          "Vì vậy khi nghiệp vụ đổi, chỉ cần sửa định nghĩa DocType; bảng, biểu mẫu, API được cập nhật theo.")],
}


def slide_so_do(anh_p, ma):
    nen = Image.new("RGB", (2752, 1548), "white")
    a = Image.open(anh_p).convert("RGB")
    bw, bh = 2752 - 120, 1548 - 150
    r = min(bw / a.width, bh / a.height)
    a = a.resize((int(a.width * r), int(a.height * r)), Image.LANCZOS)
    nen.paste(a, ((2752 - a.width) // 2, 40 + (bh - a.height) // 2))
    ve = ImageDraw.Draw(nen)
    ve.text((int(0.025 * 2752), int(0.952 * 1548)), "7. Dữ liệu tập trung", font=font(int(0.015 * 1548)), fill="#5b6472", anchor="lm")
    ve.text((int(0.955 * 2752), int(0.952 * 1548)), ma, font=font(int(0.016 * 1548)), fill="#5b6472", anchor="mm")
    b = io.BytesIO()
    nen.save(b, "JPEG", quality=92)
    return b.getvalue()


def doc_loi_noi():
    t = (GOC / "LoiNoi_Slide_CuoiKy.md").read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r"^### Slide (\d+) — (.+?)\n(.*?)(?=^### |^## |\Z)", t, re.S | re.M):
        so, tieu_de, than = int(m.group(1)), m.group(2).strip(), m.group(3).strip()
        than = re.sub(r"\*\*(.+?)\*\*", r"\1", than)
        nguoi = tieu_de.split("·")[-1].strip() if "·" in tieu_de else ""
        out[so] = (f"[{nguoi}] " if nguoi else "") + than
    return out


def font(co, dam=False):
    ten = "segoeuib.ttf" if dam else "segoeui.ttf"
    return ImageFont.truetype(str(Path("C:/Windows/Fonts") / ten), co)


def dan_vao_khung(nen, anh, k):
    W, H = nen.size
    x0, y0 = int(k["x"] * W), int(k["y"] * H)
    x1, y1 = int((k["x"] + k["w"]) * W), int((k["y"] + k["h"]) * H)
    le = int(0.006 * W)
    ImageDraw.Draw(nen).rounded_rectangle([x0 + 3, y0 + 3, x1 - 3, y1 - 3], radius=12, fill="white")
    bw, bh = x1 - x0 - 2 * le, y1 - y0 - 2 * le
    r = min(bw / anh.width, bh / anh.height)
    a = anh.convert("RGB").resize((int(anh.width * r), int(anh.height * r)), Image.LANCZOS)
    nen.paste(a, (x0 + le + (bw - a.width) // 2, y0 + le + (bh - a.height) // 2))


def xu_ly_luot(n):
    pres = Presentation(RA_NB / f"luot-{n}.pptx")
    tep_khung = RA_NB / f"khung-luot-{n}.json"
    khung = json.loads(tep_khung.read_text(encoding="utf-8")) if tep_khung.exists() else {}
    if n == 2:
        khung.update(json.loads((RA_NB / "k18.json").read_text(encoding="utf-8")))
    cfg = LUOT.get(n, {"so_dau": 0, "dan": {}})
    ket = []
    for i, sl in enumerate(pres.slides, 1):
        blob = next(sh.image.blob for sh in sl.shapes if sh.shape_type == 13)
        goc = Image.open(io.BytesIO(blob)).convert("RGB")
        nen = goc.resize((goc.width * PHONG, goc.height * PHONG), Image.LANCZOS)
        W, H = nen.size
        so = cfg["so_dau"] + i - 1
        if i in cfg["dan"]:
            k = KHUNG_TAY.get((n, i)) or khung.get(f"{i:02d}")
            if not k:
                raise SystemExit(f"Thiếu khung: lượt {n} slide {i}")
            nguon = cfg["dan"][i]
            p = nguon if isinstance(nguon, Path) else HINH / f"{nguon}.png"
            dan_vao_khung(nen, Image.open(p), k)
            if (n, i) in GIU_LAI:
                a, b, c, d = GIU_LAI[(n, i)]
                vung = goc.crop((int(a * goc.width), int(b * goc.height), int(c * goc.width), int(d * goc.height)))
                vung = vung.resize((vung.width * PHONG, vung.height * PHONG), Image.LANCZOS)
                nen.paste(vung, (int(a * W), int(b * H)))
        if (n, i) in CHE:
            a, b, c, d = CHE[(n, i)]
            mau = nen.getpixel((int(a * W) - 4, int((b + d) / 2 * H)))
            ImageDraw.Draw(nen).rectangle([int(a * W), int(b * H), int(c * W), int(d * H)], fill=mau)
        if n == 1:
            ve = ImageDraw.Draw(nen)
            ve.text((int(0.955 * W), int(0.952 * H)), str(so), font=font(int(0.016 * H)), fill="#5b6472", anchor="mm")
            ten_phan = next(t for a, b, t in PHAN_LUOT1 if a <= so <= b)
            ve.text((int(0.025 * W), int(0.952 * H)), ten_phan, font=font(int(0.015 * H)), fill="#5b6472", anchor="lm")
        ket.append((so, nen))
    return ket


def main():
    cu = Presentation(CU)
    moi = Presentation()
    moi.slide_width, moi.slide_height = cu.slide_width, cu.slide_height
    trang = moi.slide_layouts[6]
    loi_noi = doc_loi_noi()
    TAM = GOC / "notebooklm-ra" / "_ghep"
    TAM.mkdir(exist_ok=True)

    def them(anh_bytes, ghi_chu):
        s = moi.slides.add_slide(trang)
        s.shapes.add_picture(io.BytesIO(anh_bytes), 0, 0, moi.slide_width, moi.slide_height)
        if ghi_chu:
            s.notes_slide.notes_text_frame.text = ghi_chu

    SW, SH = cu.slide_width, cu.slide_height
    for sl in cu.slides:
        # giữ đúng vị trí, tỉ lệ ảnh như bản gốc (slide 9: sơ đồ 2,05:1 đặt chừa lề trên), không kéo dãn
        nen = Image.new("RGB", (2752, 1548), "white")
        for sh in sl.shapes:
            if sh.shape_type != 13:
                continue
            a = Image.open(io.BytesIO(sh.image.blob)).convert("RGB")
            x, y = round(sh.left / SW * nen.width), round(sh.top / SH * nen.height)
            w, h = round(sh.width / SW * nen.width), round(sh.height / SH * nen.height)
            nen.paste(a.resize((w, h), Image.LANCZOS), (x, y))
        b = io.BytesIO()
        nen.save(b, "JPEG", quality=92)
        ghi = sl.notes_slide.notes_text_frame.text if sl.has_notes_slide else ""
        them(b.getvalue(), ghi)
    for n in (1, 2, 3):
        for so, nen in xu_ly_luot(n):
            b = io.BytesIO()
            nen.save(b, "JPEG", quality=92)
            nen.resize((nen.width // 4, nen.height // 4)).save(TAM / f"{so:02d}.png")
            them(b.getvalue(), loi_noi.get(so, ""))
            for ma, anh_p, ghi in CHEN.get(so, []):
                slide_moi = slide_so_do(anh_p, ma)
                Image.open(io.BytesIO(slide_moi)).resize((688, 387)).save(TAM / f"{ma}.png")
                them(slide_moi, ghi)
    moi.save(DICH)
    if all((RA_NB / f"luot-{n}.pptx").exists() for n in (4, 5, 6)):
        ghi_pl = json.loads((RA_NB / "ghi_chu_phu_luc.json").read_text(encoding="utf-8"))
        so_pl = 0
        for n in (4, 5, 6):
            for _, nen in xu_ly_luot(n):
                so_pl += 1
                b = io.BytesIO()
                nen.save(b, "JPEG", quality=92)
                them(b.getvalue(), ghi_pl.get(f"PL-{so_pl:02d}", ""))
        moi.save(DAY_DU)
        print("Đã ghép bản có phụ lục:", len(moi.slides), "slide →", DAY_DU.name)
    print("Đã ghép", len(moi.slides), "slide →", DICH.name, "· thiếu lời nói:",
          [s for s in range(10, 63) if s not in loi_noi])


if __name__ == "__main__":
    main()
