@echo off
setlocal
title CampusPe QA Automation
cd /d "%~dp0"

where npm >nul 2>nul
if errorlevel 1 (
  echo Node.js and npm are required. Install Node.js 20 or later, then run this file again.
  pause
  exit /b 1
)

if not exist node_modules (
  echo Installing project dependencies...
  call npm install
  if errorlevel 1 goto :failed
)

if not exist .env (
  copy /y .env.example .env >nul
  echo Created .env with safe defaults. Authenticated tests remain disabled.
)

echo Installing Playwright browsers if needed...
call npx playwright install
if errorlevel 1 goto :failed

echo.
echo Running CampusPe QA automation...
call npm test
set RESULT=%ERRORLEVEL%

echo.
echo The HTML report is in: %CD%\playwright-report\index.html
start "" "%CD%\playwright-report\index.html"
pause
exit /b %RESULT%

:failed
echo.
echo Setup failed. Check the messages above, confirm internet access, and run again.
pause
exit /b 1
