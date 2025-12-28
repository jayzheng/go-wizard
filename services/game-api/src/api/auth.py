"""Authentication API endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from datetime import datetime

from ..models.user import UserCreate, UserLogin, UserResponse, UserModel
from ..auth.security import hash_password, verify_password
from ..auth.jwt import create_access_token, create_refresh_token, verify_token
from ..db.connection import get_database

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=dict, status_code=status.HTTP_201_CREATED)
async def register(
    user_data: UserCreate,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Register a new user account.

    Returns access token and user information.
    """
    # Check if email already exists
    existing_user = await db.users.find_one({"email": user_data.email})
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    # Check if username already exists
    existing_username = await db.users.find_one({"username": user_data.username})
    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username already taken"
        )

    # Hash password and create user
    hashed_password = hash_password(user_data.password)
    user = UserModel(
        email=user_data.email,
        username=user_data.username,
        password_hash=hashed_password
    )

    # Insert into database
    result = await db.users.insert_one(user.model_dump(by_alias=True, exclude=["id"]))
    user_id = str(result.inserted_id)

    # Create tokens
    token_data = {"sub": user_id, "email": user.email}
    access_token = create_access_token(token_data)
    refresh_token = create_refresh_token(token_data)

    return {
        "user_id": user_id,
        "email": user.email,
        "username": user.username,
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


@router.post("/login", response_model=dict)
async def login(
    credentials: UserLogin,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """
    Authenticate user and return JWT tokens.
    """
    # Find user by email
    user_doc = await db.users.find_one({"email": credentials.email})
    if not user_doc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # Verify password
    if not verify_password(credentials.password, user_doc["password_hash"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # Check if account is active
    if not user_doc.get("is_active", True):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is disabled"
        )

    # Update last login
    await db.users.update_one(
        {"_id": user_doc["_id"]},
        {"$set": {"last_login": datetime.utcnow()}}
    )

    # Create tokens
    user_id = str(user_doc["_id"])
    token_data = {"sub": user_id, "email": user_doc["email"]}
    access_token = create_access_token(token_data)
    refresh_token = create_refresh_token(token_data)

    return {
        "user_id": user_id,
        "email": user_doc["email"],
        "username": user_doc["username"],
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


@router.post("/refresh", response_model=dict)
async def refresh_access_token(refresh_token: str):
    """
    Generate new access token using refresh token.
    """
    # Verify refresh token
    payload = verify_token(refresh_token, expected_type="refresh")

    # Create new access token
    token_data = {"sub": payload["sub"], "email": payload["email"]}
    new_access_token = create_access_token(token_data)

    return {
        "access_token": new_access_token,
        "token_type": "bearer"
    }


@router.post("/logout")
async def logout():
    """
    Logout user (client should discard tokens).

    Note: Since we're using stateless JWT tokens, logout is handled client-side.
    For production, consider implementing a token blacklist.
    """
    return {"message": "Successfully logged out. Please discard your tokens."}
