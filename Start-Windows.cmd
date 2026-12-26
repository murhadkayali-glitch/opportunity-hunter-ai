@echo off
cd /d "%~dp0"
set HUNTER_PUBLIC=1
set PORT=8709
set HOST=127.0.0.1
echo Open http://127.0.0.1:8709 after startup. Press Ctrl+C to stop.
where py >nul 2>&1
if errorlevel 1 (python agent.py) else (py -3 agent.py)
pause
