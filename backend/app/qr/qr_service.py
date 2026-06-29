"""
QR Service for SecureStego

This service coordinates QR code generation and decryption workflows.
It integrates with existing cryptographic services and storage providers.

Why This Service:
- Provides a unified interface for QR operations
- Coordinates between encryption, storage, and QR generation
- Reuses existing AES-256-GCM and Argon2id services
- Handles both generation and decryption workflows

Generation Workflow:
1. Encrypt message using existing CryptoService
2. Generate secure random message ID
3. Store encrypted payload via StorageProvider
4. Generate QR code with URL
5. Return QR code image

Decryption Workflow:
1. Decode QR code or extract message ID
2. Verify QR metadata
3. Retrieve encrypted payload via StorageProvider
4. Decrypt message using existing CryptoService
5. Return plaintext message
"""

from typing import Dict, Any, Optional
from app.crypto.crypto_service import crypto_service
from app.storage.file_storage_provider import FileStorageProvider
from app.qr.qr_generator import qr_generator
from app.qr.qr_decoder import qr_decoder
from app.qr.qr_metadata import qr_metadata
from app.utils.logging_config import get_logger

logger = get_logger(__name__)


class QRService:
    """
    Service for QR code generation and decryption.
    
    Why this exists:
    - Coordinates QR generation workflow
    - Coordinates QR decryption workflow
    - Reuses existing cryptographic services
    - Integrates with storage abstraction layer
    
    Security Considerations:
    - Never embeds sensitive data in QR codes
    - QR codes contain only URLs
    - Encrypted data stored securely on server
    - Platform verification for all QR codes
    - Reuses proven AES-256-GCM and Argon2id
    """
    
    def __init__(self, storage_provider: Optional[FileStorageProvider] = None):
        """
        Initialize the QR service.
        
        Args:
            storage_provider: Optional custom storage provider.
                             Defaults to FileStorageProvider.
        """
        self.storage_provider = storage_provider or FileStorageProvider()
        logger.info("QRService initialized")
    
    def create_secure_qr(
        self,
        message: str,
        password: str,
        base_url: str
    ) -> Dict[str, Any]:
        """
        Create a secure QR code for a message.
        
        Args:
            message: Plaintext message to encrypt
            password: User password for key derivation
            base_url: Base URL for QR code (e.g., http://localhost:3000)
            
        Returns:
            Dictionary containing:
            - qr_code: PNG image data as base64 string
            - message_id: Unique message identifier
            - url: Full URL encoded in QR code
            
        Raises:
            ValueError: If parameters are invalid
            StorageError: If storage operation fails
        """
        try:
            logger.info("Starting secure QR creation workflow")
            
            # Step 1: Encrypt message using existing CryptoService
            logger.info("Encrypting message")
            encryption_result = crypto_service.encrypt_message(message, password)
            
            encrypted_payload = encryption_result["ciphertext"]
            salt = encryption_result["salt"]
            iv = encryption_result["iv"]
            
            # Extract tag from ciphertext (AES-GCM appends tag)
            # For AES-GCM, the tag is part of the ciphertext
            # We'll use the full ciphertext as the encrypted payload
            tag = ""  # Tag is embedded in AES-GCM ciphertext
            
            # Step 2: Generate secure random message ID
            logger.info("Generating message ID")
            message_id = self.storage_provider.generate_message_id()
            
            # Step 3: Store encrypted payload via StorageProvider
            logger.info(f"Storing encrypted payload: {message_id}")
            self.storage_provider.store_message(
                message_id=message_id,
                encrypted_payload=encrypted_payload,
                salt=salt,
                iv=iv,
                tag=tag
            )
            
            # Step 4: Generate QR code URL
            logger.info("Generating QR URL")
            qr_url = qr_generator.generate_qr_url(base_url, message_id)
            
            # Step 5: Generate QR code image
            logger.info("Generating QR code image")
            qr_bytes = qr_generator.generate_qr_code(qr_url)
            
            # Convert to base64 for JSON response
            import base64
            qr_base64 = base64.b64encode(qr_bytes).decode('utf-8')
            
            logger.info("Secure QR created successfully")
            
            return {
                "qr_code": qr_base64,
                "message_id": message_id,
                "url": qr_url
            }
            
        except Exception as e:
            logger.error(f"Failed to create secure QR: {e}")
            raise
    
    def decrypt_qr_message(
        self,
        message_id: str,
        password: str
    ) -> Dict[str, Any]:
        """
        Decrypt a message from a QR code.
        
        Args:
            message_id: Message ID from QR code
            password: User password for key derivation
            
        Returns:
            Dictionary containing:
            - message: Decrypted plaintext message
            - success: True if decryption succeeded
            
        Raises:
            ValueError: If parameters are invalid
            StorageError: If message not found or retrieval fails
        """
        try:
            logger.info(f"Starting QR message decryption: {message_id}")
            
            # Step 1: Retrieve encrypted payload via StorageProvider
            logger.info(f"Retrieving encrypted payload: {message_id}")
            message_data = self.storage_provider.retrieve_message(message_id)
            
            if not message_data:
                logger.warning(f"Message not found: {message_id}")
                raise ValueError("Message not found or has expired")
            
            # Step 2: Extract encryption parameters
            encrypted_payload = message_data["encryptedPayload"]
            salt = message_data["salt"]
            iv = message_data["iv"]
            
            # Step 3: Decrypt message using existing CryptoService
            logger.info("Decrypting message")
            decrypted_message = crypto_service.decrypt_message(
                ciphertext=encrypted_payload,
                password=password,
                salt=salt,
                iv=iv
            )
            
            logger.info("QR message decrypted successfully")
            
            return {
                "message": decrypted_message,
                "success": True
            }
            
        except ValueError as e:
            logger.error(f"Decryption failed: {e}")
            raise
        except Exception as e:
            logger.error(f"Failed to decrypt QR message: {e}")
            raise ValueError("Decryption failed. Please check your password and try again.")
    
    def decode_qr_from_image(self, image_data: bytes) -> Dict[str, Any]:
        """
        Decode a QR code from an uploaded image.
        
        Args:
            image_data: Image data as bytes
            
        Returns:
            Dictionary containing:
            - message_id: Extracted message ID
            - url: Extracted URL
            - success: True if decoding succeeded
            
        Raises:
            ValueError: If image is invalid or QR code cannot be decoded
        """
        try:
            logger.info("Decoding QR from uploaded image")
            
            # Step 1: Decode QR code from image
            url = qr_decoder.decode_qr_image(image_data)
            
            if not url:
                logger.warning("No QR code found in image")
                raise ValueError("No QR code found in image")
            
            # Step 2: Validate URL format
            if not qr_decoder.validate_qr_url(url):
                logger.warning(f"Invalid QR URL format: {url}")
                raise ValueError("Invalid QR code URL format")
            
            # Step 3: Extract message ID from URL
            message_id = qr_decoder.extract_message_id_from_url(url)
            
            if not message_id:
                logger.warning("Failed to extract message ID from URL")
                raise ValueError("Failed to extract message ID from QR code")
            
            # Step 4: Verify message exists
            if not self.storage_provider.message_exists(message_id):
                logger.warning(f"Message does not exist: {message_id}")
                raise ValueError("Message not found or has expired")
            
            logger.info(f"QR decoded successfully: {message_id}")
            
            return {
                "message_id": message_id,
                "url": url,
                "success": True
            }
            
        except ValueError as e:
            logger.error(f"QR decoding failed: {e}")
            raise
        except Exception as e:
            logger.error(f"Failed to decode QR from image: {e}")
            raise ValueError("Failed to decode QR code from image")
    
    def get_qr_metadata(self, message_id: str) -> Optional[Dict[str, Any]]:
        """
        Get metadata for a QR message without decrypting.
        
        Args:
            message_id: Message ID
            
        Returns:
            Dictionary containing message metadata, or None if not found
        """
        try:
            logger.info(f"Getting QR metadata: {message_id}")
            
            metadata = self.storage_provider.get_message_metadata(message_id)
            
            if metadata:
                logger.info(f"QR metadata retrieved: {message_id}")
            
            return metadata
            
        except Exception as e:
            logger.error(f"Failed to get QR metadata: {e}")
            return None
    
    def verify_qr_message_exists(self, message_id: str) -> bool:
        """
        Check if a QR message exists.
        
        Args:
            message_id: Message ID
            
        Returns:
            True if message exists, False otherwise
        """
        try:
            logger.info(f"Checking if QR message exists: {message_id}")
            
            exists = self.storage_provider.message_exists(message_id)
            
            logger.info(f"QR message exists: {message_id} -> {exists}")
            return exists
            
        except Exception as e:
            logger.error(f"Failed to check QR message existence: {e}")
            return False


# Global QR service instance
qr_service = QRService()
