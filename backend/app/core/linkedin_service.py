from app.config.settings import settings
import aiohttp
from typing import Dict, Any, Optional
import json

class LinkedInService:
    def __init__(self):
        self.client_id = settings.LINKEDIN_CLIENT_ID
        self.client_secret = settings.LINKEDIN_CLIENT_SECRET
        self.base_url = "https://api.linkedin.com/v2"
    
    async def exchange_code_for_token(self, code: str, redirect_uri: str) -> Dict[str, Any]:
        """
        Exchange authorization code for access token
        """
        url = "https://www.linkedin.com/oauth/v2/accessToken"
        data = {
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": redirect_uri,
            "client_id": self.client_id,
            "client_secret": self.client_secret
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(url, data=data) as response:
                response_data = await response.json()
                return response_data
    
    async def get_user_profile(self, access_token: str) -> Dict[str, Any]:
        """
        Get user profile information
        """
        url = f"{self.base_url}/me"
        headers = {
            "Authorization": f"Bearer {access_token}"
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers) as response:
                response_data = await response.json()
                return response_data
    
    async def post_content(self, access_token: str, content: str) -> Dict[str, Any]:
        """
        Post content to LinkedIn
        """
        # First, get user profile to get the user ID
        profile = await self.get_user_profile(access_token)
        user_id = profile.get("id")
        
        if not user_id:
            return {"error": "Could not retrieve user ID"}
        
        # Post content
        url = f"{self.base_url}/ugcPosts"
        headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json",
            "X-Restli-Protocol-Version": "2.0.0"
        }
        
        payload = {
            "author": f"urn:li:person:{user_id}",
            "lifecycleState": "PUBLISHED",
            "specificContent": {
                "com.linkedin.ugc.ShareContent": {
                    "shareCommentary": {
                        "text": content
                    },
                    "shareMediaCategory": "NONE"
                }
            },
            "visibility": {
                "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
            }
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers, json=payload) as response:
                response_data = await response.json()
                return response_data
    
    async def get_post_analytics(self, access_token: str, post_urn: str) -> Dict[str, Any]:
        """
        Get analytics for a specific post
        """
        url = f"{self.base_url}/organizationalEntityShareStatistics"
        headers = {
            "Authorization": f"Bearer {access_token}"
        }
        params = {
            "q": "organizationalEntity",
            "organizationalEntity": post_urn
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers, params=params) as response:
                response_data = await response.json()
                return response_data

# Global instance
linkedin_service = LinkedInService()