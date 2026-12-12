@echo off
setlocal
cd /d "%~dp0" || exit /b 1
if exist "venv\Scripts\zensical.exe" (
    "venv\Scripts\zensical.exe" serve %*
) else (
    zensical serve %*
)
exit /b %errorlevel%