"""FastAPI main application for Game API Service."""
import os
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from .db.connection import DatabaseConnection
from .api import auth
from .middleware.error_handler import register_exception_handlers
from .utils.logging import configure_logging, RequestIDMiddleware

# Configure logging
configure_logging(
    log_level=os.getenv("LOG_LEVEL", "INFO"),
    structured=os.getenv("STRUCTURED_LOGGING", "false").lower() == "true"
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifespan events."""
    # Startup
    logger.info("🚀 Starting Game API Service...")
    await DatabaseConnection.connect_to_database()
    logger.info("✅ Game API Service started successfully")

    yield

    # Shutdown
    logger.info("🛑 Shutting down Game API Service...")
    await DatabaseConnection.close_database_connection()
    logger.info("✅ Game API Service shutdown complete")


# Create FastAPI app
app = FastAPI(
    title="GoWizard Game API",
    description="Game API service for AI Go Training Platform",
    version="1.0.0",
    lifespan=lifespan
)

# Register exception handlers
register_exception_handlers(app)

# Add middleware
app.add_middleware(RequestIDMiddleware)

# Configure CORS
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
API_V1_PREFIX = os.getenv("API_V1_PREFIX", "/api/v1")
app.include_router(auth.router, prefix=API_V1_PREFIX)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "service": "GoWizard Game API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get(f"{API_V1_PREFIX}/health")
async def health_check():
    """Health check endpoint."""
    import datetime

    return {
        "status": "healthy",
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
        "version": "1.0.0",
        "service": "game-api"
    }
