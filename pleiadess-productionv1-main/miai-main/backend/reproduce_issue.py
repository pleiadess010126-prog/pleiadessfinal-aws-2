import requests
import json

url = "http://localhost:8000/api/v1/auth/register"
headers = {"Content-Type": "application/json"}
data = {
    "email": "test_debug_reg@example.com",
    "password": "Password123",
    "full_name": "Debug User",
    "phone": "1234567890",
    "role": "influencer",
    "preferred_language": "en"
}

print(f"Sending POST request to {url}")
print(f"Data: {json.dumps(data, indent=2)}")

try:
    response = requests.post(url, json=data, headers=headers)
    print(f"Status Code: {response.status_code}")
    print("Response Body:")
    print(response.text)
except Exception as e:
    print(f"Request failed: {e}")
