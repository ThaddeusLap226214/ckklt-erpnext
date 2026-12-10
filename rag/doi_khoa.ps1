# Chọn khóa Gemini đang dùng cho cả script trên máy (rag/.env) và ERPNext (site_config.json). Không in khóa.
#   cd rag ; .\doi_khoa.ps1 2      (1 = GEMINI_API_KEY, 2 = GEMINI_API_KEY2, ...)
param([Parameter(Mandatory = $true)][string]$So)
$ErrorActionPreference = "Stop"
$rag = Split-Path -Parent $MyInvocation.MyCommand.Path
$envFile = Join-Path $rag ".env"
$ten = if ($So -eq "1") { "GEMINI_API_KEY" } else { "GEMINI_API_KEY$So" }

$dong = Get-Content -Encoding UTF8 $envFile
$khoa = (($dong | Where-Object { $_ -match "^\s*$ten\s*=" }) -replace "^\s*$ten\s*=\s*", "").Trim().Trim('"').Trim("'")
if (-not $khoa) { Write-Host "Không thấy $ten trong rag/.env"; exit 1 }

$moi = @($dong | Where-Object { $_ -notmatch '^\s*GEMINI_KHOA_DUNG\s*=' }) + "GEMINI_KHOA_DUNG=$So"
[IO.File]::WriteAllLines($envFile, $moi, (New-Object Text.UTF8Encoding $false))

$compose = Join-Path (Split-Path -Parent $rag) "dev\docker-compose.yml"
$env:K10_GEMINI_KHOA = $khoa  # chuyển qua biến môi trường: pipe của PowerShell 5.1 chèn BOM / CR vào khóa
docker compose -f $compose exec -T -e K10_GEMINI_KHOA frappe bash -lc 'cd /home/frappe/bench-vol/frappe-bench && bench --site ckklt.localhost set-config gemini_api_key "$K10_GEMINI_KHOA" >/dev/null'
Remove-Item Env:K10_GEMINI_KHOA
Remove-Variable khoa
Write-Host "Đang dùng $ten cho máy và ERPNext."
