"""
QR Code API Routes for SecureStego

This module provides API endpoints for QR code generation and decryption.
All endpoints are separate from image steganography routes.

Endpoints:
- POST /api/qr/create - Create a secure QR code
- POST /api/qr/decode - Decode a QR code from image
- GET /api/qr/message/{id} - Get QR message metadata
- POST /api/qr/decrypt - Decrypt a QR message
"""

import base64
from fastapi import APIRouter, HTTPException, status
from app.qr.qr_service import qr_service
from app.models.schemas import (
    QRCreateRequest,
    QRCreateResponse,
    QRDecodeRequest,
    QRDecodeResponse,
    QRDecryptRequest,
    QRDecryptResponse,
    QRMessageMetadataResponse
)
from app.utils.logging_config import get_logger

logger = get_logger(__name__)

# Create router
qr_router = APIRouter(prefix="/qr", tags=["QR Code"])


@qr_router.post("/create", response_model=QRCreateResponse, status_code=status.HTTP_201_CREATED)
async def create_qr_code(request: QRCreateRequest):
    """
    Create a secure QR code for a message.
    
    Workflow:
    1. Encrypt message using AES-256-GCM and Argon2id
    2. Generate secure random message ID
    3. Store encrypted payload via StorageProvider
    4. Generate QR code with URL pointing to message
    5. Return QR code image as base64
    
    Security:
    - QR code contains only URL, no sensitive data
    - Encrypted data stored securely on server
    - Reuses existing cryptographic services
    """
    try:
        logger.info("QR create request received")
        
        # Create secure QR code
        result = qr_service.create_secure_qr(
            message=request.message,
            password=request.password,
            base_url=request.baseUrl
        )
        
        logger.info(f"QR code created successfully: {result['message_id']}")
        
        return QRCreateResponse(**result)
        
    except ValueError as e:
        logger.error(f"QR creation validation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"QR creation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create QR code"
        )


@qr_router.post("/decode", response_model=QRDecodeResponse)
async def decode_qr_code(request: QRDecodeRequest):
    """
    Decode a QR code from an uploaded image.
    
    Workflow:
    1. Decode QR code from image
    2. Extract URL from QR code
    3. Validate URL format
    4. Extract message ID from URL
    5. Verify message exists
    6. Return message ID for decryption
    
    Security:
    - Validates URL format before extraction
    - Rejects malformed URLs
    - Does not follow extracted URLs
    """
    try:
        logger.info("QR decode request received")
        
        # Decode base64 image data
        image_data = base64.b64decode(request.image_data)
        
        # Decode QR code
        result = qr_service.decode_qr_from_image(image_data)
        
        logger.info(f"QR code decoded successfully: {result['message_id']}")
        
        return QRDecodeResponse(**result)
        
    except ValueError as e:
        logger.error(f"QR decoding validation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"QR decoding error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to decode QR code"
        )


@qr_router.get("/message/{message_id}", response_model=QRMessageMetadataResponse)
async def get_qr_message_metadata(message_id: str):
    """
    Get metadata for a QR message without decrypting.
    
    This endpoint allows checking if a message exists
    and retrieving its metadata without requiring the password.
    
    Security:
    - Returns only safe metadata
    - Does not expose encrypted payload
    - Does not require password
    """
    try:
        logger.info(f"QR metadata request: {message_id}")
        
        # Get message metadata
        metadata = qr_service.get_qr_metadata(message_id)
        
        if not metadata:
            logger.warning(f"Message not found: {message_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Message not found or has expired"
            )
        
        logger.info(f"QR metadata retrieved: {message_id}")
        
        return QRMessageMetadataResponse(
            success=True,
            id=metadata["id"],
            version=metadata["version"],
            platform=metadata["platform"],
            type=metadata["type"],
            createdAt=metadata["createdAt"],
            expiresAt=metadata.get("expiresAt")
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"QR metadata retrieval error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve message metadata"
        )


@qr_router.post("/decrypt", response_model=QRDecryptResponse)
async def decrypt_qr_message(request: QRDecryptRequest):
    """
    Decrypt a QR message using the password.
    
    Workflow:
    1. Retrieve encrypted payload via StorageProvider
    2. Extract encryption parameters
    3. Decrypt message using AES-256-GCM and Argon2id
    4. Return plaintext message
    
    Security:
    - Requires correct password
    - Reuses existing cryptographic services
    - Wrong password raises error
    """
    try:
        logger.info(f"QR decrypt request: {request.message_id}")
        
        # Decrypt message
        result = qr_service.decrypt_qr_message(
            message_id=request.message_id,
            password=request.password
        )
        
        logger.info(f"QR message decrypted successfully: {request.message_id}")
        
        return QRDecryptResponse(**result)
        
    except ValueError as e:
        logger.error(f"QR decryption validation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"QR decryption error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to decrypt message"
        )
