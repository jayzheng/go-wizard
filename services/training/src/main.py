"""FastAPI main application for Training Service."""
import os
import logging
import torch
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from .db.connection import DatabaseConnection

# Configure logging
logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO"),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifespan events."""
    # Startup
    logger.info("🚀 Starting Training Service...")
    await DatabaseConnection.connect_to_database()

    # Check GPU availability
    device = os.getenv("DEFAULT_DEVICE", "cuda")
    gpu_available = torch.cuda.is_available() if device == "cuda" else False
    if gpu_available:
        logger.info(f"✅ GPU available: {torch.cuda.get_device_name(0)}")
    else:
        logger.info("⚠️  No GPU available, using CPU")

    logger.info("✅ Training Service started successfully")

    yield

    # Shutdown
    logger.info("🛑 Shutting down Training Service...")
    await DatabaseConnection.close_database_connection()
    logger.info("✅ Training Service shutdown complete")


# Create FastAPI app
app = FastAPI(
    title="GoWizard Training API",
    description="AI Training service for Go neural network training and inference",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_V1_PREFIX = os.getenv("API_V1_PREFIX", "/api/v1")


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "service": "GoWizard Training Service",
        "version": "1.0.0",
        "status": "running",
        "gpu_available": torch.cuda.is_available()
    }


@app.get(f"{API_V1_PREFIX}/health")
async def health_check():
    """Health check endpoint."""
    import datetime

    # Count active training sessions (placeholder)
    active_sessions = 0  # TODO: Query database for active sessions

    return {
        "status": "healthy",
        "gpu_available": torch.cuda.is_available(),
        "active_sessions": active_sessions,
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
        "version": "1.0.0",
        "service": "training"
    }
