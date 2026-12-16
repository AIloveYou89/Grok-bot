@echo off
REM Windows Task Scheduler example.
REM Replace C:\Users\YOUR_USER\claude-x-watch with the real folder first.
REM Do not put X_BEARER_TOKEN in this file; run-watch.ps1 reads %USERPROFILE%\.x-watch\env.
REM
REM The /ST and /MO values start a check every 2 hours from 08:00.
REM The script itself also enforces 08:00-22:00 Asia/Saigon with --window,
REM so a late or overnight run stays quiet.

schtasks /Create /F ^
  /TN "X Mention Watch" ^
  /SC HOURLY /MO 2 /ST 08:00 ^
  /TR "powershell.exe -NoProfile -ExecutionPolicy Bypass -File C:\Users\YOUR_USER\claude-x-watch\schedule\run-watch.ps1"

echo.
echo Task created. Confirm in Task Scheduler that the machine is awake at those hours.
echo First run by hand:  node C:\Users\YOUR_USER\claude-x-watch\scripts\x-mention-watch.mjs --init
