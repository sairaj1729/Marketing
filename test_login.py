import sys
import os
import asyncio

# Add the backend directory to the Python path
backend_path = os.path.join(os.path.dirname(__file__), "backend")
sys.path.insert(0, backend_path)

from app.utils.helpers import get_user_by_email
from app.core.security import verify_password

async def test_login():
    try:
        print("Testing login...")
        email = "test2@example.com"
        password = "pass123"
        
        print(f"Getting user by email: {email}")
        user = await get_user_by_email(email)
        print(f"User found: {user is not None}")
        
        if user:
            print(f"User email: {user.email}")
            print(f"User hashed password: {user.hashed_password}")
            
            print("Verifying password...")
            result = verify_password(password, user.hashed_password)
            print(f"Password verification result: {result}")
        else:
            print("User not found")
            
    except Exception as e:
        print(f"Error during login test: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_login())