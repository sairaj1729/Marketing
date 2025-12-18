import asyncio
import sys
import os
from datetime import datetime, timedelta

# Add the backend directory to the Python path
backend_path = os.path.join(os.path.dirname(__file__), "backend")
sys.path.insert(0, backend_path)

from app.config.database import db
from bson import ObjectId

async def reset_scheduled_post():
    """Reset the scheduled post status to pending"""
    # Connect to database
    db.connect()
    print("Connected to database")
    
    # Get the scheduled posts collection
    scheduled_posts_collection = db.get_collection("scheduled_posts")
    
    # Update the post status to pending
    result = await scheduled_posts_collection.update_one(
        {"_id": ObjectId("6943a8e655255fa5b9c2b636")},
        {
            "$set": {
                "status": "pending",
                "scheduled_datetime": datetime.utcnow() - timedelta(minutes=1)
            }
        }
    )
    
    print(f"Modified {result.modified_count} document(s)")
    
    # Check the updated post
    post = await scheduled_posts_collection.find_one({"_id": ObjectId("6943a8e655255fa5b9c2b636")})
    if post:
        print(f"Post status: {post['status']}")
        print(f"Scheduled datetime: {post['scheduled_datetime']}")
    
    db.close()

if __name__ == "__main__":
    asyncio.run(reset_scheduled_post())