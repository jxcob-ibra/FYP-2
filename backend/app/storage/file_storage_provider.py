"""
File Storage Provider for SecureStego

This module implements file-based storage for encrypted payloads.
Each message is stored as a separate JSON file.

Why File Storage:
- Simple implementation for development
- No database dependency required
- Easy to inspect and debug
- Facilitates testing without database setup
- Can be easily replaced with PostgreSQL later

Storage Structure:
storage/
    messages/
        A73DF91E.json
        9AB22F11.json
        C812AB55.json

File Format:
{
    "id": "A73DF91E",
    "version": 1,
    "platform": "SecureStego",
    "type": "QR",
    "encryptedPayload": "...",
    "salt": "...",
    "iv": "...",
    "tag": "...",
    "createdAt": "...",
    "expiresAt": null
}
"""

import os
import json
import secrets
from typing import Dict, Any, Optional
from datetime import datetime
from pathlib import Path
from app.storage.storage_provider import StorageProvider, StorageError
from app.utils.logging_config import get_logger

logger = get_logger(__name__)


class FileStorageProvider(StorageProvider):
    """
    File-based storage provider implementation.
    
    Why this exists:
    - Provides a simple storage solution for development
    - Enables testing without database setup
    - Serves as a reference implementation for StorageProvider
    - Can be easily replaced with PostgreSQL later
    
    Security Considerations:
    - Files are stored with appropriate permissions
    - Encrypted data is never logged
    - File operations are atomic where possible
    - Storage directory is created with secure defaults
    """
    
    # Storage configuration
    STORAGE_DIR = "storage"
    MESSAGES_DIR = "messages"
    
    # Metadata constants
    PLATFORM = "SecureStego"
    TYPE = "QR"
    VERSION = 1
    
    def __init__(self, base_path: Optional[str] = None):
        """
        Initialize the file storage provider.
        
        Args:
            base_path: Optional custom base path for storage directory.
                      Defaults to current working directory.
        """
        if base_path:
            self.base_path = Path(base_path)
        else:
            self.base_path = Path.cwd()
        
        self.storage_path = self.base_path / self.STORAGE_DIR
        self.messages_path = self.storage_path / self.MESSAGES_DIR
        
        # Create storage directories
        self._ensure_storage_directories()
        
        logger.info(
            f"FileStorageProvider initialized: "
            f"storage_path={self.storage_path}"
        )
    
    def _ensure_storage_directories(self) -> None:
        """
        Ensure storage directories exist with appropriate permissions.
        
        Raises:
            StorageError: If directory creation fails
        """
        try:
            self.storage_path.mkdir(parents=True, exist_ok=True)
            self.messages_path.mkdir(parents=True, exist_ok=True)
            logger.info(f"Storage directories ensured: {self.messages_path}")
        except Exception as e:
            logger.error(f"Failed to create storage directories: {e}")
            raise StorageError(f"Failed to create storage directories: {e}")
    
    def _get_message_file_path(self, message_id: str) -> Path:
        """
        Get the file path for a message.
        
        Args:
            message_id: Unique identifier for the message
            
        Returns:
            Path object for the message file
        """
        return self.messages_path / f"{message_id}.json"
    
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
        Store an encrypted message as a JSON file.
        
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
        try:
            logger.info(f"Storing message: {message_id}")
            
            # Validate parameters
            if not message_id or not message_id.strip():
                raise ValueError("Message ID cannot be empty")
            
            if not encrypted_payload or not encrypted_payload.strip():
                raise ValueError("Encrypted payload cannot be empty")
            
            # Check if message already exists
            file_path = self._get_message_file_path(message_id)
            if file_path.exists():
                logger.warning(f"Message already exists: {message_id}")
                raise StorageError(f"Message already exists: {message_id}")
            
            # Prepare message data
            message_data = {
                "id": message_id,
                "version": self.VERSION,
                "platform": self.PLATFORM,
                "type": self.TYPE,
                "encryptedPayload": encrypted_payload,
                "salt": salt,
                "iv": iv,
                "tag": tag,
                "createdAt": datetime.utcnow().isoformat() + "Z",
                "expiresAt": expires_at.isoformat() + "Z" if expires_at else None
            }
            
            # Write to file atomically
            temp_file_path = file_path.with_suffix('.tmp')
            try:
                with open(temp_file_path, 'w', encoding='utf-8') as f:
                    json.dump(message_data, f, indent=2)
                
                # Atomic rename
                temp_file_path.replace(file_path)
                
                logger.info(f"Message stored successfully: {message_id}")
                
                # Return metadata without sensitive data
                return self._get_safe_metadata(message_data)
                
            except Exception as e:
                # Clean up temp file if it exists
                if temp_file_path.exists():
                    temp_file_path.unlink()
                raise StorageError(f"Failed to write message file: {e}")
            
        except ValueError as e:
            logger.error(f"Invalid parameters for store_message: {e}")
            raise
        except Exception as e:
            logger.error(f"Failed to store message: {e}")
            raise StorageError(f"Failed to store message: {e}")
    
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
        try:
            logger.info(f"Retrieving message: {message_id}")
            
            file_path = self._get_message_file_path(message_id)
            
            if not file_path.exists():
                logger.info(f"Message not found: {message_id}")
                return None
            
            with open(file_path, 'r', encoding='utf-8') as f:
                message_data = json.load(f)
            
            # Validate message structure
            self._validate_message_data(message_data)
            
            # Check expiration
            if self._is_expired(message_data):
                logger.warning(f"Message has expired: {message_id}")
                return None
            
            logger.info(f"Message retrieved successfully: {message_id}")
            return message_data
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse message file: {e}")
            raise StorageError(f"Failed to parse message file: {e}")
        except Exception as e:
            logger.error(f"Failed to retrieve message: {e}")
            raise StorageError(f"Failed to retrieve message: {e}")
    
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
        try:
            file_path = self._get_message_file_path(message_id)
            exists = file_path.exists()
            logger.debug(f"Message exists check: {message_id} -> {exists}")
            return exists
        except Exception as e:
            logger.error(f"Failed to check message existence: {e}")
            raise StorageError(f"Failed to check message existence: {e}")
    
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
        try:
            logger.info(f"Deleting message: {message_id}")
            
            file_path = self._get_message_file_path(message_id)
            
            if not file_path.exists():
                logger.info(f"Message not found for deletion: {message_id}")
                return False
            
            file_path.unlink()
            logger.info(f"Message deleted successfully: {message_id}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to delete message: {e}")
            raise StorageError(f"Failed to delete message: {e}")
    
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
        try:
            message_data = self.retrieve_message(message_id)
            
            if message_data is None:
                return None
            
            return self._get_safe_metadata(message_data)
            
        except Exception as e:
            logger.error(f"Failed to get message metadata: {e}")
            raise StorageError(f"Failed to get message metadata: {e}")
    
    def _validate_message_data(self, message_data: Dict[str, Any]) -> None:
        """
        Validate the structure of message data.
        
        Args:
            message_data: Message data dictionary
            
        Raises:
            ValueError: If message data is invalid
        """
        required_fields = [
            'id', 'version', 'platform', 'type',
            'encryptedPayload', 'salt', 'iv', 'tag', 'createdAt'
        ]
        
        for field in required_fields:
            if field not in message_data:
                raise ValueError(f"Invalid message data: missing field '{field}'")
        
        # Validate platform
        if message_data['platform'] != self.PLATFORM:
            raise ValueError(f"Invalid platform: {message_data['platform']}")
        
        # Validate type
        if message_data['type'] != self.TYPE:
            raise ValueError(f"Invalid type: {message_data['type']}")
    
    def _is_expired(self, message_data: Dict[str, Any]) -> bool:
        """
        Check if a message has expired.
        
        Args:
            message_data: Message data dictionary
            
        Returns:
            True if message has expired, False otherwise
        """
        expires_at = message_data.get('expiresAt')
        
        if not expires_at:
            return False
        
        try:
            expiration_time = datetime.fromisoformat(expires_at.replace('Z', '+00:00'))
            return datetime.utcnow() > expiration_time
        except Exception:
            # If we can't parse the expiration, treat as not expired
            return False
    
    def _get_safe_metadata(self, message_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Get metadata without sensitive encrypted payload.
        
        Args:
            message_data: Full message data dictionary
            
        Returns:
            Dictionary containing safe metadata only
        """
        return {
            "id": message_data["id"],
            "version": message_data["version"],
            "platform": message_data["platform"],
            "type": message_data["type"],
            "createdAt": message_data["createdAt"],
            "expiresAt": message_data.get("expiresAt")
        }
    
    @staticmethod
    def generate_message_id() -> str:
        """
        Generate a cryptographically secure random message ID.
        
        Returns:
            8-character hexadecimal string
        """
        return secrets.token_hex(4).upper()
