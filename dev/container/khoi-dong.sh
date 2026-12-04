#!/bin/bash
# Lệnh chạy mặc định của container frappe.
# Bench đã dựng xong (có site) thì chạy `bench start`; chưa dựng thì chờ để setup.ps1 exec vào làm việc.
B=/home/frappe/bench-vol/frappe-bench
if [ -f "$B/sites/$SITE_NAME/site_config.json" ] && [ -f "$B/sites/.dung-xong" ]; then
  cd "$B" && exec bench start
else
  echo "Bench chua dung xong - cho setup.ps1"
  exec sleep infinity
fi
