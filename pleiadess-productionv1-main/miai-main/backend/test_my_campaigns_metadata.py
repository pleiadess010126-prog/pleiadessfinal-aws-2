import requests
import json

# Use Deepak's token (Influencer ID 2)
from get_token_helper import get_token

token = get_token("deepak@gmail.com", "password123")
headers = {"Authorization": f"Bearer {token}"}

response = requests.get("http://localhost:8000/api/v1/my-campaigns", headers=headers)
print(f"Status: {response.status_code}")
if response.status_code == 200:
    data = response.json()
    if len(data) > 0:
        print(json.dumps(data[0], indent=2))
    else:
        print("No campaigns found for this influencer.")
else:
    print(response.text)
