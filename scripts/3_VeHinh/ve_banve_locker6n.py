import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon

GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
THU_MUC_RA = os.path.join(GOC, "TaiLieu_MRP_Locker", "02_SanPham")
TEN_FILE = "BanVe_LOCKER-6N_KhaiTrien"

T = 0.6
BD = 1.2          # bù chấn mỗi nếp 90° (xem 02_SanPham_LOCKER-6N.md mục 3)
KG_M2 = T / 1000 * 7850
W, D, H_THAN, H_CHAN = 378, 450, 1815, 15

# Kích thước phôi phẳng (mm)
HONG = (450 + 30 + 15 - 2 * BD, H_THAN)
LUNG = (376.8 + 20 + 20 - 2 * BD, H_THAN)
KHAY = (376 + 18 + 18 - 2 * BD, 449 + 20 + 20 + 10 - 3 * BD)
CANH = (350 + 15 + 15 - 2 * BD, 298 + 15 + 15 - 2 * BD)

plt.rcParams["svg.fonttype"] = "none"
plt.rcParams["font.family"] = "DejaVu Sans"

fig = plt.figure(figsize=(46.8, 33.1))
ax = fig.add_axes([0.01, 0.01, 0.98, 0.98])
ax.set_aspect("equal")
ax.axis("off")

NET = dict(color="black", lw=1.4)
CHAN = dict(color="#c0392b", lw=1.1, ls=(0, (8, 5)))
DIM = dict(color="#1f4e9c", lw=0.7)


def rect(x, y, w, h, **kw):
    ax.add_patch(Rectangle((x, y), w, h, fill=False, **{**NET, **kw}))


def line(x1, y1, x2, y2, **kw):
    ax.plot([x1, x2], [y1, y2], **kw)


def lo_tron(x, y, d):
    ax.add_patch(Circle((x, y), d / 2, fill=False, color="black", lw=0.9))


def chu(x, y, s, size=11, **kw):
    ax.text(x, y, s, fontsize=size, **kw)


def kt(x1, y1, x2, y2, lech, nhan, size=10):
    # đường kích thước song song đoạn (x1,y1)-(x2,y2), lệch ra ngoài một khoảng "lech"
    if y1 == y2:
        yy = y1 + lech
        line(x1, y1, x1, yy, **DIM); line(x2, y2, x2, yy, **DIM)
        ax.annotate("", (x1, yy), (x2, yy), arrowprops=dict(arrowstyle="<->", color=DIM["color"], lw=0.7))
        chu((x1 + x2) / 2, yy + 8, nhan, size, ha="center", va="bottom", color=DIM["color"])
    else:
        xx = x1 + lech
        line(x1, y1, xx, y1, **DIM); line(x2, y2, xx, y2, **DIM)
        ax.annotate("", (xx, y1), (xx, y2), arrowprops=dict(arrowstyle="<->", color=DIM["color"], lw=0.7))
        chu(xx - 8, (y1 + y2) / 2, nhan, size, ha="right", va="center", rotation=90, color=DIM["color"])


def phoi_co_goc(x0, y0, w, h, khoet):
    # khoet: danh sách (x, y, w, h) tương đối phần cắt bỏ ở góc; vẽ chu vi bằng đa giác đơn giản
    rect(x0, y0, w, h, color="#bbbbbb", lw=0.6, ls=":")
    for (a, b, c, d) in khoet:
        ax.add_patch(Rectangle((x0 + a, y0 + b), c, d, facecolor="white", edgecolor="black", lw=1.0, hatch="//"))


# ---------- 1. Hình chiếu tổng thể ----------
X0, Y0 = 150, 1150
chu(X0, Y0 + 1990, "1. HÌNH CHIẾU TỔNG THỂ (mm)", 16, weight="bold")
rect(X0, Y0 + H_CHAN, W, H_THAN)
for cx in (X0 + 25, X0 + W - 45):
    rect(cx, Y0, 20, H_CHAN, lw=1.0)
buoc = (H_THAN - 1.2) / 6
for i in range(6):
    yb = Y0 + H_CHAN + 0.6 + i * buoc + (buoc - 298) / 2
    rect(X0 + 14, yb, 350, 298, lw=1.0)
    rect(X0 + W - 14 - 35 - 11, yb + 149 - 41, 22, 82, lw=0.8)
    for k in range(6):
        line(X0 + 159, yb + 215 + k * 10, X0 + 219, yb + 215 + k * 10, color="black", lw=0.8)
    ax.add_patch(Rectangle((X0 + 150, yb + 120), 80, 25, fill=False, ec="gray", lw=0.6, ls=":"))
