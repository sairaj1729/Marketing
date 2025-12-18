import os
import sys
from dotenv import load_dotenv
from backend.app.core.security import decode_access_token

# Add backend to path
sys.path.append("backend")

# Load environment variables
load_dotenv("backend/.env")

def diagnose_token():
    """Diagnose token issues"""
    print("Token Diagnosis Tool")
    print("===================")
    
    # Get token from environment or prompt
    token = input("Enter your JWT token (or press Enter to skip): ").strip()
    
    if not token:
        print("No token provided. Skipping diagnosis.")
        return
    
    print(f"\nAnalyzing token: {token[:30]}..." if len(token) > 30 else f"Analyzing token: {token}")
    
    # Try to decode the token
    try:
        decoded_data = decode_access_token(token)
        if decoded_data:
            print("✅ Token is valid!")
            print(f"User email: {decoded_data.email}")
        else:
            print("❌ Token is invalid or expired")
    except Exception as e:
        print(f"❌ Error decoding token: {e}")

if __name__ == "__main__":
    diagnose_token()