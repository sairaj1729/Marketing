import asyncio
import sys
import os

# Add the backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

from app.core.scheduler import scheduler
from app.config.database import db

async def test_scheduler_startup():
    """Test scheduler startup"""
    print("Testing scheduler startup...")
    
    # Connect to database
    db.connect()
    print("Connected to database")
    
    # Start scheduler
    print("Starting scheduler...")
    try:
        await scheduler.start_scheduler()
    except Exception as e:
        print(f"Error starting scheduler: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_scheduler_startup())