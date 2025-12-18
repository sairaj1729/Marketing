import sys
import os

# Add the backend directory to the Python path
backend_path = os.path.join(os.path.dirname(__file__), "backend")
sys.path.insert(0, backend_path)

from app.config.settings import settings

def test_settings():
    print("Testing settings...")
    print(f"FRONTEND_URL: {settings.FRONTEND_URL}")
    print(f"SECRET_KEY: {settings.SECRET_KEY[:20]}...")

if __name__ == "__main__":
    test_settings()