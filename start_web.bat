@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Starting Access WeChat Article web console...
".venv\Scripts\python.exe" web_app.py
if errorlevel 1 (
  echo.
  echo Startup failed. Please check the virtual environment and dependencies.
  pause
)

