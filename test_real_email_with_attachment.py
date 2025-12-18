#!/usr/bin/env python3
"""
Test script to verify email with attachment functionality
This script sends a real email with an attachment using the configured SMTP settings
"""

import os
import sys
sys.path.append("backend")

# Load environment variables
from dotenv import load_dotenv
load_dotenv("backend/.env")

from backend.app.core.email_service import email_service

def test_email_with_attachment():
    """Test sending email with attachment"""
    print("Testing email with attachment functionality...")
    
    # Check if email configuration exists
    if not email_service.host or not email_service.username or not email_service.password:
        print("❌ Missing email configuration in environment variables")
        return
    
    print(f"📧 Using email service with host: {email_service.host}")
    print(f"👤 Username: {email_service.username}")
    
    # Create a test attachment file
    attachment_path = "Screenshot 2025-10-13 082800.png"
    with open(attachment_path, "w") as f:
        f.write("This is a test attachment file for email testing.")
    
    # Test sending email with attachment
    try:
        result = email_service.send_email(
            to_emails=["sairajfulsundar111@gmail.com"],
            subject="Test Email with Attachment from LinkedIn AutoMarketer",
            body="""Hello,

This is a test email sent from the LinkedIn AutoMarketer application to verify that the email with attachment functionality is working correctly.

The email system should now be able to send your generated LinkedIn content to contacts via email with attachments.

Features include:
- Multiple recipient support
- File attachments
- HTML and plain text formats
- Secure SMTP transmission

Best regards,
LinkedIn AutoMarketer Team""",
            attachments=[attachment_path]
        )
        
        if result["success"]:
            print("✅ Email with attachment sent successfully!")
            print(f"Message: {result['message']}")
        else:
            print(f"❌ Failed to send email with attachment: {result['message']}")
            
    except Exception as e:
        print(f"❌ Error sending email with attachment: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Clean up test file
        if os.path.exists(attachment_path):
            os.remove(attachment_path)

if __name__ == "__main__":
    test_email_with_attachment()