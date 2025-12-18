import asyncio
import sys
import os
from datetime import datetime, timezone

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.config.database import db

async def update_linkedin_token():
    try:
        # Connect to database
        db.connect()
        
        # Get users collection
        users_collection = db.get_collection("users")
        
        # Find the user
        user = await users_collection.find_one({"email": "test@example.com"})
        
        if not user:
            print("User not found")
            return
            
        print(f"Found user: {user['email']}")
        print(f"Current LinkedIn token: {user.get('linkedin_token', 'None')}")
        
        # Update with a more realistic test token
        # In a real scenario, this would be obtained through LinkedIn OAuth
        test_token = "AQX8a5PVGvYoKn7cJ1V8Y6bF1uO9xH0X8Y9b5r3s2Q1p0O9n8M7l6K5j4I3h2G1f0E9d8C7b6A5"  # Fake token for testing
        
        result = await users_collection.update_one(
            {"email": "test@example.com"},
            {
                "$set": {
                    "linkedin_token": test_token,
                    "updated_at": datetime.now(timezone.utc)
                }
            }
        )
        
        if result.modified_count > 0:
            print("LinkedIn token updated successfully")
        else:
            print("No changes made to the user document")
            
    except Exception as e:
        print(f"Error updating LinkedIn token: {e}")
    finally:
        if db.client:
            db.close()

if __name__ == "__main__":
    asyncio.run(update_linkedin_token())