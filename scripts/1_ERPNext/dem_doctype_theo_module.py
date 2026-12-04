import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
GOC = r'D:\N4-HK1\Cơ sở Hệ thống thông tin\Project\repo'
APPS = {'erpnext': os.path.join(GOC, 'erpnext', 'erpnext'), 'hrms': os.path.join(GOC, 'hrms', 'hrms')}


def dem(app_dir):
    mods = [m.strip() for m in open(os.path.join(app_dir, 'modules.txt'), encoding='utf-8') if m.strip()]
    rows = []
    for m in mods:
        d = os.path.join(app_dir, m.lower().replace(' ', '_'))
        c = {'tong': 0, 'bang_con': 0, 'single': 0, 'submit': 0, 'virtual': 0}
        ten = []
        dt = os.path.join(d, 'doctype')
        for f in sorted(os.listdir(dt)) if os.path.isdir(dt) else []:
            p = os.path.join(dt, f, f + '.json')
            if not os.path.isfile(p):
                continue
            j = json.load(open(p, encoding='utf-8'))
            c['tong'] += 1
            if j.get('istable'):
                c['bang_con'] += 1
            elif j.get('issingle'):
                c['single'] += 1
            elif j.get('is_virtual'):
                c['virtual'] += 1
            else:
                ten.append((j.get('name'), 'S' if j.get('is_submittable') else ''))
            if j.get('is_submittable'):
                c['submit'] += 1
        rp = os.path.join(d, 'report')
        # chỉ đếm thư mục có <tên>.json (có thư mục rỗng sót lại, ví dụ stock/report/serial_)
        c['report'] = len([x for x in os.listdir(rp) if os.path.isfile(os.path.join(rp, x, x + '.json'))]) if os.path.isdir(rp) else 0
        rows.append((m, c, ten))
    return rows


for app, path in APPS.items():
    if not os.path.isdir(path):
        print(f'## {app}: không có trong repo')
        continue
    rows = dem(path)
    print(f'## {app}')
    print('| Module | Tổng DocType | Bảng con | Single | Chứng từ (submit) | Báo cáo |')
    print('|---|---|---|---|---|---|')
    tong = {'tong': 0, 'bang_con': 0, 'single': 0, 'submit': 0, 'report': 0}
    for m, c, _ in rows:
        print(f"| {m} | {c['tong']} | {c['bang_con']} | {c['single']} | {c['submit']} | {c['report']} |")
        for k in tong:
            tong[k] += c[k]
    print(f"| **Cộng** | {tong['tong']} | {tong['bang_con']} | {tong['single']} | {tong['submit']} | {tong['report']} |")
    if '--ten' in sys.argv:
        for m, _, ten in rows:
            print(f'\n### {m}: ' + ', '.join(f"{n}{'*' if s else ''}" for n, s in ten))
