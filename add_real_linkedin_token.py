"""
Script to add a real LinkedIn token to the user document for testing.
Replace 'YOUR_REAL_LINKEDIN_TOKEN' with an actual token obtained through LinkedIn OAuth.
"""

import asyncio
import sys
import os
from datetime import datetime, timezone

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.config.database import db

async def add_real_linkedin_token():
    try:
        # Connect to database
        db.connect()
        
        # Get users collection
        users_collection = db.get_collection("users")
        
        # Replace with your actual LinkedIn token obtained through OAuth
        # This is just a placeholder - you need to get a real token
        real_linkedin_token = "YOUR_REAL_LINKEDIN_TOKEN_HERE"
        
        # Update the user with the real LinkedIn token
        result = await users_collection.update_one(
            {"email": "test@example.com"},
            {
                "$set": {
                    "linkedin_token": real_linkedin_token,
                    "updated_at": datetime.now(timezone.utc)
                }
            }
        )
        
        if result.modified_count > 0:
            print("✅ Successfully updated user with real LinkedIn token!")
            print("Now scheduled posts should publish to LinkedIn.")
        else:
            print("⚠️ No changes made. User might not exist.")
            
    except Exception as e:
        print(f"❌ Error updating LinkedIn token: {e}")
    finally:
        if db.client:
            db.close()

if __name__ == "__main__":
    print("=== LinkedIn Token Update Script ===")
    print("This script updates the user with a real LinkedIn token.")
    print("Remember to replace 'YOUR_REAL_LINKEDIN_TOKEN_HERE' with an actual token.")
    print()
    asyncio.run(add_real_linkedin_token())