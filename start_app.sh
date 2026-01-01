#!/bin/bash

echo "🎯 Starting Smart Flashcards for Kids Application..."
echo ""

echo "🔧 Starting Backend Server..."
cd backend
python app.py &
BACKEND_PID=$!
cd ..

echo "🎨 Starting Frontend Server..."
cd frontend
npm start &
FRONTEND_PID=$!
cd ..

echo ""
echo "✅ Both servers are starting!"
echo "🌐 Frontend will be available at: http://localhost:3000"
echo "🔧 Backend API available at: http://localhost:5000"
echo ""
echo "📝 Note: Make sure you have installed all dependencies:"
echo "   Backend: pip install -r backend/requirements.txt"
echo "   Frontend: npm install (in frontend directory)"
echo ""
echo "Press Ctrl+C to stop both servers"

# Function to cleanup background processes
cleanup() {
    echo ""
    echo "🛑 Stopping servers..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    echo "✅ Servers stopped!"
    exit 0
}

# Set trap to cleanup on script exit
trap cleanup SIGINT SIGTERM

# Wait for user input
wait