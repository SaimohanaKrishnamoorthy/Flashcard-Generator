@echo off
echo 🎯 Starting Smart Flashcards for Kids Application...
echo.

echo 🔧 Starting Backend Server...
cd backend
start "Backend Server" cmd /k "python app.py"
cd ..

echo 🎨 Starting Frontend Server...
cd frontend
start "Frontend Server" cmd /k "npm start"
cd ..

echo.
echo ✅ Both servers are starting!
echo 🌐 Frontend will be available at: http://localhost:3000
echo 🔧 Backend API available at: http://localhost:5000
echo.
echo 📝 Note: Make sure you have installed all dependencies:
echo    Backend: pip install -r backend/requirements.txt
echo    Frontend: npm install (in frontend directory)
echo.
pause