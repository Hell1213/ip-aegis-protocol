"""
IP-NFT models for intellectual property tokens
"""

from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, ForeignKey, JSON, Numeric
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from src.models.database import Base
from datetime import datetime
from typing import Optional, List, Dict, Any


class IPNFT(Base):
    """IP-NFT model representing intellectual property tokens"""

    __tablename__ = "ipnfts"

    id = Column(Integer, primary_key=True, index=True)
    token_id = Column(Integer, unique=True, index=True, nullable=False)
    creator_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Content information
    content_hash = Column(String(255), unique=True, index=True, nullable=False)
    perceptual_hash = Column(String(255), index=True)
    ipfs_uri = Column(String(500), nullable=False)
    # image, video, audio, text
    content_type = Column(String(50), nullable=False)
    file_size = Column(Integer)

    # AI/Generation metadata
    ai_model = Column(String(100))
    prompt = Column(Text)
    generation_params = Column(JSON)
    ai_confidence = Column(Numeric(5, 4))  # 0.0000 to 1.0000

    # Ownership and collaboration
    collaborators = Column(JSON)  # List of addresses and their splits
    royalty_splits = Column(JSON)  # List of royalty percentages

    # Blockchain data
    contract_address = Column(String(42))
    transaction_hash = Column(String(66))
    block_number = Column(Integer)

    # Status
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    creator = relationship("User", back_populates="ipnfts")
    usage_alerts = relationship("UsageAlert", back_populates="ipnft")
    licenses = relationship("License", back_populates="ipnft")

    def __repr__(self):
        return f"<IPNFT(id={self.id}, token_id={self.token_id}, content_hash={self.content_hash})>"


class UsageAlert(Base):
    """Usage monitoring alerts for IP-NFTs"""

    __tablename__ = "usage_alerts"

    id = Column(Integer, primary_key=True, index=True)
    ipnft_id = Column(Integer, ForeignKey("ipnfts.id"), nullable=False)

    # Detection information
    detected_url = Column(String(1000), nullable=False)
    detected_content_hash = Column(String(255))
    similarity_score = Column(Numeric(5, 4))  # 0.0000 to 1.0000
    detection_method = Column(String(50))  # perceptual_hash, ai_vision, manual

    # Alert details
    # unauthorized_use, potential_infringement, license_violation
    alert_type = Column(String(50))
    severity = Column(String(20))  # low, medium, high, critical
    # pending, reviewed, resolved, false_positive
    status = Column(String(20), default="pending")

    # Additional data
    screenshot_url = Column(String(500))
    alert_metadata = Column(JSON)

    # Timestamps
    detected_at = Column(DateTime(timezone=True), server_default=func.now())
    reviewed_at = Column(DateTime(timezone=True))
    resolved_at = Column(DateTime(timezone=True))

    # Relationships
    ipnft = relationship("IPNFT", back_populates="usage_alerts")

    def __repr__(self):
        return f"<UsageAlert(id={self.id}, ipnft_id={self.ipnft_id}, type={self.alert_type})>"
