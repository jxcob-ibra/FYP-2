"""
Steganography Module for SecureStego

This module provides steganography operations including:
- Edge-based LSB embedding and extraction
- Platform signature verification
- Payload serialization and deserialization
"""

from .edge_lsb_embedder import edge_lsb_embedder
from .edge_lsb_extractor import edge_lsb_extractor
from .platform_signature import platform_verification_service

__version__ = "1.0.0"
