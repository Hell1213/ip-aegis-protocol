"""
Minting routes for IP-NFTs
"""

from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
from typing import Optional, List
import structlog

from src.models.database import get_db
from src.models.user import User
from src.models.ipnft import IPNFT
from src.services.auth_service import AuthService
from src.services.ai_service import AIService
from src.services.blockchain_service import BlockchainService
from src.services.storage_service import StorageService

logger = structlog.get_logger()
router = APIRouter()
security = HTTPBearer()


class MintRequest(BaseModel):
    """IP-NFT minting request"""
    content_type: str
    ai_model: Optional[str] = None
    prompt: Optional[str] = None
    # [{"address": "0x...", "split": 0.3}]
    collaborators: Optional[List[dict]] = None
    royalty_splits: Optional[List[float]] = None


class MintResponse(BaseModel):
    """IP-NFT minting response"""
    token_id: int
    content_hash: str
    perceptual_hash: str
    ipfs_uri: str
    transaction_hash: str
    contract_address: str
    block_number: int
    gas_used: int


@router.post("/analyze", response_model=dict)
async def analyze_content(
    file: UploadFile = File(...),
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    """Analyze uploaded content for IP-NFT minting"""
    try:
        # Authenticate user
        auth_service = AuthService(db)
        user = await auth_service.get_current_user(credentials.credentials)

        # Initialize AI service
        ai_service = AIService()

        # Read file content
        content = await file.read()

        # Analyze content
        analysis = await ai_service.analyze_content(
            content=content,
            content_type=file.content_type,
            filename=file.filename
        )

        logger.info("Content analyzed", user_id=user.id,
                    filename=file.filename)

        return {
            "analysis": analysis,
            "content_type": file.content_type,
            "file_size": len(content)
        }
    except Exception as e:
        logger.error("Content analysis failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Content analysis failed"
        )


@router.post("/mint", response_model=MintResponse)
async def mint_ipnft(
    mint_request: MintRequest,
    file: UploadFile = File(...),
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    """Mint a new IP-NFT"""
    try:
        # Authenticate user
        auth_service = AuthService(db)
        user = await auth_service.get_current_user(credentials.credentials)

        # Initialize services
        ai_service = AIService()
        blockchain_service = BlockchainService()
        storage_service = StorageService()

        # Read file content
        content = await file.read()

        # Analyze content
        analysis = await ai_service.analyze_content(
            content=content,
            content_type=file.content_type,
            filename=file.filename
        )

        # Upload to IPFS
        ipfs_uri = await storage_service.upload_to_ipfs(
            content=content,
            filename=file.filename,
            content_type=file.content_type
        )

        # Prepare collaborators and royalty splits
        collaborators = mint_request.collaborators or []
        royalty_splits = mint_request.royalty_splits or [
            1.0]  # Default to 100% to creator

        # Ensure royalty splits sum to 1.0
        if abs(sum(royalty_splits) - 1.0) > 0.001:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Royalty splits must sum to 1.0"
            )

        # Convert to basis points (10000 = 100%)
        royalty_splits_bp = [int(split * 10000) for split in royalty_splits]

        # Mint on blockchain
        mint_result = await blockchain_service.mint_ipnft(
            to_address=user.wallet_address,
            ipfs_uri=ipfs_uri,
            content_hash=analysis["content_hash"],
            perceptual_hash=analysis["perceptual_hash"],
            collaborators=[collab["address"] for collab in collaborators],
            royalty_splits=royalty_splits_bp,
            asset_type=mint_request.content_type,
            ai_model=mint_request.ai_model or analysis.get("ai_model"),
            prompt=mint_request.prompt or analysis.get("prompt")
        )

        # Save to database
        ipnft = IPNFT(
            token_id=mint_result["token_id"],
            creator_id=user.id,
            content_hash=analysis["content_hash"],
            perceptual_hash=analysis["perceptual_hash"],
            ipfs_uri=ipfs_uri,
            content_type=mint_request.content_type,
            file_size=len(content),
            ai_model=mint_request.ai_model or analysis.get("ai_model"),
            prompt=mint_request.prompt or analysis.get("prompt"),
            generation_params=analysis.get("generation_params"),
            ai_confidence=analysis.get("confidence"),
            collaborators=collaborators,
            royalty_splits=royalty_splits,
            contract_address=mint_result["contract_address"],
            transaction_hash=mint_result["transaction_hash"],
            block_number=mint_result["block_number"]
        )

        db.add(ipnft)
        await db.commit()
        await db.refresh(ipnft)

        logger.info("IP-NFT minted", user_id=user.id,
                    token_id=mint_result["token_id"])

        return MintResponse(
            token_id=mint_result["token_id"],
            content_hash=analysis["content_hash"],
            perceptual_hash=analysis["perceptual_hash"],
            ipfs_uri=ipfs_uri,
            transaction_hash=mint_result["transaction_hash"],
            contract_address=mint_result["contract_address"],
            block_number=mint_result["block_number"],
            gas_used=mint_result.get("gas_used", 0)
        )
    except Exception as e:
        logger.error("IP-NFT minting failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="IP-NFT minting failed"
        )


@router.get("/my-ipnfts", response_model=List[dict])
async def get_my_ipnfts(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    """Get user's IP-NFTs"""
    try:
        # Authenticate user
        auth_service = AuthService(db)
        user = await auth_service.get_current_user(credentials.credentials)

        # Query user's IP-NFTs
        from sqlalchemy import select
        stmt = select(IPNFT).where(IPNFT.creator_id == user.id)
        result = await db.execute(stmt)
        ipnfts = result.scalars().all()

        return [
            {
                "id": ipnft.id,
                "token_id": ipnft.token_id,
                "content_hash": ipnft.content_hash,
                "content_type": ipnft.content_type,
                "ipfs_uri": ipnft.ipfs_uri,
                "ai_model": ipnft.ai_model,
                "prompt": ipnft.prompt,
                "created_at": ipnft.created_at.isoformat(),
                "is_active": ipnft.is_active,
                "is_verified": ipnft.is_verified
            }
            for ipnft in ipnfts
        ]
    except Exception as e:
        logger.error("Get IP-NFTs failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to get IP-NFTs"
        )
