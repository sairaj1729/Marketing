from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from typing import Dict, Any
from app.schemas.user import UserCreate, UserLogin, UserResponse, Token
from app.schemas.auth import LinkedInAuthRequest, LinkedInAuthResponse
from app.models.user import User
from app.core.security import verify_password, get_password_hash, create_access_token
from app.core.linkedin_service import linkedin_service
from app.config.database import db
from app.utils.helpers import get_user_by_email
from app.utils.exceptions import InvalidCredentialsError
from datetime import timedelta
from app.config.settings import settings

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=UserResponse)
async def register_user(user_data: UserCreate):
    """
    Register a new user
    """
    # Check if user already exists
    existing_user = await get_user_by_email(user_data.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with this email already exists"
        )
    
    # Hash password
    hashed_password = get_password_hash(user_data.password)
    
    # Create user document
    user_doc = {
        "email": user_data.email,
        "hashed_password": hashed_password,
        "settings": {
            "notifications": {
                "postReminders": True,
                "engagementAlerts": True,
                "weeklyReports": True
            }
        }
    }
    
    # Insert user into database
    users_collection = db.get_collection("users")
    result = await users_collection.insert_one(user_doc)
    
    # Return user response
    user_response = UserResponse(
        id=str(result.inserted_id),
        email=user_data.email,
        settings=user_doc["settings"],
        created_at=result.inserted_at,
        updated_at=result.inserted_at
    )
    
    return user_response

@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    """
    Authenticate user and return access token
    """
    # Get user by email
    user = await get_user_by_email(form_data.username)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Verify password
    if not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Create access token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    
    return Token(access_token=access_token, token_type="bearer")

@router.post("/linkedin", response_model=LinkedInAuthResponse)
async def linkedin_auth(auth_data: LinkedInAuthRequest):
    """
    Authenticate with LinkedIn and store token
    """
    # Exchange code for token
    # Note: In a real application, you would use your actual redirect URI
    redirect_uri = f"{settings.FRONTEND_URL}/auth/linkedin/callback"
    
    try:
        token_data = await linkedin_service.exchange_code_for_token(
            auth_data.code, redirect_uri
        )
        
        if "error" in token_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"LinkedIn authentication failed: {token_data.get('error_description', 'Unknown error')}"
            )
        
        return LinkedInAuthResponse(
            access_token=token_data["access_token"],
            token_type=token_data.get("token_type", "Bearer"),
            expires_in=token_data.get("expires_in", 0)
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to authenticate with LinkedIn: {str(e)}"
        )

@router.post("/logout")
async def logout():
    """
    Logout user (typically handled on frontend by removing token)
    """
    return {"message": "Successfully logged out"}