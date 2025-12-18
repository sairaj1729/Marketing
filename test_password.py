import sys
import os

# Add the backend directory to the Python path
backend_path = os.path.join(os.path.dirname(__file__), "backend")
sys.path.insert(0, backend_path)

from app.core.security import get_password_hash

def test_password():
    try:
        print("Testing password hashing...")
        password = "pass123"
        print(f"Original password: {password}")
        print(f"Password length in bytes: {len(password.encode('utf-8'))}")
        
        # Test truncation logic
        if len(password.encode('utf-8')) > 72:
            truncated = password[:72].encode('utf-8').decode('utf-8', 'ignore')
            print(f"Truncated password: {truncated}")
        else:
            print("Password is within limit")
            
        # Test hashing
        hashed = get_password_hash(password)
        print(f"Hashed password: {hashed}")
        print("Success!")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_password()