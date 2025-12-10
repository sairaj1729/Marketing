from pydantic import BaseModel, EmailStr
from typing import Optional, Dict, Any
from datetime import datetime
from bson import ObjectId

class PyObjectId(ObjectId):
    @classmethod
    def __get_pydantic_json_schema__(cls, _schema, _handler):
        return {
            "type": "string",
            "format": "objectid"
        }

    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid objectid")
        return ObjectId(v)

class UserSettings(BaseModel):
    notifications: Dict[str, bool] = {
        "postReminders": True,
        "engagementAlerts": True,
        "weeklyReports": True
    }
    linkedin_credentials: Optional[Dict[str, str]] = None
    theme: str = "dark"
    timezone: str = "UTC"

class User(BaseModel):
    id: Optional[PyObjectId] = None
    email: EmailStr
    hashed_password: str
    linkedin_token: Optional[str] = None
    linkedin_refresh_token: Optional[str] = None
    settings: UserSettings = UserSettings()
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()
    
    class Config:
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}