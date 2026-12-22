@echo off
setlocal
rem Tu cai moi thu cho Sac Nuoc Tool: Python (neu chua co) + thu vien. Khong can quyen Admin.
rem Python cai vao %LOCALAPPDATA%\Programs\Python\Python312 (chi cho user nay).
set "PYV=3.12.8"
set "PYDIR=%LOCALAPPDATA%\Programs\Python\Python312"
set "PY="

rem 1) tim Python co san
if exist "%PYDIR%\python.exe" set "PY=%PYDIR%\python.exe"
if not defined PY (
  for /f "delims=" %%p in ('where python 2^>nul') do (
    if not defined PY (
      echo %%p | find /i "WindowsApps" >nul || set "PY=%%p"
    )
  )
)

rem 2) chua co: tai ban cai tu python.org va cai im lang
if not defined PY (
  echo Chua co Python. Dang tai Python %PYV% tu python.org ...
  powershell -NoProfile -ExecutionPolicy Bypass -Command "[Net.ServicePointManager]::SecurityProtocol='Tls12'; Invoke-WebRequest -UseBasicParsing 'https://www.python.org/ftp/python/%PYV%/python-%PYV%-amd64.exe' -OutFile \"$env:TEMP\python-setup.exe\""
  if not exist "%TEMP%\python-setup.exe" (
    echo Tai Python loi ^(mang?^). Tu cai tai https://www.python.org/downloads/ roi chay lai file nay.
    pause & exit /b 1
  )
  echo Dang cai Python ^(1-2 phut^) ...
  "%TEMP%\python-setup.exe" /quiet InstallAllUsers=0 PrependPath=1 Include_test=0 Include_launcher=0
  del "%TEMP%\python-setup.exe" >nul 2>nul
  if exist "%PYDIR%\python.exe" set "PY=%PYDIR%\python.exe"
)
if not defined PY (
  echo Cai Python khong thanh cong. Tu cai tai https://www.python.org/downloads/ ^(tick "Add python.exe to PATH"^).
  pause & exit /b 1
)
echo Python: %PY%

rem 3) thu vien
"%PY%" -c "import cv2, numpy, PIL, pefile" >nul 2>nul && goto co_thu_vien
echo Dang cai thu vien ^(opencv, numpy, pillow, pefile^) ...
"%PY%" -m pip install --disable-pip-version-check --timeout 120 --retries 5 opencv-python numpy pillow pefile
if errorlevel 1 (
  echo Cai thu vien loi ^(xem dong bao loi o tren^).
  pause & exit /b 1
)
:co_thu_vien
rem ghi lai duong dan python de SacNuocTool.bat dung
> "%~dp0python_path.txt" echo %PY%
echo.
echo XONG. Mo tool bang SacNuocTool.bat
if /i not "%1"=="--im" pause
exit /b 0
