"""
Health Check API Endpoint for SecureStego

This module provides health check endpoints for the entire application.
"""

from fastapi import APIRouter
from app.config import settings
from app.utils.logging_config import get_logger

logger = get_logger(__name__)

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/", status_code=200)
async def health_check():
    """
    Root health check endpoint.
    
    Returns:
        Dict with application status and version information.
    """
    return {
        "status": "healthy",
        "service": settings.app_name,
        "version": settings.app_version
    }


@router.get("/detailed", status_code=200)
async def detailed_health_check():
    """
    Detailed health check endpoint with system information.
    
    Returns:
        Dict with detailed system status and supported features.
    """
    return {
        "status": "healthy",
        "service": settings.app_name,
        "version": settings.app_version,
        "supportedFormats": ["PNG", "JPG", "JPEG", "HEIC"],
        "outputFormat": "PNG",
        "steganography": {
            "method": "Edge-Based LSB",
            "edgeDetection": "Canny"
        },
        "cryptography": {
            "encryption": "AES-256-GCM",
            "keyDerivation": "Argon2id"
        },
        "platformVerification": {
            "enabled": True,
            "method": "HMAC-SHA256"
        }
    }
