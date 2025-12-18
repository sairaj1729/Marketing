import os
import sys
import asyncio
import aiohttp
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv("backend/.env")

async def test_email_api_directly():
    """Test the email API endpoint directly with proper form data"""
    print("Testing email API endpoint directly...")
    
    # Test data
    test_data = {
        "to_emails": ["sairajfulsudnar111@gmail.com"],
        "subject": "Direct API Test Email",
        "body": "This is a test email sent directly to the API endpoint."
    }
    
    backend_url = "http://localhost:8000"  # Default backend URL
    email_endpoint = f"{backend_url}/api/v1/emails/"
    
    print(f"📧 Testing email API endpoint: {email_endpoint}")
    
    try:
        async with aiohttp.ClientSession() as session:
            # Send JSON data to the basic email endpoint
            async with session.post(
                email_endpoint,
                json=test_data,
                headers={"Content-Type": "application/json"}
            ) as response:
                print(f"Response status: {response.status}")
                if response.status == 401:
                    print("✅ Email API endpoint exists (requires authentication)")
                elif response.status == 404:
                    print("❌ Email API endpoint not found")
                elif response.status == 422:
                    print("❌ Validation error - checking response details")
                    try:
                        error_data = await response.json()
                        print(f"Validation errors: {json.dumps(error_data, indent=2)}")
                    except:
                        response_text = await response.text()
                        print(f"Response text: {response_text}")
                else:
                    print(f"? Unexpected response: {response.status}")
                    
                # Try to read response
                try:
                    response_text = await response.text()
                    print(f"Response body: {response_text[:200]}...")
                except:
                    print("Could not read response body")
                    
    except Exception as e:
        print(f"❌ Error testing email API endpoint: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("Testing email API integration...")
    asyncio.run(test_email_api_directly())