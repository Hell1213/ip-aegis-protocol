"""
License models for IP-NFT licensing
"""

from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, ForeignKey, JSON, Numeric, Enum
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from src.models.database import Base
from datetime import datetime
from enum import Enum as PyEnum


class LicenseType(PyEnum):
    """License type enumeration"""
    PERSONAL = "personal"
    COMMERCIAL = "commercial"
    EXCLUSIVE = "exclusive"
    EDITORIAL = "editorial"


class Duration(PyEnum):
    """License duration enumeration"""
    MONTH = "month"
    YEAR = "year"
    PERPETUAL = "perpetual"


class License(Base):
    """License model for IP-NFT licensing"""

    __tablename__ = "licenses"

    id = Column(Integer, primary_key=True, index=True)
    ipnft_id = Column(Integer, ForeignKey("ipnfts.id"), nullable=False)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # License details
    license_type = Column(Enum(LicenseType), nullable=False)
    duration = Column(Enum(Duration), nullable=False)
    price = Column(Numeric(18, 6), nullable=False)  # Price in wei/ETH
    currency = Column(String(10), default="ETH")

    # Terms and conditions
    terms = Column(Text)
    restrictions = Column(JSON)  # List of usage restrictions
    allowed_uses = Column(JSON)  # List of allowed use cases

    # Status
    is_active = Column(Boolean, default=True)
    is_auto_renewal = Column(Boolean, default=False)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    expires_at = Column(DateTime(timezone=True))

    # Relationships
    ipnft = relationship("IPNFT", back_populates="licenses")
    owner = relationship("User", back_populates="licenses")
    purchases = relationship("LicensePurchase", back_populates="license")

    def __repr__(self):
        return f"<License(id={self.id}, ipnft_id={self.ipnft_id}, type={self.license_type})>"


class LicensePurchase(Base):
    """License purchase records"""

    __tablename__ = "license_purchases"

    id = Column(Integer, primary_key=True, index=True)
    license_id = Column(Integer, ForeignKey("licenses.id"), nullable=False)
    buyer_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Purchase details
    amount_paid = Column(Numeric(18, 6), nullable=False)
    currency = Column(String(10), default="ETH")
    payment_method = Column(String(50))  # crypto, fiat, credit_card

    # Blockchain data
    transaction_hash = Column(String(66))
    block_number = Column(Integer)

    # Status
    # pending, confirmed, failed, refunded
    status = Column(String(20), default="pending")
    is_active = Column(Boolean, default=True)

    # Timestamps
    purchased_at = Column(DateTime(timezone=True), server_default=func.now())
    expires_at = Column(DateTime(timezone=True))

    # Relationships
    license = relationship("License", back_populates="purchases")
    buyer = relationship("User")

    def __repr__(self):
        return f"<LicensePurchase(id={self.id}, license_id={self.license_id}, buyer_id={self.buyer_id})>"
