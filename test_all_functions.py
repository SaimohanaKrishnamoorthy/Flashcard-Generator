#!/usr/bin/env python3
import requests
import json
import time

BASE_URL = "http://localhost:5000"

def test_api_endpoint(method, endpoint, data=None):
    try:
        url = f"{BASE_URL}{endpoint}"
        if method == "GET":
            response = requests.get(url, timeout=5)
        elif method == "POST":
            response = requests.post(url, json=data, timeout=5)
        
        if response.status_code == 200:
            return True, response.json()
        else:
            return False, f"Status: {response.status_code}"
    except Exception as e:
        return False, str(e)

def run_tests():
    print("TESTING ALL FUNCTIONS")
    print("=" * 50)
    
    tests = [
        # Basic endpoints
        ("GET", "/", None, "Welcome endpoint"),
        
        # Flashcard endpoints
        ("GET", "/api/flashcards/lkg/alphabet", None, "LKG Alphabet flashcards"),
        ("GET", "/api/flashcards/lkg/numbers", None, "LKG Numbers flashcards"),
        ("GET", "/api/flashcards/lkg/colors", None, "LKG Colors flashcards"),
        ("GET", "/api/flashcards/ukg/word_formation", None, "UKG Word Formation"),
        ("GET", "/api/flashcards/ukg/math", None, "UKG Math flashcards"),
        ("GET", "/api/flashcards/prep/arithmetic", None, "Prep Arithmetic"),
        ("GET", "/api/flashcards/prep/spelling", None, "Prep Spelling"),
        
        # Quiz endpoints
        ("GET", "/api/quiz/lkg/alphabet", None, "LKG Alphabet quiz"),
        ("GET", "/api/quiz/ukg/math", None, "UKG Math quiz"),
        ("GET", "/api/quiz/prep/arithmetic", None, "Prep Arithmetic quiz"),
        
        # Game endpoints
        ("GET", "/api/games/lkg/matching", None, "LKG Matching game"),
        ("GET", "/api/games/ukg/memory", None, "UKG Memory game"),
        ("GET", "/api/games/prep/puzzle", None, "Prep Puzzle game"),
        
        # Video endpoints
        ("GET", "/api/videos/lkg", None, "LKG Videos"),
        ("GET", "/api/videos/ukg", None, "UKG Videos"),
        ("GET", "/api/videos/prep", None, "Prep Videos"),
        
        # Progress endpoints
        ("POST", "/api/progress", {
            "accuracy": 0.8,
            "time": 120,
            "category": "alphabet",
            "activity": "flashcards",
            "grade": "lkg",
            "topic": "alphabet",
            "user_id": 1
        }, "Progress tracking"),
        ("GET", "/api/progress", None, "Get progress data"),
        
        # ML Recommendation endpoints
        ("GET", "/api/recommend/lkg", None, "LKG ML Recommendations"),
        ("GET", "/api/recommend/ukg", None, "UKG ML Recommendations"),
        ("GET", "/api/recommend/prep", None, "Prep ML Recommendations"),
        
        # Chatbot endpoints
        ("POST", "/api/chatbot/message", {
            "message": "Tell me about letters",
            "grade_level": "lkg"
        }, "Chatbot message"),
        ("GET", "/api/chatbot/suggestion/lkg", None, "Chatbot suggestions"),
        ("GET", "/api/chatbot/motivation", None, "Chatbot motivation"),
        
        # Database endpoints
        ("GET", "/api/db/users", None, "Database users"),
        ("GET", "/api/db/progress", None, "Database progress"),
    ]
    
    passed = 0
    failed = 0
    
    for method, endpoint, data, description in tests:
        success, result = test_api_endpoint(method, endpoint, data)
        
        if success:
            print(f"PASS: {description}")
            passed += 1
        else:
            print(f"FAIL: {description} - {result}")
            failed += 1
        
        time.sleep(0.1)  # Small delay between requests
    
    print("\n" + "=" * 50)
    print(f"RESULTS: {passed} passed, {failed} failed")
    
    if failed == 0:
        print("ALL FUNCTIONS WORKING PERFECTLY!")
    else:
        print(f"{failed} functions need attention")
    
    return passed, failed

if __name__ == "__main__":
    print("Starting comprehensive function test...")
    print("Make sure the backend server is running on localhost:5000")
    print()
    
    try:
        passed, failed = run_tests()
    except KeyboardInterrupt:
        print("\nTest interrupted by user")
    except Exception as e:
        print(f"\nTest failed with error: {e}")