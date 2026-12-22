@echo off
rem Gom nhat ky + anh loi cua tool thanh 1 file zip tren Desktop (SacNuocTool_LOI_<ngay>.zip) de gui kiem tra.
rem KHONG gom tai khoan / mat khau.
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$g = '%~dp0'.TrimEnd('\'); $t = Join-Path $env:TEMP ('sacnuoc_loi_' + [guid]::NewGuid()); New-Item -ItemType Directory $t | Out-Null;" ^
  "function Lay($ds, $den) { $d = Join-Path $t $den; New-Item -ItemType Directory -Force $d | Out-Null; foreach ($f in $ds) { if ($f) { Copy-Item $f.FullName $d -ErrorAction SilentlyContinue } } }" ^
  "Lay (Get-ChildItem $g -Filter 'nhat_ky*.log' -File) 'nhat_ky';" ^
  "Lay (Get-ChildItem (Join-Path $g 'SacNuocAutoClick\spawn_log') -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime | Select-Object -Last 50) 'spawn_log';" ^
  "Lay (Get-ChildItem (Join-Path $g 'SacNuocAutoClick\mau_nhan_vat') -File -ErrorAction SilentlyContinue | Where-Object { $_.Name -match '^(hoc_|loi_chon_|ten_thien_su)' }) 'nhan_vat';" ^
  "Lay (Get-ChildItem $env:TEMP -Filter 'sacnuoc_ban_do_*.png' -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime | Select-Object -Last 20) 'ban_do';" ^
  "Lay (Get-ChildItem (Join-Path $env:TEMP 'sacnuoc_mua_do') -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime | Select-Object -Last 20) 'mua_do';" ^
  "Lay (Get-ChildItem (Join-Path $g 'BomberTool\bot2000\log') -File -Recurse -ErrorAction SilentlyContinue | Sort-Object LastWriteTime | Select-Object -Last 30) 'bot2000_log';" ^
  "$out = Join-Path ([Environment]::GetFolderPath('Desktop')) ('SacNuocTool_LOI_' + (Get-Date -Format 'yyyyMMdd_HHmm') + '.zip');" ^
  "Compress-Archive -Path (Join-Path $t '*') -DestinationPath $out -Force; Remove-Item -Recurse -Force $t; Write-Host ('Da gom loi vao: ' + $out)"
pause
