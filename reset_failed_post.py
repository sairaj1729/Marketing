import asyncio
import sys
import os
from datetime import datetime, timedelta

# Add the backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

from app.config.database import db
from bson import ObjectId

async def reset_failed_post():
    """Reset failed post status to pending for retry"""
    print("Resetting failed post status...")
    
    # Connect to database
    db.connect()
    print("Connected to database")
    
    # Get the scheduled posts collection
    scheduled_posts_collection = db.get_collection("scheduled_posts")
    
    # Find the failed post
    failed_post = await scheduled_posts_collection.find_one({"status": "failed"})
    
    if not failed_post:
        print("No failed posts found!")
        return
    
    print(f"Found failed post: {failed_post['_id']}")
    print(f"Current status: {failed_post['status']}")
    print(f"Scheduled datetime: {failed_post['scheduled_datetime']}")
    
    # Set the post to pending and adjust the scheduled time to now
    result = await scheduled_posts_collection.update_one(
        {"_id": failed_post["_id"]},
        {
            "$set": {
                "status": "pending",
                "scheduled_datetime": datetime.utcnow() - timedelta(minutes=1)  # Past time to trigger immediately
            }
        }
    )
    
    print(f"Modified {result.modified_count} document(s)")
    
    # Verify the update
    updated_post = await scheduled_posts_collection.find_one({"_id": failed_post["_id"]})
    if updated_post:
        print(f"Updated status: {updated_post['status']}")
        print(f"Updated scheduled datetime: {updated_post['scheduled_datetime']}")
    
    db.close()
    print("Post reset complete. The scheduler should pick it up within a minute.")

if __name__ == "__main__":
    asyncio.run(reset_failed_post())