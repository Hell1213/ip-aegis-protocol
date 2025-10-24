"""
Licensing routes for IP-NFT licensing
"""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
from typing import List, Optional
import structlog

from src.models.database import get_db
from src.models.user import User
from src.models.ipnft import IPNFT
from src.models.license import License, LicensePurchase
from src.services.auth_service import AuthService
from src.services.blockchain_service import BlockchainService

logger = structlog.get_logger()
router = APIRouter()
security = HTTPBearer()


class LicenseCreateRequest(BaseModel):
    """License creation request"""
    ipnft_id: int
    license_type: str  # personal, commercial, exclusive, editorial
    duration: str  # month, year, perpetual
    price: float
    terms: Optional[str] = None
    restrictions: Optional[List[str]] = None
    allowed_uses: Optional[List[str]] = None


class LicensePurchaseRequest(BaseModel):
    """License purchase request"""
    license_id: int
    payment_method: str = "crypto"  # crypto, fiat, credit_card


class LicenseResponse(BaseModel):
    """License response model"""
    id: int
    ipnft_id: int
    license_type: str
    duration: str
    price: float
    currency: str
    terms: Optional[str]
    restrictions: Optional[List[str]]
    allowed_uses: Optional[List[str]]
    is_active: bool
    created_at: str


class LicensePurchaseResponse(BaseModel):
    """License purchase response model"""
    id: int
    license_id: int
    amount_paid: float
    currency: str
    payment_method: str
    status: str
    transaction_hash: Optional[str]
    purchased_at: str
    expires_at: Optional[str]


@router.post("/create", response_model=LicenseResponse)
async def create_license(
    request: LicenseCreateRequest,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    """Create a license for an IP-NFT"""
    try:
        # Authenticate user
        auth_service = AuthService(db)
        user = await auth_service.get_current_user(credentials.credentials)

        # Verify IP-NFT ownership
        from sqlalchemy import select
        stmt = select(IPNFT).where(IPNFT.id == request.ipnft_id,
                                   IPNFT.creator_id == user.id)
        result = await db.execute(stmt)
        ipnft = result.scalar_one_or_none()

        if not ipnft:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="IP-NFT not found or not owned by user"
            )

        # Create license
        license = License(
            ipnft_id=request.ipnft_id,
            owner_id=user.id,
            license_type=request.license_type,
            duration=request.duration,
            price=request.price,
            terms=request.terms,
            restrictions=request.restrictions or [],
            allowed_uses=request.allowed_uses or []
        )

        db.add(license)
        await db.commit()
        await db.refresh(license)

        # Create license on blockchain
        blockchain_service = BlockchainService()
        blockchain_result = await blockchain_service.create_license(
            token_id=ipnft.token_id,
            license_type=request.license_type,
            duration=request.duration,
            price=int(request.price * 10**18)  # Convert to wei
        )

        logger.info("License created", user_id=user.id, license_id=license.id)

        return LicenseResponse(
            id=license.id,
            ipnft_id=license.ipnft_id,
            license_type=license.license_type.value,
            duration=license.duration.value,
            price=float(license.price),
            currency=license.currency,
            terms=license.terms,
            restrictions=license.restrictions,
            allowed_uses=license.allowed_uses,
            is_active=license.is_active,
            created_at=license.created_at.isoformat()
        )
    except Exception as e:
        logger.error("License creation failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="License creation failed"
        )


@router.get("/available", response_model=List[LicenseResponse])
async def get_available_licenses(
    ipnft_id: Optional[int] = None,
    license_type: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """Get available licenses"""
    try:
        from sqlalchemy import select, and_
        stmt = select(License).where(License.is_active == True)

        if ipnft_id:
            stmt = stmt.where(License.ipnft_id == ipnft_id)
        if license_type:
            stmt = stmt.where(License.license_type == license_type)

        result = await db.execute(stmt)
        licenses = result.scalars().all()

        return [
            LicenseResponse(
                id=license.id,
                ipnft_id=license.ipnft_id,
                license_type=license.license_type.value,
                duration=license.duration.value,
                price=float(license.price),
                currency=license.currency,
                terms=license.terms,
                restrictions=license.restrictions,
                allowed_uses=license.allowed_uses,
                is_active=license.is_active,
                created_at=license.created_at.isoformat()
            )
            for license in licenses
        ]
    except Exception as e:
        logger.error("Get licenses failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to get licenses"
        )


@router.post("/purchase", response_model=LicensePurchaseResponse)
async def purchase_license(
    request: LicensePurchaseRequest,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    """Purchase a license"""
    try:
        # Authenticate user
        auth_service = AuthService(db)
        user = await auth_service.get_current_user(credentials.credentials)

        # Get license
        from sqlalchemy import select
        stmt = select(License).where(License.id == request.license_id)
        result = await db.execute(stmt)
        license = result.scalar_one_or_none()

        if not license:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="License not found"
            )

        if not license.is_active:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="License is not active"
            )

        # Create license purchase
        purchase = LicensePurchase(
            license_id=request.license_id,
            buyer_id=user.id,
            amount_paid=license.price,
            currency=license.currency,
            payment_method=request.payment_method,
            status="pending"
        )

        db.add(purchase)
        await db.commit()
        await db.refresh(purchase)

        # Process payment on blockchain
        blockchain_service = BlockchainService()
        blockchain_result = await blockchain_service.purchase_license(
            token_id=license.ipnft.token_id,
            license_type=license.license_type.value,
            duration=license.duration.value,
            buyer_address=user.wallet_address,
            payment_amount=int(license.price * 10**18)
        )

        # Update purchase with blockchain data
        purchase.transaction_hash = blockchain_result["transaction_hash"]
        purchase.block_number = blockchain_result["block_number"]
        purchase.status = "confirmed"

        await db.commit()

        logger.info("License purchased", user_id=user.id,
                    license_id=request.license_id)

        return LicensePurchaseResponse(
            id=purchase.id,
            license_id=purchase.license_id,
            amount_paid=float(purchase.amount_paid),
            currency=purchase.currency,
            payment_method=purchase.payment_method,
            status=purchase.status,
            transaction_hash=purchase.transaction_hash,
            purchased_at=purchase.purchased_at.isoformat(),
            expires_at=license.expires_at.isoformat() if license.expires_at else None
        )
    except Exception as e:
        logger.error("License purchase failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="License purchase failed"
        )


@router.get("/my-purchases", response_model=List[LicensePurchaseResponse])
async def get_my_purchases(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    """Get user's license purchases"""
    try:
        # Authenticate user
        auth_service = AuthService(db)
        user = await auth_service.get_current_user(credentials.credentials)

        # Get user's purchases
        from sqlalchemy import select
        stmt = select(LicensePurchase).where(
            LicensePurchase.buyer_id == user.id)
        result = await db.execute(stmt)
        purchases = result.scalars().all()

        return [
            LicensePurchaseResponse(
                id=purchase.id,
                license_id=purchase.license_id,
                amount_paid=float(purchase.amount_paid),
                currency=purchase.currency,
                payment_method=purchase.payment_method,
                status=purchase.status,
                transaction_hash=purchase.transaction_hash,
                purchased_at=purchase.purchased_at.isoformat(),
                expires_at=purchase.expires_at.isoformat() if purchase.expires_at else None
            )
            for purchase in purchases
        ]
    except Exception as e:
        logger.error("Get purchases failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to get purchases"
        )
