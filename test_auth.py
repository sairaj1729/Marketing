import sys
import os
import asyncio

# Add the backend directory to the Python path
backend_path = os.path.join(os.path.dirname(__file__), "backend")
sys.path.insert(0, backend_path)

from app.api.v1.routes.auth import register_user
from app.schemas.user import UserCreate

async def test_auth():
    try:
        print("Testing auth registration...")
        user_data = UserCreate(email="test@example.com", password="pass123")
        result = await register_user(user_data)
        print(f"Registration result: {result}")
    except Exception as e:
        print(f"Error during registration: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_auth())