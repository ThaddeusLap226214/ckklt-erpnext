# Bật nhanh để demo: mở Docker Desktop (nếu chưa), bật container, chờ web lên rồi mở trình duyệt.
Set-Location $PSScriptRoot

$dockerExe = "C:\Program Files\Docker\Docker\Docker Desktop.exe"
docker info *> $null
if (-not $?) {
    Write-Host "Dang mo Docker Desktop..."
    if (Test-Path $dockerExe) { Start-Process $dockerExe }
    $i = 0
    do { Start-Sleep -Seconds 3; $i++; docker info *> $null } until ($? -or $i -ge 60)
    if (-not $?) { Write-Host "Docker chua san sang sau 3 phut. Mo Docker Desktop bang tay roi chay lai."; Read-Host "Enter de dong"; exit 1 }
}

docker compose up -d

$e = @{}; Get-Content -Encoding UTF8 .env | ForEach-Object { if ($_ -match '^\s*([A-Z_]+)\s*=\s*(.*)$') { $e[$Matches[1]] = $Matches[2].Trim() } }
$url = "http://localhost:$($e.WEB_PORT)"
Write-Host "Cho web len tai $url ..."
$i = 0; $ok = $false
do {
    try { $r = Invoke-WebRequest "$url/api/method/ping" -UseBasicParsing -TimeoutSec 5; $ok = ($r.StatusCode -eq 200) } catch { $ok = $false }
    if (-not $ok) { Start-Sleep -Seconds 3; $i++ }
} until ($ok -or $i -ge 100)

if ($ok) { Write-Host "San sang."; Start-Process "$url/desk" } else { Write-Host "Web chua len sau 5 phut. Xem log: docker compose logs -f frappe" }
Read-Host "Enter de dong cua so nay"