chu(X0 + W / 2, Y0 - 60, "MẶT TRƯỚC", 13, ha="center", weight="bold")
kt(X0, Y0, X0 + W, Y0, -35, "378")
kt(X0 + W, Y0, X0 + W, Y0 + H_THAN + H_CHAN, 70, "1830 (gồm chân 15)")
kt(X0, Y0 + H_CHAN + 0.6 + 5 * buoc + (buoc - 298) / 2, X0, Y0 + H_CHAN + 0.6 + 5 * buoc + (buoc + 298) / 2, -25, "cánh 298")
kt(X0 + 14, Y0 + H_THAN + H_CHAN, X0 + 364, Y0 + H_THAN + H_CHAN, 30, "cánh 350")
chu(X0 + 20, Y0 + 1895, "Bản lề âm: bên TRÁI (2 cái/cánh)   ·   khóa tay nắm: bên PHẢI", 10)

XS = X0 + W + 300
rect(XS, Y0 + H_CHAN, D, H_THAN)
for cx in (XS + 25, XS + D - 45):
    rect(cx, Y0, 20, H_CHAN, lw=1.0)
line(XS + 30, Y0 + H_CHAN, XS + 30, Y0 + H_CHAN + H_THAN, **CHAN)
for i in range(1, 6):
    yv = Y0 + H_CHAN + 0.6 + i * buoc
    line(XS, yv, XS + D, yv, color="gray", lw=0.6, ls=":")
chu(XS + D / 2, Y0 - 60, "MẶT BÊN (trái)", 13, ha="center", weight="bold")
kt(XS, Y0, XS + D, Y0, -35, "450")
kt(XS + D, Y0 + H_CHAN, XS + D, Y0 + H_CHAN + buoc, 40, "bước khoang 302,4")
chu(XS + 5, Y0 + 1895, "nét chấm: vị trí 5 vách ngăn (ẩn)", 10, color="gray")

# ---------- 2. Khai triển ----------
XK = XS + D + 300
chu(XK, Y0 + 1990, "2. KHAI TRIỂN PHÔI PHẲNG — thép tấm SPCC 0,6 mm (nét liền: cạnh cắt · nét đứt đỏ: đường chấn 90° · gạch chéo: phần đột bỏ)", 16, weight="bold")

# H01 Hông ×2
hx, hy = XK, Y0
w, h = HONG
rect(hx, hy, w, h)
for xb in (449.4, 449.4 + 28.8):
    line(hx + xb, hy, hx + xb, hy + h, **CHAN)
for (a, b) in ((100, 150), (350, 150), (100, h - 150), (350, h - 150)):
    lo_tron(hx + a, hy + b, 7)
chu(hx + w / 2, hy - 60, "H01 HÔNG ×2 (trái/phải đối xứng)", 13, ha="center", weight="bold")
kt(hx, hy, hx + w, hy, -30, f"{w:.1f}".replace(".", ","))
kt(hx, hy, hx + 449.4, hy, -100, "449,4")
kt(hx + w, hy, hx + w, hy + h, 50, "1815")
chu(hx + 455, hy + h / 2, "trụ cửa: 30 + hồi 15", 9, rotation=90, va="center", color="#c0392b")
chu(hx + 110, hy + 170, "4 lỗ Ø7 ghép tủ", 9)

# L01 Lưng ×1
lx = hx + w + 230
w, h = LUNG
rect(lx, hy, w, h)
for xb in (19.4, w - 19.4):
    line(lx + xb, hy, lx + xb, hy + h, **CHAN)
for a in (w / 2 - 100, w / 2 + 100):
    lo_tron(lx + a, hy + h - 150, 8)
chu(lx + w / 2, hy - 60, "L01 LƯNG ×1", 13, ha="center", weight="bold")
kt(lx, hy, lx + w, hy, -30, f"{w:.1f}".replace(".", ","))
kt(lx + w, hy, lx + w, hy + h, 50, "1815")
chu(lx + w / 2, hy + h - 190, "2 lỗ Ø8 bắt tường", 9, ha="center")

