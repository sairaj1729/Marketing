import os
import sys
import json
from dotenv import load_dotenv
from pymongo import MongoClient
import jwt
from backend.app.config.settings import settings

# Load environment variables
load_dotenv("backend/.env")

def frontend_token_diagnostic():
    """Diagnose frontend token issues"""
    print("Frontend Token Diagnostic")
    print("========================")
    
    # 1. Check SECRET_KEY
    print(f"1. SECRET_KEY: {settings.SECRET_KEY[:30]}..." if settings.SECRET_KEY else "❌ Not found")
    
    # 2. Check user document
    print(f"\n2. User document check:")
    client = MongoClient("mongodb://localhost:27017")
    db = client["linkedin_marketing"]
    users_collection = db["users"]
    
    user_doc = users_collection.find_one()
    if not user_doc:
        print("   ❌ No user found!")
        return
    
    user_email = user_doc.get('email', 'Unknown')
    print(f"   Email: {user_email}")
    
    # 3. Simulate what happens when frontend sends its token
    # We'll create what should be a valid token
    print(f"\n3. Creating valid test token:")
    test_payload = {"sub": user_email}
    test_token = jwt.encode(test_payload, settings.SECRET_KEY, algorithm="HS256")
    print(f"   Valid token: {test_token[:50]}...")
    
    # 4. Try to decode the valid token
    try:
        decoded = jwt.decode(test_token, settings.SECRET_KEY, algorithms=["HS256"])
        print(f"   Decoded valid token: {decoded}")
        print("   ✅ Valid token works correctly")
    except Exception as e:
        print(f"   ❌ Error decoding valid token: {e}")
    
    # 5. Recommendations for frontend troubleshooting
    print(f"\n4. Frontend Troubleshooting Recommendations:")
    print("   - Clear browser cache and localStorage:")
    print("     1. Open Developer Tools (F12)")
    print("     2. Go to Application tab")
    print("     3. Expand Local Storage")
    print("     4. Right-click on your site and select 'Clear'")
    print("     5. Refresh the page")
    print("")
    print("   - Log out and log back in:")
    print("     1. Click on your profile/logout button")
    print("     2. Go to the login page")
    print("     3. Log in with:")
    print("        Email: test@example.com")
    print("        Password: pass123")
    print("")
    print("   - Check token in localStorage after login:")
    print("     1. Open Developer Tools (F12)")
    print("     2. Go to Console tab")
    print("     3. Type: localStorage.getItem('token')")
    print("     4. Verify it's a complete JWT token")

if __name__ == "__main__":
    frontend_token_diagnostic()