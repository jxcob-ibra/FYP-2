"""
Performance Scaling Test for Different Image Sizes
"""

import os
import sys
import time
import tempfile
from PIL import Image

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.image_processing.image_converter import image_converter
from app.image_processing.edge_detector import edge_detector
from app.steganography.edge_lsb_embedder import edge_lsb_embedder
from app.steganography.edge_lsb_extractor import edge_lsb_extractor
from app.utils.payload_serializer import payload_serializer
from app.steganography.platform_signature import platform_verification_service


def create_test_image(size=(1000, 1000), mode='RGB'):
    """Create a test image with edges."""
    img = Image.new(mode, size)
    pixels = img.load()
    
    width, height = size
    for y in range(height):
        for x in range(width):
            if (x // 50 + y // 50) % 2 == 0:
                if mode == 'RGB':
                    pixels[x, y] = (255, 255, 255)
                elif mode == 'RGBA':
                    pixels[x, y] = (255, 255, 255, 255)
                elif mode == 'L':
                    pixels[x, y] = 255
            else:
                if mode == 'RGB':
                    pixels[x, y] = (0, 0, 0)
                elif mode == 'RGBA':
                    pixels[x, y] = (0, 0, 0, 255)
                elif mode == 'L':
                    pixels[x, y] = 0
    
    return img


def test_size(size):
    """Test performance for a specific image size."""
    print(f"\n--- Testing size: {size[0]}x{size[1]} ({size[0]*size[1]:,} pixels) ---")
    
    # Create test image
    test_img = create_test_image(size=size, mode='RGB')
    original_path = tempfile.mktemp(suffix='.png')
    test_img.save(original_path, compress_level=9)
    test_img.close()
    
    # Convert
    start = time.perf_counter()
    converted_path, _ = image_converter.convert_to_png(original_path)
    conv_time = (time.perf_counter() - start) * 1000
    
    # Edge detection
    start = time.perf_counter()
    edge_map = edge_detector.detect_edges(converted_path, clear_lsb=True)
    edge_coords = edge_detector.get_edge_pixel_coordinates(edge_map)
    edge_time = (time.perf_counter() - start) * 1000
    
    # Create payload (size adjusted)
    pixels = size[0] * size[1]
    encrypted_data = "A" * min(10000, pixels // 10)
    salt = "B" * 16
    iv = "C" * 12
    payload_dict = payload_serializer.create_payload(
        encrypted_data=encrypted_data,
        salt=salt,
        iv=iv,
        algorithm="AES-256-GCM",
        kdf="Argon2id"
    )
    payload_binary = payload_serializer.serialize_to_binary(payload_dict)
    combined_payload, _ = platform_verification_service.prepare_payload_for_embedding(
        encrypted_payload_binary=payload_binary,
        media_type="image"
    )
    
    # Embed
    start = time.perf_counter()
    stego_path, _ = edge_lsb_embedder.embed(
        converted_path,
        combined_payload,
        edge_coords
    )
    embed_time = (time.perf_counter() - start) * 1000
    
    # Extract
    start = time.perf_counter()
    edge_map_extract = edge_detector.detect_edges(stego_path, clear_lsb=True)
    edge_coords_extract = edge_detector.get_edge_pixel_coordinates(edge_map_extract)
    extracted_payload, _ = edge_lsb_extractor.extract(
        stego_path,
        edge_coords_extract
    )
    extract_time = (time.perf_counter() - start) * 1000
    
    # Cleanup
    try:
        os.remove(original_path)
    except:
        pass
    try:
        os.remove(converted_path)
    except:
        pass
    try:
        os.remove(stego_path)
    except:
        pass
    
    total = conv_time + edge_time + embed_time + extract_time
    
    print(f"  Conversion: {conv_time:.2f} ms")
    print(f"  Edge detection: {edge_time:.2f} ms")
    print(f"  Embedding: {embed_time:.2f} ms")
    print(f"  Extraction: {extract_time:.2f} ms")
    print(f"  Total: {total:.2f} ms ({total/1000:.3f} seconds)")
    
    return {
        'size': size,
        'pixels': size[0] * size[1],
        'conv_ms': conv_time,
        'edge_ms': edge_time,
        'embed_ms': embed_time,
        'extract_ms': extract_time,
        'total_ms': total
    }


if __name__ == "__main__":
    print("\n" + "="*70)
    print("PERFORMANCE SCALING TEST")
    print("="*70)
    
    sizes = [
        (500, 500),
        (1000, 1000),
        (1500, 1500),
        (2000, 2000),
    ]
    
    results = []
    for size in sizes:
        try:
            result = test_size(size)
            results.append(result)
        except Exception as e:
            print(f"  ERROR: {e}")
    
    # Print summary
    print(f"\n{'='*70}")
    print("SCALING SUMMARY")
    print(f"{'='*70}")
    print(f"{'Size':<15} {'Pixels':<15} {'Embed (ms)':<12} {'Extract (ms)':<12} {'Total (ms)':<12} {'Total (s)':<10}")
    print(f"{'-'*70}")
    
    for r in results:
        print(f"{str(r['size']):<15} {r['pixels']:<15,} {r['embed_ms']:<12.2f} {r['extract_ms']:<12.2f} {r['total_ms']:<12.2f} {r['total_ms']/1000:<10.3f}")
    
    print(f"{'='*70}\n")
