# -*- coding: utf-8 -*-
# Giám đốc nhìn doanh nghiệp: nguồn lực, tiền đang giữ / đang nợ, khoản bỏ ra lúc đầu, thu chi hằng tháng.
# Dùng mô hình mo_hinh_quy_mo.py, phiên bản đề xuất đóng băng (giá bán 85% niêm yết). Chạy: python Project/scripts/giam_doc_nhin_dn.py
import sys

import mo_hinh_quy_mo as m

K_GIA = 1.0                 # giá theo m.TY_LE_GIA_BAN (6N 88%, mẫu khác 85% niêm yết Hòa Phát)
NAM_HOAT_DONG = 4           # đã chạy 4 năm, đang ở năm thứ 5 — Giả định
TY_LE_VAY = 0.3             # lúc đầu vay 30% vốn, 5 năm, trả gốc đều — Giả định (vay 50% thì dòng tiền không đủ trả gốc)
TIEN_MAT = 0.5e9            # tiền mặt + tài khoản giám đốc giữ ~ 1 tháng chi lương và chi phí — Giả định


def tr(x):
    return m.tr(x)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    k = m.chay_chot(k_gia=K_GIA)
    cp, sl, ngay = k['cp'], k['sl'], m.NGAY_THANG
    dt_ngay = k['dt'] / ngay
    v6, v2 = m.vat_tu_mau()
    thep_ngay = m.VAT_TU[0][1] * m._tb(1.0, m.KG_THEP_M2 / m.KG_THEP_KHO) * m.VAT_TU[0][3] * k['N']
    vt_ngay = cp['vat_tu'] / ngay
    gv_tu = m.gia_von(k) / sl
    ton = m.ton_tp_chi_tiet(k['N'])

    print('# Giám đốc nhìn doanh nghiệp (chạy giam_doc_nhin_dn.py)\n')
    print(f"Phiên bản: {m.nhan_n(k['N'])}/ngày, cơ cấu {m.W6:.0%} 6N / {m.W2:.0%} {m.MAU_2}, giá bình quân {m.so(k['gia'], 0)} đ/tủ (6N 88%, {m.MAU_2} 85% niêm yết Hòa Phát), "
          f"năm thứ {NAM_HOAT_DONG + 1} hoạt động.\n")

    print('## A. Thu – chi một tháng (tiền thật, chưa VAT)\n')
    luong = cp['nc_tt'] + cp['nc_gt']
    khac = cp['dien'] + cp['gas'] + cp['bao_tri'] + cp['ban_hang'] + cp['khac']
    von_vay = k['von_tong'] * TY_LE_VAY
    goc = von_vay / 5
    du_no = max(0.0, von_vay - goc * NAM_HOAT_DONG)
    lai_vay = du_no * m.LAI_VAY / 12
    lntt = k['lntt'] - lai_vay
    thue = max(0.0, lntt) * (m.THUE_TNDN if k['dt'] * 12 > 3e9 else 0.15)
    tra_goc = goc / 12 if du_no > 0 else 0.0
    hang = [('Thu tiền bán hàng', tr(k['dt'])), ('− Trả nhà cung cấp vật tư', tr(cp['vat_tu'])),
            ('− Trả lương, bảo hiểm (ngày 15 tháng sau)', tr(luong)), ('− Thuê xưởng, văn phòng, sân bãi', tr(cp['thue'])),
            ('− Điện, gas, bảo trì, xăng xe, quảng cáo, quản lý', tr(khac)), ('− Lãi vay', tr(lai_vay)),
            ('− Thuế thu nhập doanh nghiệp', tr(thue)), ('− Trả gốc vay', tr(tra_goc)),
            ('**= Tiền dư thật mỗi tháng**', tr(k['dt'] - cp['vat_tu'] - luong - cp['thue'] - khac - lai_vay - thue - tra_goc))]
    m.bang(['Khoản', 'tr/tháng'], hang)
    print(f"Lãi kế toán (trừ khấu hao {tr(cp['khau_hao'])} tr, chưa phải chi tiền): trước thuế {tr(lntt)} · sau thuế {tr(lntt - thue)} tr/tháng\n")

    print('## B. Tiền đang nằm ở đâu — đang giữ, đang bị nợ, đang nợ người khác (một ngày bình thường)\n')
    phai_thu_dl = 0.3 * dt_ngay * 30
    phai_thu_da = 0.4 * 0.7 * dt_ngay * 22.5
    ton_thep = thep_ngay * m.DIO_THEP
    ton_khac = (vt_ngay - thep_ngay) * m.DIO_KHAC
    wip = gv_tu * k['N'] * m.WIP_NGAY * 0.6
    tp = gv_tu * (ton['6N'] + ton[m.MAU_2])
    phai_tra_thep = thep_ngay * m.DPO_THEP
    phai_tra_khac = (vt_ngay - thep_ngay) * m.DPO_KHAC
    luong_no = luong * (m.TRE_LUONG / 30)
    nguyen_gia = sum(g for _, g, n, _b in k['ts'])
    # tài sản đời ngắn đã mua lại: chỉ tính tuổi của lần mua gần nhất
    kh_luy_ke = sum(g / n * (NAM_HOAT_DONG % n if n <= NAM_HOAT_DONG else NAM_HOAT_DONG) for _, g, n, _b in k['ts'])
    con_lai = nguyen_gia - kh_luy_ke
    coc = k['von']['coc']
    tai_san = [('Tiền mặt + tài khoản (giám đốc giữ)', TIEN_MAT, 'Giả định ~1 tháng chi'),
               ('Đại lý đang nợ (công nợ 30 ngày)', phai_thu_dl, f'30% doanh thu × 30 ngày'),
               ('Khách dự án đang nợ phần 70% (15–30 ngày sau nghiệm thu)', phai_thu_da, '40% × 70% × 22,5 ngày'),
               ('Thép tồn kho', ton_thep, f'{m.so(m.DIO_THEP, 1)} ngày dùng'),
               ('Vật tư khác tồn (khóa, bản lề, sơn, thùng…)', ton_khac, f'{m.DIO_KHAC} ngày dùng'),
               ('Hàng dở dang trên xưởng', wip, f'{m.WIP_NGAY} ngày × 60% giá vốn (Giả định)'),
               (f"Thành phẩm tồn ({m.so(ton['6N'], 0)} tủ 6N + {m.so(ton[m.MAU_2], 0)} tủ {m.MAU_2})", tp, 'theo giá vốn/tủ'),
               ('Cọc thuê xưởng', coc, '3 tháng tiền thuê'),
               (f'Máy, xe, cải tạo: nguyên giá {tr(nguyen_gia)} tr, đã khấu hao {NAM_HOAT_DONG} năm', con_lai, 'giá trị còn lại')]
    no = [('Nợ nhà cung cấp thép', phai_tra_thep, f'{m.DPO_THEP} ngày'), ('Nợ nhà cung cấp vật tư khác', phai_tra_khac, f'{m.DPO_KHAC} ngày'),
          ('Lương, bảo hiểm chưa trả (trả ngày 15 tháng sau)', luong_no, f'{m.TRE_LUONG} ngày lương'),
          (f'Dư nợ vay ngân hàng (vay {m.so(TY_LE_VAY * 100, 0)}% lúc đầu, đã trả {NAM_HOAT_DONG}/5 năm)', du_no, 'Giả định')]
    m.bang(['Tài sản — tiền đang nằm ở', 'tr', 'Cách tính'], [(a, tr(b), c) for a, b, c in tai_san] + [('**Cộng tài sản**', tr(sum(x[1] for x in tai_san)), '')])
    m.bang(['Đang nợ người khác', 'tr', 'Cách tính'], [(a, tr(b), c) for a, b, c in no] + [('**Cộng nợ**', tr(sum(x[1] for x in no)), '')])
    print(f"**Phần của chủ (tài sản − nợ) ≈ {tr(sum(x[1] for x in tai_san) - sum(x[1] for x in no))} tr**\n")

    print('## C. Khoản đã bỏ ra lúc đầu\n')
    ten = dict(may_tb='Máy, thiết bị, xe, cải tạo, xử lý nước thải', coc='Cọc thuê xưởng', vld='Vật tư, hàng tồn ban đầu, công nợ khách',
               quy_luong='Quỹ lương ứng trước', lo_kd='Lỗ những tháng chạy thử, khởi động')
    m.bang(['Khoản', 'tr'], [(ten[x], tr(v)) for x, v in k['von'].items()] + [('**Cộng**', tr(k['von_tong']))])
    print(f"Nguồn: chủ {tr(k['von_tong'] * (1 - TY_LE_VAY))} tr + vay {tr(von_vay)} tr (Giả định) · tiền dư mỗi tháng sau khi hết nợ ≈ "
          f"{tr(k['lnst'] + k['kh'])} tr → thu lại vốn chủ sau ≈ {m.so(k['von_tong'] * (1 - TY_LE_VAY) / ((k['lnst'] + k['kh']) * 12), 1)} năm (giản đơn)\n")

    print('## D. Nguồn lực\n')
    print(f"- Người: {k['tong_nguoi']} (trực tiếp {k['truc_tiep']}: ca 1 {k['nd1']}, ca 2 {k['nd2']} · gián tiếp {k['gian_tiep']}) · quỹ lương + bảo hiểm {tr(luong)} tr/tháng")
    print(f"- Máy: {m.may_txt(k)}")
    print(f"- Mặt bằng thuê: xưởng {m.so(k['xuong'], 0)} m² · văn phòng {m.so(k['vp'], 0)} m² · sân bãi {m.SAN_BAI_M2} m²")
    print(f"- Sản lượng {m.so(k['N'] * ngay, 0)} tủ/tháng · đơn/tháng {m.so(sum(k['kd_info']['don'].values()), 0)} · giá vốn bình quân {m.so(gv_tu, 0)} đ/tủ\n")


if __name__ == '__main__':
    main()
