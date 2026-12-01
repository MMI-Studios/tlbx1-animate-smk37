@echo off
rem Serves the Animate updater at http://127.0.0.1:8795/web/update.html
rem Use Chrome or Edge: the updater needs Web MIDI with SysEx.
cd /d "%~dp0.."
set PY=python
where python >nul 2>nul || set PY=py
where %PY% >nul 2>nul || (echo Python was not found. Install it from python.org, then run this again. & pause & exit /b 1)
echo Starting the updater server... keep this window open (Ctrl+C to stop).
rem Open Edge a moment after the server starts.
start "" cmd /c "timeout /t 2 /nobreak >nul & start msedge http://127.0.0.1:8795/web/update.html"
%PY% -m http.server 8795 --bind 127.0.0.1 --directory "%~dp0.."
echo.
echo The server stopped. If you saw an error above, it explains why.
pause
