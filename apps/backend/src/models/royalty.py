"""
Royalty models for IP-NFT revenue distribution
"""

from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, ForeignKey, JSON, Numeric
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from src.models.database import Base
from datetime import datetime


class RoyaltyPayment(Base):
    """Royalty payment records"""

    __tablename__ = "royalty_payments"

    id = Column(Integer, primary_key=True, index=True)
    ipnft_id = Column(Integer, ForeignKey("ipnfts.id"), nullable=False)
    recipient_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Payment details
    amount = Column(Numeric(18, 6), nullable=False)  # Amount in wei/ETH
    currency = Column(String(10), default="ETH")
    royalty_percentage = Column(Numeric(5, 4))  # 0.0000 to 1.0000

    # Source information
    source_type = Column(String(50))  # license_purchase, usage_fee, settlement
    source_id = Column(Integer)  # ID of the source transaction
    source_description = Column(Text)

    # Blockchain data
    transaction_hash = Column(String(66))
    block_number = Column(Integer)

    # Status
    # pending, confirmed, failed, refunded
    status = Column(String(20), default="pending")
    is_processed = Column(Boolean, default=False)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    processed_at = Column(DateTime(timezone=True))

    # Relationships
    ipnft = relationship("IPNFT")
    recipient = relationship("User", back_populates="royalty_payments")

    def __repr__(self):
        return f"<RoyaltyPayment(id={self.id}, amount={self.amount}, recipient_id={self.recipient_id})>"


class RoyaltyDistribution(Base):
    """Royalty distribution configuration"""

    __tablename__ = "royalty_distributions"

    id = Column(Integer, primary_key=True, index=True)
    ipnft_id = Column(Integer, ForeignKey("ipnfts.id"), nullable=False)

    # Distribution configuration
    distribution_rules = Column(JSON)  # Rules for automatic distribution
    auto_distribute = Column(Boolean, default=True)
    # Minimum amount to distribute
    distribution_threshold = Column(Numeric(18, 6), default=0.001)

    # Status
    is_active = Column(Boolean, default=True)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    ipnft = relationship("IPNFT")

    def __repr__(self):
        return f"<RoyaltyDistribution(id={self.id}, ipnft_id={self.ipnft_id})>"
