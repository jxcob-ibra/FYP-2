"""
QR Performance Profiling Test

This module profiles the QR generation workflow to identify bottlenecks.
Measures execution time of each stage in the pipeline.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import time
from app.qr.qr_service import qr_service
from app.crypto.crypto_service import crypto_service
from app.storage.file_storage_provider import FileStorageProvider
from app.qr.qr_generator import qr_generator


def profile_qr_generation():
    """
    Profile the complete QR generation workflow.
    Measures execution time of each stage.
    """
    print("\n" + "="*60)
    print("QR GENERATION PERFORMANCE PROFILE")
    print("="*60)
    
    # Test data
    message = "This is a test message for QR code generation performance profiling."
    password = "TestPassword123!"
    base_url = "http://localhost:3000"
    
    timings = {}
    
    # Stage 1: Input validation
    start = time.time()
    if not message or not password or not base_url:
        raise ValueError("Invalid input")
    timings['input_validation'] = time.time() - start
    
    # Stage 2: Password processing (Argon2id key derivation for encryption)
    start = time.time()
    from app.crypto.argon2id import argon2id_kdf
    salt = argon2id_kdf.generate_salt()
    key = argon2id_kdf.derive_key(password, salt)
    timings['argon2id_kdf'] = time.time() - start
    
    # Stage 3: AES encryption
    start = time.time()
    from app.crypto.aes_gcm import aes_gcm_cipher
    result = aes_gcm_cipher.encrypt_b64(message, key)
    encrypted_payload = result["ciphertext"]
    iv = result["iv"]
    timings['aes_encryption'] = time.time() - start
    
    # Stage 4: Message ID generation
    start = time.time()
    storage_provider = FileStorageProvider()
    message_id = storage_provider.generate_message_id()
    timings['message_id_generation'] = time.time() - start
    
    # Stage 5: File storage
    start = time.time()
    salt_b64 = salt.hex() if isinstance(salt, bytes) else salt
    storage_provider.store_message(
        message_id=message_id,
        encrypted_payload=encrypted_payload,
        salt=salt_b64,
        iv=iv,
        tag=""
    )
    timings['file_storage'] = time.time() - start
    
    # Stage 6: QR URL generation
    start = time.time()
    qr_url = qr_generator.generate_qr_url(base_url, message_id)
    timings['qr_url_generation'] = time.time() - start
    
    # Stage 7: QR code generation
    start = time.time()
    qr_bytes = qr_generator.generate_qr_code(qr_url)
    timings['qr_generation'] = time.time() - start
    
    # Stage 8: Base64 encoding
    start = time.time()
    import base64
    qr_base64 = base64.b64encode(qr_bytes).decode('utf-8')
    timings['base64_encoding'] = time.time() - start
    
    # Total time
    total_time = sum(timings.values())
    
    # Print results
    print(f"\nStage-wise Execution Times:")
    print("-" * 60)
    for stage, duration in timings.items():
        percentage = (duration / total_time) * 100
        print(f"{stage:30s}: {duration*1000:8.2f} ms ({percentage:5.1f}%)")
    
    print("-" * 60)
    print(f"{'TOTAL':30s}: {total_time*1000:8.2f} ms (100.0%)")
    print("="*60)
    
    # Identify bottleneck
    bottleneck = max(timings.items(), key=lambda x: x[1])
    print(f"\nBOTTLENECK: {bottleneck[0]} ({bottleneck[1]*1000:.2f} ms)")
    print("="*60)
    
    # Cleanup
    storage_provider.delete_message(message_id)
    
    return timings


def profile_full_qr_service():
    """
    Profile the full QR service create_secure_qr method.
    """
    print("\n" + "="*60)
    print("FULL QR SERVICE PROFILE")
    print("="*60)
    
    message = "This is a test message for QR code generation performance profiling."
    password = "TestPassword123!"
    base_url = "http://localhost:3000"
    
    start = time.time()
    result = qr_service.create_secure_qr(message, password, base_url)
    total_time = time.time() - start
    
    print(f"\nTotal QR Service Execution Time: {total_time*1000:.2f} ms")
    print(f"Message ID: {result['message_id']}")
    print("="*60)
    
    # Cleanup
    qr_service.storage_provider.delete_message(result['message_id'])
    
    return total_time


if __name__ == "__main__":
    # Run profiling
    profile_qr_generation()
    profile_full_qr_service()
