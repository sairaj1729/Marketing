import asyncio
import logging
from datetime import datetime, timezone, timedelta
from typing import Dict, Any
from bson import ObjectId
from app.core.linkedin_service import linkedin_service
from app.config.database import db

logger = logging.getLogger(__name__)

class PostScheduler:
    def __init__(self):
        self.running = False
        self.check_interval = 60  # Check every minute
    
    async def start_scheduler(self):
        """
        Start the post scheduler
        """
        self.running = True
        logger.info("Post scheduler started")
        
        while self.running:
            try:
                await self.check_and_publish_posts()
                await asyncio.sleep(self.check_interval)
            except Exception as e:
                logger.error(f"Error in scheduler: {str(e)}")
                await asyncio.sleep(self.check_interval)
    
    async def stop_scheduler(self):
        """
        Stop the post scheduler
        """
        self.running = False
        logger.info("Post scheduler stopped")
    
    async def check_and_publish_posts(self):
        """
        Check for posts that need to be published and publish them
        """
        try:
            # Get the scheduled posts collection
            scheduled_posts_collection = db.get_collection("scheduled_posts")
            
            # Find posts that are pending and scheduled for now or in the past
            # Convert current time to UTC for comparison
            current_time = datetime.now(timezone.utc)
            
            logger.debug(f"Checking for scheduled posts at {current_time}")
            
            # Find pending posts with scheduled_datetime <= current_time
            pending_posts = await scheduled_posts_collection.find({
                "status": "pending",
                "scheduled_datetime": {"$lte": current_time}
            }).to_list(length=None)
            
            logger.debug(f"Found {len(pending_posts)} pending posts to publish")
            
            # Publish each pending post
            for post in pending_posts:
                logger.debug(f"Publishing post {post.get('_id')} with scheduled time {post.get('scheduled_datetime')}")
                await self.publish_post(post)
                
        except Exception as e:
            logger.error(f"Error checking scheduled posts: {str(e)}")
    
    async def publish_post(self, post: Dict[str, Any]):
        """
        Publish a scheduled post to LinkedIn
        """
        try:
            # Get the users collection to get user's LinkedIn token
            users_collection = db.get_collection("users")
            # Convert user_id from string to ObjectId for proper lookup
            user = await users_collection.find_one({"_id": ObjectId(post["user_id"])})
            
            if not user or not user.get("linkedin_token"):
                logger.error(f"User {post['user_id']} has no LinkedIn token")
                # Update post status to failed
                scheduled_posts_collection = db.get_collection("scheduled_posts")
                await scheduled_posts_collection.update_one(
                    {"_id": post["_id"]},
                    {"$set": {"status": "failed", "updated_at": datetime.now(timezone.utc)}}
                )
                return
            
            # Publish to LinkedIn
            result = linkedin_service.post_content(
                user["linkedin_token"],
                user.get("linkedin_member_urn", "urn:li:person:unknown"),
                post["content"]
            )
            
            # Update post status based on result
            scheduled_posts_collection = db.get_collection("scheduled_posts")
            if not result.get("success", False):
                await scheduled_posts_collection.update_one(
                    {"_id": post["_id"]},
                    {"$set": {
                        "status": "failed", 
                        "updated_at": datetime.now(timezone.utc)
                    }}
                )
                logger.error(f"Failed to publish post {post['_id']}: {result.get('message', 'Unknown error')}")
            else:
                # Extract the post URN from the response
                post_urn = result.get("id", "")
                await scheduled_posts_collection.update_one(
                    {"_id": post["_id"]},
                    {"$set": {
                        "status": "published", 
                        "linkedin_post_id": post_urn,
                        "updated_at": datetime.now(timezone.utc)
                    }}
                )
                logger.info(f"Successfully published post {post['_id']}")
                
        except Exception as e:
            logger.error(f"Error publishing post {post.get('_id', 'unknown')}: {str(e)}")
            # Update post status to failed
            scheduled_posts_collection = db.get_collection("scheduled_posts")
            await scheduled_posts_collection.update_one(
                {"_id": post["_id"]},
                {"$set": {"status": "failed", "updated_at": datetime.now(timezone.utc)}}
            )

# Global instance
scheduler = PostScheduler()