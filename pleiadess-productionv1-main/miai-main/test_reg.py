import requests
import json

data = {
    'email': 'newuser@test.com',
    'password': 'Test1234',
    'full_name': 'New User',
    'role': 'influencer',
    'preferred_language': 'en'
}

try:
    print("Testing registration endpoint...")
    r = requests.post('http://localhost:8000/api/v1/auth/register', json=data)
    print(f"Status Code: {r.status_code}")
    print(f"Response: {r.text}")
except Exception as e:
    print(f"Error: {e}")
