"""
Storage Module for SecureStego

This module provides an abstraction layer for storing encrypted payloads.
It supports multiple storage backends (file, database) through a common interface.
"""

from app.storage.storage_provider import StorageProvider
from app.storage.file_storage_provider import FileStorageProvider

__all__ = ['StorageProvider', 'FileStorageProvider']