# Khay N01 / V01 / D01 ×7
kx = lx + w + 230
ky = hy + 1300
w, h = KHAY
khoet = [(0, 0, 18, 20), (w - 18, 0, 18, 20), (0, 451.2, 46.8, h - 451.2), (w - 46.8, 451.2, 46.8, h - 451.2)]
phoi_co_goc(kx, ky, w, h, khoet)
poly = [(18, 0), (w - 18, 0), (w - 18, 20), (w, 20), (w, 451.2), (w - 46.8, 451.2), (w - 46.8, h), (46.8, h), (46.8, 451.2), (0, 451.2), (0, 20), (18, 20)]
ax.add_patch(Polygon([(kx + a, ky + b) for a, b in poly], closed=True, fill=False, **NET))
for xb in (17.4, w - 17.4):
    line(kx + xb, ky + 19.4, kx + xb, ky + 467.2, **CHAN)
for yb in (19.4, 467.2):
    line(kx + 17.4, ky + yb, kx + w - 17.4, ky + yb, **CHAN)
line(kx + 46.8, ky + 486.0, kx + w - 46.8, ky + 486.0, **CHAN)
for (a, b) in ((57.4, 59.4), (w - 57.4, 59.4), (57.4, 427.2), (w - 57.4, 427.2)):
    lo_tron(kx + a, ky + b, 7)
chu(kx + w / 2, ky - 60, "N01 NÓC ×1 · V01 VÁCH ×5 · D01 ĐÁY ×1 (chung phôi)", 13, ha="center", weight="bold")
kt(kx, ky, kx + w, ky, -30, f"{w:.1f}".replace(".", ","))
kt(kx + w, ky, kx + w, ky + h, 50, f"{h:.1f}".replace(".", ","))
chu(kx + w / 2, ky + 240, "4 lỗ Ø7 chân: CHỈ có ở D01", 9, ha="center")
chu(kx + w / 2, ky + 505, "mép trước 20 + hồi 10 (ray ngang khung cửa)", 9, ha="center")

# C01 Cánh ×6
cx, cy = kx, hy + 250
w, h = CANH
f = 14.4
phoi_co_goc(cx, cy, w, h, [(0, 0, f, f), (w - f, 0, f, f), (0, h - f, f, f), (w - f, h - f, f, f)])
poly = [(f, 0), (w - f, 0), (w - f, f), (w, f), (w, h - f), (w - f, h - f), (w - f, h), (f, h), (f, h - f), (0, h - f), (0, f), (f, f)]
ax.add_patch(Polygon([(cx + a, cy + b) for a, b in poly], closed=True, fill=False, **NET))
for xb in (f, w - f):
    line(cx + xb, cy + f, cx + xb, cy + h - f, **CHAN)
for yb in (f, h - f):
    line(cx + f, cy + yb, cx + w - f, cy + yb, **CHAN)
ax.add_patch(Rectangle((cx + w - f - 35 - 11, cy + h / 2 - 41), 22, 82, fill=False, ec="black", lw=1.0, hatch="//"))
for k in range(6):
    ax.add_patch(Rectangle((cx + w / 2 - 30, cy + 215 + k * 10), 60, 5, fill=False, ec="black", lw=0.8))
for yb in (54.4, 84.4, h - 84.4, h - 54.4):
    lo_tron(cx + 7.2, cy + yb, 4.2)
for yb in (60, 90):
    lo_tron(cx + w - f - 16, cy + yb, 4.2)
chu(cx + w / 2, cy - 60, "C01 CÁNH ×6 (nhìn từ mặt ngoài)", 13, ha="center", weight="bold")
kt(cx, cy, cx + w, cy, -30, f"{w:.1f}".replace(".", ","))
kt(cx + w, cy, cx + w, cy + h, 50, f"{h:.1f}".replace(".", ","))
chu(cx + w - 60, cy + h / 2 + 50, "lỗ khóa 22×82", 9, ha="center")
chu(cx + w / 2, cy + 285, "6 khe gió 60×5", 9, ha="center")
chu(cx + 20, cy + 110, "4 lỗ Ø4,2\nđinh tán bản lề", 8)
chu(cx + w - 130, cy + 30, "2 lỗ Ø4,2 tai khóa", 8)

# ---------- 4. Mặt cắt ngang A-A qua một khoang (nhìn từ trên xuống, phóng 1,5 lần) ----------
M, AX, AY = 1.5, 3700, 1950
P = lambda x, y: (AX + x * M, AY + (y + 60) * M)


def net(pts, **kw):
    xs, ys = zip(*[P(*p) for p in pts])
    ax.plot(xs, ys, **{**dict(color="black", lw=2.0), **kw})


