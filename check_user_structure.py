import os
import sys
from dotenv import load_dotenv

# Add backend to path
sys.path.append("backend")

# Load environment variables
load_dotenv("backend/.env")

from backend.app.config.database import db

def check_user_structure():
    """Check the actual structure of user documents in the database"""
    print("Checking user structure in database...")
    
    # Connect to database
    db.connect()
    print("Connected to MongoDB database: linkedin_marketing")
    
    # Get users collection
    users_collection = db.get_collection("users")
    
    # Find one user document
    user_doc = users_collection.find_one()
    
    if user_doc:
        print("\nUser document structure:")
        for key, value in user_doc.items():
            if key == "_id":
                print(f"  {key}: {value} (ObjectId)")
            else:
                # Truncate long values for readability
                value_str = str(value)
                if len(value_str) > 100:
                    value_str = value_str[:100] + "..."
                print(f"  {key}: {value_str}")
    else:
        print("No users found in database!")
    
    # Close connection
    db.close()
    print("\nClosed MongoDB connection")

if __name__ == "__main__":
    check_user_structure()