import asyncio
import sys
import os

# Add the backend directory to the Python path
backend_path = os.path.join(os.path.dirname(__file__), "backend")
sys.path.insert(0, backend_path)

from app.core.scheduler import scheduler
from app.config.database import db

async def test_scheduler():
    """Test the scheduler manually"""
    print("Testing scheduler...")
    
    # Connect to database
    db.connect()
    print("Connected to database")
    
    # Manually check and publish posts
    print("Checking for scheduled posts to publish...")
    await scheduler.check_and_publish_posts()
    print("Scheduler check completed")

if __name__ == "__main__":
    asyncio.run(test_scheduler())