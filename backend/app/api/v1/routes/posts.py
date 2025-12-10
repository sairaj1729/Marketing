from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.models.user import User
from app.schemas.post import PostGenerateRequest, PostGenerateResponse, ScheduledPostCreate, ScheduledPostUpdate, ScheduledPostResponse
from app.api.v1.deps import get_current_active_user
from app.core.ai_service import ai_service
from app.config.database import db
from app.utils.helpers import is_valid_object_id
from datetime import datetime
from bson import ObjectId

router = APIRouter(prefix="/posts", tags=["Posts"])

@router.post("/generate", response_model=PostGenerateResponse)
async def generate_post(request: PostGenerateRequest, current_user: User = Depends(get_current_active_user)):
    """
    Generate a LinkedIn post using AI
    """
    try:
        # Generate post content using AI service
        generated_content = await ai_service.generate_linkedin_post(
            topic=request.topic,
            tone=request.tone,
            audience=request.audience,
            url=request.url
        )
        
        # Store generated post in database
        generated_posts_collection = db.get_collection("generated_posts")
        post_doc = {
            "user_id": str(current_user.id),
            "topic": request.topic,
            "tone": request.tone,
            "audience": request.audience,
            "url": request.url,
            "generated_content": generated_content,
            "created_at": datetime.utcnow()
        }
        
        await generated_posts_collection.insert_one(post_doc)
        
        return PostGenerateResponse(post=generated_content)
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate post: {str(e)}"
        )

@router.post("/generate-public", response_model=PostGenerateResponse)
async def generate_post_public(request: PostGenerateRequest):
    """
    Generate a LinkedIn post using AI (public endpoint for testing)
    """
    try:
        # For testing, return a dummy post
        dummy_post = f"""🚀 {request.topic}: Transforming the Future!

Working with {request.audience} has never been more exciting. Today's innovations in {request.topic} are reshaping how we approach challenges and create opportunities.

The power of {request.tone} communication can make all the difference in connecting with your audience.

#Innovation #{''.join(request.topic.split()).capitalize()} #{''.join(request.audience.split()).capitalize()}"""

        return PostGenerateResponse(post=dummy_post)
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate post: {str(e)}"
        )

@router.post("/scheduled", response_model=ScheduledPostResponse)
async def create_scheduled_post(request: ScheduledPostCreate, current_user: User = Depends(get_current_active_user)):
    """
    Schedule a post for later publishing
    """
    # Create scheduled post document
    scheduled_post_doc = {
        "user_id": str(current_user.id),
        "content": request.content,
        "scheduled_datetime": request.scheduled_datetime,
        "status": "pending",  # pending, published, failed
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }
    
    # Insert into database
    scheduled_posts_collection = db.get_collection("scheduled_posts")
    result = await scheduled_posts_collection.insert_one(scheduled_post_doc)
    
    # Return response
    scheduled_post_doc["id"] = str(result.inserted_id)
    return ScheduledPostResponse(**scheduled_post_doc)

@router.get("/scheduled", response_model=List[ScheduledPostResponse])
async def get_scheduled_posts(current_user: User = Depends(get_current_active_user)):
    """
    Get all scheduled posts for the current user
    """
    scheduled_posts_collection = db.get_collection("scheduled_posts")
    posts_cursor = scheduled_posts_collection.find({"user_id": str(current_user.id)}).sort("scheduled_datetime", 1)
    posts = await posts_cursor.to_list(length=None)
    
    # Convert to response models
    response_posts = []
    for post in posts:
        post["id"] = str(post["_id"])
        del post["_id"]
        response_posts.append(ScheduledPostResponse(**post))
    
    return response_posts

@router.get("/scheduled/{post_id}", response_model=ScheduledPostResponse)
async def get_scheduled_post(post_id: str, current_user: User = Depends(get_current_active_user)):
    """
    Get a specific scheduled post
    """
    # Validate post ID
    if not is_valid_object_id(post_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid post ID"
        )
    
    # Find post
    scheduled_posts_collection = db.get_collection("scheduled_posts")
    post = await scheduled_posts_collection.find_one({
        "_id": ObjectId(post_id),
        "user_id": str(current_user.id)
    })
    
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scheduled post not found"
        )
    
    # Convert to response model
    post["id"] = str(post["_id"])
    del post["_id"]
    return ScheduledPostResponse(**post)

@router.put("/scheduled/{post_id}", response_model=ScheduledPostResponse)
async def update_scheduled_post(
    post_id: str, 
    request: ScheduledPostUpdate, 
    current_user: User = Depends(get_current_active_user)
):
    """
    Update a scheduled post
    """
    # Validate post ID
    if not is_valid_object_id(post_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid post ID"
        )
    
    # Find post
    scheduled_posts_collection = db.get_collection("scheduled_posts")
    existing_post = await scheduled_posts_collection.find_one({
        "_id": ObjectId(post_id),
        "user_id": str(current_user.id)
    })
    
    if not existing_post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scheduled post not found"
        )
    
    # Prepare update data
    update_data = {}
    if request.content is not None:
        update_data["content"] = request.content
    if request.scheduled_datetime is not None:
        update_data["scheduled_datetime"] = request.scheduled_datetime
    if request.status is not None:
        update_data["status"] = request.status
    
    # Only update if there's data to update
    if update_data:
        update_data["updated_at"] = datetime.utcnow()
        await scheduled_posts_collection.update_one(
            {"_id": ObjectId(post_id)},
            {"$set": update_data}
        )
    
    # Get updated post
    updated_post = await scheduled_posts_collection.find_one({"_id": ObjectId(post_id)})
    updated_post["id"] = str(updated_post["_id"])
    del updated_post["_id"]
    
    return ScheduledPostResponse(**updated_post)

@router.delete("/scheduled/{post_id}")
async def delete_scheduled_post(post_id: str, current_user: User = Depends(get_current_active_user)):
    """
    Delete a scheduled post
    """
    # Validate post ID
    if not is_valid_object_id(post_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid post ID"
        )
    
    # Find and delete post
    scheduled_posts_collection = db.get_collection("scheduled_posts")
    result = await scheduled_posts_collection.delete_one({
        "_id": ObjectId(post_id),
        "user_id": str(current_user.id)
    })
    
    if result.deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scheduled post not found"
        )
    
    return {"message": "Scheduled post deleted successfully"}