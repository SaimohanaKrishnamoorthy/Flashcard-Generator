import requests
import json

# Login to get token
login_data = {
    "username": "admin",
    "password": "admin123"
}

response = requests.post('http://localhost:5000/api/login', json=login_data)
print("Login response:", response.status_code)
print("Login data:", response.json())

if response.status_code == 200:
    token = response.json()['access_token']
    print("Token:", token[:50] + "...")
    
    # Test admin endpoints
    headers = {'Authorization': f'Bearer {token}'}
    
    users_response = requests.get('http://localhost:5000/api/admin/users', headers=headers)
    print("Users endpoint:", users_response.status_code)
    if users_response.status_code != 200:
        print("Users error:", users_response.text)
    
    progress_response = requests.get('http://localhost:5000/api/admin/progress', headers=headers)
    print("Progress endpoint:", progress_response.status_code)
    if progress_response.status_code != 200:
        print("Progress error:", progress_response.text)
else:
    print("Login failed")