"""
Royalty routes for IP-NFT revenue distribution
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
from src.models.royalty import RoyaltyPayment, RoyaltyDistribution
from src.services.auth_service import AuthService
from src.services.blockchain_service import BlockchainService

logger = structlog.get_logger()
router = APIRouter()
security = HTTPBearer()


class RoyaltyPaymentResponse(BaseModel):
    """Royalty payment response model"""
    id: int
    ipnft_id: int
    recipient_address: str
    amount: float
    currency: str
    royalty_percentage: float
    source_type: str
    source_description: str
    status: str
    transaction_hash: Optional[str]
    created_at: str
    processed_at: Optional[str]


class RoyaltyDistributionResponse(BaseModel):
    """Royalty distribution response model"""
    id: int
    ipnft_id: int
    distribution_rules: dict
    auto_distribute: bool
    distribution_threshold: float
    is_active: bool
    created_at: str


@router.get("/payments", response_model=List[RoyaltyPaymentResponse])
async def get_royalty_payments(
    ipnft_id: Optional[int] = None,
    status: Optional[str] = None,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    """Get royalty payments for user's IP-NFTs"""
    try:
        # Authenticate user
        auth_service = AuthService(db)
        user = await auth_service.get_current_user(credentials.credentials)

        # Build query
        from sqlalchemy import select, and_
        stmt = select(RoyaltyPayment).join(
            IPNFT).where(IPNFT.creator_id == user.id)

        if ipnft_id:
            stmt = stmt.where(RoyaltyPayment.ipnft_id == ipnft_id)
        if status:
            stmt = stmt.where(RoyaltyPayment.status == status)

        result = await db.execute(stmt)
        payments = result.scalars().all()

        return [
            RoyaltyPaymentResponse(
                id=payment.id,
                ipnft_id=payment.ipnft_id,
                recipient_address=payment.recipient.wallet_address,
                amount=float(payment.amount),
                currency=payment.currency,
                royalty_percentage=float(payment.royalty_percentage),
                source_type=payment.source_type,
                source_description=payment.source_description,
                status=payment.status,
                transaction_hash=payment.transaction_hash,
                created_at=payment.created_at.isoformat(),
                processed_at=payment.processed_at.isoformat() if payment.processed_at else None
            )
            for payment in payments
        ]
    except Exception as e:
        logger.error("Get royalty payments failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to get royalty payments"
        )


@router.get("/distributions", response_model=List[RoyaltyDistributionResponse])
async def get_royalty_distributions(
    ipnft_id: Optional[int] = None,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    """Get royalty distribution configurations"""
    try:
        # Authenticate user
        auth_service = AuthService(db)
        user = await auth_service.get_current_user(credentials.credentials)

        # Build query
        from sqlalchemy import select, and_
        stmt = select(RoyaltyDistribution).join(
            IPNFT).where(IPNFT.creator_id == user.id)

        if ipnft_id:
            stmt = stmt.where(RoyaltyDistribution.ipnft_id == ipnft_id)

        result = await db.execute(stmt)
        distributions = result.scalars().all()

        return [
            RoyaltyDistributionResponse(
                id=distribution.id,
                ipnft_id=distribution.ipnft_id,
                distribution_rules=distribution.distribution_rules,
                auto_distribute=distribution.auto_distribute,
                distribution_threshold=float(
                    distribution.distribution_threshold),
                is_active=distribution.is_active,
                created_at=distribution.created_at.isoformat()
            )
            for distribution in distributions
        ]
    except Exception as e:
        logger.error("Get royalty distributions failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to get royalty distributions"
        )


@router.post("/distribute")
async def distribute_royalties(
    ipnft_id: int,
    amount: float,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    """Manually distribute royalties for an IP-NFT"""
    try:
        # Authenticate user
        auth_service = AuthService(db)
        user = await auth_service.get_current_user(credentials.credentials)

        # Verify IP-NFT ownership
        from sqlalchemy import select
        stmt = select(IPNFT).where(IPNFT.id == ipnft_id,
                                   IPNFT.creator_id == user.id)
        result = await db.execute(stmt)
        ipnft = result.scalar_one_or_none()

        if not ipnft:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="IP-NFT not found or not owned by user"
            )

        # Get collaborators and royalty splits
        collaborators = ipnft.collaborators or []
        royalty_splits = ipnft.royalty_splits or [1.0]

        # Ensure we have the same number of collaborators and splits
        if len(collaborators) != len(royalty_splits):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Mismatch between collaborators and royalty splits"
            )

        # Distribute royalties on blockchain
        blockchain_service = BlockchainService()
        blockchain_result = await blockchain_service.distribute_royalties(
            token_id=ipnft.token_id,
            amount=int(amount * 10**18),  # Convert to wei
            recipients=[collab["address"] for collab in collaborators],
            splits=[int(split * 10000)
                    for split in royalty_splits]  # Convert to basis points
        )

        # Create royalty payment records
        for i, collaborator in enumerate(collaborators):
            payment = RoyaltyPayment(
                ipnft_id=ipnft.id,
                # Assuming collaborator has user_id
                recipient_id=collaborator["user_id"],
                amount=amount * royalty_splits[i],
                currency="ETH",
                royalty_percentage=royalty_splits[i],
                source_type="manual_distribution",
                source_description="Manual royalty distribution",
                transaction_hash=blockchain_result["transaction_hash"],
                block_number=blockchain_result["block_number"],
                status="confirmed"
            )
            db.add(payment)

        await db.commit()

        logger.info("Royalties distributed", user_id=user.id,
                    ipnft_id=ipnft_id, amount=amount)

        return {
            "message": "Royalties distributed successfully",
            "transaction_hash": blockchain_result["transaction_hash"],
            "amount_distributed": amount,
            "recipients": len(collaborators)
        }
    except Exception as e:
        logger.error("Royalty distribution failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Royalty distribution failed"
        )


@router.get("/stats")
async def get_royalty_stats(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    """Get royalty statistics for user"""
    try:
        # Authenticate user
        auth_service = AuthService(db)
        user = await auth_service.get_current_user(credentials.credentials)

        # Get user's IP-NFTs
        from sqlalchemy import select, func
        stmt = select(IPNFT).where(IPNFT.creator_id == user.id)
        result = await db.execute(stmt)
        ipnfts = result.scalars().all()

        # Calculate stats
        total_ipnfts = len(ipnfts)
        total_royalties = 0.0
        total_payments = 0

        for ipnft in ipnfts:
            # Get royalty payments for this IP-NFT
            stmt = select(RoyaltyPayment).where(
                RoyaltyPayment.ipnft_id == ipnft.id)
            result = await db.execute(stmt)
            payments = result.scalars().all()

            for payment in payments:
                if payment.status == "confirmed":
                    total_royalties += float(payment.amount)
                    total_payments += 1

        return {
            "total_ipnfts": total_ipnfts,
            "total_royalties": total_royalties,
            "total_payments": total_payments,
            "average_royalty": total_royalties / total_payments if total_payments > 0 else 0
        }
    except Exception as e:
        logger.error("Get royalty stats failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to get royalty stats"
        )
