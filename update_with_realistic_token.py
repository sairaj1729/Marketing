"""
Script to update the user with a more realistic LinkedIn token.
This simulates what would happen if you went through the LinkedIn OAuth flow.
"""

import asyncio
import sys
import os
from datetime import datetime, timezone

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.config.database import db

async def update_with_realistic_token():
    try:
        # Connect to database
        db.connect()
        
        # Get users collection
        users_collection = db.get_collection("users")
        
        # A more realistic LinkedIn token format (this is still a fake token for testing)
        # In a real scenario, this would be obtained through LinkedIn OAuth
        realistic_linkedin_token = "AQX8a5PVGvYoKn7cJ1V8Y6bF1uO9xH0X8Y9b5r3s2Q1p0O9n8M7l6K5j4I3h2G1f0E9d8C7b6A5"
        
        # Update the user with the realistic LinkedIn token
        result = await users_collection.update_one(
            {"email": "test@example.com"},
            {
                "$set": {
                    "linkedin_token": realistic_linkedin_token,
                    "updated_at": datetime.now(timezone.utc)
                }
            }
        )
        
        if result.modified_count > 0:
            print("✅ Successfully updated user with realistic LinkedIn token!")
            print("Token format is now more realistic and should pass LinkedIn's format validation.")
            print("Scheduled posts should now attempt to publish (they may still fail due to being fake tokens,")
            print("but they should pass format validation).")
        else:
            print("⚠️ No changes made. User might not exist.")
            
        # Also update localStorage values to match (this would normally happen in the frontend)
        print("\n📝 To update localStorage in your browser:")
        print("1. Open your browser's developer tools (F12)")
        print("2. Go to the Console tab")
        print("3. Run these commands:")
        print(f'   localStorage.setItem("linkedin_access_token", "{realistic_linkedin_token}");')
        print('   localStorage.setItem("linkedin_member_urn", "urn:li:person:test-user-123");')
        print("4. Refresh the page")
            
    except Exception as e:
        print(f"❌ Error updating LinkedIn token: {e}")
    finally:
        if db.client:
            db.close()

if __name__ == "__main__":
    print("=== LinkedIn Token Update Script ===")
    print("This script updates the user with a more realistic LinkedIn token.")
    print()
    asyncio.run(update_with_realistic_token())