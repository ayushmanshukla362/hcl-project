@echo off
cd /d "%~dp0"
echo Launching Sales Performance Dashboard...
python -m streamlit run dashboard\app.py
pause
