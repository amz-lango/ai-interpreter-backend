"""FastAPI application main module."""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .core.config import settings
from .core.logging import get_logger, setup_logging
from .db.session import create_tables
from .api.v1 import routes_auth, routes_users

# Setup logging
setup_logging()
logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("Starting AI Interpreter backend...")
    
    # Initialize database with tables
    try:
        await create_tables()
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Database initialization failed: {e}")
        # Don't fail startup if database init fails
    
    yield
    
    # Shutdown
    logger.info("Shutting down AI Interpreter backend...")


# Create FastAPI app
app = FastAPI(
    title="AI Interpreter API",
    description="AI Code Interpreter Backend",
    version="0.1.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(
    routes_users.router,
    prefix="/api/v1/users",
    tags=["users"]
)

app.include_router(
    routes_auth.router,
    prefix="/api/v1/auth",
    tags=["auth"]
)


# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "ai-interpreter-backend"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.app_host,
        port=settings.app_port,
        reload=True
    )
