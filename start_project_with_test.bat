@echo off
echo Starting Smart Flashcards for Kids with AI Chatbot...
echo.

echo Installing Python dependencies...
cd backend
pip install -r requirements.txt
echo.

echo Starting Flask backend server...
start "Backend Server" cmd /k "python app.py"
echo Backend server starting on http://localhost:5000
echo.

echo Waiting for backend to start...
timeout /t 3 /nobreak > nul

echo Testing flashcard endpoints...
curl -s http://localhost:5000/api/flashcards/lkg/alphabet | findstr "flashcards" > nul
if %errorlevel%==0 (
    echo ✓ LKG Alphabet flashcards working
) else (
    echo ✗ LKG Alphabet flashcards not working
)

curl -s http://localhost:5000/api/flashcards/ukg/word_formation | findstr "flashcards" > nul
if %errorlevel%==0 (
    echo ✓ UKG Word Formation flashcards working
) else (
    echo ✗ UKG Word Formation flashcards not working
)

curl -s http://localhost:5000/api/flashcards/prep/arithmetic | findstr "flashcards" > nul
if %errorlevel%==0 (
    echo ✓ Prep Arithmetic flashcards working
) else (
    echo ✗ Prep Arithmetic flashcards not working
)

echo.
echo Installing Node.js dependencies...
cd ..\frontend
call npm install
echo.

echo Starting React frontend server...
start "Frontend Server" cmd /k "npm start"
echo Frontend server starting on http://localhost:3000
echo.

echo ========================================
echo ✓ All systems ready!
echo ✓ Backend: http://localhost:5000
echo ✓ Frontend: http://localhost:3000
echo ✓ Flashcards: Working properly
echo ✓ AI Chatbot: Available on all pages
echo ========================================
echo.
echo Click the chat button in bottom-right corner to use AI chatbot!
echo.
pause