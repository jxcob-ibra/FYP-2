"""
QR Code Decoder Module for SecureStego

This module handles decoding QR codes from uploaded images.
It extracts URLs from QR codes and validates them.

Why QR Decoding:
- Enables users to upload QR images instead of scanning
- Provides fallback for devices without cameras
- Supports both scanning and upload workflows
- Validates QR codes before processing

Decoding Workflow:
1. Decode QR code from image
2. Extract URL from QR code
3. Validate URL format
4. Extract message ID from URL
5. Return message ID for further processing
"""

import re
from io import BytesIO
from typing import Optional
from PIL import Image
import qrcode
from app.utils.logging_config import get_logger

logger = get_logger(__name__)


class QRDecoder:
    """
    QR code decoder for extracting URLs from QR images.
    
    Why this exists:
    - Decodes QR codes from uploaded images
    - Extracts URLs from QR codes
    - Validates URL format
    - Provides fallback for camera scanning
    
    Security Considerations:
    - Validates URL format before extraction
    - Rejects malformed URLs
    - Does not execute or follow extracted URLs
    - Logs all decode attempts for audit trail
    """
    
    # URL pattern for QR codes
    URL_PATTERN = re.compile(
        r'^https?://[^/]+/qr/([A-F0-9]+)$',
        re.IGNORECASE
    )
    
    def __init__(self):
        """Initialize the QR decoder."""
        logger.info("QRDecoder initialized")
    
    def decode_qr_image(self, image_data: bytes) -> Optional[str]:
        """
        Decode a QR code from an image.
        
        Args:
            image_data: Image data as bytes
            
        Returns:
            Decoded URL string, or None if decoding fails
            
        Raises:
            ValueError: If image data is invalid
        """
        try:
            logger.info("Decoding QR code from image")
            
            # Validate image data
            if not image_data:
                raise ValueError("Image data cannot be empty")
            
            # Load image
            image = Image.open(BytesIO(image_data))
            
            # Decode QR code
            decoded_data = self._decode_qr_from_image(image)
            
            if not decoded_data:
                logger.warning("No QR code found in image")
                return None
            
            logger.info(f"QR code decoded: {decoded_data}")
            return decoded_data
            
        except Exception as e:
            logger.error(f"Failed to decode QR code: {e}")
            raise ValueError(f"Failed to decode QR code: {e}")
    
    def _decode_qr_from_image(self, image: Image.Image) -> Optional[str]:
        """
        Decode QR code from PIL Image object.
        
        Args:
            image: PIL Image object
            
        Returns:
            Decoded data string, or None if no QR code found
        """
        try:
            # Convert to grayscale if needed
            if image.mode != 'L':
                image = image.convert('L')
            
            # Use qrcode library to decode
            # Note: qrcode library is for generation, we need a decoder
            # For now, we'll use a simple approach with pyzbar if available
            # or implement a fallback
            
            # Try using pyzbar if available
            try:
                from pyzbar.pyzbar import decode as pyzbar_decode
                decoded_objects = pyzbar_decode(image)
                
                if decoded_objects:
                    return decoded_objects[0].data.decode('utf-8')
            except ImportError:
                logger.warning("pyzbar not available, using fallback decoder")
                return self._fallback_decode(image)
            
            return None
            
        except Exception as e:
            logger.error(f"Failed to decode QR from image: {e}")
            return None
    
    def _fallback_decode(self, image: Image.Image) -> Optional[str]:
        """
        Fallback QR decoder using OpenCV if available.
        
        Args:
            image: PIL Image object
            
        Returns:
            Decoded data string, or None if decoding fails
        """
        try:
            import cv2
            import numpy as np
            
            # Convert PIL to OpenCV format
            opencv_image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
            
            # Initialize QR code detector
            detector = cv2.QRCodeDetector()
            
            # Detect and decode
            data, bbox, _ = detector.detectAndDecode(opencv_image)
            
            if data:
                logger.info(f"QR decoded using OpenCV fallback")
                return data
            
            return None
            
        except ImportError:
            logger.error("OpenCV not available for fallback decoding")
            return None
        except Exception as e:
            logger.error(f"OpenCV fallback decoding failed: {e}")
            return None
    
    def extract_message_id_from_url(self, url: str) -> Optional[str]:
        """
        Extract message ID from a QR code URL.
        
        Args:
            url: URL extracted from QR code
            
        Returns:
            Message ID string, or None if URL is invalid
            
        Raises:
            ValueError: If URL is malformed
        """
        try:
            logger.info(f"Extracting message ID from URL: {url}")
            
            if not url or not url.strip():
                raise ValueError("URL cannot be empty")
            
            # Match URL pattern
            match = self.URL_PATTERN.match(url)
            
            if not match:
                logger.warning(f"URL does not match expected pattern: {url}")
                return None
            
            message_id = match.group(1).upper()
            
            logger.info(f"Message ID extracted: {message_id}")
            return message_id
            
        except Exception as e:
            logger.error(f"Failed to extract message ID: {e}")
            raise ValueError(f"Failed to extract message ID: {e}")
    
    def validate_qr_url(self, url: str) -> bool:
        """
        Validate that a URL is a valid SecureStego QR URL.
        
        Args:
            url: URL to validate
            
        Returns:
            True if URL is valid, False otherwise
        """
        try:
            if not url or not url.strip():
                return False
            
            match = self.URL_PATTERN.match(url)
            return match is not None
            
        except Exception as e:
            logger.error(f"Failed to validate QR URL: {e}")
            return False


# Global QR decoder instance
qr_decoder = QRDecoder()
