"""
AES-256-GCM Encryption Module for SecureStego

This module handles authenticated encryption using AES-256-GCM,
which provides both confidentiality and integrity.

Security Features:
- AES-256 with GCM mode (authenticated encryption)
- 96-bit IV (recommended for GCM)
- Built-in authentication tag
- Resistant to chosen ciphertext attacks
"""

import os
import base64
import secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.backends import default_backend
from typing import Tuple, Dict
from app.utils.logging_config import get_logger

logger = get_logger(__name__)


class AESGCMCipher:
    """
    AES-256-GCM authenticated encryption implementation.
    
    Why this exists:
    - Provides authenticated encryption (confidentiality + integrity)
    - Industry-standard AES-256 algorithm
    - GCM mode prevents tampering
    - Automatic authentication tag generation
    
    Security Considerations:
    - 256-bit key for strong encryption
    - 96-bit IV (recommended for GCM)
    - Unique IV for each encryption
    - Authentication tag verifies integrity
    """
    
    KEY_SIZE = 32  # 256 bits
    IV_SIZE = 12   # 96 bits (recommended for GCM)
    
    def __init__(self):
        """Initialize AES-GCM cipher."""
        logger.info("AESGCMCipher initialized")
    
    def encrypt(self, plaintext: bytes, key: bytes) -> Tuple[bytes, bytes]:
        """
        Encrypt plaintext using AES-256-GCM.
        
        Args:
            plaintext: Data to encrypt (bytes)
            key: 256-bit encryption key
            
        Returns:
            Tuple of (ciphertext, iv)
            
        Raises:
            ValueError: If key length is invalid
        """
        if len(key) != self.KEY_SIZE:
            raise ValueError(
                f"Invalid key length: {len(key)}. Expected: {self.KEY_SIZE}"
            )
        
        try:
            # Generate random IV
            iv = secrets.token_bytes(self.IV_SIZE)
            
            # Encrypt with AES-256-GCM
            aesgcm = AESGCM(key)
            ciphertext = aesgcm.encrypt(iv, plaintext, None)
            
            logger.debug(f"Encrypted {len(plaintext)} bytes using AES-256-GCM")
            return ciphertext, iv
            
        except Exception as e:
            logger.error(f"Encryption failed: {e}")
            raise
    
    def decrypt(self, ciphertext: bytes, iv: bytes, key: bytes) -> bytes:
        """
        Decrypt ciphertext using AES-256-GCM.
        
        Args:
            ciphertext: Data to decrypt (includes auth tag)
            iv: Initialization vector used during encryption
            key: 256-bit decryption key
            
        Returns:
            Decrypted plaintext
            
        Raises:
            ValueError: If key or IV length is invalid, or decryption fails
        """
        if len(key) != self.KEY_SIZE:
            raise ValueError(
                f"Invalid key length: {len(key)}. Expected: {self.KEY_SIZE}"
            )
        
        if len(iv) != self.IV_SIZE:
            raise ValueError(
                f"Invalid IV length: {len(iv)}. Expected: {self.IV_SIZE}"
            )
        
        try:
            # Decrypt with AES-256-GCM
            aesgcm = AESGCM(key)
            plaintext = aesgcm.decrypt(iv, ciphertext, None)
            
            logger.debug(f"Decrypted {len(plaintext)} bytes using AES-256-GCM")
            return plaintext
            
        except Exception as e:
            logger.error(f"Decryption failed: {e}")
            raise ValueError("Decryption failed. Data may be corrupted or wrong key.")
    
    def encrypt_b64(self, plaintext: str, key: bytes) -> Dict[str, str]:
        """
        Encrypt plaintext and return base64-encoded result.
        
        Args:
            plaintext: String to encrypt
            key: 256-bit encryption key
            
        Returns:
            Dict with base64-encoded ciphertext and iv
        """
        plaintext_bytes = plaintext.encode('utf-8')
        ciphertext, iv = self.encrypt(plaintext_bytes, key)
        
        return {
            "ciphertext": base64.b64encode(ciphertext).decode('utf-8'),
            "iv": base64.b64encode(iv).decode('utf-8')
        }
    
    def decrypt_b64(self, ciphertext_b64: str, iv_b64: str, key: bytes) -> str:
        """
        Decrypt base64-encoded ciphertext.
        
        Args:
            ciphertext_b64: Base64-encoded ciphertext
            iv_b64: Base64-encoded IV
            key: 256-bit decryption key
            
        Returns:
            Decrypted plaintext string
        """
        ciphertext = base64.b64decode(ciphertext_b64)
        iv = base64.b64decode(iv_b64)
        plaintext_bytes = self.decrypt(ciphertext, iv, key)
        return plaintext_bytes.decode('utf-8')
    
    def generate_iv(self) -> bytes:
        """
        Generate a random IV for encryption.
        
        Returns:
            Random IV bytes (IV_SIZE bytes)
        """
        iv = secrets.token_bytes(self.IV_SIZE)
        logger.debug(f"Generated random IV: {len(iv)} bytes")
        return iv
    
    def generate_iv_b64(self) -> str:
        """
        Generate a random IV and return as base64 string.
        
        Returns:
            Base64-encoded IV string
        """
        iv = self.generate_iv()
        return base64.b64encode(iv).decode('utf-8')


# Global AES-GCM cipher instance
aes_gcm_cipher = AESGCMCipher()
