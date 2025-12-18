import os
import sys
import asyncio
import aiohttp
from dotenv import load_dotenv
from pymongo import MongoClient

# Load environment variables
load_dotenv("backend/.env")

async def simulate_email_request():
    """Simulate the exact email request that's failing"""
    print("Simulating Email Request")
    print("======================")
    
    # Connect to MongoDB to get a valid user
    client = MongoClient("mongodb://localhost:27017")
    db = client["linkedin_marketing"]
    users_collection = db["users"]
    
    user_doc = users_collection.find_one()
    if not user_doc:
        print("❌ No user found in database!")
        return
    
    user_email = user_doc['email']
    print(f"Using user: {user_email}")
    
    # Test the email endpoint directly
    email_endpoint = "http://localhost:8000/api/v1/emails/with-attachment"
    print(f"Testing endpoint: {email_endpoint}")
    
    # Create form data similar to what the frontend sends
    form_data = aiohttp.FormData()
    form_data.add_field('to_emails', '["test@example.com"]')
    form_data.add_field('subject', 'Test Email')
    form_data.add_field('body', 'This is a test email')
    
    try:
        async with aiohttp.ClientSession() as session:
            # Send request without authentication (should fail with 401)
            print("\n1. Testing without authentication...")
            async with session.post(email_endpoint, data=form_data) as response:
                print(f"   Status: {response.status}")
                if response.status == 401:
                    print("   ✅ Expected 401 Unauthorized (no auth token)")
                else:
                    print(f"   ❌ Unexpected status: {response.status}")
            
            # Send request with malformed token (should fail with 401)
            print("\n2. Testing with malformed token...")
            async with session.post(
                email_endpoint, 
                data=form_data,
                headers={"Authorization": "Bearer invalid-token"}
            ) as response:
                print(f"   Status: {response.status}")
                if response.status == 401:
                    print("   ✅ Expected 401 Unauthorized (invalid token)")
                else:
                    print(f"   ❌ Unexpected status: {response.status}")
                    
    except Exception as e:
        print(f"❌ Error during request simulation: {e}")

if __name__ == "__main__":
    asyncio.run(simulate_email_request())