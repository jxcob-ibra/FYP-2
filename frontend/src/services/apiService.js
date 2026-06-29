/**
 * API Service for SecureStego
 * 
 * Handles all API communication with the backend.
 * Uses the new Argon2id-based encryption endpoints.
 */

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

/**
 * Make API request with error handling
 * @param {string} endpoint - API endpoint
 * @param {object} options - Fetch options
 * @returns {Promise<object>} Response data
 */
async function apiRequest(endpoint, options = {}) {
  const url = `${API_BASE_URL}${endpoint}`;
  
  const defaultOptions = {
    headers: {
      'Content-Type': 'application/json',
    },
    ...options
  };
  
  try {
    const response = await fetch(url, defaultOptions);
    
    if (!response.ok) {
      const errorData = await response.json().catch(() => ({ detail: 'Unknown error' }));
      throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
    }
    
    return await response.json();
  } catch (error) {
    console.error('API request error:', error);
    throw error;
  }
}

/**
 * Encrypt a message using the backend API
 * @param {string} message - Plaintext message to encrypt
 * @param {string} password - User password
 * @returns {Promise<object>} Encryption response with ciphertext, salt, iv, etc.
 */
export async function encryptMessage(message, password) {
  const startTime = performance.now();
  
  try {
    const response = await apiRequest('/api/crypto/encrypt', {
      method: 'POST',
      body: JSON.stringify({
        message,
        password
      })
    });
    
    const endTime = performance.now();
    const processingTime = ((endTime - startTime) / 1000).toFixed(3);
    
    return {
      ...response,
      processingTime,
      originalMessage: message
    };
  } catch (error) {
    console.error('Encryption API error:', error);
    throw new Error(error.message || 'Failed to encrypt message');
  }
}

/**
 * Decrypt a message using the backend API
 * @param {string} ciphertext - Base64 encoded ciphertext
 * @param {string} password - User password
 * @param {string} salt - Base64 encoded salt
 * @param {string} iv - Base64 encoded IV
 * @returns {Promise<object>} Decryption response with original message
 */
export async function decryptMessage(ciphertext, password, salt, iv) {
  const startTime = performance.now();
  
  try {
    const response = await apiRequest('/api/crypto/decrypt', {
      method: 'POST',
      body: JSON.stringify({
        ciphertext,
        password,
        salt,
        iv
      })
    });
    
    const endTime = performance.now();
    const processingTime = ((endTime - startTime) / 1000).toFixed(3);
    
    return {
      ...response,
      processingTime
    };
  } catch (error) {
    console.error('Decryption API error:', error);
    throw new Error(error.message || 'Failed to decrypt message');
  }
}

/**
 * Check backend health
 * @returns {Promise<object>} Health status
 */
export async function checkHealth() {
  return apiRequest('/health');
}

/**
 * Get API base URL
 * @returns {string} API base URL
 */
export function getApiBaseUrl() {
  return API_BASE_URL;
}

/**
 * Embed encrypted message into an image using steganography
 * @param {File} imageFile - Image file to embed message into
 * @param {string} encryptedMessage - Base64 encoded encrypted message
 * @param {string} salt - Base64 encoded salt for key derivation
 * @param {string} iv - Base64 encoded IV for encryption
 * @param {string} algorithm - Encryption algorithm used (default: AES-256-GCM)
 * @param {string} kdf - Key derivation function used (default: Argon2id)
 * @returns {Promise<object>} Embed response with stego image information
 */
export async function embedMessage(imageFile, encryptedMessage, salt, iv, algorithm = 'AES-256-GCM', kdf = 'Argon2id') {
  const startTime = performance.now();
  
  try {
    const formData = new FormData();
    formData.append('image', imageFile);
    formData.append('encryptedMessage', encryptedMessage);
    formData.append('salt', salt);
    formData.append('iv', iv);
    formData.append('algorithm', algorithm);
    formData.append('kdf', kdf);
    
    const response = await fetch(`${API_BASE_URL}/api/embed/embed`, {
      method: 'POST',
      body: formData,
    });
    
    if (!response.ok) {
      const errorData = await response.json().catch(() => ({ detail: 'Unknown error' }));
      throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
    }
    
    const result = await response.json();
    
    const endTime = performance.now();
    const processingTime = ((endTime - startTime) / 1000).toFixed(3);
    
    return {
      ...result,
      processingTime,
      originalFileName: imageFile.name
    };
  } catch (error) {
    console.error('Embed API error:', error);
    throw new Error(error.message || 'Failed to embed message');
  }
}