chu(AX - 100, AY + 560 * M, "4. MẶT CẮT NGANG A-A qua 1 khoang (nhìn từ trên, phóng 1,5 lần so với hình 1)", 14, weight="bold")
net([(30, 15), (30, 0), (0, 0), (0, 450)])
net([(348, 15), (348, 0), (378, 0), (378, 450)])
net([(1, 430), (1, 449.4), (377, 449.4), (377, 430)], color="#1e8449")
net([(31, 0), (347, 0)], color="#ca6f1e", ls="--", lw=1.4)
net([(14, -2), (14, -17), (364, -17), (364, -2)], color="#7d3c98")
ax.add_patch(Circle(P(18, -6), 5, color="black"))
ax.add_patch(Rectangle(P(318, -26), 22 * M, 18 * M, color="#7d3c98"))
net([(330, -2), (330, 6), (345, 6)], lw=2.5)
kt(*P(0, -17), *P(378, -17), -75, "378")
kt(*P(30, 15), *P(348, 15), 70, "lòng cửa 318")
kt(*P(378, 0), *P(378, 450), 60, "450")
for (x, y, s, ha) in (
    (0, 250, "H01 hông trái", "right"), (378, 250, "H01 hông phải", "left"),
    (189, 470, "L01 lưng (mép gấp 20 áp vào hông → hàn điểm)", "center"),
    (189, 28, "ray trước của vách/nóc/đáy (khuất dưới)", "center"),
    (189, -32, "C01 cánh 350, mép gấp 15, trùm 16 mm lên trụ mỗi bên", "center"),
    (-10, -12, "trục bản lề âm", "right"),
    (390, -12, "khóa: lưỡi cam quay ra sau trụ phải", "left"),
    (40, 120, "trụ cửa = mép hông gấp 30 + hồi 15", "left"),
):
    xx, yy = P(x, y)
    chu(xx + (-12 if ha == "right" else 12 if ha == "left" else 0), yy, s, 10, ha=ha, va="center")

# ---------- 3. Xếp phôi trên tấm 1220 × 2440 (tỉ lệ 1/2 so với hình trên) ----------
S = 0.5
NX, NY = 150, 80
chu(NX, NY + 730, "3. XẾP PHÔI CHO 1 TỦ TRÊN 2 TẤM 1220 × 2440 — vẽ tỉ lệ 1/2 so với các hình trên; cắt bằng máy cắt tấm (đường cắt thẳng suốt)", 16, weight="bold")
mau = {"H": "#d6eaf8", "L": "#d5f5e3", "K": "#fdebd0", "C": "#f5eef8", "P": "#e5e5e5"}


def manh(x0, y0, x, y, w, h, loai, nhan):
    ax.add_patch(Rectangle((x0 + x * S, y0 + y * S), w * S, h * S, facecolor=mau[loai], edgecolor="black", lw=0.8))
    chu(x0 + (x + w / 2) * S, y0 + (y + h / 2) * S, nhan, 9, ha="center", va="center")


hw, kw_, kh, lw_ = HONG[0], KHAY[0], KHAY[1], LUNG[0]
cw, ch = CANH
for idx, (ox, ten) in enumerate(((NX, "TẤM A"), (NX + 2440 * S + 120, "TẤM B"))):
    oy = NY + 60
    ax.add_patch(Rectangle((ox, oy), 2440 * S, 1220 * S, fill=False, ec="black", lw=1.6))
    chu(ox, oy + 1220 * S + 15, ten + " (1220 × 2440)", 12, weight="bold")
    if idx == 0:
        for j in range(2):
            manh(ox, oy, 0, j * hw, 1815, hw, "H", "H01 hông")
            manh(ox, oy, 1815, j * hw, kh, kw_, "K", "khay")
        manh(ox, oy, 0, 2 * hw, 2440, 1220 - 2 * hw, "P", f"phế liệu {1220 - 2 * hw:.1f} × 2440".replace(".", ","))
    else:
        manh(ox, oy, 0, 0, 1815, lw_, "L", "L01 lưng")
        manh(ox, oy, 1815, 0, kh, kw_, "K", "khay")
        for j in range(4):
            manh(ox, oy, j * kh, lw_, kh, kw_, "K", "khay")
        manh(ox, oy, 4 * kh, lw_, ch, cw, "C", "cánh")
        for j in range(7):
            manh(ox, oy, j * ch, lw_ + kw_, ch, cw, "C", "cánh" if j < 5 else "cánh dư")
