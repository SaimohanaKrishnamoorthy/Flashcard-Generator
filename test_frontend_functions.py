#!/usr/bin/env python3
import requests
import time

FRONTEND_URL = "http://localhost:3000"

def test_frontend_page(path, description):
    try:
        response = requests.get(f"{FRONTEND_URL}{path}", timeout=10)
        if response.status_code == 200:
            return True, "OK"
        else:
            return False, f"Status: {response.status_code}"
    except Exception as e:
        return False, str(e)

def run_frontend_tests():
    print("TESTING FRONTEND PAGES")
    print("=" * 50)
    
    pages = [
        ("/", "Home page"),
        ("/lkg", "LKG page"),
        ("/ukg", "UKG page"), 
        ("/prep", "Prep page"),
        ("/login", "Login page"),
        ("/signup", "Signup page"),
        ("/lkg/alphabet", "LKG Alphabet topic"),
        ("/ukg/math", "UKG Math topic"),
        ("/prep/arithmetic", "Prep Arithmetic topic"),
    ]
    
    passed = 0
    failed = 0
    
    for path, description in pages:
        success, result = test_frontend_page(path, description)
        
        if success:
            print(f"PASS: {description}")
            passed += 1
        else:
            print(f"FAIL: {description} - {result}")
            failed += 1
        
        time.sleep(0.5)
    
    print("\n" + "=" * 50)
    print(f"FRONTEND RESULTS: {passed} passed, {failed} failed")
    
    return passed, failed

if __name__ == "__main__":
    print("Testing frontend pages...")
    print("Make sure the frontend server is running on localhost:3000")
    print()
    
    try:
        passed, failed = run_frontend_tests()
        
        if failed == 0:
            print("ALL FRONTEND PAGES WORKING!")
        else:
            print(f"{failed} pages need attention")
            
    except Exception as e:
        print(f"Frontend test failed: {e}")