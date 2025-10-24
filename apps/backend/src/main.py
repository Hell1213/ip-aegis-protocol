"""
D-IP-NFT Backend API
Main FastAPI application entry point
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
import structlog
from contextlib import asynccontextmanager

from src.api.routes import auth, mint, monitor, license, royalty
from src.models.database import init_db
from src.services.ai_service import AIService
from src.services.blockchain_service import BlockchainService
from src.services.storage_service import StorageService

# Configure structured logging
structlog.configure(
    processors=[
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.PositionalArgumentsFormatter(),
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.UnicodeDecoder(),
        structlog.processors.JSONRenderer()
    ],
    context_class=dict,
    logger_factory=structlog.stdlib.LoggerFactory(),
    wrapper_class=structlog.stdlib.BoundLogger,
    cache_logger_on_first_use=True,
)

logger = structlog.get_logger()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    # Startup
    logger.info("Starting D-IP-NFT Backend API")

    # Initialize database
    await init_db()
    logger.info("Database initialized")

    # Initialize services
    app.state.ai_service = AIService()
    app.state.blockchain_service = BlockchainService()
    app.state.storage_service = StorageService()
    logger.info("Services initialized")

    yield

    # Shutdown
    logger.info("Shutting down D-IP-NFT Backend API")


# Create FastAPI app
app = FastAPI(
    title="D-IP-NFT API",
    description="Decentralized Intellectual Property Protection for AI-Generated Content",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# Add middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://dipnft.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["localhost", "127.0.0.1", "*.dipnft.com"]
)

# Include routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(mint.router, prefix="/api/v1/mint", tags=["Minting"])
app.include_router(monitor.router, prefix="/api/v1/monitor",
                   tags=["Monitoring"])
app.include_router(license.router, prefix="/api/v1/license",
                   tags=["Licensing"])
app.include_router(royalty.router, prefix="/api/v1/royalty",
                   tags=["Royalties"])


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "D-IP-NFT API",
        "version": "0.1.0",
        "status": "active"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": "2024-01-01T00:00:00Z"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
