"""
Authentication service
"""

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.models.user import User
from jose import JWTError, jwt
from passlib.context import CryptContext
from datetime import datetime, timedelta
from typing import Optional
import os
import structlog

logger = structlog.get_logger()

# JWT settings
SECRET_KEY = os.getenv("JWT_SECRET_KEY", "your-secret-key")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class AuthService:
    """Authentication service for user management"""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def register_user(
        self,
        wallet_address: str,
        username: Optional[str] = None,
        email: Optional[str] = None,
        display_name: Optional[str] = None
    ) -> tuple[User, str]:
        """Register a new user"""
        # Check if user already exists
        stmt = select(User).where(User.wallet_address == wallet_address)
        result = await self.db.execute(stmt)
        existing_user = result.scalar_one_or_none()

        if existing_user:
            # Update last login
            existing_user.last_login = datetime.utcnow()
            await self.db.commit()
            await self.db.refresh(existing_user)

            # Generate token
            token = self._create_access_token(existing_user.id)
            return existing_user, token

        # Create new user
        user = User(
            wallet_address=wallet_address,
            username=username,
            email=email,
            display_name=display_name,
            last_login=datetime.utcnow()
        )

        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)

        # Generate token
        token = self._create_access_token(user.id)

        logger.info("User registered", user_id=user.id, wallet=wallet_address)
        return user, token

    async def authenticate_wallet(
        self,
        wallet_address: str,
        signature: str,
        message: str
    ) -> tuple[User, str]:
        """Authenticate user with wallet signature"""
        # Verify signature (simplified - in production, use proper signature verification)
        # For now, we'll just check if the user exists

        stmt = select(User).where(User.wallet_address == wallet_address)
        result = await self.db.execute(stmt)
        user = result.scalar_one_or_none()

        if not user:
            raise ValueError("User not found")

        # Update last login
        user.last_login = datetime.utcnow()
        await self.db.commit()
        await self.db.refresh(user)

        # Generate token
        token = self._create_access_token(user.id)

        logger.info("User authenticated", user_id=user.id,
                    wallet=wallet_address)
        return user, token

    async def get_current_user(self, token: str) -> User:
        """Get current user from JWT token"""
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            user_id: int = payload.get("sub")
            if user_id is None:
                raise ValueError("Invalid token")
        except JWTError:
            raise ValueError("Invalid token")

        stmt = select(User).where(User.id == user_id)
        result = await self.db.execute(stmt)
        user = result.scalar_one_or_none()

        if user is None:
            raise ValueError("User not found")

        return user

    async def update_profile(self, token: str, **kwargs) -> User:
        """Update user profile"""
        user = await self.get_current_user(token)

        # Update fields
        for key, value in kwargs.items():
            if hasattr(user, key) and value is not None:
                setattr(user, key, value)

        await self.db.commit()
        await self.db.refresh(user)

        logger.info("Profile updated", user_id=user.id)
        return user

    def _create_access_token(self, user_id: int) -> str:
        """Create JWT access token"""
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        to_encode = {"exp": expire, "sub": str(user_id)}
        encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
        return encoded_jwt
