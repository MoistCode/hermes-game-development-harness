@echo off
title Hermes game studio - provider keys
where py >nul 2>nul
if %errorlevel%==0 (
  py "%~dp0scripts\add_provider_keys.py"
) else (
  python "%~dp0scripts\add_provider_keys.py"
)
echo.
pause
