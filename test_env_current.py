import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

print("Checking environment variables after loading .env from current directory...")
print(f"OPENROUTER_API_KEY: {'SET' if os.getenv('OPENROUTER_API_KEY') else 'NOT SET'}")
print(f"TOGETHER_API_KEY: {'SET' if os.getenv('TOGETHER_API_KEY') else 'NOT SET'}")
print(f"HUGGING_FACE_API_KEY: {'SET' if os.getenv('HUGGING_FACE_API_KEY') else 'NOT SET'}")

# Print the actual values (first 10 chars for security)
if os.getenv('OPENROUTER_API_KEY'):
    print(f"OPENROUTER_API_KEY (first 10 chars): {os.getenv('OPENROUTER_API_KEY')[:10]}...")
if os.getenv('HUGGING_FACE_API_KEY'):
    print(f"HUGGING_FACE_API_KEY (first 10 chars): {os.getenv('HUGGING_FACE_API_KEY')[:10]}...")