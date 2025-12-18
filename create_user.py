import sys
import os
import asyncio
sys.path.append("backend")

# Add the backend directory to the Python path
backend_path = os.path.join(os.path.dirname(__file__), "backend")
sys.path.insert(0, backend_path)

from app.config.database import db
from app.core.security import get_password_hash

async def create_user():
    # Connect to database
    db.connect()
    
    # Create a test user
    email = "test@example.com"
    password = "pass123"  # Shorter password
    
    # Check if user already exists
    users_collection = db.get_collection("users")
    existing_user = await users_collection.find_one({"email": email})
    
    if existing_user:
        print(f"User {email} already exists")
        db.close()
        return
    
    # Hash password
    hashed_password = get_password_hash(password)
    
    # Create user document
    user_doc = {
        "email": email,
        "hashed_password": hashed_password,
        "settings": {
            "notifications": {
                "postReminders": True,
                "engagementAlerts": True,
                "weeklyReports": True
            }
        }
    }
    
    # Insert user into database
    result = await users_collection.insert_one(user_doc)
    
    if result.inserted_id:
        print(f"User {email} created successfully with ID: {result.inserted_id}")
    else:
        print("Failed to create user")
    
    # Close database connection
    db.close()

if __name__ == "__main__":
    asyncio.run(create_user())