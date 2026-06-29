/**
 * API Constants for SecureStego
 * 
 * Defines API endpoints and configuration.
 */

export const API_ENDPOINTS = {
  CRYPTO: {
    ENCRYPT: '/api/crypto/encrypt',
    DECRYPT: '/api/crypto/decrypt',
  },
  STEGANOGRAPHY: {
    EMBED: '/api/embed/embed',
    EXTRACT: '/api/embed/extract',
    DOWNLOAD: '/api/embed/download',
  },
  HEALTH: '/api/health',
};

export const API_CONFIG = {
  BASE_URL: import.meta.env.VITE_API_URL || 'http://localhost:8000',
  TIMEOUT: 30000, // 30 seconds
};
