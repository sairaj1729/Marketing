import asyncio
import sys
import os

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.config.database import db
from app.core.security import get_password_hash

async def fix_user_password():
    try:
        # Connect to database
        db.connect()
        
        # Get users collection
        users_collection = db.get_collection("users")
        
        # Find the user
        user = await users_collection.find_one({"email": "test@example.com"})
        
        if not user:
            print("User not found")
            return
            
        print(f"Found user: {user['email']}")
        print(f"Has hashed password: {'Yes' if user.get('hashed_password') else 'No'}")
        
        # Add a password if it doesn't exist
        if not user.get('hashed_password'):
            password = "password123"  # Default password for testing
            hashed_password = get_password_hash(password)
            
            # Update the user document
            result = await users_collection.update_one(
                {"email": "test@example.com"},
                {"$set": {"hashed_password": hashed_password}}
            )
            
            if result.modified_count > 0:
                print(f"Password added successfully for user {user['email']}")
                print(f"You can now login with email: test@example.com and password: {password}")
            else:
                print("Failed to update user password")
        else:
            print("User already has a password")
            
    except Exception as e:
        print(f"Error fixing user password: {e}")
    finally:
        if db.client:
            db.close()

if __name__ == "__main__":
    asyncio.run(fix_user_password())