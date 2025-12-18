"""
Script to fix LinkedIn member URN issue for scheduled posts.

This script provides guidance on how to fix the "urn:li:person:unknown" error
that occurs when scheduled posts fail to publish to LinkedIn.
"""

def main():
    print("=" * 60)
    print("LinkedIn Scheduled Post Fix")
    print("=" * 60)
    print()
    
    print("Issue: Your scheduled post failed because the LinkedIn member URN is missing.")
    print("Error: 'urn:li:person:unknown' is not a valid LinkedIn member identifier.")
    print()
    
    print("Solution Options:")
    print("1. Reconnect your LinkedIn account through the app (Recommended)")
    print("   - Go to Settings page")
    print("   - Click 'Connect to LinkedIn'")
    print("   - Complete the authentication flow")
    print("   - This automatically stores your correct member URN")
    print()
    
    print("2. Manually add your member URN to the database:")
    print("   Run this MongoDB command:")
    print("   --------------------------------------------------------------")
    print("   mongosh linkedin_marketing")
    print("   db.users.updateOne(")
    print('     {"email": "test@example.com"},')
    print("     {")
    print("       $set: {")
    print('         "linkedin_member_urn": "urn:li:person:YOUR_ACTUAL_LINKEDIN_ID"')
    print("       }")
    print("     }")
    print("   )")
    print("   --------------------------------------------------------------")
    print()
    
    print("How to find your LinkedIn member ID:")
    print("1. Go to your LinkedIn profile")
    print("2. Look at the URL in your browser")
    print("3. It should look like: https://www.linkedin.com/in/YOUR-ID/")
    print("4. Your member URN will be: urn:li:person:YOUR-ID")
    print()
    
    print("After fixing the member URN:")
    print("1. Reset the failed post status to 'pending'")
    print("2. Wait for the scheduler to automatically publish it")
    print("   (runs every minute)")

if __name__ == "__main__":
    main()