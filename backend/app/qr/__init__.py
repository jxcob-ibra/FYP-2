"""
Secure QR Code Module for SecureStego

This module provides secure QR code generation and decoding functionality.
QR codes contain only secure URLs pointing to encrypted messages stored on the server.

Architecture:
- QR codes act as secure pointers to encrypted data
- Encrypted payloads are stored via StorageProvider abstraction
- Platform verification ensures QR codes originate from SecureStego
- Reuses existing AES-256-GCM and Argon2id cryptographic services
"""

from app.qr.qr_service import QRService

__all__ = ['QRService']
