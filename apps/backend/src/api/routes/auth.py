"""
Authentication routes
"""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
from typing import Optional
import structlog

from src.models.database import get_db
from src.models.user import User
from src.services.auth_service import AuthService

logger = structlog.get_logger()
router = APIRouter()
security = HTTPBearer()


class UserCreate(BaseModel):
    """User creation request"""
    wallet_address: str
    username: Optional[str] = None
    email: Optional[str] = None
    display_name: Optional[str] = None


class UserResponse(BaseModel):
    """User response model"""
    id: int
    wallet_address: str
    username: Optional[str]
    email: Optional[str]
    display_name: Optional[str]
    bio: Optional[str]
    avatar_url: Optional[str]
    is_active: bool
    is_verified: bool
    created_at: str
    last_login: Optional[str]

    class Config:
        from_attributes = True


class LoginResponse(BaseModel):
    """Login response model"""
    user: UserResponse
    access_token: str
    token_type: str = "bearer"


@router.post("/register", response_model=LoginResponse)
async def register(
    user_data: UserCreate,
    db: AsyncSession = Depends(get_db)
):
    """Register a new user with wallet address"""
    try:
        auth_service = AuthService(db)
        user, token = await auth_service.register_user(
            wallet_address=user_data.wallet_address,
            username=user_data.username,
            email=user_data.email,
            display_name=user_data.display_name
        )

        logger.info("User registered", user_id=user.id,
                    wallet=user.wallet_address)

        return LoginResponse(
            user=UserResponse.from_orm(user),
            access_token=token
        )
    except Exception as e:
        logger.error("Registration failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Registration failed"
        )


@router.post("/login", response_model=LoginResponse)
async def login(
    wallet_address: str,
    signature: str,
    message: str,
    db: AsyncSession = Depends(get_db)
):
    """Login with wallet signature"""
    try:
        auth_service = AuthService(db)
        user, token = await auth_service.authenticate_wallet(
            wallet_address=wallet_address,
            signature=signature,
            message=message
        )

        logger.info("User logged in", user_id=user.id,
                    wallet=user.wallet_address)

        return LoginResponse(
            user=UserResponse.from_orm(user),
            access_token=token
        )
    except Exception as e:
        logger.error("Login failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication failed"
        )


@router.get("/me", response_model=UserResponse)
async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    """Get current user information"""
    try:
        auth_service = AuthService(db)
        user = await auth_service.get_current_user(credentials.credentials)

        return UserResponse.from_orm(user)
    except Exception as e:
        logger.error("Get user failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )


@router.put("/profile", response_model=UserResponse)
async def update_profile(
    profile_data: dict,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    """Update user profile"""
    try:
        auth_service = AuthService(db)
        user = await auth_service.update_profile(
            credentials.credentials,
            **profile_data
        )

        logger.info("Profile updated", user_id=user.id)

        return UserResponse.from_orm(user)
    except Exception as e:
        logger.error("Profile update failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Profile update failed"
        )
