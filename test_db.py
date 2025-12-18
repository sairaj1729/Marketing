import sys
import os
import asyncio

# Add the backend directory to the Python path
backend_path = os.path.join(os.path.dirname(__file__), "backend")
sys.path.insert(0, backend_path)

from app.config.database import db
from app.core.security import get_password_hash
from datetime import datetime

async def test_db():
    try:
        print("Connecting to database...")
        db.connect()
        print("Connected to database")
        
        # Test inserting a user
        users_collection = db.get_collection("users")
        
        # Check if user already exists
        existing_user = await users_collection.find_one({"email": "test@example.com"})
        if existing_user:
            print("User already exists, deleting...")
            await users_collection.delete_one({"email": "test@example.com"})
        
        # Create a test user with a shorter password
        print("Creating test user...")
        now = datetime.now()
        hashed_password = get_password_hash("pass123")  # Shorter password
        
        user_doc = {
            "email": "test@example.com",
            "hashed_password": hashed_password,
            "settings": {
                "notifications": {
                    "postReminders": True,
                    "engagementAlerts": True,
                    "weeklyReports": True
                }
            },
            "created_at": now,
            "updated_at": now
        }
        
        result = await users_collection.insert_one(user_doc)
        print(f"User inserted with ID: {result.inserted_id}")
        
        # Retrieve the user
        user = await users_collection.find_one({"email": "test@example.com"})
        print(f"Retrieved user: {user}")
        
        db.close()
        print("Database connection closed")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_db())