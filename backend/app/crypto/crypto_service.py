"""
Crypto Service for SecureStego

This service provides a unified interface for encryption operations,
coordinating between Argon2id key derivation and AES-256-GCM encryption.
"""

import base64
from typing import Dict
from app.crypto.argon2id import argon2id_kdf
from app.crypto.aes_gcm import aes_gcm_cipher
from app.utils.logging_config import get_logger

logger = get_logger(__name__)


class CryptoService:
    """
    Unified service for cryptographic operations.
    
    Why this exists:
    - Provides a clean API for encryption/decryption
    - Coordinates key derivation and encryption
    - Handles base64 encoding/decoding automatically
    - Manages salt and IV generation
    
    Security Considerations:
    - Uses Argon2id for secure key derivation
    - Uses AES-256-GCM for authenticated encryption
    - Generates unique salt and IV for each operation
    - Never exposes raw cryptographic parameters to frontend
    """
    
    def __init__(self):
        """Initialize the crypto service."""
        logger.info("CryptoService initialized")
    
    def encrypt_message(self, message: str, password: str) -> Dict[str, str]:
        """
        Encrypt a message using Argon2id key derivation and AES-256-GCM.
        
        Args:
            message: Plaintext message to encrypt
            password: User password for key derivation
            
        Returns:
            Dictionary containing:
            - ciphertext: Base64 encoded encrypted data
            - salt: Base64 encoded salt
            - iv: Base64 encoded IV
            - algorithm: Encryption algorithm used
            - kdf: Key derivation function used
        """
        try:
            logger.info("Starting encryption process")
            
            # Generate random salt
            salt = argon2id_kdf.generate_salt()
            
            # Derive encryption key using Argon2id
            key = argon2id_kdf.derive_key(password, salt)
            
            # Encrypt message using AES-256-GCM
            result = aes_gcm_cipher.encrypt_b64(message, key)
            
            # Prepare response with salt
            response = {
                "ciphertext": result["ciphertext"],
                "salt": base64.b64encode(salt).decode('utf-8'),
                "iv": result["iv"],
                "algorithm": "AES-256-GCM",
                "kdf": "Argon2id"
            }
            
            logger.info("Encryption completed successfully")
            return response
            
        except Exception as e:
            logger.error(f"Encryption error: {e}")
            raise
    
    def decrypt_message(self, ciphertext: str, password: str, salt: str, iv: str) -> str:
        """
        Decrypt a message using Argon2id key derivation and AES-256-GCM.
        
        Args:
            ciphertext: Base64 encoded ciphertext
            password: User password for key derivation
            salt: Base64 encoded salt
            iv: Base64 encoded IV
            
        Returns:
            Decrypted plaintext message
            
        Raises:
            ValueError: If decryption fails (wrong password or corrupted data)
        """
        try:
            logger.info("Starting decryption process")
            
            # Decode salt from base64
            salt_bytes = base64.b64decode(salt)
            
            # Derive encryption key using Argon2id
            key = argon2id_kdf.derive_key(password, salt_bytes)
            
            # Decrypt using AES-256-GCM
            message = aes_gcm_cipher.decrypt_b64(ciphertext, iv, key)
            
            logger.info("Decryption completed successfully")
            return message
            
        except Exception as e:
            logger.error(f"Decryption error: {e}")
            raise ValueError("Decryption failed. Check your password and try again.")
    
    def generate_salt(self) -> str:
        """
        Generate a random salt for key derivation.
        
        Returns:
            Base64 encoded salt
        """
        return argon2id_kdf.generate_salt_b64()
    
    def generate_iv(self) -> str:
        """
        Generate a random IV for AES-GCM.
        
        Returns:
            Base64 encoded IV
        """
        return aes_gcm_cipher.generate_iv_b64()


# Global crypto service instance
crypto_service = CryptoService()
