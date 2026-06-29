"""
QR Metadata Module for SecureStego

This module handles QR code metadata and platform verification.
It ensures that QR codes originate from SecureStego and are not tampered with.

Why Platform Verification:
- Prevents acceptance of QR codes from other generators
- Ensures data integrity and authenticity
- Provides security against QR code spoofing attacks
- Maintains trust in the SecureStego ecosystem

Metadata Structure:
{
    "platform": "SecureStego",
    "version": 1,
    "type": "QR",
    "identifier": "message_id",
    "signature": "platform_signature"
}
"""

import hmac
import hashlib
import base64
from typing import Dict, Any
from app.config import settings
from app.utils.logging_config import get_logger

logger = get_logger(__name__)


class QRMetadata:
    """
    Handles QR code metadata and platform verification.
    
    Why this exists:
    - Provides platform verification for QR codes
    - Ensures QR codes originate from SecureStego
    - Prevents acceptance of QR codes from other generators
    - Maintains security against spoofing attacks
    
    Security Considerations:
    - Uses HMAC for signature generation and verification
    - Platform secret key must be kept secure
    - Signature covers all critical metadata fields
    - Verification fails fast on invalid signatures
    """
    
    # Metadata constants
    PLATFORM = "SecureStego"
    VERSION = 1
    TYPE = "QR"
    
    def __init__(self):
        """Initialize the QR metadata handler."""
        self.platform_secret_key = settings.platform_secret_key
        logger.info("QRMetadata initialized")
    
    def create_metadata(self, message_id: str) -> Dict[str, Any]:
        """
        Create metadata for a QR code.
        
        Args:
            message_id: Unique identifier for the message
            
        Returns:
            Dictionary containing QR metadata with signature
        """
        try:
            logger.info(f"Creating QR metadata for message: {message_id}")
            
            metadata = {
                "platform": self.PLATFORM,
                "version": self.VERSION,
                "type": self.TYPE,
                "identifier": message_id
            }
            
            # Generate signature
            signature = self._generate_signature(metadata)
            metadata["signature"] = signature
            
            logger.info(f"QR metadata created with signature")
            return metadata
            
        except Exception as e:
            logger.error(f"Failed to create QR metadata: {e}")
            raise
    
    def verify_metadata(self, metadata: Dict[str, Any]) -> bool:
        """
        Verify that QR metadata is valid and originates from SecureStego.
        
        Args:
            metadata: Dictionary containing QR metadata
            
        Returns:
            True if metadata is valid, False otherwise
        """
        try:
            logger.info("Verifying QR metadata")
            
            # Check required fields
            required_fields = ['platform', 'version', 'type', 'identifier', 'signature']
            for field in required_fields:
                if field not in metadata:
                    logger.warning(f"Missing required field: {field}")
                    return False
            
            # Verify platform
            if metadata['platform'] != self.PLATFORM:
                logger.warning(f"Invalid platform: {metadata['platform']}")
                return False
            
            # Verify version
            if metadata['version'] != self.VERSION:
                logger.warning(f"Invalid version: {metadata['version']}")
                return False
            
            # Verify type
            if metadata['type'] != self.TYPE:
                logger.warning(f"Invalid type: {metadata['type']}")
                return False
            
            # Verify signature
            signature = metadata['signature']
            metadata_copy = metadata.copy()
            metadata_copy.pop('signature')
            
            expected_signature = self._generate_signature(metadata_copy)
            
            if not hmac.compare_digest(signature, expected_signature):
                logger.warning("Invalid signature")
                return False
            
            logger.info("QR metadata verified successfully")
            return True
            
        except Exception as e:
            logger.error(f"Failed to verify QR metadata: {e}")
            return False
    
    def _generate_signature(self, metadata: Dict[str, Any]) -> str:
        """
        Generate HMAC signature for metadata.
        
        Args:
            metadata: Dictionary containing metadata to sign
            
        Returns:
            Base64-encoded HMAC signature
        """
        # Create a canonical string representation
        canonical_string = self._canonicalize_metadata(metadata)
        
        # Generate HMAC using SHA-256
        hmac_obj = hmac.new(
            self.platform_secret_key.encode('utf-8'),
            canonical_string.encode('utf-8'),
            hashlib.sha256
        )
        
        signature = hmac_obj.digest()
        signature_b64 = base64.b64encode(signature).decode('utf-8')
        
        logger.debug(f"Generated signature: {signature_b64[:16]}...")
        return signature_b64
    
    def _canonicalize_metadata(self, metadata: Dict[str, Any]) -> str:
        """
        Convert metadata to a canonical string for signing.
        
        Args:
            metadata: Dictionary containing metadata
            
        Returns:
            Canonical string representation
        """
        # Sort keys for consistent ordering
        sorted_keys = sorted(metadata.keys())
        
        # Create key-value pairs
        pairs = []
        for key in sorted_keys:
            value = metadata[key]
            pairs.append(f"{key}={value}")
        
        # Join with separator
        canonical = "|".join(pairs)
        
        logger.debug(f"Canonical string: {canonical}")
        return canonical
    
    def extract_message_id(self, metadata: Dict[str, Any]) -> str:
        """
        Extract message ID from verified metadata.
        
        Args:
            metadata: Verified metadata dictionary
            
        Returns:
            Message ID string
            
        Raises:
            ValueError: If metadata is invalid or missing identifier
        """
        if 'identifier' not in metadata:
            raise ValueError("Metadata missing identifier field")
        
        message_id = metadata['identifier']
        logger.info(f"Extracted message ID: {message_id}")
        return message_id


# Global QR metadata instance
qr_metadata = QRMetadata()
