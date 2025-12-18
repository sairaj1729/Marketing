import asyncio
import sys
import os

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.config.database import db
from app.config.settings import settings

async def check_users():
    try:
        # Connect to database
        db.connect()
        
        # Get users collection
        users_collection = db.get_collection("users")
        
        # Count users
        user_count = await users_collection.count_documents({})
        print(f"Total users in database: {user_count}")
        
        # List all users
        users = []
        async for user in users_collection.find():
            users.append(user)
            
        if users:
            print("\nUsers in database:")
            for user in users:
                print(f"- Email: {user.get('email', 'N/A')}")
                print(f"  ID: {user.get('_id', 'N/A')}")
                print(f"  Has LinkedIn token: {'Yes' if user.get('linkedin_token') else 'No'}")
                print(f"  Has hashed password: {'Yes' if user.get('hashed_password') else 'No'}")
                print()
        else:
            print("No users found in database")
            
    except Exception as e:
        print(f"Error checking users: {e}")
    finally:
        if db.client:
            db.close()

if __name__ == "__main__":
    asyncio.run(check_users())