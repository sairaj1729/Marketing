#!/usr/bin/env python3
"""
Test script for frontend email component integration
This script verifies that the frontend can communicate with the backend email API
"""

import asyncio
import aiohttp
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv("backend/.env")

async def test_email_endpoint():
    """Test the email endpoint"""
    backend_url = os.getenv("VITE_BACKEND_URL", "http://localhost:8000")
    email_endpoint = f"{backend_url}/api/v1/emails/"
    
    print(f"Testing email endpoint: {email_endpoint}")
    
    # Test data
    test_data = {
        "to_emails": ["test@example.com"],
        "subject": "Test Email from LinkedIn AutoMarketer",
        "body": "This is a test email sent from the LinkedIn AutoMarketer application.",
        "html_body": "<h1>Test Email</h1><p>This is a test email sent from the LinkedIn AutoMarketer application.</p>"
    }
    
    try:
        async with aiohttp.ClientSession() as session:
            # Since we don't have a valid token, we expect a 401 error
            # This test is just to verify the endpoint exists
            async with session.post(
                email_endpoint,
                json=test_data,
                headers={"Content-Type": "application/json"}
            ) as response:
                print(f"Response status: {response.status}")
                if response.status == 401:
                    print("✓ Email endpoint exists (requires authentication)")
                elif response.status == 404:
                    print("✗ Email endpoint not found")
                else:
                    print(f"? Unexpected response: {response.status}")
                    
                # Try to read response
                try:
                    response_text = await response.text()
                    print(f"Response body: {response_text[:200]}...")
                except:
                    print("Could not read response body")
                    
    except Exception as e:
        print(f"Error testing email endpoint: {e}")

if __name__ == "__main__":
    print("Testing frontend email integration...")
    asyncio.run(test_email_endpoint())