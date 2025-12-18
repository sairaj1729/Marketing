import asyncio
import sys
import os
from datetime import datetime
from bson import ObjectId

# Add the backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

from app.core.scheduler import scheduler
from app.config.database import db

async def debug_scheduler_detailed():
    """Debug scheduler with detailed output"""
    print("Debugging scheduler with detailed output...")
    
    # Connect to database
    db.connect()
    print("Connected to database")
    
    try:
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
        
        # Publish each pending post
        for post in pending_posts:
            print(f"Processing post: {post['_id']}")
            print(f"Post user_id: {post['user_id']} (type: {type(post['user_id'])})")
            
            # Get the users collection to get user's LinkedIn token
            users_collection = db.get_collection("users")
            print("Looking up user...")
            
            # Convert user_id from string to ObjectId for proper lookup
            user = await users_collection.find_one({"_id": ObjectId(post["user_id"])})
            print(f"User lookup result: {user is not None}")
            
            if user:
                print(f"User email: {user.get('email')}")
                print(f"Has LinkedIn token: {'linkedin_token' in user}")
                if 'linkedin_token' in user:
                    print(f"LinkedIn token length: {len(user['linkedin_token'])}")
            
            # Try to publish the post
            print("Attempting to publish post...")
            await scheduler.publish_post(post)
            print("Publish attempt completed")
            
    except Exception as e:
        print(f"Error in scheduler: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(debug_scheduler_detailed())