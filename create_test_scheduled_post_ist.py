import asyncio
import sys
import os
from datetime import datetime, timedelta, timezone

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.config.database import db

async def create_test_scheduled_post():
    try:
        # Connect to database
        db.connect()
        
        # Get collections
        users_collection = db.get_collection("users")
        scheduled_posts_collection = db.get_collection("scheduled_posts")
        
        # Find a user
        user = await users_collection.find_one()
        if not user:
            print("No user found in database")
            return
            
        user_id = str(user["_id"])
        print(f"Found user: {user['email']}")
        
        # Create a post scheduled for 1 minute from now in IST
        # Current time in IST
        ist_offset = timezone(timedelta(hours=5, minutes=30))
        current_ist_time = datetime.now(ist_offset)
        scheduled_time = current_ist_time + timedelta(minutes=1)
        
        # Convert to UTC for storage
        scheduled_time_utc = scheduled_time.astimezone(timezone.utc)
        
        test_post = {
            "user_id": user_id,
            "content": "This is a test post scheduled in IST time. It should be posted automatically.",
            "scheduled_datetime": scheduled_time_utc,  # Store in UTC
            "status": "pending",
            "created_at": datetime.now(timezone.utc),
            "updated_at": datetime.now(timezone.utc)
        }
        
        # Insert the post
        result = await scheduled_posts_collection.insert_one(test_post)
        print(f"Created scheduled post with ID: {result.inserted_id}")
        print(f"Scheduled for: {scheduled_time} (IST)")
        print(f"Stored as: {scheduled_time_utc} (UTC)")
        
    except Exception as e:
        print(f"Error creating scheduled post: {e}")
    finally:
        if db.client:
            db.close()

if __name__ == "__main__":
    asyncio.run(create_test_scheduled_post())