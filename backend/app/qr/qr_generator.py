"""
QR Code Generator Module for SecureStego

This module handles QR code generation for secure message URLs.
QR codes contain only URLs pointing to encrypted messages stored on the server.

Why QR Codes:
- Easy to scan with mobile devices
- Universal compatibility across platforms
- No sensitive data embedded in QR code
- Acts as secure pointer to encrypted data
- Facilitates offline-to-online workflow

QR Content:
The QR code contains only: https://domain/qr/{message_id}
No plaintext, no password, no encrypted payload.
"""

import qrcode
from io import BytesIO
from typing import Optional
from app.utils.logging_config import get_logger

logger = get_logger(__name__)


class QRGenerator:
    """
    QR code generator for secure message URLs.
    
    Why this exists:
    - Generates QR codes containing only secure URLs
    - Ensures QR codes are scannable and reliable
    - Provides configurable QR code parameters
    - Supports different error correction levels
    
    Security Considerations:
    - QR codes contain only URLs, no sensitive data
    - URLs point to server-side encrypted data
    - No plaintext or passwords embedded
    - High error correction for reliability
    """
    
    def __init__(self):
        """Initialize the QR generator."""
        logger.info("QRGenerator initialized")
    
    def generate_qr_code(
        self,
        url: str,
        size: int = 300,
        error_correction: str = 'M',
        border: int = 4
    ) -> bytes:
        """
        Generate a QR code for a given URL.
        
        Args:
            url: URL to encode in the QR code
            size: Size of the QR code image in pixels (default: 300)
            error_correction: Error correction level (L, M, Q, H) (default: M)
            border: Border size in modules (default: 4)
            
        Returns:
            PNG image data as bytes
            
        Raises:
            ValueError: If parameters are invalid
        """
        try:
            logger.info(f"Generating QR code for URL: {url}")
            
            # Validate parameters
            if not url or not url.strip():
                raise ValueError("URL cannot be empty")
            
            if size < 100 or size > 2000:
                raise ValueError("Size must be between 100 and 2000 pixels")
            
            # Map error correction level
            error_correction_map = {
                'L': qrcode.constants.ERROR_CORRECT_L,
                'M': qrcode.constants.ERROR_CORRECT_M,
                'Q': qrcode.constants.ERROR_CORRECT_Q,
                'H': qrcode.constants.ERROR_CORRECT_H
            }
            
            ec_level = error_correction_map.get(error_correction.upper())
            if ec_level is None:
                raise ValueError(f"Invalid error correction level: {error_correction}")
            
            # Generate QR code
            qr = qrcode.QRCode(
                version=None,
                error_correction=ec_level,
                box_size=10,
                border=border
            )
            
            qr.add_data(url)
            qr.make(fit=True)
            
            # Create image
            img = qr.make_image(fill_color="black", back_color="white")
            
            # Resize to desired size
            img = img.resize((size, size))
            
            # Convert to bytes
            buffer = BytesIO()
            img.save(buffer, format='PNG')
            qr_bytes = buffer.getvalue()
            
            logger.info(f"QR code generated successfully: {len(qr_bytes)} bytes")
            return qr_bytes
            
        except Exception as e:
            logger.error(f"Failed to generate QR code: {e}")
            raise ValueError(f"Failed to generate QR code: {e}")
    
    def generate_qr_url(self, base_url: str, message_id: str) -> str:
        """
        Generate the full URL for a QR code.
        
        Args:
            base_url: Base URL of the application (e.g., http://localhost:3000)
            message_id: Unique identifier for the message
            
        Returns:
            Full URL for the QR code
            
        Raises:
            ValueError: If parameters are invalid
        """
        try:
            logger.info(f"Generating QR URL for message: {message_id}")
            
            if not base_url or not base_url.strip():
                raise ValueError("Base URL cannot be empty")
            
            if not message_id or not message_id.strip():
                raise ValueError("Message ID cannot be empty")
            
            # Remove trailing slash from base URL
            base_url = base_url.rstrip('/')
            
            # Construct full URL
            qr_url = f"{base_url}/qr/{message_id}"
            
            logger.info(f"QR URL generated: {qr_url}")
            return qr_url
            
        except Exception as e:
            logger.error(f"Failed to generate QR URL: {e}")
            raise ValueError(f"Failed to generate QR URL: {e}")


# Global QR generator instance
qr_generator = QRGenerator()
