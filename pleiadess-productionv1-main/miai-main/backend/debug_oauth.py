import sys
import os

# Add backend to path
sys.path.append(os.getcwd())

from app.services.oauth_service import oauth
from app.core.config import settings

print(f"Settings Google Client ID: {settings.GOOGLE_CLIENT_ID}")
print(f"OAuth object: {oauth}")

try:
    client = oauth.google
    print(f"Client: {client}")
    print(f"Client Type: {type(client)}")
    print(f"Client ID: {client.client_id}")
except Exception as e:
    print(f"Error accessing client: {e}")
    import traceback
    traceback.print_exc()
