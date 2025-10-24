"""
User model and authentication
"""

from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from src.models.database import Base
from datetime import datetime
from typing import Optional


class User(Base):
    """User model for authentication and profile management"""

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    wallet_address = Column(String(42), unique=True,
                            index=True, nullable=False)
    username = Column(String(50), unique=True, index=True)
    email = Column(String(100), unique=True, index=True)
    display_name = Column(String(100))
    bio = Column(Text)
    avatar_url = Column(String(500))

    # Authentication
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    last_login = Column(DateTime(timezone=True))

    # Relationships
    ipnfts = relationship("IPNFT", back_populates="creator")
    licenses = relationship("License", back_populates="owner")
    royalty_payments = relationship(
        "RoyaltyPayment", back_populates="recipient")

    def __repr__(self):
        return f"<User(id={self.id}, wallet={self.wallet_address}, username={self.username})>"
