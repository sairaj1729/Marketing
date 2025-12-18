import os
import sys
from dotenv import load_dotenv

# Change to the backend directory
backend_path = os.path.join(os.path.dirname(__file__), 'backend')
os.chdir(backend_path)

# Load environment variables from .env file
load_dotenv()

print("Current working directory:", os.getcwd())
print("Checking environment variables after loading .env from backend directory...")
print(f"OPENROUTER_API_KEY: {'SET' if os.getenv('OPENROUTER_API_KEY') else 'NOT SET'}")
print(f"TOGETHER_API_KEY: {'SET' if os.getenv('TOGETHER_API_KEY') else 'NOT SET'}")
print(f"HUGGING_FACE_API_KEY: {'SET' if os.getenv('HUGGING_FACE_API_KEY') else 'NOT SET'}")

# Print the actual values (first 10 chars for security)
if os.getenv('OPENROUTER_API_KEY'):
    print(f"OPENROUTER_API_KEY (first 10 chars): {os.getenv('OPENROUTER_API_KEY')[:10]}...")
if os.getenv('HUGGING_FACE_API_KEY'):
    print(f"HUGGING_FACE_API_KEY (first 10 chars): {os.getenv('HUGGING_FACE_API_KEY')[:10]}...")