import requests
import json

API_URL = "http://localhost:8000"

# Registration Data
user_data = {
    "email": "test_register_v2@example.com",
    "password": "Password123", # Matches complexity
    "full_name": "Test User V2",
    "phone": "9876543210",
    "role": "influencer",
    "preferred_language": "en"
}

print(f"Testing Registration with data: {json.dumps(user_data, indent=2)}")

try:
    resp = requests.post(f"{API_URL}/api/v1/auth/register", json=user_data)
    
    print(f"Status Code: {resp.status_code}")
    if resp.status_code == 201:
        print("✅ Registration Successful")
        print(resp.json())
    else:
        print("❌ Registration Failed")
        print(resp.text)

except Exception as e:
    print(f"Error: {e}")
