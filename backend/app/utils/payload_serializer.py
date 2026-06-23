"""
Payload Serializer Module for SecureStego

This module handles the serialization of steganography payloads.
It creates a structured payload format that includes metadata alongside the encrypted data.

Why Structured Payload:
- Allows versioning for future compatibility
- Includes encryption algorithm information
- Stores timestamp for audit trail
- Enables validation during extraction
- Facilitates future extensions (video, audio steganography)

Payload Structure:
{
    "version": "1.0",
    "algorithm": "AES-256-GCM",
    "timestamp": "ISO-8601 timestamp",
    "encryptedData": "base64 encoded encrypted message"
}

Note: Deserialization is handled by payload_deserializer.py
"""

import json
from datetime import datetime
from typing import Dict, Any
from app.utils.logging_config import get_logger

logger = get_logger(__name__)


class PayloadSerializer:
    """
    Serializes steganography payloads for embedding.
    
    Why this exists:
    - Provides a consistent payload format for embedding
    - Includes metadata for validation and debugging
    - Enables version control for future changes
    - Facilitates extraction with proper validation
    
    Security Considerations:
    - Payload is JSON-encoded for easy parsing
    - Encrypted data is base64-encoded for binary safety
    - Timestamp provides audit trail
    - Version field enables backward compatibility
    """
    
    # Current payload version
    PAYLOAD_VERSION = "1.0"
    
    # Default encryption algorithm
    DEFAULT_ALGORITHM = "AES-256-GCM"
    
    def __init__(self):
        """Initialize the payload serializer."""
        logger.info("PayloadSerializer initialized")
    
    def create_payload(
        self,
        encrypted_data: str,
        algorithm: str = None,
        version: str = None
    ) -> Dict[str, Any]:
        """
        Create a structured payload for embedding.
        
        This method:
        1. Creates a dictionary with metadata
        2. Includes version, algorithm, timestamp
        3. Adds the encrypted data
        4. Returns the structured payload
        
        Parameters:
        encrypted_data (str):
            Base64-encoded encrypted message from encryption service.
        algorithm (str, optional):
            Encryption algorithm used (default: AES-256-GCM).
        version (str, optional):
            Payload version (default: current version).
            
        Returns:
        Dict[str, Any]: Structured payload dictionary.
        """
        try:
            logger.info("Creating structured payload")
            
            payload = {
                "version": version or self.PAYLOAD_VERSION,
                "algorithm": algorithm or self.DEFAULT_ALGORITHM,
                "timestamp": datetime.utcnow().isoformat() + "Z",
                "encryptedData": encrypted_data
            }
            
            logger.info(
                f"Payload created: version={payload['version']}, "
                f"algorithm={payload['algorithm']}"
            )
            
            return payload
            
        except Exception as e:
            logger.error(f"Payload creation error: {e}")
            raise
    
    def serialize_to_binary(self, payload: Dict[str, Any]) -> bytes:
        """
        Convert payload dictionary to binary format for embedding.
        
        This method:
        1. Converts dictionary to JSON string
        2. Encodes JSON string to UTF-8 bytes
        3. Returns binary data ready for embedding
        
        Parameters:
        payload (Dict[str, Any]):
            Structured payload dictionary.
            
        Returns:
        bytes: Binary representation of payload.
            
        Raises:
        ValueError: If payload cannot be serialized.
        """
        try:
            logger.info("Serializing payload to binary")
            
            # Convert to JSON string
            json_string = json.dumps(payload, separators=(',', ':'))
            
            # Encode to UTF-8 bytes
            binary_data = json_string.encode('utf-8')
            
            logger.info(f"Payload serialized: {len(binary_data)} bytes")
            
            return binary_data
            
        except Exception as e:
            logger.error(f"Payload serialization error: {e}")
            raise ValueError(f"Failed to serialize payload: {e}")
    
    def get_payload_size(self, payload: Dict[str, Any]) -> int:
        """
        Calculate the binary size of a payload.
        
        Parameters:
        payload (Dict[str, Any]):
            Payload dictionary.
            
        Returns:
        int: Size in bytes when serialized.
        """
        binary_data = self.serialize_to_binary(payload)
        return len(binary_data)


# Global payload serializer instance
payload_serializer = PayloadSerializer()
