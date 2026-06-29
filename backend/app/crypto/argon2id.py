"""
Argon2id Key Derivation Module for SecureStego

This module handles password-based key derivation using Argon2id,
a memory-hard KDF resistant to GPU/ASIC attacks.

Security Features:
- Argon2id (hybrid of Argon2i and Argon2d)
- OWASP-recommended parameters
- Configurable time cost, memory cost, and parallelism
- Random salt generation for each operation
"""

import os
import base64
import secrets
from argon2.low_level import hash_secret_raw, Type
from typing import Tuple
from app.config import settings
from app.utils.logging_config import get_logger

logger = get_logger(__name__)


class Argon2idKDF:
    """
    Argon2id key derivation function implementation.
    
    Why this exists:
    - Provides secure password-based key derivation
    - Resists GPU/ASIC attacks through memory hardness
    - Follows OWASP security recommendations
    - Generates deterministic keys from passwords
    
    Security Considerations:
    - Uses Argon2id (best of Argon2i and Argon2d)
    - Parameters loaded from secure configuration
    - Unique salt for each key derivation
    - 256-bit output key for AES-256
    """
    
    def __init__(self):
        """Initialize Argon2id KDF with configuration parameters."""
        self.time_cost = settings.argon2_time_cost
        self.memory_cost = settings.argon2_memory_cost
        self.parallelism = settings.argon2_parallelism
        self.hash_len = 32  # 256 bits for AES-256
        self.salt_len = settings.argon2_salt_len
        
        logger.info(
            f"Argon2idKDF initialized: time_cost={self.time_cost}, "
            f"memory_cost={self.memory_cost} KiB, parallelism={self.parallelism}"
        )
    
    def derive_key(self, password: str, salt: bytes) -> bytes:
        """
        Derive a 256-bit encryption key from password using Argon2id.
        
        Args:
            password: User password string
            salt: Random salt bytes (must be salt_len bytes)
            
        Returns:
            32-byte derived key suitable for AES-256
            
        Raises:
            ValueError: If salt length is invalid
        """
        if len(salt) != self.salt_len:
            raise ValueError(
                f"Invalid salt length: {len(salt)}. Expected: {self.salt_len}"
            )
        
        try:
            key = hash_secret_raw(
                secret=password.encode('utf-8'),
                salt=salt,
                time_cost=self.time_cost,
                memory_cost=self.memory_cost,
                parallelism=self.parallelism,
                hash_len=self.hash_len,
                type=Type.ID
            )
            
            logger.debug("Key derived successfully using Argon2id")
            return key
            
        except Exception as e:
            logger.error(f"Key derivation failed: {e}")
            raise
    
    def generate_salt(self) -> bytes:
        """
        Generate a cryptographically secure random salt.
        
        Returns:
            Random salt bytes (salt_len bytes)
        """
        salt = secrets.token_bytes(self.salt_len)
        logger.debug(f"Generated random salt: {len(salt)} bytes")
        return salt
    
    def generate_salt_b64(self) -> str:
        """
        Generate a random salt and return as base64 string.
        
        Returns:
            Base64-encoded salt string
        """
        salt = self.generate_salt()
        return base64.b64encode(salt).decode('utf-8')
    
    def hash_password(self, password: str, salt: bytes) -> str:
        """
        Generate a password hash for verification purposes.
        
        This is separate from key derivation - used for temporary
        password verification in storage.
        
        Args:
            password: User password string
            salt: Random salt bytes
            
        Returns:
            Base64-encoded password hash
        """
        hash_bytes = hash_secret_raw(
            secret=password.encode('utf-8'),
            salt=salt,
            time_cost=self.time_cost,
            memory_cost=self.memory_cost,
            parallelism=self.parallelism,
            hash_len=self.hash_len,
            type=Type.ID
        )
        return base64.b64encode(hash_bytes).decode('utf-8')
    
    def hash_password_with_salt(self, password: str) -> tuple[str, str]:
        """
        Generate a password hash with a new random salt.
        
        Convenience method that generates salt and hash together.
        
        Args:
            password: User password string
            
        Returns:
            Tuple of (base64 salt, base64 password hash)
        """
        salt = self.generate_salt()
        salt_b64 = base64.b64encode(salt).decode('utf-8')
        hash_b64 = self.hash_password(password, salt)
        return salt_b64, hash_b64


# Global Argon2id KDF instance
argon2id_kdf = Argon2idKDF()
