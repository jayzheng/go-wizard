"""User model schema for MongoDB."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field
from bson import ObjectId


class PyObjectId(ObjectId):
    """Custom ObjectId type for Pydantic."""

    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return ObjectId(v)

    @classmethod
    def __modify_schema__(cls, field_schema):
        field_schema.update(type="string")


class UserPreferences(BaseModel):
    """User preferences sub-document."""
    default_board_size: int = Field(default=19, ge=9, le=19)
    notation_style: str = Field(default="numeric")
    show_coordinates: bool = True
    sound_enabled: bool = True
    theme: str = Field(default="light")


class UserModel(BaseModel):
    """User model for MongoDB documents."""
    id: Optional[PyObjectId] = Field(default_factory=PyObjectId, alias="_id")
    email: EmailStr
    username: str = Field(min_length=3, max_length=30, pattern=r'^[a-zA-Z0-9_]+$')
    password_hash: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    last_login: Optional[datetime] = None
    preferences: UserPreferences = Field(default_factory=UserPreferences)
    is_active: bool = True
    roles: list[str] = Field(default_factory=lambda: ["user"])

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}
        json_schema_extra = {
            "example": {
                "email": "alice@example.com",
                "username": "alice_player",
                "password_hash": "$2b$12$...",
                "is_active": True,
                "roles": ["user"]
            }
        }


class UserCreate(BaseModel):
    """Schema for user registration."""
    email: EmailStr
    username: str = Field(min_length=3, max_length=30, pattern=r'^[a-zA-Z0-9_]+$')
    password: str = Field(min_length=8)


class UserLogin(BaseModel):
    """Schema for user login."""
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    """Schema for user response (without password_hash)."""
    id: str = Field(alias="_id")
    email: EmailStr
    username: str
    created_at: datetime
    last_login: Optional[datetime]
    preferences: UserPreferences
    is_active: bool

    class Config:
        populate_by_name = True
