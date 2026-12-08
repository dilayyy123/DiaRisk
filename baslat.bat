@echo off
cd /d "%~dp0"
set PY=py
where py >nul 2>nul || set PY=python
if not exist .venv\Scripts\python.exe %PY% -m venv .venv || goto hata
.venv\Scripts\python -m pip install -r requirements.txt || goto hata
if not exist model.joblib .venv\Scripts\python train.py || goto hata
echo Site: http://localhost:8000
.venv\Scripts\python app.py
:hata
pause
