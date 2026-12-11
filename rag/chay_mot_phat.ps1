# Phần B của K10: chạy MỘT LẦN sau khi đã có GEMINI_API_KEY trong rag/.env.
#   cd rag ; powershell -ExecutionPolicy Bypass -File .\chay_mot_phat.ps1
# Không in khóa. Gặp lỗi 429 (hết hạn mức miễn phí) thì mã tự chờ và thử lại; dừng hẳn thì chạy lại, đoạn nào
# đã có vector được giữ (không gọi API lại).
$ErrorActionPreference = "Stop"
$rag = Split-Path -Parent $MyInvocation.MyCommand.Path
$goc = Split-Path -Parent $rag
Set-Location $rag

$envFile = Join-Path $rag ".env"
if (-not (Test-Path $envFile) -or -not (Select-String -Path $envFile -Pattern '^\s*GEMINI_API_KEY\s*=\s*\S+' -Quiet)) {
    Write-Host "Chưa có GEMINI_API_KEY trong rag/.env. Tạo file từ .env.example rồi dán khóa vào." ; exit 1
}

python -m pip install -q -r requirements.txt
python -X utf8 -m danh_gia.kiem_dap_an                 # kiểm bộ câu hỏi ↔ trang nguồn (không tốn API)
python -X utf8 -m rag_core.nap                         # CHỈ để chấm điểm ngoài hệ thống: embedding → du_lieu/kho_doan.json
python -X utf8 -m danh_gia.cham --nhan sau             # chấm bộ câu hỏi (ghi danh_gia/ket_qua_sau.json)
python -X utf8 -m danh_gia.cham --bao-cao              # dựng danh_gia/KET-QUA.md

# Đưa khóa vào site (site_config.json, không vào repo). Việc nạp thật do ERPNext tự làm trong job nền khi lưu Tai Lieu Xuong.
$khoa = ((Get-Content $envFile | Where-Object { $_ -match '^\s*GEMINI_API_KEY\s*=' }) -replace '^\s*GEMINI_API_KEY\s*=\s*', '').Trim().Trim('"').Trim("'")
$env:K10_GEMINI_KHOA = $khoa  # chuyển qua biến môi trường: pipe của PowerShell 5.1 chèn BOM / CR vào khóa
docker compose -f "$goc\dev\docker-compose.yml" exec -T -e K10_GEMINI_KHOA frappe bash -lc 'cd /home/frappe/bench-vol/frappe-bench && bench --site ckklt.localhost set-config gemini_api_key "$K10_GEMINI_KHOA"'
Remove-Item Env:K10_GEMINI_KHOA
docker compose -f "$goc\dev\docker-compose.yml" exec -T frappe bash -lc "cd /home/frappe/bench-vol/frappe-bench && bench --site ckklt.localhost set-config ckklt_rag_path /home/frappe/rag"
Remove-Variable khoa

python -X utf8 nap_vao_erpnext.py --cho                # đưa danh mục lên Tai Lieu Xuong, đợi job nạp xong
python -X utf8 nghiem_thu_erpnext.py
