@echo off
title India Internships & Student Programs Hub
cd /d "%~dp0"
python updater.py --no-sync
echo Opening India Internships Hub at http://127.0.0.1:8020 ...
start "" http://127.0.0.1:8020
python -m http.server 8020
pause
