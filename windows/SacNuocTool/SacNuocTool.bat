@echo off
setlocal
rem Mo bang dieu khien BOT 800 / BOT 2000. Lan dau (hoac thieu thu vien) thi tu chay CAI_DAT.bat.
rem Them --on de mo la bat luon.
cd /d "%~dp0"
set "PY="
if exist "python_path.txt" set /p PY=<"python_path.txt"
if defined PY if not exist "%PY%" set "PY="
if not defined PY goto cai
"%PY%" -c "import cv2, numpy, PIL, pefile" >nul 2>nul || goto cai
goto chay

:cai
echo Lan dau mo tool: dang tu cai Python + thu vien ...
call "%~dp0CAI_DAT.bat" --im || (pause & exit /b 1)
set /p PY=<"python_path.txt"

:chay
set "PYW=%PY:python.exe=pythonw.exe%"
if not exist "%PYW%" set "PYW=%PY%"
start "" "%PYW%" -X utf8 "%~dp0SacNuocTool.pyw" %*
