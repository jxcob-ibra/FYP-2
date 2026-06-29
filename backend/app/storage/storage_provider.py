"""
Storage Provider Abstraction Layer for SecureStego

This module defines the interface for storage providers.
All storage implementations must adhere to this interface.

Why Abstraction:
- Enables switching between storage backends without modifying application code
- Facilitates testing with mock implementations
- Supports future migration from file storage to PostgreSQL
- Follows Dependency Inversion Principle

Storage Format:
Each message is stored with the following structure:
{
    "id": "unique_identifier",
    "version": 1,
    "platform": "SecureStego",
    "type": "QR",
    "encryptedPayload": "base64_encoded_encrypted_data",
    "salt": "base64_encoded_salt",
    "iv": "base64_encoded_iv",
    "tag": "base64_encoded_auth_tag",
    "createdAt": "ISO-8601_timestamp",
    "expiresAt": null_or_ISO-8601_timestamp
}
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from datetime import datetime
from app.utils.logging_config import get_logger

logger = get_logger(__name__)


class StorageProvider(ABC):
    """
    Abstract interface for storage providers.
    
    Why this exists:
    - Defines a contract for all storage implementations
    - Enables easy switching between storage backends
    - Facilitates testing with mock implementations
    - Supports future database migration
    
    Security Considerations:
    - All implementations must handle sensitive data securely
    - Encrypted payloads must never be logged
    - Access control must be enforced at implementation level
    - Storage operations must be atomic where possible
    """
    
    @abstractmethod
    def store_message(
        self,
        message_id: str,
        encrypted_payload: str,
        salt: str,
        iv: str,
        tag: str,
        expires_at: Optional[datetime] = None
    ) -> Dict[str, Any]:
        """
        Store an encrypted message with its metadata.
        
        Args:
            message_id: Unique identifier for the message
            encrypted_payload: Base64-encoded encrypted message
            salt: Base64-encoded salt for key derivation
            iv: Base64-encoded IV for encryption
            tag: Base64-encoded authentication tag
            expires_at: Optional expiration timestamp
            
        Returns:
            Dictionary containing the stored message metadata
            
        Raises:
            StorageError: If storage operation fails
            ValueError: If parameters are invalid
        """
        pass
    
    @abstractmethod
    def retrieve_message(self, message_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve a stored message by its ID.
        
        Args:
            message_id: Unique identifier for the message
            
        Returns:
            Dictionary containing message metadata and encrypted payload,
            or None if message not found
            
        Raises:
            StorageError: If retrieval operation fails
        """
        pass
    
    @abstractmethod
    def message_exists(self, message_id: str) -> bool:
        """
        Check if a message exists in storage.
        
        Args:
            message_id: Unique identifier for the message
            
        Returns:
            True if message exists, False otherwise
            
        Raises:
            StorageError: If check operation fails
        """
        pass
    
    @abstractmethod
    def delete_message(self, message_id: str) -> bool:
        """
        Delete a message from storage.
        
        Args:
            message_id: Unique identifier for the message
            
        Returns:
            True if message was deleted, False if not found
            
        Raises:
            StorageError: If deletion operation fails
        """
        pass
    
    @abstractmethod
    def get_message_metadata(self, message_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve message metadata without the encrypted payload.
        
        Args:
            message_id: Unique identifier for the message
            
        Returns:
            Dictionary containing message metadata (without encrypted_payload),
            or None if message not found
            
        Raises:
            StorageError: If retrieval operation fails
        """
        pass


class StorageError(Exception):
    """
    Custom exception for storage-related errors.
    
    Why this exists:
    - Provides specific error handling for storage operations
    - Enables graceful error handling in application code
    - Allows differentiation between storage and other errors
    """
    pass
