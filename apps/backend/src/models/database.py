"""
Database configuration and models
"""

from sqlalchemy import create_engine, MetaData
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
import os
from typing import AsyncGenerator

# Import models after Base is defined to avoid circular imports

# Database URL from environment
DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql://user:password@localhost/dipnft")

# Check if using SQLite for local testing
if DATABASE_URL.startswith("sqlite"):
    # Use synchronous SQLite for local testing
    engine = create_engine(DATABASE_URL, echo=True)
    async_engine = None
else:
    # Use async engine for PostgreSQL
    engine = create_async_engine(
        DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://"),
        echo=True,
        future=True
    )
    async_engine = engine

# Create session factory based on engine type
if DATABASE_URL.startswith("sqlite"):
    # Synchronous session for SQLite
    from sqlalchemy.orm import sessionmaker as sync_sessionmaker
    SessionLocal = sync_sessionmaker(
        autocommit=False, autoflush=False, bind=engine)
    AsyncSessionLocal = None
else:
    # Async session for PostgreSQL
    AsyncSessionLocal = sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )
    SessionLocal = None

# Create base class for models
Base = declarative_base()


async def init_db():
    """Initialize database tables"""
    if DATABASE_URL.startswith("sqlite"):
        # Synchronous initialization for SQLite
        # Import all models to ensure they're registered
        from src.models.user import User
        from src.models.ipnft import IPNFT, UsageAlert
        from src.models.license import License, LicensePurchase
        from src.models.royalty import RoyaltyPayment

        # Create all tables
        Base.metadata.create_all(bind=engine)
    else:
        # Async initialization for PostgreSQL
        async with engine.begin() as conn:
            # Import all models to ensure they're registered
            from src.models.user import User
            from src.models.ipnft import IPNFT, UsageAlert
            from src.models.license import License, LicensePurchase
            from src.models.royalty import RoyaltyPayment

            # Create all tables
            await conn.run_sync(Base.metadata.create_all)


async def get_db():
    """Dependency to get database session"""
    if DATABASE_URL.startswith("sqlite"):
        # Synchronous session for SQLite
        from sqlalchemy.orm import Session
        session = SessionLocal()
        try:
            yield session
        finally:
            session.close()
    else:
        # Async session for PostgreSQL
        async with AsyncSessionLocal() as session:
            try:
                yield session
            finally:
                await session.close()
