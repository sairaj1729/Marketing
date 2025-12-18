import asyncio
import sys
import os
from datetime import datetime

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.config.database import db

async def check_scheduled_posts():
    try:
        # Connect to database
        db.connect()
        
        # Get scheduled posts collection
        scheduled_posts_collection = db.get_collection("scheduled_posts")
        
        # Count posts
        post_count = await scheduled_posts_collection.count_documents({})
        print(f"Total scheduled posts in database: {post_count}")
        
        # List all posts
        posts = []
        async for post in scheduled_posts_collection.find():
            posts.append(post)
            
        if posts:
            print("\nScheduled posts in database:")
            for post in posts:
                print(f"- ID: {post.get('_id', 'N/A')}")
                print(f"  User ID: {post.get('user_id', 'N/A')}")
                print(f"  Content: {post.get('content', 'N/A')[:50]}...")
                print(f"  Scheduled DateTime: {post.get('scheduled_datetime', 'N/A')}")
                print(f"  Status: {post.get('status', 'N/A')}")
                print(f"  Created At: {post.get('created_at', 'N/A')}")
                print()
        else:
            print("No scheduled posts found in database")
            
    except Exception as e:
        print(f"Error checking scheduled posts: {e}")
    finally:
        if db.client:
            db.close()

if __name__ == "__main__":
    asyncio.run(check_scheduled_posts())