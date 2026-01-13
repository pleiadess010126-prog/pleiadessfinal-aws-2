import requests

# Test login
data = {
    'username': 'admin@miai.com',
    'password': 'Admin@123'
}

print("Testing login endpoint...")
try:
    r = requests.post('http://localhost:8000/api/v1/auth/login', data=data)
    print(f"Status: {r.status_code}")
    if r.status_code == 200:
        print("SUCCESS: Login working!")
        print(f"Response: {r.json()}")
    else:
        print(f"ERROR Response: {r.text}")
except Exception as e:
    print(f"Connection Error: {e}")
