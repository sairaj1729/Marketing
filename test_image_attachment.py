#!/usr/bin/env python3
"""
Test script to verify image attachment functionality
This script sends a real email with an image attachment using the configured SMTP settings
"""

import os
import sys
sys.path.append("backend")

# Load environment variables
from dotenv import load_dotenv
load_dotenv("backend/.env")

from backend.app.core.email_service import email_service

def test_image_attachment():
    """Test sending email with image attachment"""
    print("Testing image attachment functionality...")
    
    # Check if email configuration exists
    if not email_service.host or not email_service.username or not email_service.password:
        print("❌ Missing email configuration in environment variables")
        return
    
    print(f"📧 Using email service with host: {email_service.host}")
    print(f"👤 Username: {email_service.username}")
    
    # Create a test image file (PNG format)
    image_path = "test_image.png"
    with open(image_path, "wb") as f:
        # Write a simple PNG header to create a valid image file
        f.write(b'\x89PNG\r\n\x1a\n')
        f.write(b'\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89')
        f.write(b'\x00\x00\x00\nIDATx\x9cc\xf8\x0f\x00\x01\x01\x01\x00\xd1\x8d\xcd\xbf')
        f.write(b'\x00\x00\x00\x00IEND\xaeB`\x82')
    
    # Test sending email with image attachment
    try:
        result = email_service.send_email(
            to_emails=["sairajfulsudnar111@gmail.com"],
            subject="Test Email with Image Attachment",
            body="""Hello,

This is a test email with an image attachment from the LinkedIn AutoMarketer application.

The image should be properly attached and viewable in your email client.

Best regards,
LinkedIn AutoMarketer Team""",
            attachments=[image_path]
        )
        
        if result["success"]:
            print("✅ Email with image attachment sent successfully!")
            print(f"Message: {result['message']}")
        else:
            print(f"❌ Failed to send email with image attachment: {result['message']}")
            
    except Exception as e:
        print(f"❌ Error sending email with image attachment: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Clean up test file
        if os.path.exists(image_path):
            os.remove(image_path)

if __name__ == "__main__":
    test_image_attachment()