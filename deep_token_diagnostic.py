import os
import sys
from dotenv import load_dotenv
from pymongo import MongoClient
import jwt
from datetime import datetime, timedelta
from backend.app.config.settings import settings

# Load environment variables
load_dotenv("backend/.env")

def deep_token_diagnostic():
    """Deep diagnostic of token validation issues"""
    print("Deep Token Diagnostic")
    print("====================")
    
    # 1. Check SECRET_KEY configuration
    print(f"1. SECRET_KEY configuration:")
    print(f"   From settings: {settings.SECRET_KEY[:30]}..." if settings.SECRET_KEY else "   ❌ Not found")
    
    # 2. Connect to MongoDB and get user
    print(f"\n2. User information:")
    client = MongoClient("mongodb://localhost:27017")
    db = client["linkedin_marketing"]
    users_collection = db["users"]
    
    user_doc = users_collection.find_one()
    if not user_doc:
        print("   ❌ No user found!")
        return
    
    user_email = user_doc.get('email', 'Unknown')
    print(f"   Email: {user_email}")
    
    # 3. Create a new valid token
    print(f"\n3. Creating new test token:")
    token_data = {"sub": user_email}
    expire = datetime.utcnow() + timedelta(minutes=30)
    to_encode = token_data.copy()
    to_encode.update({"exp": expire})
    
    # Create token with the same method as the application
    try:
        test_token = jwt.encode(to_encode, settings.SECRET_KEY, algorithm="HS256")
        print(f"   New token: {test_token[:50]}...")
    except Exception as e:
        print(f"   ❌ Error creating token: {e}")
        return
    
    # 4. Try to decode the new token
    print(f"\n4. Decoding new test token:")
    try:
        decoded_payload = jwt.decode(test_token, settings.SECRET_KEY, algorithms=["HS256"])
        print(f"   Decoded payload: {decoded_payload}")
        print("   ✅ New token validates correctly")
    except Exception as e:
        print(f"   ❌ Error decoding new token: {e}")
        return
    
    # 5. Analyze the token from the frontend log
    print(f"\n5. Analysis of frontend token:")
    frontend_token = "eyJhbGciOiJIUzI1NiIs"  # From the log
    print(f"   Frontend token (partial): {frontend_token}...")
    
    # Try to decode the frontend token
    try:
        frontend_payload = jwt.decode(frontend_token, settings.SECRET_KEY, algorithms=["HS256"])
        print(f"   Frontend token payload: {frontend_payload}")
        print("   ✅ Frontend token validates correctly")
    except jwt.ExpiredSignatureError:
        print("   ⚠️ Frontend token has expired")
    except jwt.InvalidTokenError as e:
        print(f"   ❌ Frontend token is invalid: {e}")
    except Exception as e:
        print(f"   ❌ Error decoding frontend token: {e}")
    
    print(f"\n6. Recommendations:")
    print("   - The authentication system is working correctly with new tokens")
    print("   - The issue is likely with the specific token being sent from the frontend")
    print("   - Try logging out and logging back in to get a fresh token")
    print("   - Clear browser cache and localStorage if the issue persists")

if __name__ == "__main__":
    deep_token_diagnostic()