import asyncio
import sys
import os
from datetime import datetime, timedelta

# Add the backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

from app.config.database import db

async def create_test_scheduled_post():
    """Create a test scheduled post"""
    print("Creating test scheduled post...")
    
    # Connect to database
    db.connect()
    print("Connected to database")
    
    # Get the user ID
    users_collection = db.get_collection("users")
    user = await users_collection.find_one({"email": "test@example.com"})
    
    if not user:
        print("User not found!")
        return
    
    print(f"Found user: {user['email']}")
    user_id = str(user['_id'])
    print(f"User ID: {user_id}")
    
    # Create a test scheduled post
    scheduled_posts_collection = db.get_collection("scheduled_posts")
    
    # Create a post scheduled for 1 minute ago (so it will be picked up immediately)
    test_post = {
        "user_id": user_id,
        "content": "This is a test post to verify the scheduler is working correctly.",
        "scheduled_datetime": datetime.utcnow() - timedelta(minutes=1),
        "status": "pending",
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }
    
    result = await scheduled_posts_collection.insert_one(test_post)
    print(f"Created scheduled post with ID: {result.inserted_id}")
    
    db.close()

if __name__ == "__main__":
    asyncio.run(create_test_scheduled_post())