@echo off
rem Double-click this file to set everything up on Windows.
cd /d "%~dp0"
set "PY="
py -3 -c "import sys; sys.exit(sys.version_info < (3, 12))" >nul 2>nul && set "PY=py -3"
if not defined PY python -c "import sys; sys.exit(sys.version_info < (3, 12))" >nul 2>nul && set "PY=python"
if not defined PY if exist "%USERPROFILE%\anaconda3\python.exe" "%USERPROFILE%\anaconda3\python.exe" -c "import sys; sys.exit(sys.version_info < (3, 12))" >nul 2>nul && set PY="%USERPROFILE%\anaconda3\python.exe"
if not defined PY (
  echo Python 3.12 or newer was not found. Install it from python.org, then try again.
  echo FAILED: no Python 3.12 or newer found > setup_log.txt
  pause
  exit /b 1
)
%PY% install.py
pause
