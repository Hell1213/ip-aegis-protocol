"""
Monitoring routes for usage detection
"""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
from typing import List, Optional
import structlog

from src.models.database import get_db
from src.models.user import User
from src.models.ipnft import IPNFT, UsageAlert
from src.services.auth_service import AuthService
from src.services.ai_service import AIService

logger = structlog.get_logger()
router = APIRouter()
security = HTTPBearer()


class MonitoringRequest(BaseModel):
    """Monitoring request model"""
    ipnft_id: int
    search_urls: List[str]
    detection_method: str = "perceptual_hash"  # perceptual_hash, ai_vision, manual


class MonitoringResponse(BaseModel):
    """Monitoring response model"""
    monitoring_id: int
    status: str
    detections: List[dict]
    created_at: str


class UsageAlertResponse(BaseModel):
    """Usage alert response model"""
    id: int
    ipnft_id: int
    detected_url: str
    similarity_score: float
    alert_type: str
    severity: str
    status: str
    detected_at: str


@router.post("/start", response_model=MonitoringResponse)
async def start_monitoring(
    request: MonitoringRequest,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    """Start monitoring an IP-NFT for usage"""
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

        # Initialize AI service
        ai_service = AIService()

        # Start monitoring (in a real implementation, this would start background tasks)
        detections = await ai_service.detect_usage(
            content_hash=ipnft.content_hash,
            perceptual_hash=ipnft.perceptual_hash,
            search_urls=request.search_urls
        )

        # Create usage alerts for detections
        for detection in detections:
            alert = UsageAlert(
                ipnft_id=ipnft.id,
                detected_url=detection["url"],
                detected_content_hash=detection.get("content_hash"),
                similarity_score=detection["similarity_score"],
                detection_method=request.detection_method,
                alert_type="unauthorized_use",
                severity="medium" if detection["similarity_score"] > 0.8 else "low",
                screenshot_url=detection.get("screenshot_url")
            )
            db.add(alert)

        await db.commit()

        logger.info("Monitoring started", user_id=user.id,
                    ipnft_id=request.ipnft_id)

        return MonitoringResponse(
            monitoring_id=1,  # Mock monitoring ID
            status="active",
            detections=detections,
            created_at="2024-01-01T00:00:00Z"
        )
    except Exception as e:
        logger.error("Monitoring start failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Monitoring start failed"
        )


@router.get("/alerts", response_model=List[UsageAlertResponse])
async def get_usage_alerts(
    ipnft_id: Optional[int] = None,
    status: Optional[str] = None,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    """Get usage alerts for user's IP-NFTs"""
    try:
        # Authenticate user
        auth_service = AuthService(db)
        user = await auth_service.get_current_user(credentials.credentials)

        # Build query
        from sqlalchemy import select, and_
        stmt = select(UsageAlert).join(IPNFT).where(
            IPNFT.creator_id == user.id)

        if ipnft_id:
            stmt = stmt.where(UsageAlert.ipnft_id == ipnft_id)
        if status:
            stmt = stmt.where(UsageAlert.status == status)

        result = await db.execute(stmt)
        alerts = result.scalars().all()

        return [
            UsageAlertResponse(
                id=alert.id,
                ipnft_id=alert.ipnft_id,
                detected_url=alert.detected_url,
                similarity_score=float(alert.similarity_score),
                alert_type=alert.alert_type,
                severity=alert.severity,
                status=alert.status,
                detected_at=alert.detected_at.isoformat()
            )
            for alert in alerts
        ]
    except Exception as e:
        logger.error("Get alerts failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to get alerts"
        )


@router.put("/alerts/{alert_id}/status")
async def update_alert_status(
    alert_id: int,
    new_status: str,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    """Update alert status"""
    try:
        # Authenticate user
        auth_service = AuthService(db)
        user = await auth_service.get_current_user(credentials.credentials)

        # Get alert and verify ownership
        from sqlalchemy import select
        stmt = select(UsageAlert).join(IPNFT).where(
            and_(
                UsageAlert.id == alert_id,
                IPNFT.creator_id == user.id
            )
        )
        result = await db.execute(stmt)
        alert = result.scalar_one_or_none()

        if not alert:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Alert not found or not owned by user"
            )

        # Update status
        alert.status = new_status
        if new_status == "reviewed":
            alert.reviewed_at = "2024-01-01T00:00:00Z"  # Mock timestamp
        elif new_status == "resolved":
            alert.resolved_at = "2024-01-01T00:00:00Z"  # Mock timestamp

        await db.commit()

        logger.info("Alert status updated",
                    alert_id=alert_id, new_status=new_status)

        return {"message": "Alert status updated successfully"}
    except Exception as e:
        logger.error("Alert status update failed", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Alert status update failed"
        )
