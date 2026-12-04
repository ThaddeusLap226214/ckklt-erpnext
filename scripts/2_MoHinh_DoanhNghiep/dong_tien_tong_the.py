# -*- coding: utf-8 -*-
# Dòng tiền tổng thể của cấu hình chốt (vốn – vay – mua – bán – lương – khấu hao – hoàn vốn). Dùng mô hình mo_hinh_quy_mo.py.
# Chạy: python Project/scripts/dong_tien_tong_the.py  — in bảng markdown cho 09_DongTien_TongThe.md
import sys

import mo_hinh_quy_mo as m

TY_LE_VAY = 0.3        # vay 30% vốn ban đầu, thế chấp máy móc — Giả định 26/10 (vay 50% thì dòng tiền không đủ trả gốc)
NAM_VAY = 5            # vay trung hạn 5 năm, trả gốc đều cuối mỗi năm — Giả định
LAI_VAY = m.LAI_VAY    # 9,22%/năm trên dư nợ — VIB 09/2026 (07 [10])


def tr(x):
    return m.tr(x)


def mua_lai(k, y):
    return sum(g for _, g, n, _b in k['ts'] if n < m.NAM_DU_AN and y % n == 0 and y < m.NAM_DU_AN)


def bang_nam(k):
    von, vay = k['von_tong'], k['von_tong'] * TY_LE_VAY
    chu = von - vay
    goc = vay / NAM_VAY
    ts_tndn = m.THUE_TNDN if k['dt'] * 12 > 3e9 else 0.15
    rows, du_no, luy_ke = [], vay, -chu
    for y in range(1, m.NAM_DU_AN + 1):
        lai = du_no * LAI_VAY
        tra_goc = goc if y <= NAM_VAY else 0.0
        lntt = k['lntt'] * 12 - lai
        thue = max(0.0, lntt) * ts_tndn
        lnst = lntt - thue
        kh = k['kh'] * 12
        ml = mua_lai(k, y)
        thu_hoi = k['von']['vld'] + k['von']['quy_luong'] + k['von']['coc'] if y == m.NAM_DU_AN else 0.0
        cf = lnst + kh - tra_goc - ml + thu_hoi
        luy_ke += cf
        rows.append(dict(y=y, du_no=du_no, lai=lai, goc=tra_goc, lntt=lntt, thue=thue, lnst=lnst, kh=kh, ml=ml, thu_hoi=thu_hoi,
                         cf=cf, luy_ke=luy_ke))
        du_no -= tra_goc
    return chu, vay, rows


