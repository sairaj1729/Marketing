from fastapi import APIRouter, Depends, HTTPException, status, Header
from fastapi.security import OAuth2PasswordRequestForm
from typing import Optional
from datetime import datetime, timedelta
from pydantic import BaseModel
from app.config.settings import settings
from app.core.security import verify_password, get_password_hash, create_access_token
from app.schemas.user import UserCreate, UserResponse
from app.schemas.auth import Token
from app.utils.helpers import get_user_by_email
from app.models.user import User
from app.config.database import db
from app.core.linkedin_service import linkedin_service
import logging

# Define a model for the LinkedIn callback request
class LinkedInCallbackRequest(BaseModel):
    code: str

class LinkedInProfileResponse(BaseModel):
    name: str
    headline: Optional[str] = None
    profile_picture_url: Optional[str] = None

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=UserResponse)
async def register_user(user_data: UserCreate):
    """
    Register a new user
    """
    logger.info(f"Registering user with email: {user_data.email}")
    
    try:
        # Ensure database is connected
        logger.info("Ensuring database is connected")
        if not hasattr(db, 'database') or db.database is None:
            logger.info("Connecting to database")
            db.connect()
        
        # Check if user already exists
        logger.info("Checking if user already exists")
        existing_user = await get_user_by_email(user_data.email)
        logger.info(f"Existing user check result: {existing_user is not None}")
        
        if existing_user:
            logger.warning(f"User with email {user_data.email} already exists")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email already exists"
            )
        
        logger.info("User does not exist, proceeding with registration")
        
        # Hash password
        logger.info("Hashing password")
        hashed_password = get_password_hash(user_data.password)
        logger.info("Password hashed successfully")
        
        # Create timestamps
        now = datetime.now()
        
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
            },
            "created_at": now,
            "updated_at": now
        }
        
        logger.info("Inserting user document into database")
        # Insert user into database
        users_collection = db.get_collection("users")
        result = await users_collection.insert_one(user_doc)
        logger.info(f"User inserted with ID: {result.inserted_id}")
        
        if not result.inserted_id:
            logger.error("Failed to insert user into database")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to create user"
            )
        
        # Return user response
        user_response = UserResponse(
            id=str(result.inserted_id),
            email=user_data.email,
            settings=user_doc["settings"],
            created_at=now,
            updated_at=now
        )
        
        logger.info(f"User registered successfully: {user_response}")
        return user_response
        
    except Exception as e:
        logger.error(f"Error during user registration: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error during registration"
        )

@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    """
    Authenticate user and return access token
    """
    logger.info(f"Login attempt for user: {form_data.username}")
    
    try:
        # Ensure database is connected
        logger.info("Ensuring database is connected")
        if not hasattr(db, 'database') or db.database is None:
            logger.info("Connecting to database")
            db.connect()
        
        # Get user by email
        logger.info("Getting user by email")
        user = await get_user_by_email(form_data.username)
        logger.info(f"User found: {user is not None}")
        
        if not user:
            logger.warning("User not found")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Verify password
        logger.info("Verifying password")
        if not verify_password(form_data.password, user.hashed_password):
            logger.warning("Password verification failed")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        logger.info("Password verified successfully")
        
        # Create access token
        logger.info("Creating access token")
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": user.email}, expires_delta=access_token_expires
        )
        
        logger.info("Login successful")
        return Token(access_token=access_token, token_type="bearer")
        
    except Exception as e:
        logger.error(f"Error during login: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error during login"
        )

@router.get("/linkedin")
async def linkedin_auth():
    """
    Redirect user to LinkedIn OAuth
    """
    # In a real application, you would redirect to LinkedIn's OAuth endpoint
    # For now, we'll just return the URL
    redirect_uri = settings.LINKEDIN_REDIRECT_URI or f"{settings.FRONTEND_URL}/callback"
    return {
        "auth_url": f"https://www.linkedin.com/oauth/v2/authorization?response_type=code&client_id={settings.LINKEDIN_CLIENT_ID}&redirect_uri={redirect_uri}&scope=r_liteprofile%20w_member_social"
    }

@router.post("/linkedin")
async def linkedin_callback(request: LinkedInCallbackRequest):
    """
    Handle LinkedIn OAuth callback
    """
    try:
        # Exchange code for access token
        redirect_uri = settings.LINKEDIN_REDIRECT_URI or f"{settings.FRONTEND_URL}/callback"
        
        token_data = linkedin_service.exchange_code_for_token(
            request.code, redirect_uri
        )
        
        if "error" in token_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"LinkedIn authentication failed: {token_data.get('error_description', 'Unknown error')}"
            )
        
        # Get user profile to retrieve member URN
        profile_data = linkedin_service.get_detailed_profile(token_data["access_token"])
        
        if "sub" in profile_data:
            member_urn = f"urn:li:person:{profile_data['sub']}"
        else:
            member_urn = "urn:li:person:unknown"
        
        # Extract relevant profile information
        profile_info = {
            "name": profile_data.get("name", "LinkedIn User"),
            "headline": profile_data.get("headline", "Professional"),
            "picture": profile_data.get("picture", None)
        }
        
        # Update user document with LinkedIn token, member URN, and profile data
        # We need to identify the user properly - for now we'll update the test user
        users_collection = db.get_collection("users")
        # Update the specific test user
        await users_collection.update_one(
            {"email": "test@example.com"},  # Update the test user
            {
                "$set": {
                    "linkedin_token": token_data["access_token"],
                    "linkedin_member_urn": member_urn,
                    "linkedin_profile": profile_info,
                    "updated_at": datetime.now()
                }
            }
        )
        
        return {
            "access_token": token_data["access_token"],
            "token_type": token_data.get("token_type", "Bearer"),
            "expires_in": token_data.get("expires_in", 0),
            "member_urn": member_urn,
            "profile": profile_info
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to authenticate with LinkedIn: {str(e)}"
        )

@router.get("/linkedin/profile", response_model=LinkedInProfileResponse)
async def get_linkedin_profile(authorization: str = Header(None)):
    """
    Get LinkedIn profile information for the authenticated user
    """
    try:
        # Extract access token from Authorization header
        if not authorization or not authorization.startswith("Bearer "):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Missing or invalid authorization header"
            )
        
        access_token = authorization[len("Bearer "):]
        
        # Fetch profile data from user document
        users_collection = db.get_collection("users")
        user = await users_collection.find_one({"linkedin_token": access_token})
        
        if not user or not user.get("linkedin_profile"):
            # Fallback to fetching from LinkedIn API
            profile_data = linkedin_service.get_detailed_profile(access_token)
            
            # Extract relevant information
            name = profile_data.get("name", "LinkedIn User")
            headline = profile_data.get("headline", "Professional")
            profile_picture_url = profile_data.get("picture", None)
        else:
            # Use profile data from user document
            profile_data = user["linkedin_profile"]
            name = profile_data.get("name", "LinkedIn User")
            headline = profile_data.get("headline", "Professional")
            profile_picture_url = profile_data.get("picture", None)
        
        return LinkedInProfileResponse(
            name=name,
            headline=headline,
            profile_picture_url=profile_picture_url
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch LinkedIn profile: {str(e)}"
        )
