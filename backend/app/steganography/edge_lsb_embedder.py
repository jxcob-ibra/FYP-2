"""
Edge-Based LSB Embedder Module for SecureStego

This module implements the embedding logic for hiding encrypted data
inside edge pixels of an image using Least Significant Bit (LSB) steganography.

Why Edge-Based LSB:
- Edge regions are less sensitive to visual changes
- Hiding data only in edges reduces perceptible distortion
- Improves resistance against simple steganalysis
- Better preserves image quality compared to sequential LSB

Embedding Process:
1. Load PNG image pixels
2. Get edge pixel coordinates from edge detector
3. Convert payload to binary
4. Embed bits into LSB of edge pixels (RGB channels)
5. Save modified image as stego image
"""

import cv2
import numpy as np
import logging
from typing import Tuple, Dict
import struct

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EdgeLSBEmbedder:
    """
    Embeds encrypted payload into edge pixels using Edge-Based LSB steganography.
    
    Why this exists:
    - Implements the core embedding algorithm
    - Ensures data is hidden only in edge pixels
    - Preserves image quality by avoiding smooth regions
    - Provides capacity checking before embedding
    
    Security Considerations:
    - Only modifies LSB of edge pixels (minimal visual impact)
    - Embeds data across all RGB channels for capacity
    - Includes payload length header for extraction
    - Uses deterministic edge selection (same image = same locations)
    """
    
    # Number of bits to hide per pixel (1 LSB per channel)
    # For RGB: 3 bits per pixel (1 per channel)
    # For grayscale: 1 bit per pixel
    BITS_PER_PIXEL_RGB = 3
    BITS_PER_PIXEL_GRAY = 1
    
    # Size of payload length header in bytes (4 bytes = 32 bits = max 4GB payload)
    HEADER_SIZE = 4
    
    def __init__(self):
        """Initialize the edge LSB embedder."""
        logger.info("EdgeLSBEmbedder initialized")
    
    def embed(
        self,
        image_path: str,
        payload: bytes,
        edge_coordinates: list
    ) -> Tuple[str, Dict]:
        """
        Embed payload into edge pixels of the image.
        
        This method:
        1. Loads the PNG image
        2. Calculates required capacity
        3. Checks if image has sufficient edge pixels
        4. Embeds payload length header
        5. Embeds payload data into edge pixels
        6. Saves stego image
        
        Parameters:
        image_path (str):
            Path to the PNG image file.
        payload (bytes):
            Binary payload data to embed.
        edge_coordinates (list):
            List of (row, col) tuples for edge pixels.
            
        Returns:
        Tuple[str, Dict]:
            - Path to the generated stego image
            - Dictionary with embedding statistics
            
        Raises:
        ValueError: If image capacity is insufficient
        IOError: If image cannot be processed
        """
        try:
            logger.info(f"Starting embedding process for: {image_path}")
            
            # Load image preserving alpha channel
            image = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)
            if image is None:
                raise IOError(f"Failed to load image: {image_path}")
            
            height, width = image.shape[:2]
            channels = image.shape[2] if len(image.shape) == 3 else 1
            has_alpha = channels == 4
            is_grayscale = (len(image.shape) == 2) or (channels == 1)
            
            # Determine bits per pixel based on image mode
            bits_per_pixel = self.BITS_PER_PIXEL_GRAY if is_grayscale else self.BITS_PER_PIXEL_RGB
            
            logger.info(f"Image loaded: {width}x{height}, channels: {channels}, has_alpha: {has_alpha}, is_grayscale: {is_grayscale}, bits_per_pixel: {bits_per_pixel}")
            
            # Calculate required capacity
            payload_size_bits = len(payload) * 8
            header_size_bits = self.HEADER_SIZE * 8
            total_bits_needed = payload_size_bits + header_size_bits
            
            # Calculate available capacity
            available_pixels = len(edge_coordinates)
            available_capacity_bits = available_pixels * bits_per_pixel
            
            logger.info(
                f"Capacity check: needed={total_bits_needed} bits, "
                f"available={available_capacity_bits} bits"
            )
            
            # Check capacity
            if total_bits_needed > available_capacity_bits:
                raise ValueError(
                    f"Image capacity exceeded. "
                    f"Need {total_bits_needed} bits but only have {available_capacity_bits} bits. "
                    f"Please upload a larger image."
                )
            
            # Embed payload
            stego_image = self._embed_data(
                image,
                payload,
                edge_coordinates,
                has_alpha,
                is_grayscale
            )
            
            # Save stego image with optimal compression using PIL
            import tempfile
            import os
            from PIL import Image
            
            temp_file = tempfile.NamedTemporaryFile(
                suffix='_stego.png',
                delete=False
            )
            stego_path = temp_file.name
            temp_file.close()
            
            # Convert OpenCV image to PIL Image for optimal PNG writing
            if is_grayscale:
                # Grayscale - keep as L mode
                pil_image = Image.fromarray(stego_image, mode='L')
            elif has_alpha:
                # BGRA to RGBA
                pil_image = Image.fromarray(cv2.cvtColor(stego_image, cv2.COLOR_BGRA2RGBA))
            else:
                # BGR to RGB
                pil_image = Image.fromarray(cv2.cvtColor(stego_image, cv2.COLOR_BGR2RGB))
            
            # Save with PNG compression level 9 for maximum compression (lossless)
            pil_image.save(stego_path, format='PNG', compress_level=9, optimize=True)
            logger.info(f"Stego image saved with compression level 9 (optimized): {stego_path}")
            
            # Calculate statistics
            stats = {
                'imageWidth': width,
                'imageHeight': height,
                'totalPixels': width * height,
                'edgePixels': available_pixels,
                'payloadSize': len(payload),
                'headerSize': self.HEADER_SIZE,
                'totalBitsUsed': total_bits_needed,
                'capacityRemaining': available_capacity_bits - total_bits_needed,
                'capacityUsedPercent': (total_bits_needed / available_capacity_bits) * 100
            }
            
            logger.info(f"Embedding completed successfully. Stats: {stats}")
            
            return stego_path, stats
            
        except Exception as e:
            logger.error(f"Embedding error: {e}")
            raise
    
    def _embed_data(
        self,
        image: np.ndarray,
        payload: bytes,
        edge_coordinates: list,
        has_alpha: bool = False,
        is_grayscale: bool = False
    ) -> np.ndarray:
        """
        Internal method to embed data into image pixels.
        
        Optimized with vectorized NumPy operations for performance.
        
        Parameters:
        image (np.ndarray):
            Image array (BGR, BGRA, or grayscale format).
        payload (bytes):
            Binary payload data to embed.
        edge_coordinates (list):
            List of (row, col) tuples for edge pixels.
        has_alpha (bool):
            Whether the image has an alpha channel.
        is_grayscale (bool):
            Whether the image is grayscale.
            
        Returns:
        np.ndarray: Modified image array with embedded data.
        """
        # Create a copy to avoid modifying original
        stego_image = image.copy()
        
        # Prepare data: header (payload length) + payload
        payload_length = len(payload)
        header = struct.pack('>I', payload_length)  # 4-byte big-endian
        data_to_embed = header + payload
        
        # Convert to bit stream
        bit_stream = self._bytes_to_bits(data_to_embed)
        
        # Convert edge coordinates to NumPy array for vectorized operations
        edge_coords_array = np.array(edge_coordinates, dtype=np.int32)
        
        if is_grayscale:
            # Grayscale: embed 1 bit per pixel using vectorized operations
            num_pixels_needed = len(bit_stream)
            num_pixels_available = len(edge_coords_array)
            num_pixels_to_use = min(num_pixels_needed, num_pixels_available)
            
            if num_pixels_to_use > 0:
                # Extract pixels to modify
                rows = edge_coords_array[:num_pixels_to_use, 0]
                cols = edge_coords_array[:num_pixels_to_use, 1]
                pixels = stego_image[rows, cols].copy()
                
                # Vectorized LSB modification: clear LSB and set to our bits
                # Convert bits to numpy array
                bits_array = np.array(bit_stream[:num_pixels_to_use], dtype=np.uint8)
                
                # Clear LSB and set to our bits using vectorized operation
                pixels = (pixels & 0xFE) | bits_array
                
                # Write back to image
                stego_image[rows, cols] = pixels
                
                bit_index = num_pixels_to_use
            else:
                bit_index = 0
        else:
            # Color: embed 3 bits per pixel (B, G, R channels) using vectorized operations
            bits_per_pixel = 3
            num_pixels_needed = (len(bit_stream) + bits_per_pixel - 1) // bits_per_pixel
            num_pixels_available = len(edge_coords_array)
            num_pixels_to_use = min(num_pixels_needed, num_pixels_available)
            
            if num_pixels_to_use > 0:
                # Extract pixels to modify
                rows = edge_coords_array[:num_pixels_to_use, 0]
                cols = edge_coords_array[:num_pixels_to_use, 1]
                pixels = stego_image[rows, cols].copy()
                
                # Pad bit stream to multiple of 3 for easier processing
                padded_length = ((len(bit_stream) + 2) // 3) * 3
                padded_bits = bit_stream + [0] * (padded_length - len(bit_stream))
                
                # Reshape bits into (num_pixels, 3) array
                bits_reshaped = np.array(padded_bits[:num_pixels_to_use * 3], dtype=np.uint8).reshape(-1, 3)
                
                # Vectorized LSB modification for each channel
                # Clear LSB and set to our bits for all channels at once
                pixels[:, :3] = (pixels[:, :3] & 0xFE) | bits_reshaped
                
                # Write back to image
                stego_image[rows, cols] = pixels
                
                bit_index = len(bit_stream)
            else:
                bit_index = 0
        
        logger.info(f"Embedded {bit_index} bits into {len(edge_coordinates)} edge pixels (is_grayscale: {is_grayscale}, alpha preserved: {has_alpha})")
        
        return stego_image
    
    def _bytes_to_bits(self, data: bytes) -> list:
        """
        Convert bytes to list of bits.
        
        Parameters:
        data (bytes):
            Binary data.
            
        Returns:
        list: List of bits (0 or 1).
        """
        bits = []
        for byte in data:
            for i in range(8):
                bits.append((byte >> (7 - i)) & 1)
        return bits
    
    def calculate_capacity(self, edge_pixel_count: int, is_grayscale: bool = False) -> Dict:
        """
        Calculate steganography capacity based on edge pixel count.
        
        Parameters:
        edge_pixel_count (int):
            Number of edge pixels in the image.
        is_grayscale (bool):
            Whether the image is grayscale.
            
        Returns:
        Dict: Capacity information including total, used, and remaining.
        """
        bits_per_pixel = self.BITS_PER_PIXEL_GRAY if is_grayscale else self.BITS_PER_PIXEL_RGB
        total_capacity_bits = edge_pixel_count * bits_per_pixel
        header_capacity_bits = self.HEADER_SIZE * 8
        data_capacity_bits = total_capacity_bits - header_capacity_bits
        data_capacity_bytes = data_capacity_bits // 8
        
        return {
            'totalCapacityBits': total_capacity_bits,
            'headerCapacityBits': header_capacity_bits,
            'dataCapacityBits': data_capacity_bits,
            'dataCapacityBytes': data_capacity_bytes
        }


# Global edge LSB embedder instance
edge_lsb_embedder = EdgeLSBEmbedder()