def npv(chu, rows, r):
    return -chu + sum(x['cf'] / (1 + r) ** x['y'] for x in rows)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    k = m.chay_chot()
    cp, sl = k['cp'], k['sl']
    print(f"# Kết quả chạy dong_tien_tong_the.py — cấu hình chốt {m.nhan_n(k['N'])}/ngày (cơ cấu {m.W6:.0%} 6N / {m.W2:.0%} {m.MAU_2}), {m.PA[k['pa']]['ten']}\n")
    print(f"Máy: {m.may_txt(k)} · người {k['tong_nguoi']} (trực tiếp {k['truc_tiep']}, gián tiếp {k['gian_tiep']}) · "
          f"vật tư {m.so(k['vt_tu'], 0)} đ/tủ · giá bình quân {m.so(k['gia'], 0)} đ/tủ\n")

    print('## A. Một tháng (chưa tính lãi vay)\n')
    ten = dict(vat_tu='Vật tư', nc_tt='Nhân công trực tiếp (lương + BH + ăn ca + tháng 13)', nc_gt='Nhân công gián tiếp',
               dien='Điện', gas='Gas', khau_hao='Khấu hao (không chi tiền trong tháng)', bao_tri='Bảo trì', thue='Thuê mặt bằng (xưởng + văn phòng + sân bãi 1.000 m²)',
               ban_hang='Bán hàng (xe, bảo hành, quảng cáo)', khac='Quản lý, nước')
    hang = [('Doanh thu', tr(k['dt']), m.so(k['dt'] / sl, 0))]
    hang += [(f'− {ten[x]}', tr(v), m.so(v / sl, 0)) for x, v in cp.items()]
    hang += [('= Lãi trước thuế (chưa trừ lãi vay)', tr(k['lntt']), m.so(k['lntt'] / sl, 0)),
             ('= Lãi sau thuế (chưa trừ lãi vay)', tr(k['lnst']), m.so(k['lnst'] / sl, 0)),
             ('Tiền từ hoạt động = lãi sau thuế + khấu hao', tr(k['lnst'] + k['kh']), '')]
    m.bang(['Khoản', 'tr/tháng', 'đ/tủ'], hang)
    print(f"Biên gộp {m.so(100 * (k['dt'] - m.gia_von(k)) / k['dt'], 1)}% · lãi sau thuế/doanh thu {m.so(100 * k['lnst'] / k['dt'], 1)}%\n")

    print('## B. Vốn ban đầu và nguồn vốn\n')
    ten_v = dict(may_tb='Máy, thiết bị, xe, cải tạo, xử lý nước thải', coc='Cọc thuê xưởng 3 tháng',
                 vld='Vốn lưu động vật tư (thép, vật tư khác, hàng dở, kho thành phẩm, công nợ khách − công nợ NCC)',
                 quy_luong='Quỹ lương + chi phí ứng trước (1 tháng)', lo_kd='Lỗ tháng chạy thử + 4 tháng khởi động')
    m.bang(['Khoản', 'tr'], [(ten_v[x], tr(v)) for x, v in k['von'].items()] + [('**Cộng**', tr(k['von_tong']))])
    chu, vay, rows = bang_nam(k)
    print(f"Nguồn: **chủ góp {tr(chu)} tr ({m.so(100 * (1 - TY_LE_VAY), 0)}%) · vay {tr(vay)} tr ({m.so(100 * TY_LE_VAY, 0)}%)**, "
          f"{NAM_VAY} năm, trả gốc đều {tr(vay / NAM_VAY)} tr/năm, lãi {m.so(100 * LAI_VAY, 2)}%/năm trên dư nợ\n")

    print('## C. Mười năm — dòng tiền của chủ (tr)\n')
    m.bang(['Năm', 'Dư nợ đầu năm', 'Lãi vay', 'Lãi trước thuế', 'Thuế TNDN', 'Lãi sau thuế', '+ Khấu hao', '− Trả gốc',
            '− Mua lại tài sản hết hạn', '+ Thu hồi vốn lưu động', '= Tiền về chủ', 'Lũy kế (từ −vốn chủ)'],
           [(x['y'], tr(x['du_no']), tr(x['lai']), tr(x['lntt']), tr(x['thue']), tr(x['lnst']), tr(x['kh']), tr(x['goc']),
             tr(x['ml']), tr(x['thu_hoi']), tr(x['cf']), tr(x['luy_ke'])) for x in rows])
    hv = next((x['y'] for x in rows if x['luy_ke'] >= 0), None)
    print(f"- Chủ hoàn vốn (lũy kế ≥ 0) ở năm: {hv if hv else 'chưa trong 10 năm'}")
    print(f"- NPV của chủ @5,9% (gửi tiết kiệm): {tr(npv(chu, rows, m.LAI_TIET_KIEM))} tr · @9,22%: {tr(npv(chu, rows, LAI_VAY))} tr")
    print(f"- Đối chiếu dự án (không vay, mô hình gốc): NPV @9,22% {tr(k['npv_vay'])} tr · hoàn vốn giản đơn {m.hv(k['hv_don'])} năm\n")

    print('## D. Độ nhạy (giữ cấu hình chốt, vay 50%)\n')
    hang = []
    for ten_b, kw in [('Gốc', {}), ('Giá bán −5%', dict(k_gia=0.95)), ('Giá bán −10%', dict(k_gia=0.90)),
                      ('Giá thép +10%', dict(k_thep=1.1)), ('Phút thao tác +20%', dict(kp=1.2))]:
        x = m.chay_chot(**kw)
        c, _, r = bang_nam(x)
        hv = next((z['y'] for z in r if z['luy_ke'] >= 0), None)
        hang.append((ten_b, tr(x['lnst']), tr(r[0]['lnst'] / 12), tr(r[0]['cf'] / 12), hv if hv else 'không', tr(npv(c, r, m.LAI_TIET_KIEM))))
    m.bang(['Biến', 'LNST/tháng chưa vay', 'LNST/tháng năm 1 (sau lãi vay)', 'Tiền về chủ/tháng năm 1', 'Chủ hoàn vốn (năm)',
            'NPV chủ @5,9%'], hang)


if __name__ == '__main__':
    main()
