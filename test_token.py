import sys
import os
sys.path.append("backend")

# Add the backend directory to the Python path
backend_path = os.path.join(os.path.dirname(__file__), "backend")
sys.path.insert(0, backend_path)

from app.config.settings import settings
from app.core.security import decode_access_token, create_access_token
from app.schemas.auth import TokenData
from datetime import timedelta
import logging

# Set up logging
logging.basicConfig(level=logging.DEBUG)

def test_token():
    # Test creating a token
    print("Testing token creation and validation...")
    print(f"Using secret key: {settings.SECRET_KEY[:20]}...")
    
    # Create a test token
    test_data = {"sub": "test@example.com"}
    token = create_access_token(test_data, timedelta(minutes=30))
    print(f"Created token: {token[:30]}...")
    
    # Try to decode it
    decoded = decode_access_token(token)
    print(f"Decoded token: {decoded}")
    
    # Now try with a fake token
    fake_token = "fake.token.here"
    print(f"Trying to decode fake token: {fake_token}")
    decoded_fake = decode_access_token(fake_token)
    print(f"Decoded fake token: {decoded_fake}")

if __name__ == "__main__":
    test_token()