chu(NX, NY + 20, "Tấm A: 2 hông + 2 khay · Tấm B: 1 lưng + 5 khay + 8 cánh (dùng 6, dư 2) → đủ 1 tủ: 2 hông, 1 lưng, 7 khay, 6 cánh", 11)

# ---------- Khung tên ----------
TX, TY = 3550, 80
rect(TX, TY, 1400, 560, lw=1.6)
dong = [
    ("Bản vẽ: LOCKER-6N — tủ locker 1 khoang 6 ngăn, hình chiếu tổng thể + khai triển phôi + xếp phôi", 13, "bold"),
    ("Kích thước tổng: W378 × D450 × H1830 mm · thép tấm cán nguội SPCC 0,6 mm · sơn tĩnh điện ghi sáng", 11, "normal"),
    ("Đơn vị: mm · bù chấn 1,2 mm/nếp 90° (R trong ≈ 1,0; K = 0,44) · dung sai chung ±0,5 (giả định)", 11, "normal"),
    ("Nhóm tự vẽ, dựa trên kích thước công khai Hòa Phát TU986 — KHÔNG phải bản vẽ của hãng.", 12, "bold"),
    ("Kích thước chi tiết bên trong, lỗ, bản lề, khóa: giả định của nhóm (xem 02_SanPham_LOCKER-6N.md).", 11, "normal"),
    ("Sinh bởi scripts/ve_banve_locker6n.py · CKKLT (tên hư cấu) · đồ án Cơ sở Hệ thống thông tin · 19/10/2026", 10, "normal"),
]
for i, (s, size, wgt) in enumerate(dong):
    chu(TX + 25, TY + 510 - i * 85, s, size, weight=wgt)

ax.set_xlim(0, 5000)
ax.set_ylim(0, 3250)

os.makedirs(THU_MUC_RA, exist_ok=True)
duong_svg = os.path.join(THU_MUC_RA, TEN_FILE + ".svg")
duong_png = os.path.join(THU_MUC_RA, TEN_FILE + ".png")
fig.savefig(duong_svg)
fig.savefig(duong_png, dpi=60)

# ---------- In bảng khối lượng để đối chiếu với file .md ----------
lo = lambda d: 3.14159 * d * d / 4
dien_tich = {
    "H01": HONG[0] * HONG[1] - 4 * lo(7),
    "L01": LUNG[0] * LUNG[1] - 2 * lo(8),
    "N01/V01": KHAY[0] * KHAY[1] - 2 * 18 * 20 - 2 * 46.8 * (KHAY[1] - 451.2),
    "D01": KHAY[0] * KHAY[1] - 2 * 18 * 20 - 2 * 46.8 * (KHAY[1] - 451.2) - 4 * lo(7),
    "C01": CANH[0] * CANH[1] - 4 * 14.4 ** 2 - 22 * 82 - 6 * 60 * 5 - 6 * lo(4.2),
}
so_luong = {"H01": 2, "L01": 1, "N01/V01": 6, "D01": 1, "C01": 6}
tong = 0
print(f"{'Chi tiết':10}{'phôi (mm)':>22}{'m²/cái':>10}{'kg/cái':>9}{'SL':>4}{'kg':>9}")
phoi = {"H01": HONG, "L01": LUNG, "N01/V01": KHAY, "D01": KHAY, "C01": CANH}
for k, a in dien_tich.items():
    m2 = a / 1e6
    kg = m2 * KG_M2 * so_luong[k]
    tong += kg
    print(f"{k:10}{phoi[k][0]:>10.1f} x {phoi[k][1]:<9.1f}{m2:>10.4f}{m2 * KG_M2:>9.3f}{so_luong[k]:>4}{kg:>9.2f}")
tam = 1.22 * 2.44 * KG_M2
print(f"Tổng thép tinh (net) / tủ: {tong:.2f} kg")
print(f"Thép mua / tủ: 2 tấm × {tam:.2f} = {2 * tam:.2f} kg")
print(f"Hao hụt = ({2 * tam:.2f} - {tong:.2f}) / {2 * tam:.2f} = {(2 * tam - tong) / (2 * tam) * 100:.1f}%  ·  hệ số định mức = {2 * tam / tong:.3f}")
dt_son = sum(dien_tich[k] * so_luong[k] for k in dien_tich) / 1e6 * 2
print(f"Diện tích sơn 2 mặt: {dt_son:.2f} m² → bột ở 8 m²/kg: {dt_son / 8:.2f} kg")
print("Đã ghi:", duong_svg)
print("Đã ghi:", duong_png)
