"""
API Module for SecureStego

This module provides API endpoints including:
- Embed endpoint for steganography
- Crypto endpoint for encryption/decryption
- QR code endpoints for secure QR generation and decryption
- Health check endpoints
"""

from .embed import router as embed_router
from .crypto import router as crypto_router
from .qr import qr_router
from .health import router as health_router

__all__ = ["embed_router", "crypto_router", "qr_router", "health_router"]
