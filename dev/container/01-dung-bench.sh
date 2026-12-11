#!/bin/bash
# Chạy trong container (user frappe). Dựng bench + tải ERPNext v16.35.0 + nối app ckklt. Chạy lại được (bỏ qua bước đã xong).
set -e
cd /home/frappe/bench-vol
git config --global --add safe.directory '*'
git config --global user.name "dev" ; git config --global user.email "dev@ckklt.local"

if [ ! -d frappe-bench/apps/frappe ]; then
  bench init --skip-redis-config-generation --frappe-branch v16.35.0 frappe-bench
fi
cd frappe-bench
bench set-config -g db_host mariadb
bench set-config -g redis_cache redis://redis-cache:6379
bench set-config -g redis_queue redis://redis-queue:6379
bench set-config -g redis_socketio redis://redis-queue:6379
sed -i '/redis/d' Procfile

if [ ! -d apps/erpnext ]; then
  bench get-app --branch v16.35.0 --resolve-deps erpnext https://github.com/frappe/erpnext
fi

# Frappe HR (hrms) cho K6. Tag v16.49.0 khai tương thích frappe >=16.0 (v16.50 trở lên đòi frappe >=16.50, site đang v16.35.0)
if [ ! -d apps/hrms ]; then
  bench get-app --branch v16.49.0 hrms https://github.com/frappe/hrms
fi

# App ckklt: mã nguồn nằm trong repo dự án (bind mount ở /home/frappe/ckklt-src)
SRC=/home/frappe/ckklt-src
if [ ! -e apps/ckklt ]; then
  if [ ! -f "$SRC/pyproject.toml" ]; then
    echo ">> Chua co ma nguon app ckklt: tao bang bench new-app"
    printf 'CKKLT
Ung dung rieng do an CKKLT
Nhom CKKLT
dev@ckklt.local
mit
n

' | bench new-app ckklt --no-git
    cp -r apps/ckklt/. "$SRC"/
    rm -rf apps/ckklt "$SRC/.git"
  fi
  ln -s "$SRC" apps/ckklt
fi
./env/bin/pip install -q -e apps/ckklt
grep -qx ckklt sites/apps.txt || echo ckklt >> sites/apps.txt
echo ">> Bench xong: $(bench version | tr '\n' ' ')"
