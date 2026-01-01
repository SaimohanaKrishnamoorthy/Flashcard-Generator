from flask import Flask, request, jsonify, session
from flask_cors import CORS
from flask_jwt_extended import JWTManager, jwt_required, create_access_token, get_jwt_identity
from collections import defaultdict
import threading
import random
from database import db
from datetime import timedelta
from chatbot import KidzChatbot
from visual_ai_agent import VisualAIAgent
from voice_ai_agent import VoiceAIAgent
from datetime import datetime

app = Flask(__name__)
app.config['JWT_SECRET_KEY'] = 'your-secret-string'  # Change this in production
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)
app.secret_key = 'your-secret-key'  # Change this in production

CORS(app)  # Enable CORS for all routes
jwt = JWTManager(app)

# Initialize AI agents
chatbot = KidzChatbot()
visual_ai = VisualAIAgent()
voice_ai = VoiceAIAgent()

# Comprehensive flashcards data organized by grade level
FLASHCARDS = {
    "lkg": {
        "alphabet": [
            {"letter": "A", "word": "Apple", "image": "https://images.unsplash.com/photo-1568702846914-96b305d2aaeb?w=400&h=300&fit=crop", "sound": "/static/sounds/apple.mp3"},
            {"letter": "B", "word": "Ball", "image": "https://images.unsplash.com/photo-1551698618-1dfe5d97d256?w=400&h=300&fit=crop", "sound": "/static/sounds/ball.mp3"},
            {"letter": "C", "word": "Cat", "image": "https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?w=400&h=300&fit=crop", "sound": "/static/sounds/cat.mp3"},
            {"letter": "D", "word": "Dog", "image": "https://images.unsplash.com/photo-1552053831-71594a27632d?w=400&h=300&fit=crop", "sound": "/static/sounds/dog.mp3"},
            {"letter": "E", "word": "Elephant", "image": "https://images.unsplash.com/photo-1564760055775-d63b17a55c44?w=400&h=300&fit=crop", "sound": "/static/sounds/elephant.mp3"},
            {"letter": "F", "word": "Fish", "image": "https://images.unsplash.com/photo-1535591273668-578e31182c4f?w=400&h=300&fit=crop", "sound": "/static/sounds/fish.mp3"},
            {"letter": "G", "word": "Giraffe", "image": "https://images.unsplash.com/photo-1547036967-23d11aacaee0?w=400&h=300&fit=crop", "sound": "/static/sounds/giraffe.mp3"},
            {"letter": "H", "word": "House", "image": "https://images.unsplash.com/photo-1570129477492-45c003edd2be?w=400&h=300&fit=crop", "sound": "/static/sounds/house.mp3"},
            {"letter": "I", "word": "Ice", "image": "https://images.unsplash.com/photo-1578662996442-48f60103fc96?w=400&h=300&fit=crop", "sound": "/static/sounds/ice.mp3"},
            {"letter": "J", "word": "Juice", "image": "https://images.unsplash.com/photo-1622597467836-f3285f2131b8?w=400&h=300&fit=crop", "sound": "/static/sounds/juice.mp3"},
            {"letter": "K", "word": "Kite", "image": "https://images.unsplash.com/photo-1578662996442-48f60103fc96?w=400&h=300&fit=crop", "sound": "/static/sounds/kite.mp3"},
            {"letter": "L", "word": "Lion", "image": "https://images.unsplash.com/photo-1546182990-dffeafbe841d?w=400&h=300&fit=crop", "sound": "/static/sounds/lion.mp3"},
            {"letter": "M", "word": "Moon", "image": "https://images.unsplash.com/photo-1446776653964-20c1d3a81b06?w=400&h=300&fit=crop", "sound": "/static/sounds/moon.mp3"},
            {"letter": "N", "word": "Nest", "image": "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?w=400&h=300&fit=crop", "sound": "/static/sounds/nest.mp3"},
            {"letter": "O", "word": "Orange", "image": "https://images.unsplash.com/photo-1547036967-23d11aacaee0?w=400&h=300&fit=crop", "sound": "/static/sounds/orange.mp3"},
            {"letter": "P", "word": "Parrot", "image": "https://images.unsplash.com/photo-1444927714506-8492d94b5ba0?w=400&h=300&fit=crop", "sound": "/static/sounds/parrot.mp3"},
            {"letter": "Q", "word": "Queen", "image": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&h=300&fit=crop", "sound": "/static/sounds/queen.mp3"},
            {"letter": "R", "word": "Rabbit", "image": "https://images.unsplash.com/photo-1585110396000-c9ffd4e4b308?w=400&h=300&fit=crop", "sound": "/static/sounds/rabbit.mp3"},
            {"letter": "S", "word": "Sun", "image": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=300&fit=crop", "sound": "/static/sounds/sun.mp3"},
            {"letter": "T", "word": "Tiger", "image": "https://images.unsplash.com/photo-1551836022-deb4988cc6c0?w=400&h=300&fit=crop", "sound": "/static/sounds/tiger.mp3"},
            {"letter": "U", "word": "Umbrella", "image": "https://images.unsplash.com/photo-1578662996442-48f60103fc96?w=400&h=300&fit=crop", "sound": "/static/sounds/umbrella.mp3"},
            {"letter": "V", "word": "Van", "image": "https://images.unsplash.com/photo-1544620347-c4fd4a3d5957?w=400&h=300&fit=crop", "sound": "/static/sounds/van.mp3"},
            {"letter": "W", "word": "Water", "image": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=300&fit=crop", "sound": "/static/sounds/water.mp3"},
            {"letter": "X", "word": "Xray", "image": "https://images.unsplash.com/photo-1559757148-5c350d0d3c56?w=400&h=300&fit=crop", "sound": "/static/sounds/xray.mp3"},
            {"letter": "Y", "word": "Yak", "image": "https://images.unsplash.com/photo-1516467508483-a7212febe31a?w=400&h=300&fit=crop", "sound": "/static/sounds/yak.mp3"},
            {"letter": "Z", "word": "Zebra", "image": "https://images.unsplash.com/photo-1551836022-deb4988cc6c0?w=400&h=300&fit=crop", "sound": "/static/sounds/zebra.mp3"},
        ],
        "numbers": [
            {"number": "1", "word": "One", "image": "https://images.unsplash.com/photo-1594736797933-d0401ba2fe65?w=400&h=300&fit=crop", "sound": "/static/sounds/one.mp3"},
            {"number": "2", "word": "Two", "image": "https://images.unsplash.com/photo-1594736797933-d0401ba2fe65?w=400&h=300&fit=crop", "sound": "/static/sounds/two.mp3"},
            {"number": "3", "word": "Three", "image": "https://images.unsplash.com/photo-1594736797933-d0401ba2fe65?w=400&h=300&fit=crop", "sound": "/static/sounds/three.mp3"},
            {"number": "4", "word": "Four", "image": "https://images.unsplash.com/photo-1593766827228-8737b4534aa6?w=400&h=300&fit=crop", "sound": "/static/sounds/four.mp3"},
            {"number": "5", "word": "Five", "image": "https://images.unsplash.com/photo-1490750967868-88aa4486c946?w=400&h=300&fit=crop", "sound": "/static/sounds/five.mp3"},
            {"number": "6", "word": "Six", "image": "https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?w=400&h=300&fit=crop", "sound": "/static/sounds/six.mp3"},
            {"number": "7", "word": "Seven", "image": "https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?w=400&h=300&fit=crop", "sound": "/static/sounds/seven.mp3"},
            {"number": "8", "word": "Eight", "image": "https://images.unsplash.com/photo-1547036967-23d11aacaee0?w=400&h=300&fit=crop", "sound": "/static/sounds/eight.mp3"},
            {"number": "9", "word": "Nine", "image": "https://images.unsplash.com/photo-1593766827228-8737b4534aa6?w=400&h=300&fit=crop", "sound": "/static/sounds/nine.mp3"},
            {"number": "10", "word": "Ten", "image": "https://images.unsplash.com/photo-1490750967868-88aa4486c946?w=400&h=300&fit=crop", "sound": "/static/sounds/ten.mp3"},
        ],
        "colors": [
            {"color": "Red", "example": "Apple", "hex": "#FF0000", "sound": "/static/sounds/red.mp3"},
            {"color": "Blue", "example": "Sky", "hex": "#0000FF", "sound": "/static/sounds/blue.mp3"},
            {"color": "Green", "example": "Grass", "hex": "#00FF00", "sound": "/static/sounds/green.mp3"},
            {"color": "Yellow", "example": "Sun", "hex": "#FFFF00", "sound": "/static/sounds/yellow.mp3"},
            {"color": "Orange", "example": "Orange", "hex": "#FFA500", "sound": "/static/sounds/orange.mp3"},
            {"color": "Purple", "example": "Grapes", "hex": "#800080", "sound": "/static/sounds/purple.mp3"},
            {"color": "Pink", "example": "Flower", "hex": "#FFC0CB", "sound": "/static/sounds/pink.mp3"},
            {"color": "Brown", "example": "Tree", "hex": "#A52A2A", "sound": "/static/sounds/brown.mp3"},
        ],
        "animals": [
            {"name": "Lion", "sound_makes": "Roar", "image": "https://images.unsplash.com/photo-1546182990-dffeafbe841d?w=400&h=300&fit=crop", "sound": "/static/sounds/lion.mp3"},
            {"name": "Cow", "sound_makes": "Moo", "image": "https://images.unsplash.com/photo-1516467508483-a7212febe31a?w=400&h=300&fit=crop", "sound": "/static/sounds/cow.mp3"},
            {"name": "Dog", "sound_makes": "Bark", "image": "https://images.unsplash.com/photo-1552053831-71594a27632d?w=400&h=300&fit=crop", "sound": "/static/sounds/dog.mp3"},
            {"name": "Cat", "sound_makes": "Meow", "image": "https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?w=400&h=300&fit=crop", "sound": "/static/sounds/cat.mp3"},
            {"name": "Elephant", "sound_makes": "Trumpet", "image": "https://images.unsplash.com/photo-1564760055775-d63b17a55c44?w=400&h=300&fit=crop", "sound": "/static/sounds/elephant.mp3"},
            {"name": "Duck", "sound_makes": "Quack", "image": "https://images.unsplash.com/photo-1444927714506-8492d94b5ba0?w=400&h=300&fit=crop", "sound": "/static/sounds/duck.mp3"},
            {"name": "Horse", "sound_makes": "Neigh", "image": "https://images.unsplash.com/photo-1516467508483-a7212febe31a?w=400&h=300&fit=crop", "sound": "/static/sounds/horse.mp3"},
            {"name": "Sheep", "sound_makes": "Baa", "image": "https://images.unsplash.com/photo-1516467508483-a7212febe31a?w=400&h=300&fit=crop", "sound": "/static/sounds/sheep.mp3"},
        ],
        "fruits": [
            {"name": "Apple", "color": "Red", "image": "https://images.unsplash.com/photo-1568702846914-96b305d2aaeb?w=400&h=300&fit=crop", "sound": "/static/sounds/apple.mp3"},
            {"name": "Banana", "color": "Yellow", "image": "https://images.unsplash.com/photo-1571091718767-18b5b1457add?w=400&h=300&fit=crop", "sound": "/static/sounds/banana.mp3"},
            {"name": "Orange", "color": "Orange", "image": "https://images.unsplash.com/photo-1580052614034-c55d20bfee3b?w=400&h=300&fit=crop", "sound": "/static/sounds/orange.mp3"},
            {"name": "Grapes", "color": "Purple", "image": "https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?w=400&h=300&fit=crop", "sound": "/static/sounds/grapes.mp3"},
            {"name": "Strawberry", "color": "Red", "image": "https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?w=400&h=300&fit=crop", "sound": "/static/sounds/strawberry.mp3"},
            {"name": "Mango", "color": "Yellow", "image": "https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?w=400&h=300&fit=crop", "sound": "/static/sounds/mango.mp3"},
        ],
        "shapes": [
            {"name": "Circle", "sides": "0", "example": "Ball", "image": "https://images.unsplash.com/photo-1593766827228-8737b4534aa6?w=400&h=300&fit=crop", "sound": "/static/sounds/circle.mp3"},
            {"name": "Square", "sides": "4", "example": "Window", "image": "https://images.unsplash.com/photo-1564013799919-ab600027ffc6?w=400&h=300&fit=crop", "sound": "/static/sounds/square.mp3"},
            {"name": "Triangle", "sides": "3", "example": "Pizza Slice", "image": "https://images.unsplash.com/photo-1565299624946-b28f40a0ca4b?w=400&h=300&fit=crop", "sound": "/static/sounds/triangle.mp3"},
            {"name": "Rectangle", "sides": "4", "example": "Door", "image": "https://images.unsplash.com/photo-1564013799919-ab600027ffc6?w=400&h=300&fit=crop", "sound": "/static/sounds/rectangle.mp3"},
        ]
    },
    "ukg": {
        "word_formation": [
            {"word": "CAT", "letters": ["C", "A", "T"], "image": "https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?w=400&h=300&fit=crop", "sound": "/static/sounds/cat.mp3"},
            {"word": "SUN", "letters": ["S", "U", "N"], "image": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=300&fit=crop", "sound": "/static/sounds/sun.mp3"},
            {"word": "DOG", "letters": ["D", "O", "G"], "image": "https://images.unsplash.com/photo-1552053831-71594a27632d?w=400&h=300&fit=crop", "sound": "/static/sounds/dog.mp3"},
            {"word": "BAT", "letters": ["B", "A", "T"], "image": "https://images.unsplash.com/photo-1578662996442-48f60103fc96?w=400&h=300&fit=crop", "sound": "/static/sounds/bat.mp3"},
            {"word": "HAT", "letters": ["H", "A", "T"], "image": "https://images.unsplash.com/photo-1521369909029-2afed882baee?w=400&h=300&fit=crop", "sound": "/static/sounds/hat.mp3"},
            {"word": "BUS", "letters": ["B", "U", "S"], "image": "https://images.unsplash.com/photo-1544620347-c4fd4a3d5957?w=400&h=300&fit=crop", "sound": "/static/sounds/bus.mp3"},
        ],
        "math": [
            {"question": "2 + 1", "answer": "3", "type": "addition", "image": "https://images.unsplash.com/photo-1509909756405-be0199881695?w=400&h=300&fit=crop"},
            {"question": "5 - 2", "answer": "3", "type": "subtraction", "image": "https://images.unsplash.com/photo-1558618047-3c8c76ca7d13?w=400&h=300&fit=crop"},
            {"question": "3 + 2", "answer": "5", "type": "addition", "image": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=400&h=300&fit=crop"},
            {"question": "4 - 1", "answer": "3", "type": "subtraction", "image": "https://images.unsplash.com/photo-1509909756405-be0199881695?w=400&h=300&fit=crop"},
            {"question": "6 + 1", "answer": "7", "type": "addition", "image": "https://images.unsplash.com/photo-1558618047-3c8c76ca7d13?w=400&h=300&fit=crop"},
            {"question": "8 - 3", "answer": "5", "type": "subtraction", "image": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=400&h=300&fit=crop"},
        ],
        "shapes": [
            {"name": "Circle", "sides": "0", "example": "Ball", "image": "https://images.unsplash.com/photo-1593766827228-8737b4534aa6?w=400&h=300&fit=crop", "sound": "/static/sounds/circle.mp3"},
            {"name": "Square", "sides": "4", "example": "Box", "image": "https://images.unsplash.com/photo-1558618047-3c8c76ca7d13?w=400&h=300&fit=crop", "sound": "/static/sounds/square.mp3"},
            {"name": "Triangle", "sides": "3", "example": "Roof", "image": "https://images.unsplash.com/photo-1564013799919-ab600027ffc6?w=400&h=300&fit=crop", "sound": "/static/sounds/triangle.mp3"},
            {"name": "Rectangle", "sides": "4", "example": "Book", "image": "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=400&h=300&fit=crop", "sound": "/static/sounds/rectangle.mp3"},
        ],
        "body_parts": [
            {"name": "Eyes", "function": "See", "image": "https://images.unsplash.com/photo-1559757148-5c350d0d3c56?w=400&h=300&fit=crop", "sound": "/static/sounds/eyes.mp3"},
            {"name": "Hands", "function": "Touch", "image": "https://images.unsplash.com/photo-1559757175-0eb30cd8c063?w=400&h=300&fit=crop", "sound": "/static/sounds/hands.mp3"},
            {"name": "Ears", "function": "Hear", "image": "https://images.unsplash.com/photo-1559757148-5c350d0d3c56?w=400&h=300&fit=crop", "sound": "/static/sounds/ears.mp3"},
            {"name": "Nose", "function": "Smell", "image": "https://images.unsplash.com/photo-1559757148-5c350d0d3c56?w=400&h=300&fit=crop", "sound": "/static/sounds/nose.mp3"},
        ],
        "missing_letters": [
            {"word": "C_T", "missing": "A", "complete": "CAT", "image": "https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?w=400&h=300&fit=crop"},
            {"word": "D_G", "missing": "O", "complete": "DOG", "image": "https://images.unsplash.com/photo-1552053831-71594a27632d?w=400&h=300&fit=crop"},
            {"word": "S_N", "missing": "U", "complete": "SUN", "image": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=300&fit=crop"},
            {"word": "B_T", "missing": "A", "complete": "BAT", "image": "https://images.unsplash.com/photo-1578662996442-48f60103fc96?w=400&h=300&fit=crop"},
        ]
    },
    "prep": {
        "arithmetic": [
            {"question": "12 + 8", "answer": "20", "type": "addition", "image": "https://images.unsplash.com/photo-1558618047-3c8c76ca7d13?w=400&h=300&fit=crop"},
            {"question": "15 - 7", "answer": "8", "type": "subtraction", "image": "https://images.unsplash.com/photo-1509909756405-be0199881695?w=400&h=300&fit=crop"},
            {"question": "6 × 3", "answer": "18", "type": "multiplication", "image": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=400&h=300&fit=crop"},
            {"question": "20 ÷ 4", "answer": "5", "type": "division", "image": "https://images.unsplash.com/photo-1558618047-3c8c76ca7d13?w=400&h=300&fit=crop"},
            {"question": "25 + 15", "answer": "40", "type": "addition", "image": "https://images.unsplash.com/photo-1558618047-3c8c76ca7d13?w=400&h=300&fit=crop"},
            {"question": "30 - 12", "answer": "18", "type": "subtraction", "image": "https://images.unsplash.com/photo-1509909756405-be0199881695?w=400&h=300&fit=crop"},
        ],
        "spelling": [
            {"word": "ELEPHANT", "difficulty": "medium", "image": "https://images.unsplash.com/photo-1564760055775-d63b17a55c44?w=400&h=300&fit=crop"},
            {"word": "BUTTERFLY", "difficulty": "hard", "image": "https://images.unsplash.com/photo-1444927714506-8492d94b5ba0?w=400&h=300&fit=crop"},
            {"word": "RAINBOW", "difficulty": "medium", "image": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=300&fit=crop"},
            {"word": "MOUNTAIN", "difficulty": "hard", "image": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=300&fit=crop"},
            {"word": "FLOWER", "difficulty": "medium", "image": "https://images.unsplash.com/photo-1490750967868-88aa4486c946?w=400&h=300&fit=crop"},
            {"word": "COMPUTER", "difficulty": "hard", "image": "https://images.unsplash.com/photo-1484807352052-23338990c6c6?w=400&h=300&fit=crop"},
        ],
        "vocabulary": [
            {"word": "Happy", "meaning": "Feeling joy", "example": "I am happy today", "image": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&h=300&fit=crop"},
            {"word": "Brave", "meaning": "Not afraid", "example": "The brave firefighter saved the cat", "image": "https://images.unsplash.com/photo-1551836022-deb4988cc6c0?w=400&h=300&fit=crop"},
            {"word": "Kind", "meaning": "Being nice", "example": "She is very kind to animals", "image": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&h=300&fit=crop"},
            {"word": "Smart", "meaning": "Very clever", "example": "The smart student solved the puzzle", "image": "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=400&h=300&fit=crop"},
            {"word": "Strong", "meaning": "Having power", "example": "The strong man lifted the box", "image": "https://images.unsplash.com/photo-1551836022-deb4988cc6c0?w=400&h=300&fit=crop"},
        ],
        "science": [
            {"topic": "Weather", "question": "What makes rain?", "answer": "Clouds", "image": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=300&fit=crop"},
            {"topic": "Animals", "question": "Which animal is the king of jungle?", "answer": "Lion", "image": "https://images.unsplash.com/photo-1546182990-dffeafbe841d?w=400&h=300&fit=crop"},
            {"topic": "Plants", "question": "What do plants need to grow?", "answer": "Water and sunlight", "image": "https://images.unsplash.com/photo-1490750967868-88aa4486c946?w=400&h=300&fit=crop"},
            {"topic": "Solar System", "question": "Which planet is closest to the sun?", "answer": "Mercury", "image": "https://images.unsplash.com/photo-1446776653964-20c1d3a81b06?w=400&h=300&fit=crop"},
            {"topic": "Human Body", "question": "How many bones are in human body?", "answer": "206", "image": "https://images.unsplash.com/photo-1559757148-5c350d0d3c56?w=400&h=300&fit=crop"},
        ],
        "reading": [
            {"title": "The Ant and Grasshopper", "moral": "Work hard", "image": "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=400&h=300&fit=crop"},
            {"title": "The Tortoise and Hare", "moral": "Slow and steady wins", "image": "https://images.unsplash.com/photo-1585110396000-c9ffd4e4b308?w=400&h=300&fit=crop"},
            {"title": "The Lion and Mouse", "moral": "Kindness matters", "image": "https://images.unsplash.com/photo-1546182990-dffeafbe841d?w=400&h=300&fit=crop"},
            {"title": "The Boy Who Cried Wolf", "moral": "Always tell truth", "image": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&h=300&fit=crop"},
        ]
    }
}

# YouTube educational videos by category - Using verified working video IDs
YOUTUBE_VIDEOS = {
    "lkg": {
        "alphabet": [
            {"title": "ABC Song - Alphabet Song", "video_id": "75p-N9YKqNo"},
            {"title": "Learn ABC with Animals", "video_id": "pWepfJ-8XU0"},
            {"title": "Phonics Song for Kids", "video_id": "saF3-f0XWAY"}
        ],
        "numbers": [
            {"title": "Numbers Song 1-10", "video_id": "Aq4UAI2IdgE"},
            {"title": "Counting 1 to 20", "video_id": "0TgLtF3PMOc"},
            {"title": "Number Recognition", "video_id": "DR-cfDsHCGA"}
        ],
        "colors": [
            {"title": "Colors Song for Children", "video_id": "tkpfg-1FJLU"},
            {"title": "Learn Colors for Kids", "video_id": "rNaOy_Ai8hE"},
            {"title": "Rainbow Colors", "video_id": "SLZcWGQQsmg"}
        ],
        "animals": [
            {"title": "Animal Sounds Song", "video_id": "t99ULJjCsaM"},
            {"title": "Farm Animals", "video_id": "_6HzoUcx3eo"},
            {"title": "Wild Animals", "video_id": "OwRmivbNgQk"}
        ],
        "fruits": [
            {"title": "Fruits Song", "video_id": "gvwHbMbmukw"},
            {"title": "Learn Fruit Names", "video_id": "dKJyS2--5rY"},
            {"title": "Healthy Fruits", "video_id": "GqcP_0hwGMc"}
        ],
        "shapes": [
            {"title": "Shapes Song", "video_id": "WTeqUejf3D0"},
            {"title": "Learn Shapes", "video_id": "TJhfi7dWKaY"},
            {"title": "Basic Shapes", "video_id": "FTVq7zn7jdE"}
        ]
    },
    "ukg": {
        "word_formation": [
            {"title": "Phonics Song", "video_id": "saF3-f0XWAY"},
            {"title": "CVC Words", "video_id": "BqhXUW_v-1s"},
            {"title": "Three Letter Words", "video_id": "TvMyssfAUx0"}
        ],
        "math": [
            {"title": "Addition Song", "video_id": "Aq4UAI2IdgE"},
            {"title": "Subtraction Song", "video_id": "0TgLtF3PMOc"},
            {"title": "Simple Math", "video_id": "DR-cfDsHCGA"}
        ],
        "shapes": [
            {"title": "2D Shapes", "video_id": "WTeqUejf3D0"},
            {"title": "Shapes and Colors", "video_id": "TJhfi7dWKaY"},
            {"title": "Geometry for Kids", "video_id": "FTVq7zn7jdE"}
        ],
        "body_parts": [
            {"title": "Body Parts Song", "video_id": "h4eueDYPTIg"},
            {"title": "Head Shoulders Knees", "video_id": "ZanHgPprl-0"},
            {"title": "Five Senses", "video_id": "q1xNuU7gaAQ"}
        ],
        "missing_letters": [
            {"title": "Missing Letters", "video_id": "saF3-f0XWAY"},
            {"title": "Fill in Blanks", "video_id": "pWepfJ-8XU0"},
            {"title": "Letter Recognition", "video_id": "75p-N9YKqNo"}
        ]
    },
    "prep": {
        "arithmetic": [
            {"title": "Addition & Subtraction", "video_id": "Aq4UAI2IdgE"},
            {"title": "Multiplication Song", "video_id": "0TgLtF3PMOc"},
            {"title": "Division for Kids", "video_id": "DR-cfDsHCGA"}
        ],
        "spelling": [
            {"title": "Spelling Rules", "video_id": "saF3-f0XWAY"},
            {"title": "Long Words", "video_id": "pWepfJ-8XU0"},
            {"title": "Phonics & Spelling", "video_id": "75p-N9YKqNo"}
        ],
        "vocabulary": [
            {"title": "Vocabulary Building", "video_id": "h4eueDYPTIg"},
            {"title": "Word Meanings", "video_id": "q1xNuU7gaAQ"},
            {"title": "Synonyms & Antonyms", "video_id": "ZanHgPprl-0"}
        ],
        "science": [
            {"title": "Science for Kids", "video_id": "KRZF5tPUFoo"},
            {"title": "Solar System", "video_id": "BZ-qLUIj_A0"},
            {"title": "Plants & Animals", "video_id": "StJbS_-InJI"}
        ],
        "reading": [
            {"title": "Moral Stories", "video_id": "l4WNrvVjiTw"},
            {"title": "Reading Skills", "video_id": "6yRJH2W_dAM"},
            {"title": "Story Time", "video_id": "dFzAU3u06Ps"}
        ]
    }
}

# In-memory storage for progress entries
_progress_lock = threading.Lock()
progress_entries = []  # each entry: {"category": str, "accuracy": float, "time": float, "activity": str, "grade": str, "topic": str}

# Try to use scikit-learn for a simple ML-based recommender; otherwise fallback to heuristic
use_sklearn = False
model = None

try:
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.preprocessing import StandardScaler
    import numpy as np

    # Create a small synthetic training set mapping (accuracy, time) -> recommended activity
    # Labels: 0=flashcards, 1=quiz, 2=game
    X_synth = np.array([
        [0.30, 300],  # low accuracy, long time -> review flashcards
        [0.50, 180],
        [0.80, 120],  # high accuracy, short time -> try quiz or game
        [0.90, 90],
        [0.60, 200],
        [0.40, 250],
        [0.85, 100],
    ])
    y_synth = np.array([0, 0, 1, 2, 1, 0, 2])

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_synth)
    model = KNeighborsClassifier(n_neighbors=3)
    model.fit(X_scaled, y_synth)
    use_sklearn = True
except Exception as e:
    # surface underlying import/build issues so environments without wheels can diagnose quickly
    print(f"Failed to initialize scikit-learn model: {e}")
    use_sklearn = False





@app.route("/")
def welcome():
    return jsonify({"message": "Welcome to the Kidz learning backend.", "status": "running", "timestamp": datetime.now().isoformat()})

@app.route("/health")
def health_check():
    return jsonify({"status": "healthy", "services": {"database": "connected" if db.connection else "disconnected", "ai_agents": "active"}, "timestamp": datetime.now().isoformat()})


@app.route("/api/flashcards/<grade>/<topic>")
def get_flashcards(grade, topic):
    if grade not in FLASHCARDS or topic not in FLASHCARDS[grade]:
        return jsonify({"error": "Unknown grade or topic"}), 404
    cards = FLASHCARDS[grade][topic]
    return jsonify({"grade": grade, "topic": topic, "flashcards": cards})


@app.route("/api/flashcards/<grade>")
def get_all_flashcards_for_grade(grade):
    if grade not in FLASHCARDS:
        return jsonify({"error": "Unknown grade"}), 404
    return jsonify({"grade": grade, "topics": FLASHCARDS[grade]})


@app.route("/api/quiz/<grade>/<topic>")
def get_quiz(grade, topic):
    if grade not in FLASHCARDS or topic not in FLASHCARDS[grade]:
        return jsonify({"error": "Unknown grade or topic"}), 404
    
    cards = FLASHCARDS[grade][topic]
    questions = []
    
    # Generate different types of questions based on grade and topic
    if grade == "lkg":
        questions = generate_lkg_quiz(cards, topic)
    elif grade == "ukg":
        questions = generate_ukg_quiz(cards, topic)
    elif grade == "prep":
        questions = generate_prep_quiz(cards, topic)
    
    return jsonify({"grade": grade, "topic": topic, "quiz": questions})


@app.route("/api/games/<grade>/<game_type>")
def get_game(grade, game_type):
    if grade not in FLASHCARDS:
        return jsonify({"error": "Unknown grade"}), 404
    
    game_data = generate_game_data(grade, game_type)
    return jsonify({"grade": grade, "game_type": game_type, "game_data": game_data})


@app.route("/api/videos/<grade>")
def get_videos(grade):
    if grade not in YOUTUBE_VIDEOS:
        return jsonify({"error": "Unknown grade"}), 404
    return jsonify({"grade": grade, "videos": YOUTUBE_VIDEOS[grade]})

@app.route("/api/videos/<grade>/<topic>")
def get_topic_videos(grade, topic):
    if grade not in YOUTUBE_VIDEOS or topic not in YOUTUBE_VIDEOS[grade]:
        return jsonify({"error": "Unknown grade or topic"}), 404
    return jsonify({"grade": grade, "topic": topic, "videos": YOUTUBE_VIDEOS[grade][topic]})


@app.route("/api/progress", methods=["POST"])
def post_progress():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Invalid or missing JSON"}), 400

    try:
        accuracy = float(data.get("accuracy"))
        time_spent = float(data.get("time"))
        category = data.get("category", "unknown")
        activity = data.get("activity", "unknown")
        grade = data.get("grade", "unknown")
        topic = data.get("topic", "unknown")
        user_id = data.get("user_id", 1)
    except Exception:
        return jsonify({"error": "Malformed data; expected numeric 'accuracy' and 'time'"}), 400

    # Always save to memory for immediate display
    entry = {
        "category": category, 
        "accuracy": accuracy, 
        "time": time_spent, 
        "activity": activity,
        "grade": grade,
        "topic": topic,
        "created_at": datetime.now().isoformat(),
        "user_id": user_id
    }
    with _progress_lock:
        progress_entries.append(entry)

    # Try to save to database, but don't fail if it doesn't work
    progress_id = None
    try:
        if db and db.connection:
            progress_id = db.save_progress(user_id, grade, topic, activity, accuracy, int(time_spent))
    except Exception as e:
        print(f"Database save failed: {e}")

    return jsonify({"status": "ok", "progress_id": progress_id})


@app.route("/api/progress", methods=["GET"])
def get_progress():
    with _progress_lock:
        # Return in-memory progress data for immediate display
        if progress_entries:
            metrics = calculate_progress_metrics(progress_entries)
            return jsonify({
                "entries": progress_entries,
                "metrics": metrics,
                "source": "memory"
            })
    
    # Fallback to database if available
    try:
        if db and db.connection:
            all_progress = db.get_all_progress()
            if all_progress:
                metrics = calculate_progress_metrics(all_progress)
                return jsonify({
                    "entries": all_progress,
                    "metrics": metrics,
                    "source": "database"
                })
    except Exception as e:
        print(f"Database fetch failed: {e}")
    
    return jsonify({"entries": [], "source": "none"})


def calculate_progress_metrics(progress_data):
    """Calculate comprehensive progress metrics"""
    if not progress_data:
        return {
            "total_activities": 0,
            "average_accuracy": 0,
            "total_time_spent": 0,
            "stars_earned": 0,
            "current_streak": 0,
            "topics_completed": [],
            "accuracy_by_category": {},
            "recent_achievements": []
        }
    
    from datetime import datetime, timedelta
    
    total_activities = len(progress_data)
    accuracies = [float(p.get('accuracy', 0)) for p in progress_data]
    avg_accuracy = sum(accuracies) / len(accuracies) if accuracies else 0
    total_time = sum([int(p.get('time_spent', 0)) for p in progress_data])
    
    # Calculate stars (5 stars for >90%, 4 for >80%, etc.)
    stars = sum([
        5 if acc > 0.9 else 4 if acc > 0.8 else 3 if acc > 0.7 else 2 if acc > 0.6 else 1
        for acc in accuracies
    ])
    
    # Calculate streak (consecutive days with activities)
    streak = calculate_streak(progress_data)
    
    # Group by topic
    topics_by_category = {}
    for entry in progress_data:
        cat = entry.get('topic', 'unknown')
        if cat not in topics_by_category:
            topics_by_category[cat] = []
        topics_by_category[cat].append(float(entry.get('accuracy', 0)))
    
    # Calculate accuracy by category
    accuracy_by_cat = {
        cat: round((sum(accs) / len(accs) * 100), 1) if accs else 0
        for cat, accs in topics_by_category.items()
    }
    
    # Determine achievements
    achievements = []
    if avg_accuracy > 0.9:
        achievements.append({"name": "Accuracy Master", "icon": "🏆", "description": "Over 90% average accuracy"})
    if total_activities > 20:
        achievements.append({"name": "Dedicated Learner", "icon": "⭐", "description": "Completed 20+ activities"})
    if streak >= 7:
        achievements.append({"name": "Week Warrior", "icon": "🔥", "description": f"{streak} day streak!"})
    
    return {
        "total_activities": total_activities,
        "average_accuracy": round(avg_accuracy * 100, 1),
        "total_time_spent": total_time,
        "stars_earned": stars,
        "current_streak": streak,
        "topics_completed": list(topics_by_category.keys()),
        "accuracy_by_category": accuracy_by_cat,
        "achievements": achievements
    }


def calculate_streak(progress_data):
    """Calculate consecutive days with activities"""
    if not progress_data:
        return 0
    
    from datetime import datetime, timedelta
    
    # Sort by date
    sorted_data = sorted(progress_data, key=lambda x: x.get('created_at', ''), reverse=True)
    
    streak = 0
    today = datetime.now().date()
    current_date = today
    
    for entry in sorted_data:
        try:
            entry_date = datetime.fromisoformat(entry.get('created_at', '')).date()
            if entry_date == current_date or entry_date == current_date - timedelta(days=1):
                streak += 1
                current_date = entry_date
            else:
                break
        except:
            pass
    
    return streak


@app.route("/api/recommend/<grade>")
def recommend(grade):
    with _progress_lock:
        # Filter progress entries for the specific grade
        grade_entries = [e for e in progress_entries if e.get("grade") == grade]
        if grade_entries:
            last = grade_entries[-1]
        else:
            last = None

    if last and use_sklearn and model is not None:
        try:
            import numpy as np
            x = np.array([[last["accuracy"], last["time"]]])
            x_scaled = scaler.transform(x)
            pred = int(model.predict(x_scaled)[0])
            mapping = {0: "flashcards", 1: "quiz", 2: "game"}
            activity_rec = mapping.get(pred, "flashcards")
            
            # Recommend specific topic based on performance
            topic_rec = recommend_topic_for_grade(grade, grade_entries)
            
            return jsonify({
                "activity": activity_rec, 
                "topic": topic_rec,
                "grade": grade,
                "reason": "model"
            })
        except Exception:
            pass

    # Fallback heuristic
    if not last:
        default_topic = get_default_topic_for_grade(grade)
        return jsonify({
            "activity": "flashcards", 
            "topic": default_topic,
            "grade": grade,
            "reason": "no data"
        })

    acc = last["accuracy"]
    t = last["time"]
    if acc < 0.6:
        rec = "flashcards"
    elif acc >= 0.6 and acc < 0.85:
        rec = "quiz"
    else:
        rec = "game"

    if t > 400 and rec == "game":
        rec = "quiz"

    topic_rec = recommend_topic_for_grade(grade, grade_entries)
    
    return jsonify({
        "activity": rec, 
        "topic": topic_rec,
        "grade": grade,
        "reason": "heuristic"
    })


def generate_lkg_quiz(cards, topic):
    questions = []
    if topic == "alphabet":
        import random
        question_types = [
            "What letter does {word} start with?",
            "Which letter comes first in {word}?",
            "What is the first letter of {word}?",
            "Which letter begins the word {word}?",
            "What letter do you see at the start of {word}?"
        ]
        
        # Generate varied questions for letters
        for i, card in enumerate(cards):
            all_letters = [c["letter"] for c in cards]
            wrong_choices = [l for l in all_letters if l != card["letter"]]
            random.shuffle(wrong_choices)
            choices = [card["letter"]] + wrong_choices[:3]
            random.shuffle(choices)
            
            # Use different question formats
            question_template = question_types[i % len(question_types)]
            
            questions.append({
                "question": question_template.format(word=card['word']),
                "answer": card["letter"],
                "choices": choices,
                "image": card["image"]
            })
            
        # Add some sequence questions
        sequence_questions = [
            {"question": "Which letter comes after A?", "answer": "B", "choices": ["B", "C", "D", "A"], "image": None},
            {"question": "Which letter comes before C?", "answer": "B", "choices": ["A", "B", "D", "E"], "image": None},
            {"question": "What comes after M?", "answer": "N", "choices": ["N", "O", "L", "P"], "image": None},
            {"question": "Which letter comes before Z?", "answer": "Y", "choices": ["X", "Y", "W", "V"], "image": None},
            {"question": "What letter is between N and P?", "answer": "O", "choices": ["O", "M", "Q", "R"], "image": None}
        ]
        questions.extend(sequence_questions)
        
    elif topic == "colors":
        color_questions = [
            {"question": "What color is this?", "answer": card["color"], "choices": [card["color"], "Purple", "Pink", "Brown"], "image": card["image"]}
            for card in cards
        ]
        # Add conceptual color questions
        concept_questions = [
            {"question": "What color is the sun?", "answer": "Yellow", "choices": ["Yellow", "Blue", "Red", "Green"], "image": None},
            {"question": "What color is grass?", "answer": "Green", "choices": ["Green", "Blue", "Yellow", "Red"], "image": None},
            {"question": "What color is the sky?", "answer": "Blue", "choices": ["Blue", "Green", "Yellow", "Red"], "image": None},
            {"question": "What color are strawberries?", "answer": "Red", "choices": ["Red", "Blue", "Yellow", "Green"], "image": None},
            {"question": "What color are carrots?", "answer": "Orange", "choices": ["Orange", "Purple", "Pink", "Brown"], "image": None}
        ]
        questions.extend(color_questions + concept_questions)
        
    elif topic == "numbers":
        for card in cards:
            questions.append({
                "question": f"What number is this?",
                "answer": card["word"],
                "choices": [card["word"], "Two", "Three", "Four"],
                "image": card["image"]
            })
        # Add counting questions
        counting_questions = [
            {"question": "What comes after 3?", "answer": "4", "choices": ["4", "5", "2", "6"], "image": "https://images.unsplash.com/photo-1593766827228-8737b4534aa6?w=400&h=300&fit=crop"},
            {"question": "What comes before 5?", "answer": "4", "choices": ["4", "3", "6", "7"], "image": "https://images.unsplash.com/photo-1490750967868-88aa4486c946?w=400&h=300&fit=crop"},
            {"question": "What comes after 7?", "answer": "8", "choices": ["8", "9", "6", "10"], "image": None},
            {"question": "What comes before 10?", "answer": "9", "choices": ["9", "8", "11", "7"], "image": None}
        ]
        questions.extend(counting_questions)
        
    elif topic == "animals":
        for card in cards:
            questions.extend([
                {"question": f"What animal is this?", "answer": card["name"], "choices": [card["name"], "Tiger", "Bear", "Monkey"], "image": card["image"]},
                {"question": f"What sound does a {card['name']} make?", "answer": card["sound_makes"], "choices": [card["sound_makes"], "Meow", "Woof", "Chirp"], "image": card["image"]}
            ])
            
    elif topic == "fruits":
        for card in cards:
            questions.extend([
                {"question": f"What fruit is this?", "answer": card["name"], "choices": [card["name"], "Mango", "Grapes", "Pineapple"], "image": card["image"]},
                {"question": f"What color is a {card['name']}?", "answer": card["color"], "choices": [card["color"], "Purple", "Black", "White"], "image": card["image"]}
            ])
            
    elif topic == "shapes":
        for card in cards:
            questions.extend([
                {"question": f"What shape is this?", "answer": card["name"], "choices": [card["name"], "Pentagon", "Hexagon", "Oval"], "image": card["image"]},
                {"question": f"How many sides does a {card['name']} have?", "answer": card["sides"], "choices": [card["sides"], "5", "6", "8"], "image": card["image"]},
                {"question": f"What looks like a {card['name']}?", "answer": card["example"], "choices": [card["example"], "Car", "Tree", "House"], "image": card["image"]}
            ])
    
    return questions

def generate_ukg_quiz(cards, topic):
    questions = []
    if topic == "math":
        for card in cards:
            questions.append({
                "question": card["question"],
                "answer": card["answer"],
                "choices": [card["answer"], "1", "2", "6"],
                "type": card["type"]
            })
        # Add word problems
        word_problems = [
            {"question": "Tom has 3 apples. He gets 2 more. How many apples does he have?", "answer": "5", "choices": ["5", "4", "6", "3"], "type": "word_problem"},
            {"question": "There are 4 birds. 1 flies away. How many birds are left?", "answer": "3", "choices": ["3", "2", "4", "5"], "type": "word_problem"}
        ]
        questions.extend(word_problems)
        
    elif topic == "word_formation":
        for card in cards:
            questions.extend([
                {"question": f"What word do these letters make: {' '.join(card['letters'])}?", "answer": card["word"], "choices": [card["word"], "BAT", "RAT", "HAT"], "image": card["image"]},
                {"question": f"How many letters are in {card['word']}?", "answer": str(len(card['word'])), "choices": [str(len(card['word'])), "2", "4", "5"], "image": card["image"]}
            ])
            
    elif topic == "shapes":
        for card in cards:
            questions.extend([
                {"question": f"What shape is this?", "answer": card["name"], "choices": [card["name"], "Pentagon", "Hexagon", "Oval"], "image": card["image"]},
                {"question": f"How many sides does a {card['name']} have?", "answer": card["sides"], "choices": [card["sides"], "5", "6", "8"], "image": card["image"]}
            ])
            
    elif topic == "body_parts":
        for card in cards:
            questions.extend([
                {"question": f"What body part is this?", "answer": card["name"], "choices": [card["name"], "Mouth", "Fingers", "Toes"], "image": card["image"]},
                {"question": f"What do we use {card['name']} for?", "answer": card["function"], "choices": [card["function"], "Walk", "Eat", "Sleep"], "image": card["image"]}
            ])
    
    return questions

def generate_prep_quiz(cards, topic):
    questions = []
    if topic == "arithmetic":
        for card in cards:
            questions.append({
                "question": card["question"],
                "answer": card["answer"],
                "choices": [card["answer"], "10", "15", "25"],
                "type": card["type"]
            })
        # Add word problems
        word_problems = [
            {"question": "A box has 24 chocolates. If 8 are eaten, how many are left?", "answer": "16", "choices": ["16", "14", "18", "12"], "type": "word_problem"},
            {"question": "There are 5 groups of 4 students each. How many students in total?", "answer": "20", "choices": ["20", "15", "25", "18"], "type": "word_problem"}
        ]
        questions.extend(word_problems)
        
    elif topic == "spelling":
        import random
        for card in cards:
            scrambled = list(card["word"])
            random.shuffle(scrambled)
            questions.extend([
                {"question": f"Unscramble these letters: {''.join(scrambled)}", "answer": card["word"], "choices": [card["word"], "TIGER", "MONKEY", "RABBIT"], "image": card["image"]},
                {"question": f"How many letters are in {card['word']}?", "answer": str(len(card["word"])), "choices": [str(len(card["word"])), "5", "6", "9"], "image": card["image"]}
            ])
            
    elif topic == "vocabulary":
        for card in cards:
            questions.extend([
                {"question": f"What does '{card['word']}' mean?", "answer": card["meaning"], "choices": [card["meaning"], "Being sad", "Being angry", "Being tired"], "image": card["image"]},
                {"question": f"Which sentence uses '{card['word']}' correctly?", "answer": card["example"], "choices": [card["example"], "I am sad today", "I am angry now", "I am tired"], "image": card["image"]}
            ])
            
    elif topic == "science":
        for card in cards:
            questions.extend([
                {"question": card["question"], "answer": card["answer"], "choices": [card["answer"], "Water", "Air", "Fire"], "image": card["image"]},
                {"question": f"What topic does this belong to?", "answer": card["topic"], "choices": [card["topic"], "Math", "Art", "Music"], "image": card["image"]}
            ])
            
    elif topic == "reading":
        for card in cards:
            questions.extend([
                {"question": f"What is the moral of '{card['title']}'?", "answer": card["moral"], "choices": [card["moral"], "Be lazy", "Give up", "Be mean"], "image": card["image"]},
                {"question": f"What type of story is '{card['title']}'?", "answer": "Moral story", "choices": ["Moral story", "Horror story", "Love story", "Mystery"], "image": card["image"]}
            ])
    
    return questions

def generate_game_data(grade, game_type):
    games = {
        "lkg": {
            "alphabet": {
                "type": "letter_match",
                "title": "Letter Matching Game",
                "questions": [
                    {"question": "Which letter does Apple start with?", "answer": "A", "choices": ["A", "B", "C", "D"]},
                    {"question": "Which letter does Ball start with?", "answer": "B", "choices": ["A", "B", "C", "D"]}
                ]
            },
            "numbers": {
                "type": "counting_game",
                "title": "Counting Fun",
                "questions": [
                    {"question": "Count the stars: ⭐⭐⭐", "answer": 3, "choices": [2, 3, 4, 5]},
                    {"question": "Count the hearts: ❤️❤️", "answer": 2, "choices": [1, 2, 3, 4]}
                ]
            },
            "colors": {
                "type": "color_game",
                "title": "Color Matching",
                "questions": [
                    {"question": "What color is this? 🔴", "answer": "Red", "choices": ["Red", "Blue", "Green", "Yellow"]}
                ]
            },
            "animals": {
                "type": "animal_game",
                "title": "Animal Sounds",
                "questions": [
                    {"question": "What sound does a cow make?", "answer": "Moo", "choices": ["Moo", "Woof", "Meow", "Roar"]}
                ]
            },
            "fruits": {
                "type": "fruit_game",
                "title": "Fruit Colors",
                "questions": [
                    {"question": "What color is an apple?", "answer": "Red", "choices": ["Red", "Blue", "Green", "Purple"]}
                ]
            },
            "shapes": {
                "type": "shape_game",
                "title": "Shape Detective",
                "questions": [
                    {"question": "How many sides does a circle have?", "answer": "0", "choices": ["0", "3", "4", "5"]}
                ]
            }
        },
        "ukg": {
            "word_formation": {
                "type": "word_puzzle",
                "title": "Complete the Word",
                "questions": [
                    {"question": "Complete: C_T", "answer": "A", "choices": ["A", "E", "I", "O"]}
                ]
            },
            "math": {
                "type": "math_game",
                "title": "Simple Math",
                "questions": [
                    {"question": "2 + 1 = ?", "answer": 3, "choices": [2, 3, 4, 5]}
                ]
            }
        },
        "prep": {
            "arithmetic": {
                "type": "math_challenge",
                "title": "Math Challenge",
                "questions": [
                    {"question": "12 + 8 = ?", "answer": 20, "choices": [18, 19, 20, 21]}
                ]
            },
            "vocabulary": {
                "type": "word_meaning",
                "title": "Word Meanings",
                "questions": [
                    {"question": "What does 'Happy' mean?", "answer": "Feeling joy", "choices": ["Feeling sad", "Feeling joy", "Feeling angry", "Feeling tired"]}
                ]
            }
        }
    }
    
    if grade in games and game_type in games[grade]:
        return games[grade][game_type]
    
    return {"type": "default", "message": "Game available! Check frontend Games component."}

def recommend_topic_for_grade(grade, entries):
    if not entries:
        return get_default_topic_for_grade(grade)
    
    # Analyze performance by topic
    topic_performance = {}
    for entry in entries:
        topic = entry.get("topic", "unknown")
        if topic not in topic_performance:
            topic_performance[topic] = []
        topic_performance[topic].append(entry["accuracy"])
    
    # Find topic with lowest average accuracy for improvement
    lowest_topic = None
    lowest_avg = 1.0
    
    for topic, accuracies in topic_performance.items():
        avg_acc = sum(accuracies) / len(accuracies)
        if avg_acc < lowest_avg:
            lowest_avg = avg_acc
            lowest_topic = topic
    
    return lowest_topic if lowest_topic else get_default_topic_for_grade(grade)

def get_default_topic_for_grade(grade):
    defaults = {
        "lkg": "alphabet",
        "ukg": "word_formation", 
        "prep": "arithmetic"
    }
    return defaults.get(grade, "alphabet")

# Authentication routes
@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    
    required_fields = ['username', 'email', 'password', 'fullName']
    for field in required_fields:
        if not data.get(field):
            return jsonify({'error': f'{field} is required'}), 400
    
    user_id = db.create_user(
        username=data['username'],
        email=data['email'],
        password=data['password'],
        full_name=data['fullName'],
        child_name=data.get('childName'),
        child_age=data.get('childAge'),
        grade_level=data.get('gradeLevel')
    )
    
    if user_id:
        return jsonify({'message': 'User created successfully', 'user_id': user_id}), 201
    else:
        return jsonify({'error': 'Username or email already exists'}), 400

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400
    
    user = db.authenticate_user(username, password)
    
    if user:
        access_token = create_access_token(identity=str(user['id']))
        return jsonify({
            'access_token': access_token,
            'user': user
        }), 200
    else:
        return jsonify({'error': 'Invalid credentials'}), 401

@app.route('/api/admin/users', methods=['GET'])
@jwt_required()
def get_all_users():
    current_user_id = int(get_jwt_identity())
    
    # Check if user is admin
    cursor = db.connection.cursor(dictionary=True)
    cursor.execute("SELECT is_admin FROM users WHERE id = %s", (current_user_id,))
    user = cursor.fetchone()
    cursor.close()
    
    if not user or not user['is_admin']:
        return jsonify({'error': 'Admin access required'}), 403
    
    users = db.get_all_users()
    return jsonify({'users': users}), 200

@app.route('/api/admin/progress', methods=['GET'])
@jwt_required()
def get_all_progress():
    current_user_id = int(get_jwt_identity())
    
    # Check if user is admin
    cursor = db.connection.cursor(dictionary=True)
    cursor.execute("SELECT is_admin FROM users WHERE id = %s", (current_user_id,))
    user = cursor.fetchone()
    cursor.close()
    
    if not user or not user['is_admin']:
        return jsonify({'error': 'Admin access required'}), 403
    
    progress = db.get_all_progress()
    return jsonify({'progress': progress}), 200

@app.route('/api/user/progress', methods=['GET'])
@jwt_required()
def get_user_progress():
    current_user_id = int(get_jwt_identity())
    progress = db.get_user_progress(current_user_id)
    return jsonify({'progress': progress}), 200

@app.route('/api/db/users')
def view_users():
    cursor = db.connection.cursor(dictionary=True)
    cursor.execute("SELECT id, username, email, full_name, child_name, child_age, grade_level, is_admin, created_at, last_login FROM users")
    users = cursor.fetchall()
    cursor.close()
    return jsonify({'users': users})

@app.route('/api/db/progress')
def view_progress():
    cursor = db.connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM progress ORDER BY created_at DESC LIMIT 50")
    progress = cursor.fetchall()
    cursor.close()
    return jsonify({'progress': progress})

# Chatbot endpoints
@app.route('/api/chatbot/message', methods=['POST'])
def chatbot_message():
    data = request.get_json()
    message = data.get('message', '')
    grade_level = data.get('grade_level', 'lkg')
    
    if not message:
        return jsonify({'error': 'Message is required'}), 400
    
    response = chatbot.get_response(message, grade_level)
    
    return jsonify({
        'response': response,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/chatbot/suggestion/<grade_level>')
def get_learning_suggestion(grade_level):
    suggestion = chatbot.get_learning_suggestion(grade_level)
    return jsonify({
        'suggestion': suggestion,
        'motivational_message': chatbot.get_motivational_message()
    })

@app.route('/api/chatbot/motivation')
def get_motivation():
    return jsonify({
        'message': chatbot.get_motivational_message()
    })

# Visual AI endpoints
@app.route('/api/visual/character/<grade>/<topic>')
def get_character_illustration(grade, topic):
    character = visual_ai.generate_character_illustration(grade, topic)
    return jsonify(character)

@app.route('/api/visual/interactive-prompt', methods=['POST'])
def create_interactive_prompt():
    data = request.get_json()
    content = data.get('content', '')
    grade = data.get('grade', 'lkg')
    
    prompt = visual_ai.create_interactive_prompt(content, grade)
    return jsonify(prompt)

@app.route('/api/visual/drag-drop-game', methods=['POST'])
def create_drag_drop_game():
    data = request.get_json()
    items = data.get('items', [])
    grade = data.get('grade', 'lkg')
    
    game = visual_ai.generate_drag_drop_game(items, grade)
    return jsonify(game)

# Voice AI endpoints
@app.route('/api/voice/interaction', methods=['POST'])
def create_voice_interaction():
    data = request.get_json()
    content = data.get('content', '')
    grade = data.get('grade', 'lkg')
    topic = data.get('topic', 'alphabet')
    
    interaction = voice_ai.create_voice_interaction(content, grade, topic)
    return jsonify(interaction)

@app.route('/api/voice/process', methods=['POST'])
def process_voice_input():
    data = request.get_json()
    audio_data = data.get('audio_data', '')
    expected_answer = data.get('expected_answer', '')
    
    result = voice_ai.process_voice_input(audio_data, expected_answer)
    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)