import os
import sys
import asyncio
import aiohttp
import json
sys.path.append("backend")

# Load environment variables
from dotenv import load_dotenv
load_dotenv("backend/.env")

async def test_email_api():
    """Test the email API endpoint"""
    print("Testing email API endpoint...")
    
    # Test data
    test_data = {
        "to_emails": ["sairajfulsudnar111@gmail.com"],
        "subject": "Demo Email from LinkedIn AutoMarketer API",
        "body": """Hello,

This is a demo email sent from the LinkedIn AutoMarketer application using the API endpoint.

The email system is now working correctly and can be used to send your generated LinkedIn content to contacts via email.

Features include:
- Multiple recipient support
- File attachments
- HTML and plain text formats
- Secure SMTP transmission

Best regards,
LinkedIn AutoMarketer Team"""
    }
    
    backend_url = "http://localhost:8000"  # Default backend URL
    email_endpoint = f"{backend_url}/api/v1/emails/"
    
    print(f"📧 Testing email API endpoint: {email_endpoint}")
    
    try:
        async with aiohttp.ClientSession() as session:
            # Since we don't have a valid token, we expect a 401 error
            # This test is just to verify the endpoint exists and responds correctly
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
    asyncio.run(test_email_api())