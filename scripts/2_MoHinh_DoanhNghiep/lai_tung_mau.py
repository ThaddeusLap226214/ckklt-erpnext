# -*- coding: utf-8 -*-
# Lãi ước tính từng mẫu tủ: giá ròng − vật tư − (hệ số quy đổi × chi phí chuyển đổi mỗi tủ quy đổi 6N).
# Chi phí chuyển đổi = mọi chi phí ngoài vật tư của xưởng (lương, điện, khấu hao, thuê…) chia theo thời gian chiếm trạm nút thắt.
# Chạy: python Project/scripts/lai_tung_mau.py
import sys

import mo_hinh_quy_mo as m

TY_LE = {'6N': 0.88, '6V': 0.88}   # giá bán bình quân / niêm yết Hòa Phát; mẫu khác 0,85 — BucTranh mục 1
HE_KENH = 0.85

# (mã, cột, tầng/cột, rộng 1 cột mm, khoang có đợt+suốt treo, giá niêm yết, vật tư biết trước, hệ số biết trước, nguồn giá)
MAU = [
    ('6N', 1, 6, 378, 0, 2.280e6, 1055544, 1.00, 'Hòa Phát TU986'),
    ('4N', 1, 4, 378, 0, 2.040e6, None, None, 'Hòa Phát TU984'),
    ('3N', 1, 3, 378, 0, 1.969e6, None, None, 'Hòa Phát TU983'),
    ('2K', 1, 2, 378, 2, 1.822e6, 751000, 0.76, 'Hòa Phát TU982'),
    ('1K', 1, 1, 378, 1, 1.777e6, None, None, 'Hòa Phát TU981'),
    ('1T', 1, 1, 300, 1, 1.742e6, 550000, 0.50, 'Hòa Phát UNTP01 (thấp 1,2 m — vật tư, hệ số Giả định)'),
    ('4T', 2, 2, 309.5, 4, 2.923e6, None, None, 'Hòa Phát TU982-2K'),
    ('8T', 2, 4, 381, 0, 3.106e6, None, None, 'Hòa Phát TU984-2L'),
    ('12N', 3, 4, 305, 0, 4.126e6, None, None, 'Hòa Phát TU984-3K'),
    ('18N', 3, 6, 305, 0, 4.655e6, 2844500, 3.04, 'Hòa Phát TU986-3K (đã giảm 9%)'),
    ('6V', 1, 6, 305, 0, None, None, None, 'Lyon (Mỹ) — không niêm yết giá'),
    ('12V', 2, 6, 305, 0, None, None, None, 'ghép 2 cột 6V — không có giá'),
]


def he_so(cot, tang):
    # khớp 3 mẫu đã tính kỹ: 2K 0,74 (thật 0,76) · 6N 1,02 (1,00) · 18N 3,06 (3,04) — Giả định nội suy
    return cot * (0.60 + 0.07 * tang)


def vat_tu(cot, tang, rong, treo):
    # khớp: 6N 1,058 tr · 2K 0,746 (thật 0,751) · 18N 2,866 (thật 2,845); cột hẹp bớt thép theo tỉ lệ rộng — Giả định nội suy
    w = 0.5 + 0.5 * rong / 378
    return 1e6 * (cot * (0.47 + 0.098 * tang) * w + 0.04 * treo)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    with m.co_cau_tam({'6N': 1, m.MAU_2: 0}):
        k = m.chay(m.N_QUY_DOI, m.CAU_HINH_CHOT['pa'], m.CAU_HINH_CHOT['cho2'])
    cpcd = (k['tong'] - k['cp']['vat_tu']) / k['sl']
    print('# Lãi ước tính từng mẫu (chạy lai_tung_mau.py)\n')
    print(f"Chi phí chuyển đổi mỗi tủ quy đổi 6N = (tổng chi phí − vật tư) ÷ tủ/tháng của xưởng chạy thuần 6N ở {m.N_QUY_DOI} tủ/ngày, "
          f"cấu hình chốt, có sân bãi = **{m.so(cpcd, 0)} đ**. Giá ròng = niêm yết × 0,85 (6N, 6V: 0,88).\n")
    hang = []
    for ma, cot, tang, rong, treo, gia, vt, h, ng in MAU:
        h_ = h if h is not None else he_so(cot, tang)
        vt_ = vt if vt is not None else vat_tu(cot, tang, rong, treo)
        cd = h_ * cpcd
        if gia:
            rong_ = gia * TY_LE.get(ma, HE_KENH)
            lai = rong_ - vt_ - cd
            hang.append((ma, f'{cot}×{tang}', m.so(gia, 0), m.so(rong_, 0), m.so(vt_, 0), m.so(h_, 2), m.so(cd, 0), m.so(lai, 0),
                         f'{m.so(100 * lai / rong_, 1)}%', 'có lãi' if lai > 0 else '**lỗ**', ng))
        else:
            gia_hoa = (vt_ + cd) / HE_KENH
            hang.append((ma, f'{cot}×{tang}', '—', '—', m.so(vt_, 0), m.so(h_, 2), m.so(cd, 0), '—', '—',
                         f'giá niêm yết cần ≥ {m.so(gia_hoa, 0)} để hòa', ng))
    m.bang(['Mẫu', 'Cột×tầng', 'Niêm yết', 'Giá ròng', 'Vật tư', 'Hệ số quy đổi', 'Chi phí chuyển đổi', 'Lãi trước thuế/tủ', '% giá ròng',
            'Kết luận', 'Nguồn giá'], hang)


if __name__ == '__main__':
    main()
