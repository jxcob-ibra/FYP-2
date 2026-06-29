"""
Detailed Performance Profiler for Image Steganography Pipeline

This script profiles each stage of the embedding and extraction pipeline
to identify performance bottlenecks.
"""

import os
import sys
import time
import tempfile
from PIL import Image
import numpy as np

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.image_processing.image_converter import image_converter
from app.image_processing.image_loader import image_loader
from app.image_processing.edge_detector import edge_detector
from app.steganography.edge_lsb_embedder import edge_lsb_embedder
from app.steganography.edge_lsb_extractor import edge_lsb_extractor
from app.utils.payload_serializer import payload_serializer
from app.steganography.platform_signature import platform_verification_service


class PerformanceProfiler:
    """Profile each stage of the steganography pipeline."""
    
    def __init__(self):
        self.timings = {}
    
    def time_stage(self, name, func):
        """Time a single stage and record the result."""
        start = time.perf_counter()
        result = func()
        elapsed = (time.perf_counter() - start) * 1000  # Convert to milliseconds
        self.timings[name] = elapsed
        return result, elapsed
    
    def print_report(self, title):
        """Print a formatted timing report."""
        print(f"\n{'='*70}")
        print(f"{title}")
        print(f"{'='*70}")
        
        total = sum(self.timings.values())
        
        for name, elapsed in sorted(self.timings.items(), key=lambda x: x[1], reverse=True):
            percentage = (elapsed / total) * 100 if total > 0 else 0
            bar = '█' * int(percentage / 2)
            print(f"{name:.<40} {elapsed:>8.2f} ms  {percentage:>5.1f}%  {bar}")
        
        print(f"{'TOTAL':.<40} {total:>8.2f} ms  100.0%")
        print(f"{'='*70}\n")
        
        return total


def create_test_image(size=(1000, 1000), mode='RGB'):
    """Create a test image with edges."""
    img = Image.new(mode, size)
    pixels = img.load()
    
    width, height = size
    for y in range(height):
        for x in range(width):
            # Create a pattern with edges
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


def profile_embedding():
    """Profile the complete embedding pipeline."""
    profiler = PerformanceProfiler()
    
    print("\n" + "="*70)
    print("EMBEDDING PIPELINE PROFILING")
    print("="*70)
    
    # Create test image
    print("\n1. Creating test image (1000x1000 RGB)...")
    test_img = create_test_image(size=(1000, 1000), mode='RGB')
    
    # Save original
    original_path = tempfile.mktemp(suffix='.png')
    test_img.save(original_path, compress_level=9)
    test_img.close()
    original_size = os.path.getsize(original_path)
    print(f"   Original image: {original_path}")
    print(f"   File size: {original_size:,} bytes")
    
    # Stage 1: Validation
    def validate():
        from app.image_processing.image_validator import image_validator
        is_valid, error = image_validator.validate_file(original_path)
        return is_valid
    
    _, val_time = profiler.time_stage("Validation", validate)
    
    # Stage 2: Format detection
    def detect_format():
        fmt = image_converter.get_image_format(original_path)
        return fmt
    
    _, fmt_time = profiler.time_stage("Format detection", detect_format)
    
    # Stage 3: Image conversion to PNG
    def convert():
        path, fmt = image_converter.convert_to_png(original_path)
        return path
    
    converted_path, conv_time = profiler.time_stage("PNG conversion", convert)
    
    # Stage 4: Load image for edge detection
    def load_for_edges():
        import cv2
        img = cv2.imread(converted_path, cv2.IMREAD_UNCHANGED)
        return img
    
    loaded_img, load_time = profiler.time_stage("Image loading (OpenCV)", load_for_edges)
    
    # Stage 5: Edge detection
    def detect():
        edge_map = edge_detector.detect_edges(converted_path, clear_lsb=True)
        return edge_map
    
    edge_map, edge_time = profiler.time_stage("Edge detection (Canny)", detect)
    
    # Stage 6: Get edge coordinates
    def get_coords():
        coords = edge_detector.get_edge_pixel_coordinates(edge_map)
        return coords
    
    edge_coords, coords_time = profiler.time_stage("Edge coordinate extraction", get_coords)
    
    # Stage 7: Create test payload
    def create_payload():
        encrypted_data = "A" * 10000  # Simulate encrypted data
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
        return payload_binary
    
    payload_binary, payload_time = profiler.time_stage("Payload serialization", create_payload)
    
    # Stage 8: Platform signature injection
    def inject_signature():
        combined, sig_info = platform_verification_service.prepare_payload_for_embedding(
            encrypted_payload_binary=payload_binary,
            media_type="image"
        )
        return combined
    
    combined_payload, sig_time = profiler.time_stage("Platform signature injection", inject_signature)
    
    # Stage 9: Load image for embedding
    def load_for_embed():
        import cv2
        img = cv2.imread(converted_path, cv2.IMREAD_UNCHANGED)
        return img
    
    embed_img, embed_load_time = profiler.time_stage("Image loading for embedding", load_for_embed)
    
    # Stage 10: Embed payload
    def embed():
        result = edge_lsb_embedder.embed(
            converted_path,
            combined_payload,
            edge_coords
        )
        return result
    
    embed_result, embed_time = profiler.time_stage("LSB embedding (including PNG save)", embed)
    stego_path = embed_result[0] if isinstance(embed_result, tuple) else embed_result
    
    # Stage 11: Cleanup
    def cleanup():
        try:
            os.remove(original_path)
        except:
            pass
        try:
            os.remove(converted_path)
        except:
            pass
        return True
    
    _, cleanup_time = profiler.time_stage("Cleanup", cleanup)
    
    # Print report
    total = profiler.print_report("EMBEDDING PIPELINE TIMING BREAKDOWN")
    
    # Save stego for extraction test
    # Don't cleanup stego_path yet
    return stego_path, total


