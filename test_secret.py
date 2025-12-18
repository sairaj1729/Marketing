import os
import sys

# Add the backend directory to the Python path
backend_path = os.path.join(os.path.dirname(__file__), "backend")
sys.path.insert(0, backend_path)

from app.config.settings import settings

print("SECRET_KEY from settings:", settings.SECRET_KEY)
print("Expected from .env:", "your-super-secret-key-change-this-in-production")
print("Match:", settings.SECRET_KEY == "your-super-secret-key-change-this-in-production")