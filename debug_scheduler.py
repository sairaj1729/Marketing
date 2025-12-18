import asyncio
import sys
import os
from datetime import datetime

# Add the backend directory to the Python path
backend_path = os.path.join(os.path.dirname(__file__), "backend")
sys.path.insert(0, backend_path)

from app.core.scheduler import scheduler
from app.config.database import db

async def debug_scheduler():
    """Debug the scheduler to see what's happening"""
    print("Debugging scheduler...")
    
    # Connect to database
    db.connect()
    print("Connected to database")
    
    # Get the scheduled posts collection
    scheduled_posts_collection = db.get_collection("scheduled_posts")
    
    # Find posts that are pending and scheduled for now or in the past
    current_time = datetime.utcnow()
    print(f"Current time: {current_time}")
    
    pending_posts = await scheduled_posts_collection.find({
        "status": "pending",
        "scheduled_datetime": {"$lte": current_time}
    }).to_list(length=None)
    
    print(f"Found {len(pending_posts)} pending posts")
    
    for post in pending_posts:
        print(f"Post ID: {post['_id']}")
        print(f"User ID: {post['user_id']}")
        print(f"Scheduled datetime: {post['scheduled_datetime']}")
        
        # Get the users collection to get user's LinkedIn token
        users_collection = db.get_collection("users")
        user = await users_collection.find_one({"_id": post["user_id"]})
        
        print(f"User: {user}")
        if user:
            print(f"User has LinkedIn token: {'linkedin_token' in user}")
            if 'linkedin_token' in user:
                print(f"LinkedIn token length: {len(user['linkedin_token'])}")
            else:
                print("Available user fields:", list(user.keys()))
        
        # Try to publish the post
        print("Attempting to publish post...")
        await scheduler.publish_post(post)
        print("Publish attempt completed")

if __name__ == "__main__":
    asyncio.run(debug_scheduler())