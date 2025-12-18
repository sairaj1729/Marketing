import os
import sys
import asyncio
from dotenv import load_dotenv

# Add backend to path
sys.path.append("backend")

# Load environment variables
load_dotenv("backend/.env")

from backend.app.core.security import create_access_token, decode_access_token
from backend.app.schemas.auth import TokenData
from backend.app.utils.helpers import get_user_by_email
from backend.app.models.user import User

async def test_authentication():
    """Test the current authentication flow"""
    print("Testing current authentication flow...")
    
    # Test 1: Create a token for existing user
    print("\n1. Creating access token for test@example.com")
    token_data = {"sub": "test@example.com"}
    token = create_access_token(token_data)
    print(f"   Token created: {token[:20]}...")
    
    # Test 2: Decode the token
    print("\n2. Decoding access token")
    decoded_data = decode_access_token(token)
    print(f"   Decoded data: {decoded_data}")
    
    # Test 3: Get user from database
    print("\n3. Retrieving user from database")
    user = await get_user_by_email("test@example.com")
    if user:
        print(f"   User found: {user.email}")
        print(f"   User has LinkedIn token: {'Yes' if user.linkedin_token else 'No'}")
    else:
        print("   User not found!")
    
    # Test 4: Test with fake token (should fail)
    print("\n4. Testing with fake token (should fail)")
    fake_token = "fake.token.string"
    fake_data = decode_access_token(fake_token)
    print(f"   Fake token decode result: {fake_data}")
    
    print("\nAuthentication test completed!")

if __name__ == "__main__":
    asyncio.run(test_authentication())