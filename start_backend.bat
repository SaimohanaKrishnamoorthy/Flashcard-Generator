@echo off
echo Starting Smart Flashcards Backend...
cd /d "%~dp0backend"
echo Backend directory: %cd%
python app.py
pause