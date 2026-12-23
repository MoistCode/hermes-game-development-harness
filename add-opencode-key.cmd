@echo off
title Hermes game studio - OpenCode Go key setup
where py >nul 2>nul
if %errorlevel%==0 (
  py "%~dp0scripts\add_opencode_key.py"
) else (
  python "%~dp0scripts\add_opencode_key.py"
)
echo.
pause
