from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config.database import db
from app.config.settings import settings
from app.api.v1 import api_router
from app.core.scheduler import scheduler
import asyncio

# Create FastAPI app
app = FastAPI(
    title="LinkedIn AutoMarketer API",
    description="Backend API for LinkedIn marketing automation tool",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Event handlers
@app.on_event("startup")
async def startup_event():
    """
    Startup event handler
    """
    # Connect to database
    db.connect()
    
    # Start the post scheduler
    asyncio.create_task(scheduler.start_scheduler())

@app.on_event("shutdown")
async def shutdown_event():
    """
    Shutdown event handler
    """
    # Stop the post scheduler
    await scheduler.stop_scheduler()
    
    # Close database connection
    db.close()

# Include API routes
app.include_router(api_router, prefix="/api/v1")

# Health check endpoint
@app.get("/")
async def root():
    """
    Root endpoint - health check
    """
    return {"message": "LinkedIn AutoMarketer API is running"}

@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {
        "status": "healthy",
        "service": "LinkedIn AutoMarketer API"
    }