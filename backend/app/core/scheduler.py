import asyncio
import logging
from datetime import datetime
from typing import Dict, Any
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
            current_time = datetime.utcnow()
            pending_posts = await scheduled_posts_collection.find({
                "status": "pending",
                "scheduled_datetime": {"$lte": current_time}
            }).to_list(length=None)
            
            # Publish each pending post
            for post in pending_posts:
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
            user = await users_collection.find_one({"_id": post["user_id"]})
            
            if not user or not user.get("linkedin_token"):
                logger.error(f"User {post['user_id']} has no LinkedIn token")
                # Update post status to failed
                scheduled_posts_collection = db.get_collection("scheduled_posts")
                await scheduled_posts_collection.update_one(
                    {"_id": post["_id"]},
                    {"$set": {"status": "failed", "updated_at": datetime.utcnow()}}
                )
                return
            
            # Publish to LinkedIn
            result = await linkedin_service.post_content(
                user["linkedin_token"], 
                post["content"]
            )
            
            # Update post status based on result
            scheduled_posts_collection = db.get_collection("scheduled_posts")
            if "error" in result:
                await scheduled_posts_collection.update_one(
                    {"_id": post["_id"]},
                    {"$set": {
                        "status": "failed", 
                        "updated_at": datetime.utcnow()
                    }}
                )
                logger.error(f"Failed to publish post {post['_id']}: {result['error']}")
            else:
                # Extract the post URN from the response
                post_urn = result.get("id", "")
                await scheduled_posts_collection.update_one(
                    {"_id": post["_id"]},
                    {"$set": {
                        "status": "published", 
                        "linkedin_post_id": post_urn,
                        "updated_at": datetime.utcnow()
                    }}
                )
                logger.info(f"Successfully published post {post['_id']}")
                
        except Exception as e:
            logger.error(f"Error publishing post {post.get('_id', 'unknown')}: {str(e)}")
            # Update post status to failed
            scheduled_posts_collection = db.get_collection("scheduled_posts")
            await scheduled_posts_collection.update_one(
                {"_id": post["_id"]},
                {"$set": {"status": "failed", "updated_at": datetime.utcnow()}}
            )

# Global instance
scheduler = PostScheduler()