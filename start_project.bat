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

echo Installing Node.js dependencies...
cd ..\frontend
call npm install
echo.

echo Starting React frontend server...
start "Frontend Server" cmd /k "npm start"
echo Frontend server starting on http://localhost:3000
echo.

echo Both servers are starting...
echo Backend: http://localhost:5000
echo Frontend: http://localhost:3000
echo.
echo The AI chatbot is now available on all pages!
echo Click the chat button in the bottom-right corner to start chatting.
echo.
pause