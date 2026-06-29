/**
 * Media Constants for SecureStego
 * 
 * Defines media type constants and limits.
 */

export const MEDIA_TYPES = {
  IMAGE: {
    ALLOWED_EXTENSIONS: ['.png', '.jpg', '.jpeg', '.heic', '.heif'],
    MAX_SIZE_MB: 50,
  },
};

export const STEGANOGRAPHY_METHODS = {
  IMAGE: 'Edge-Based LSB',
};
