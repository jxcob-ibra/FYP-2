from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.config import settings
from app.api import embed_router, crypto_router, health_router, qr_router
from app.utils.logging_config import LoggingConfig, get_logger

# Configure centralized logging
LoggingConfig.setup_logging()
logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup and shutdown events.
    
    This replaces the deprecated @app.on_event decorators.
    """
    # Startup
    logger.info(f"Starting {settings.app_name} v{settings.app_version}")
    logger.info(f"Debug mode: {settings.debug}")
    logger.info(f"API prefix: {settings.api_prefix}")
    yield
    # Shutdown
    logger.info(f"Shutting down {settings.app_name}")


# Create FastAPI application
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="SecureStego Backend API - Secure steganography platform with Argon2id encryption",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health_router, prefix=settings.api_prefix)
app.include_router(crypto_router, prefix=settings.api_prefix)
app.include_router(embed_router, prefix=settings.api_prefix)
app.include_router(qr_router, prefix=settings.api_prefix)


@app.get("/", tags=["root"])
async def root():
    """Root endpoint with API information."""
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "status": "running",
        "endpoints": {
            "docs": "/api/docs",
            "health": f"{settings.api_prefix}/health",
            "crypto": {
                "encrypt": f"{settings.api_prefix}/crypto/encrypt",
                "decrypt": f"{settings.api_prefix}/crypto/decrypt"
            },
            "steganography": {
                "embed": f"{settings.api_prefix}/embed/embed",
                "extract": f"{settings.api_prefix}/embed/extract",
                "download": f"{settings.api_prefix}/embed/download/{{filename}}"
            },
            "qr": {
                "create": f"{settings.api_prefix}/qr/create",
                "decode": f"{settings.api_prefix}/qr/decode",
                "message": f"{settings.api_prefix}/qr/message/{{id}}",
                "decrypt": f"{settings.api_prefix}/qr/decrypt"
            }
        }
    }


@app.get("/health", tags=["health"])
async def health():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": settings.app_name,
        "version": settings.app_version
    }
