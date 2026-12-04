import hashlib
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
# Đầu vào: md5_container_erpnext_13-11.txt = md5sum các file .py/.json/.js của apps/erpnext trong container backend
REPO = r'D:\N4-HK1\Cơ sở Hệ thống thông tin\Project\repo\erpnext'
c = {}
for line in open('md5_container_erpnext_13-11.txt', encoding='utf-8'):
    h, p = line.rstrip('\n').split('  ', 1)
    c[p] = h
r = {}
for p in c:
    f = os.path.join(REPO, p)
    if os.path.isfile(f):
        b = open(f, 'rb').read()
        # Git trên Windows (autocrlf) đổi LF → CRLF khi checkout; file gốc vốn CRLF thì giữ nguyên → so cả hai dạng
        r[p] = {hashlib.md5(b).hexdigest(), hashlib.md5(b.replace(b'\r\n', b'\n')).hexdigest()}
khac = [p for p in r if c[p] not in r[p]]
chi_container = [p for p in c if p not in r]
loc = set()
for root, _, fs in os.walk(os.path.join(REPO, 'erpnext')):
    if 'node_modules' in root:
        continue
    for f in fs:
        if f.endswith(('.py', '.json', '.js')):
            loc.add(os.path.relpath(os.path.join(root, f), REPO).replace(os.sep, '/'))
chi_repo = sorted(loc - set(c))
print('file trong container:', len(c), '| trùng tên với repo:', len(r), '| nội dung khác:', len(khac))
print('khác:', khac[:20])
print('chỉ có trong container:', len(chi_container), chi_container[:45])
print('chỉ có trong repo:', len(chi_repo), chi_repo[:10])
