#!/bin/bash
# Tạo site, cài erpnext + ckklt. Cần biến môi trường: SITE_NAME, DB_ROOT_PASSWORD, ADMIN_PASSWORD (setup.ps1 truyền vào).
set -e
cd /home/frappe/bench-vol/frappe-bench
if [ ! -d "sites/$SITE_NAME" ]; then
  bench new-site --mariadb-user-host-login-scope=% --db-root-password "$DB_ROOT_PASSWORD" --admin-password "$ADMIN_PASSWORD" "$SITE_NAME"
fi
bench --site "$SITE_NAME" list-apps | grep -q erpnext || bench --site "$SITE_NAME" install-app erpnext
bench --site "$SITE_NAME" list-apps | grep -q hrms || bench --site "$SITE_NAME" install-app hrms
bench --site "$SITE_NAME" list-apps | grep -q ckklt || bench --site "$SITE_NAME" install-app ckklt
bench set-config -g server_script_enabled true
bench --site "$SITE_NAME" set-config developer_mode 1
bench --site "$SITE_NAME" set-config host_name "http://$SITE_NAME:${WEB_PORT}"
bench use "$SITE_NAME"
bench --site "$SITE_NAME" clear-cache
touch sites/.dung-xong
echo ">> Site $SITE_NAME san sang"
