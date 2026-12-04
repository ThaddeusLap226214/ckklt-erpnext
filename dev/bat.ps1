# Bật lại môi trường sau khi tắt máy / tắt Docker. Dữ liệu còn nguyên trong volume.
Set-Location $PSScriptRoot
docker compose up -d
$e = @{}; Get-Content -Encoding UTF8 .env | ForEach-Object { if ($_ -match '^\s*([A-Z_]+)\s*=\s*(.*)$') { $e[$Matches[1]] = $Matches[2].Trim() } }
Write-Host "Cho 1-2 phut roi mo http://$($e.SITE_NAME):$($e.WEB_PORT)"
