import sys
import os
sys.path.append("backend")

# Add the backend directory to the Python path
backend_path = os.path.join(os.path.dirname(__file__), "backend")
sys.path.insert(0, backend_path)

import asyncio
import httpx
from app.config.settings import settings

async def register_user():
    # Test registering a user
    print("Registering test user...")
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                "http://localhost:8000/api/v1/auth/register",
                json={
                    "email": "test@example.com",
                    "password": "password123"
                }
            )
            print(f"Registration response status: {response.status_code}")
            print(f"Registration response: {response.text}")
        except Exception as e:
            print(f"Registration error: {e}")

if __name__ == "__main__":
    asyncio.run(register_user())