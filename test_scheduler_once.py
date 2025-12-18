import asyncio
import sys
import os

# Add the backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

from app.core.scheduler import scheduler
from app.config.database import db

async def test_scheduler_once():
    """Test scheduler once"""
    print("Testing scheduler once...")
    
    # Connect to database
    db.connect()
    print("Connected to database")
    
    # Run scheduler once
    print("Running scheduler once...")
    try:
        await scheduler.check_and_publish_posts()
        print("Scheduler run completed")
    except Exception as e:
        print(f"Error running scheduler: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_scheduler_once())