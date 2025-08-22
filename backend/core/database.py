import asyncio
import logging
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

from core.config import settings

logger = logging.getLogger(__name__)

# Database engine
engine = None
async_session = None
Base = declarative_base()

async def init_db():
    """Initialize database connection"""
    global engine, async_session
    
    try:
        # Convert SQLite URL for async
        database_url = settings.DATABASE_URL
        if database_url.startswith("sqlite:///"):
            database_url = database_url.replace("sqlite:///", "sqlite+aiosqlite:///")
        
        engine = create_async_engine(
            database_url,
            echo=settings.DEBUG,
            future=True
        )
        
        async_session = sessionmaker(
            engine, class_=AsyncSession, expire_on_commit=False
        )
        
        # Create tables
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        
        logger.info("Database initialized successfully")
        
    except Exception as e:
        logger.error(f"Failed to initialize database: {str(e)}")
        raise

async def get_db():
    """Get database session"""
    async with async_session() as session:
        try:
            yield session
        finally:
            await session.close()

async def close_db():
    """Close database connection"""
    if engine:
        await engine.dispose()