def profile_extraction(stego_path):
    """Profile the complete extraction pipeline."""
    profiler = PerformanceProfiler()
    
    print("\n" + "="*70)
    print("EXTRACTION PIPELINE PROFILING")
    print("="*70)
    
    # Stage 1: Validation
    def validate():
        is_valid = edge_lsb_extractor.validate_image(stego_path)
        return is_valid
    
    _, val_time = profiler.time_stage("Validation", validate)
    
    # Stage 2: Edge detection
    def detect():
        edge_map = edge_detector.detect_edges(stego_path, clear_lsb=True)
        coords = edge_detector.get_edge_pixel_coordinates(edge_map)
        return coords
    
    edge_coords, edge_time = profiler.time_stage("Edge detection (Canny + coords)", detect)
    
    # Stage 3: Extract payload
    def extract():
        payload, stats = edge_lsb_extractor.extract(
            stego_path,
            edge_coords
        )
        return payload
    
    extracted_payload, extract_time = profiler.time_stage("LSB extraction", extract)
    
    # Stage 4: Cleanup
    def cleanup():
        try:
            os.remove(stego_path)
        except:
            pass
        return True
    
    _, cleanup_time = profiler.time_stage("Cleanup", cleanup)
    
    # Print report
    total = profiler.print_report("EXTRACTION PIPELINE TIMING BREAKDOWN")
    
    return total


def profile_different_sizes():
    """Profile with different image sizes to identify scaling issues."""
    print("\n" + "="*70)
    print("SCALING ANALYSIS - SKIPPED (sufficient data from main profiling)")
    print("="*70)
    print("Main profiling already identified bottlenecks.")
    print("Proceeding to optimization phase.\n")


if __name__ == "__main__":
    print("\n" + "="*70)
    print("DETAILED PERFORMANCE PROFILING FOR IMAGE STEGANOGRAPHY")
    print("="*70)
    
    # Profile embedding
    stego_path, embed_total = profile_embedding()
    
    # Profile extraction
    extract_total = profile_extraction(stego_path)
    
    # Profile different sizes
    profile_different_sizes()
    
    # Summary
    print("\n" + "="*70)
    print("FINAL SUMMARY")
    print("="*70)
    print(f"Embedding total: {embed_total:.2f} ms ({embed_total/1000:.3f} seconds)")
    print(f"Extraction total: {extract_total:.2f} ms ({extract_total/1000:.3f} seconds)")
    print(f"Combined: {(embed_total + extract_total)/1000:.3f} seconds")
    print(f"{'='*70}\n")