/**
 * Extract encrypted message from a stego image
 * @param {File} imageFile - Stego image file containing hidden message
 * @returns {Promise<object>} Extract response with encrypted message and statistics
 */
export async function extractMessage(imageFile) {
  const startTime = performance.now();
  
  try {
    const formData = new FormData();
    formData.append('image', imageFile);
    
    const response = await fetch(`${API_BASE_URL}/api/embed/extract`, {
      method: 'POST',
      body: formData,
    });
    
    if (!response.ok) {
      const errorData = await response.json().catch(() => ({ detail: 'Unknown error' }));
      throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
    }
    
    const result = await response.json();
    
    const endTime = performance.now();
    const processingTime = ((endTime - startTime) / 1000).toFixed(3);
    
    return {
      ...result,
      processingTime,
      originalFileName: imageFile.name
    };
  } catch (error) {
    console.error('Extract API error:', error);
    throw new Error(error.message || 'Failed to extract message');
  }
}

/**
 * Download stego image from server
 * @param {string} filename - Name of the stego image file
 * @returns {Promise<Blob>} Blob of the stego image
 */
export async function downloadStegoImage(filename) {
  try {
    const response = await fetch(`${API_BASE_URL}/api/embed/download/${filename}`);
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    return await response.blob();
  } catch (error) {
    console.error('Download error:', error);
    throw new Error(error.message || 'Failed to download stego image');
  }
}

/**
 * Create a secure QR code for a message
 * @param {string} message - Plaintext message to encrypt
 * @param {string} password - User password for key derivation
 * @param {string} baseUrl - Base URL for QR code (e.g., http://localhost:3000)
 * @returns {Promise<object>} QR creation response with base64-encoded QR image
 */
export async function createQRCode(message, password, baseUrl) {
  const startTime = performance.now();
  
  try {
    const response = await apiRequest('/api/qr/create', {
      method: 'POST',
      body: JSON.stringify({
        message,
        password,
        baseUrl
      })
    });
    
    const endTime = performance.now();
    const processingTime = ((endTime - startTime) / 1000).toFixed(3);
    
    return {
      ...response,
      processingTime
    };
  } catch (error) {
    console.error('QR creation API error:', error);
    throw new Error(error.message || 'Failed to create QR code');
  }
}

/**
 * Decode a QR code from an uploaded image
 * @param {File} imageFile - QR code image file
 * @returns {Promise<object>} QR decode response with message ID and URL
 */
export async function decodeQRCode(imageFile) {
  const startTime = performance.now();
  
  try {
    // Convert image to base64
    const base64Image = await fileToBase64(imageFile);
    
    const response = await apiRequest('/api/qr/decode', {
      method: 'POST',
      body: JSON.stringify({
        image_data: base64Image
      })
    });
    
    const endTime = performance.now();
    const processingTime = ((endTime - startTime) / 1000).toFixed(3);
    
    return {
      ...response,
      processingTime
    };
  } catch (error) {
    console.error('QR decode API error:', error);
    throw new Error(error.message || 'Failed to decode QR code');
  }
}

/**
 * Get QR message metadata without decrypting
 * @param {string} messageId - Message ID from QR code
 * @returns {Promise<object>} Message metadata
 */
export async function getQRMessageMetadata(messageId) {
  try {
    const response = await apiRequest(`/api/qr/message/${messageId}`, {
      method: 'GET'
    });
    
    return response;
  } catch (error) {
    console.error('QR metadata API error:', error);
    throw new Error(error.message || 'Failed to get message metadata');
  }
}

/**
 * Decrypt a QR message using password
 * @param {string} messageId - Message ID from QR code
 * @param {string} password - User password for key derivation
 * @returns {Promise<object>} Decryption response with plaintext message
 */
export async function decryptQRMessage(messageId, password) {
  const startTime = performance.now();
  
  try {
    const response = await apiRequest('/api/qr/decrypt', {
      method: 'POST',
      body: JSON.stringify({
        message_id: messageId,
        password
      })
    });
    
    const endTime = performance.now();
    const processingTime = ((endTime - startTime) / 1000).toFixed(3);
    
    return {
      ...response,
      processingTime
    };
  } catch (error) {
    console.error('QR decryption API error:', error);
    throw new Error(error.message || 'Failed to decrypt message');
  }
}

/**
 * Convert file to base64 string
 * @param {File} file - File to convert
 * @returns {Promise<string>} Base64-encoded file data
 */
function fileToBase64(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.readAsDataURL(file);
    reader.onload = () => {
      // Remove data URL prefix (e.g., "data:image/png;base64,")
      const base64 = reader.result.split(',')[1];
      resolve(base64);
    };
    reader.onerror = error => reject(error);
  });
}
