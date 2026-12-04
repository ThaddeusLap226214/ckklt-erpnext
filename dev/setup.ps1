# Dựng môi trường dev CKKLT từ đầu (chạy một lần; chạy lại an toàn - bước nào xong thì bỏ qua).
#   cd <repo>\dev ; powershell -ExecutionPolicy Bypass -File .\setup.ps1
# Không xóa volume, không drop-site.
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot

function Doc-Env($duongDan) {
  $h = @{}
  Get-Content -Encoding UTF8 $duongDan | ForEach-Object {
    if ($_ -match '^\s*([A-Z_]+)\s*=\s*(.*)$') { $h[$Matches[1]] = $Matches[2].Trim() }
  }
  return $h
}
function Mat-Khau-Ngau-Nhien {
  -join ((48..57) + (65..90) + (97..122) | Get-Random -Count 20 | ForEach-Object { [char]$_ })
}

# 1. Docker chạy chưa?
docker info *> $null
if ($LASTEXITCODE -ne 0) {
  Write-Host 'Docker chua chay. Bat Docker Desktop roi chay lai.' -ForegroundColor Red; exit 1
}

# 2. .env (không commit)
if (-not (Test-Path .env)) {
  $mau = Get-Content -Encoding UTF8 .env.example -Raw
  $mau = $mau -replace 'DB_ROOT_PASSWORD=.*', ("DB_ROOT_PASSWORD=" + (Mat-Khau-Ngau-Nhien))
  $mau = $mau -replace 'ADMIN_PASSWORD=.*', ("ADMIN_PASSWORD=" + (Mat-Khau-Ngau-Nhien))
  Set-Content -Encoding UTF8 .env $mau
  Write-Host 'Da tao .env voi mat khau ngau nhien (xem file .env de lay mat khau Administrator).'
}
$e = Doc-Env .env

# 3. Bật container
docker compose up -d
if ($LASTEXITCODE -ne 0) { exit 1 }

# 4. Volume mới thuộc root -> trao cho user frappe
docker compose exec -u root frappe chown frappe:frappe /home/frappe/bench-vol

# 5. Dựng bench + app (10-20 phút lần đầu)
docker compose exec frappe bash /home/frappe/dev-scripts/01-dung-bench.sh
if ($LASTEXITCODE -ne 0) { Write-Host 'Loi o buoc dung bench' -ForegroundColor Red; exit 1 }

# 6. Tạo site + cài erpnext, ckklt
docker compose exec -e SITE_NAME=$($e.SITE_NAME) -e DB_ROOT_PASSWORD=$($e.DB_ROOT_PASSWORD) -e ADMIN_PASSWORD=$($e.ADMIN_PASSWORD) -e WEB_PORT=$($e.WEB_PORT) frappe bash /home/frappe/dev-scripts/02-tao-site.sh
if ($LASTEXITCODE -ne 0) { Write-Host 'Loi o buoc tao site' -ForegroundColor Red; exit 1 }

# 7. Khởi động lại để container chạy `bench start`
docker compose restart frappe

# 8. Setup Wizard + dữ liệu nền (cần Python 3 trên Windows)
Write-Host 'Cho site len (toi da 3 phut)...'
$url = "http://localhost:$($e.WEB_PORT)"
for ($i = 0; $i -lt 36; $i++) {
  try { Invoke-WebRequest -UseBasicParsing "$url/api/method/ping" -TimeoutSec 5 | Out-Null; break } catch { Start-Sleep 5 }
}
$env:ERP_URL = $url
$env:ERP_PASSWORD = $e.ADMIN_PASSWORD
python -X utf8 ..\scripts\1_ERPNext\chay_setup_wizard.py
python -X utf8 ..\scripts\1_ERPNext\nap_du_lieu.py
Write-Host "Xong. Mo $url (Administrator / mat khau trong dev\.env)" -ForegroundColor Green
