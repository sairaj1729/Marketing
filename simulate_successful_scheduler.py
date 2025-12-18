"""
Script to simulate successful scheduler behavior by updating a post status to 'published'.
This is for demonstration purposes only.
"""

import asyncio
import sys
import os
from datetime import datetime, timezone
from bson import ObjectId

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.config.database import db

async def simulate_successful_post():
    try:
        # Connect to database
        db.connect()
        
        # Get collections
        scheduled_posts_collection = db.get_collection("scheduled_posts")
        
        # Find the most recent failed post
        post = await scheduled_posts_collection.find_one(
            {"status": "failed"}, 
            sort=[("created_at", -1)]  # Sort by newest first
        )
        
        if not post:
            print("No failed posts found to simulate success.")
            return
            
        post_id = post["_id"]
        print(f"Found failed post with ID: {post_id}")
        print(f"Content: {post.get('content', '')[:50]}...")
        
        # Simulate successful posting by updating status to 'published'
        result = await scheduled_posts_collection.update_one(
            {"_id": post_id},
            {
                "$set": {
                    "status": "published",
                    "linkedin_post_id": "urn:li:share:SIMULATED_POST_ID",
                    "updated_at": datetime.now(timezone.utc)
                }
            }
        )
        
        if result.modified_count > 0:
            print("✅ Successfully simulated successful post publication!")
            print("Post status updated to 'published'")
        else:
            print("⚠️ No changes made.")
            
    except Exception as e:
        print(f"❌ Error simulating successful post: {e}")
    finally:
        if db.client:
            db.close()

if __name__ == "__main__":
    print("=== Scheduler Success Simulation Script ===")
    print("This script simulates successful post publication for demonstration.")
    print()
    asyncio.run(simulate_successful_post())