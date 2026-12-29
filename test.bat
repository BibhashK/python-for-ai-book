@echo off
rem Double-click this file to test every AI example with your own key.
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Please run setup.bat first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" extras\live_test.py
pause
