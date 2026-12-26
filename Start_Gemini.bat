@echo off
setlocal
cd /d "%~dp0"
title Sales Performance - Gemini connection v2
py -3 -c "import sys;sys.exit(sys.version_info[:2] < (3,10))" >nul 2>&1
if not errorlevel 1 (
  py -3 gemini_helper.py
  goto end
)
python -c "import sys;sys.exit(sys.version_info[:2] < (3,10))" >nul 2>&1
if not errorlevel 1 (
  python gemini_helper.py
  goto end
)
echo Install Python 3.10 or newer from https://www.python.org/downloads/windows/
:end
pause
