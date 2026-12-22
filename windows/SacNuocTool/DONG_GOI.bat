@echo off
chcp 65001 >nul
rem Nen tool thanh SacNuocTool_<ngay>.zip (canh thu muc tool) de gui may khac.
rem KHONG dua vao: tai khoan / mat khau (tai_khoan.json), trang thai, thong ke vang, log, anh loi.
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$g = '%~dp0'.TrimEnd('\'); $out = Join-Path (Split-Path $g) ('SacNuocTool_' + (Get-Date -Format 'yyyyMMdd_HHmm') + '.zip');" ^
  "$bo = 'tai_khoan\.json$|trang_thai\.json|cai_dat\.json|duong_dan_game\.txt|python_path\.txt|\.lock$|\\__pycache__\\|\\log\\|\\spawn_log\\|\\ban_ghi\\|\\thu_di_anh\\|thong_ke_o\.json$|\.tmp$|\.zip$|nhat_ky.*\.log$|hoc_thien_su_.*\.png$|loi_chon_.*\.png$';" ^
  "$tmp = Join-Path $env:TEMP ('sacnuoc_goi_' + [guid]::NewGuid()); New-Item -ItemType Directory $tmp | Out-Null;" ^
  "Get-ChildItem $g -Recurse -File | Where-Object { $_.FullName -notmatch $bo } | ForEach-Object { $d = Join-Path $tmp ('SacNuocTool' + $_.FullName.Substring($g.Length)); New-Item -ItemType Directory -Force (Split-Path $d) | Out-Null; Copy-Item $_.FullName $d };" ^
  "Compress-Archive -Path (Join-Path $tmp 'SacNuocTool') -DestinationPath $out -Force; Remove-Item -Recurse -Force $tmp; Write-Host ('Da nen: ' + $out)"
pause
