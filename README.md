# SecureStego - Secure Image Steganography & QR Code Platform

A production-ready full-stack web application for securely hiding encrypted messages inside images using advanced edge-based LSB steganography and military-grade encryption, plus secure QR code generation and decryption.

## Project Overview

SecureStego is a Final Year Project that implements:
- **Advanced Image Steganography**: Edge-based LSB steganography using Canny edge detection
- **Secure QR Codes**: URL-based QR codes pointing to encrypted messages stored on the server
- **Strong Encryption**: Argon2id key derivation with AES-256-GCM authenticated encryption (OWASP-recommended)
- **Platform Signature Verification**: HMAC-SHA256 based signature system for authenticity
- **Storage Abstraction**: Temporary file storage layer designed for easy PostgreSQL migration
- **Modern React frontend** with cybersecurity-inspired design
- **FastAPI backend** with clean, modular architecture
- **Image Format Support**: PNG, JPG, JPEG, HEIC (auto-converted to PNG for processing)

## Architecture

### Encryption Flow

```
User Message
    ↓
[Encryption] Argon2id Key Derivation + AES-256-GCM
    ↓
Encrypted Message (Base64)
    ↓
[Serialization] Structured Payload with Metadata
    ↓
[Platform Signature] HMAC-SHA256 Signature Injection
    ↓
[Image Processing] Convert to PNG (if needed) + Edge Detection
    ↓
[Steganography] Embed into Edge Pixels (LSB)
    ↓
Stego PNG Download
```

### Decryption Flow

```
Stego PNG Upload
    ↓
[Image Validation] Verify PNG format
    ↓
[Edge Detection] Identify edge pixels
    ↓
[Steganography] Extract from Edge Pixels (LSB)
    ↓
[Platform Signature] Verify HMAC-SHA256 Signature
    ↓
[Deserialization] Extract Encrypted Message
    ↓
[Decryption] Argon2id Key Derivation + AES-256-GCM
    ↓
Original Message
```

### QR Code Generation Flow

```
User Message + Password
    ↓
[Encryption] Argon2id Key Derivation + AES-256-GCM
    ↓
Encrypted Payload (Base64)
    ↓
[Storage] Store via StorageProvider (JSON files)
    ↓
Generate Secure Random Message ID
    ↓
[QR Generation] Create QR with URL only
    ↓
QR Code Download (URL: http://domain/qr/{message_id})
```

### QR Code Decryption Flow

```
QR Code Scan/Upload
    ↓
[QR Decoding] Extract URL from QR code
    ↓
[URL Validation] Verify SecureStego URL format
    ↓
Extract Message ID from URL
    ↓
[Storage] Retrieve encrypted payload via StorageProvider
    ↓
[Decryption] Argon2id Key Derivation + AES-256-GCM
    ↓
Original Message
```

## Project Structure

```
project-root/
├── frontend/                    # Frontend (React + Vite)
│   ├── src/
│   │   ├── components/
│   │   │   ├── common/          # Reusable UI components (Button, Card, Loader, etc.)
│   │   │   ├── dashboard/       # Dashboard cards (Upload, Password, Message, Action, Result)
│   │   │   └── layout/          # Layout components (AppHeader, AppFooter)
│   │   ├── pages/               # Page components
│   │   │   ├── Landing.jsx      # Landing page
│   │   │   ├── EmbedMessage.jsx # Embed message in image
│   │   │   ├── ExtractMessage.jsx # Extract message from image
│   │   │   ├── QRLanding.jsx    # QR landing page
│   │   │   ├── QREmbed.jsx      # Generate QR code
│   │   │   ├── QRExtract.jsx    # Decrypt QR code
│   │   │   ├── About.jsx        # About page
│   │   │   └── NotFound.jsx     # 404 page
│   │   ├── services/             # API services (apiService, encryptionService)
│   │   ├── constants/           # Application constants (API endpoints, media types)
│   │   ├── context/             # React contexts (EncryptionContext)
│   │   ├── App.jsx              # Main app with routing
│   │   └── main.jsx             # React entry point
│   ├── public/                  # Public assets
│   ├── package.json             # Node.js dependencies
│   ├── vite.config.js           # Vite configuration
│   └── tailwind.config.js       # Tailwind configuration
├── backend/                     # Backend (FastAPI)
│   ├── app/
│   │   ├── main.py              # FastAPI application
│   │   ├── config/              # Configuration (settings)
│   │   ├── models/              # Pydantic models/schemas
│   │   ├── api/                 # API endpoints
│   │   │   ├── embed.py         # Steganography endpoints
│   │   │   ├── crypto.py        # Encryption endpoints
│   │   │   ├── qr.py            # QR code endpoints
│   │   │   └── health.py        # Health check
│   │   ├── crypto/              # Cryptography modules
│   │   │   ├── argon2id.py      # Key derivation
│   │   │   ├── aes_gcm.py       # Encryption
│   │   │   └── crypto_service.py
│   │   ├── image_processing/    # Image processing modules
│   │   │   ├── image_converter.py
│   │   │   ├── image_validator.py
│   │   │   ├── edge_detector.py
│   │   │   └── image_loader.py
│   │   ├── steganography/       # Steganography algorithms
│   │   │   ├── edge_lsb_embedder.py
│   │   │   ├── edge_lsb_extractor.py
│   │   │   ├── platform_signature.py
│   │   │   └── verification/
│   │   ├── qr/                  # QR code modules
│   │   │   ├── qr_service.py    # QR business logic
│   │   │   ├── qr_generator.py  # QR code generation
│   │   │   ├── qr_decoder.py    # QR code decoding
│   │   │   ├── qr_metadata.py   # QR platform verification
│   │   │   └── __init__.py
│   │   ├── storage/             # Storage abstraction
│   │   │   ├── storage_provider.py      # Storage interface
│   │   │   ├── file_storage_provider.py  # File-based storage
│   │   │   └── __init__.py
│   │   ├── services/            # Business logic
│   │   │   └── image_steganography_service.py
│   │   ├── utils/               # Utilities (logging, exceptions)
│   │   ├── middleware/          # Custom middleware
│   │   └── core/                # Core application logic
│   ├── requirements.txt         # Python dependencies
│   └── .env.example             # Environment template
└── README.md                    # This file
```

## Tech Stack

### Frontend
- **React 18** - Modern React with hooks
- **Vite** - Fast build tool and dev server
- **Tailwind CSS** - Utility-first CSS framework
- **React Router** - Client-side routing
- **Lucide React** - Modern icon library
- **Framer Motion** - Animation library

### Backend
- **Python 3.8+** - Programming language
- **FastAPI** - Modern web framework
- **Uvicorn** - ASGI server
- **Cryptography** - Encryption library
- **Pydantic** - Data validation
- **Python-dotenv** - Environment variables
- **OpenCV** - Computer vision and image processing
- **Pillow** - Image processing library
- **NumPy** - Numerical computing
- **qrcode** - QR code generation
- **pyzbar** - QR code decoding

## Quick Start

### Prerequisites
- **Node.js** (v16 or higher)
- **Python** (v3.8 or higher)
- **npm** or **yarn**
- **pip**

### Backend Setup

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Create and activate virtual environment:**

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python -m venv venv
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Configure environment:**
```bash
cp .env.example .env
```

Generate a secure platform secret key:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Edit `.env` and replace `PLATFORM_SECRET_KEY` with the generated key.

5. **Start backend server:**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory:**
```bash
cd frontend
```

2. **Install dependencies:**
```bash
npm install
```

3. **Configure environment:**
```bash
cp .env.example .env
```

Edit `.env` and set `VITE_API_URL=http://localhost:8000`

4. **Start frontend server:**
```bash
npm run dev
```

Frontend will be available at `http://localhost:5173` (or another port if 5173 is in use)

**Note:** If port 5173 is already in use, Vite will automatically try the next available port (e.g., 5174). Check the terminal output for the actual URL.

### Verify Installation

1. Open `http://localhost:8000/api/docs` - API documentation (Swagger UI)
2. Open the frontend URL shown in the terminal (usually `http://localhost:5173`)
3. Test embedding a message in the Embed Message page

### Troubleshooting White Page Issue

If you see a white page when accessing the frontend:

1. **Check the terminal output** - Ensure the frontend server started successfully and shows a URL
2. **Check browser console** - Press F12 and look for JavaScript errors in the Console tab
3. **Verify backend is running** - Ensure the backend server is running on port 8000
4. **Clear browser cache** - Try hard refresh (Ctrl+Shift+R or Cmd+Shift+R)
5. **Check port conflicts** - If port 5173 is in use, use the port shown in the terminal output
6. **Restart frontend server** - Stop the server (Ctrl+C) and run `npm run dev` again

## Installation & Setup

### Prerequisites

- **Node.js** (v16 or higher)
- **Python** (v3.8 or higher)
- **npm** or **yarn**
- **pip**

### Step 1: Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

4. Install Python dependencies:
```bash
pip install -r requirements.txt
```

5. Create environment file:
```bash
cp .env.example .env
```

6. Generate a secure platform secret key:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

7. Edit `.env` file and replace `PLATFORM_SECRET_KEY` with the generated key:
```env
PLATFORM_SECRET_KEY=your_generated_64_character_hex_key_here
```

8. Start the backend server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The backend API will be available at `http://localhost:8000`

### Step 2: Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install Node.js dependencies:
```bash
npm install
```

3. Create environment file:
```bash
cp .env.example .env
```

4. Start the frontend development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

### Step 3: Verify Setup

1. Open `http://localhost:8000/api/docs` to see the API documentation
2. Open `http://localhost:5173` to see the frontend application
3. Test the embedding workflow in the Embed Message page

## Security Features

### Encryption
- **AES-256-GCM**: Military-grade authenticated encryption
- **Argon2id**: OWASP-recommended memory-hard key derivation (resistant to GPU/ASIC attacks)
- **Configurable Parameters**: Time cost, memory cost, parallelism from environment
- **Random salt generation**: Unique salt for each encryption
- **Random nonce generation**: Unique nonce for each GCM operation

### Steganography
- **Edge-Based LSB**: Data hidden in edge pixels using Canny edge detection
- **Platform Signature**: HMAC-SHA256 signature verifies file authenticity
- **Automatic PNG Conversion**: JPG/JPEG/HEIC converted to PNG for lossless processing
- **Image Quality Preservation**: Maintains resolution, transparency, and color profile

### Security Practices
- **Platform Verification**: Rejects files not created by this platform
- **Input validation**: All inputs validated
- **Error handling**: Comprehensive error handling
- **Logging**: Detailed logging for monitoring
- **CORS protection**: Configured CORS origins

## API Endpoints

### POST /api/crypto/encrypt
Encrypt a message using Argon2id key derivation and AES-256-GCM.

**Request:**
```json
{
  "message": "plaintext message",
  "password": "user password"
}
```

**Response:**
```json
{
  "success": true,
  "ciphertext": "base64_encoded_ciphertext",
  "salt": "base64_encoded_salt",
  "iv": "base64_encoded_iv",
  "algorithm": "AES-256-GCM",
  "kdf": "Argon2id"
}
```

### POST /api/crypto/decrypt
Decrypt a message using Argon2id key derivation and AES-256-GCM.

**Request:**
```json
{
  "ciphertext": "base64_encoded_ciphertext",
  "password": "user password",
  "salt": "base64_encoded_salt",
  "iv": "base64_encoded_iv"
}
```

**Response:**
```json
{
  "success": true,
  "message": "decrypted plaintext message"
}
```

### POST /api/embed/embed
Embed encrypted message into image.

**Request:** (multipart/form-data)
- `image`: Image file (PNG, JPG, JPEG, HEIC)
- `encryptedMessage`: Base64 encoded encrypted message
- `salt`: Base64 encoded salt
- `iv`: Base64 encoded IV
- `algorithm`: Encryption algorithm (default: AES-256-GCM)
- `kdf`: Key derivation function (default: Argon2id)

**Response:**
```json
{
  "success": true,
  "filename": "stego_image.png",
  "originalFormat": "PNG",
  "edgePixels": 15234,
  "capacity": 45702,
  "payloadSize": 1024,
  "processingTime": 0.234
}
```

### POST /api/embed/extract
Extract encrypted message from stego image.

**Request:** (multipart/form-data)
- `image`: Stego PNG file

**Response:**
```json
{
  "success": true,
  "encryptedData": "base64_encrypted_data",
  "salt": "base64_encoded_salt",
  "iv": "base64_encoded_iv",
  "algorithm": "AES-256-GCM",
  "kdf": "Argon2id",
  "platformVerified": true,
  "edgePixels": 15234,
  "processingTime": 0.189
}
```

### GET /api/embed/download/{filename}
Download stego image from server.

### GET /api/health
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "service": "SecureStego",
  "version": "1.0.0"
}
```

### POST /api/qr/create
Create a secure QR code for a message.

**Request:**
```json
{
  "message": "plaintext message",
  "password": "user password",
  "baseUrl": "http://localhost:3000"
}
```

**Response:**
```json
{
  "success": true,
  "qr_code": "base64_encoded_png_image",
  "message_id": "A73DF91E",
  "url": "http://localhost:3000/qr/A73DF91E"
}
```

### POST /api/qr/decode
Decode a QR code from an uploaded image.

**Request:**
```json
{
  "image_data": "base64_encoded_image"
}
```

**Response:**
```json
{
  "success": true,
  "message_id": "A73DF91E",
  "url": "http://localhost:3000/qr/A73DF91E"
}
```

### GET /api/qr/message/{message_id}
Get QR message metadata without decrypting.

**Response:**
```json
{
  "success": true,
  "id": "A73DF91E",
  "version": 1,
  "platform": "SecureStego",
  "type": "QR",
  "createdAt": "2024-01-01T00:00:00Z",
  "expiresAt": null
}
```

### POST /api/qr/decrypt
Decrypt a QR message using password.

**Request:**
```json
{
  "message_id": "A73DF91E",
  "password": "user password"
}
```

**Response:**
```json
{
  "success": true,
  "message": "decrypted plaintext message"
}
```

## Frontend Features

### Pages
- **Landing Page** (`/`): Hero section with feature overview and navigation to Embed/Extract/QR/About
- **Embed Message** (`/embed`): Multi-step embedding interface for hiding messages in images
- **Extract Message** (`/extract`): Multi-step extraction interface for revealing messages from images
- **QR Landing** (`/qr`): QR code feature overview and navigation
- **QR Embed** (`/qr/embed`): Generate secure QR codes for messages
- **QR Extract** (`/qr/extract`): Decrypt messages from uploaded QR codes
- **QR Access** (`/qr/:messageId`): Access page for scanned QR codes with password entry
- **About** (`/about`): Process flow, technical details, and technology stack information
- **404 Page** (`*`): Custom 404 page with navigation back to home

### UI Components
- **Glassmorphism**: Modern glass-like effects with backdrop blur
- **Dark Theme**: Cybersecurity-inspired design with slate/cyber color palette
- **Responsive**: Mobile, tablet, and desktop support
- **Animations**: Smooth transitions with Framer Motion
- **Accessibility**: Keyboard navigation and proper contrast ratios

### Frontend Architecture
- **React Router v6**: Client-side routing with proper route configuration
- **Error Boundary**: Catches JavaScript errors and displays fallback UI
- **Service Layer**: API service for backend communication
- **Context API**: Encryption context for state management
- **Component Hierarchy**: Clean separation between layout, common, and dashboard components

## Testing

### Test Embedding Workflow

1. Navigate to `http://localhost:5173/embed`
2. Upload an image (PNG, JPG, JPEG, or HEIC)
3. Enter a strong password
4. Type a secret message
5. Click "Encrypt & Hide Message"
6. Verify success message appears
7. Download the stego PNG

### Test Extraction Workflow

1. Navigate to `http://localhost:5173/extract`
2. Upload the stego PNG
3. Enter the same password used for embedding
4. Click "Extract Secret Message"
5. Verify the original message is displayed

### Test Platform Signature Verification

1. Try to extract from a PNG not created by SecureStego
2. Verify the system rejects the file with appropriate error message

### Test Wrong Password

1. Try to extract with wrong password
2. Verify decryption fails with appropriate error message

### Test QR Code Generation

1. Navigate to `http://localhost:5173/qr/embed`
2. Enter a strong password
3. Type a secret message
4. Click "Generate QR Code"
5. Verify QR code is displayed
6. Download the QR code PNG

### Test QR Code Decryption

1. Navigate to `http://localhost:5173/qr/extract`
2. Upload the QR code image
3. Click "Decode QR Code"
4. Enter the same password used for generation
5. Click "Decrypt Message"
6. Verify the original message is displayed

### Test QR Code Scan and Access

1. Generate a QR code using the QR Embed page
2. Scan the QR code with a phone camera or QR reader
3. The browser will open `http://localhost:3000/qr/{messageId}`
4. Verify the QR Access page loads
5. Enter the password used for generation
6. Click "Decrypt Message"
7. Verify the original message is displayed
8. Test error cases:
   - Scan with invalid message ID
   - Enter wrong password
   - Verify appropriate error messages are displayed

## Configuration

### Backend Environment Variables
Edit `backend/.env`:
```env
PLATFORM_SECRET_KEY=your_64_character_hex_key
APP_NAME=SecureStego
APP_VERSION=1.0.0
DEBUG=False
API_PREFIX=/api
CORS_ORIGINS_STR=http://localhost:5173,http://localhost:3000
ARGON2_TIME_COST=3
ARGON2_MEMORY_COST=65536
ARGON2_PARALLELISM=4
ARGON2_HASH_LEN=32
ARGON2_SALT_LEN=16
MAX_IMAGE_SIZE_MB=50
LOG_LEVEL=INFO
```

### Frontend Environment Variables
Edit `frontend/.env`:
```env
VITE_API_URL=http://localhost:8000
```

## Troubleshooting

### Backend Issues
- **ImportError**: Ensure virtual environment is activated
- **KeyError**: Check `.env` file exists and has correct values
- **CORS errors**: Verify `CORS_ORIGINS` includes frontend URL

### Frontend Issues
- **API connection failed**: Verify backend is running on port 8000
- **Build errors**: Clear node_modules and reinstall dependencies

### Steganography Issues
- **Insufficient capacity**: Try a larger image or shorter message
- **Platform signature verification failed**: Ensure file was created by SecureStego
- **Decryption failed**: Verify correct password was used

### QR Code Issues
- **QR decoding failed**: Ensure QR code was generated by SecureStego
- **Message not found**: Verify message ID is valid and message hasn't expired
- **Decryption failed**: Verify correct password was used
- **Invalid URL format**: Ensure QR code contains a valid SecureStego URL

## License

This project is developed as a Final Year Project.

## Development Team

This project demonstrates:
- Modern full-stack development with frontend/backend separation
- Security best practices (Argon2id, AES-256-GCM, HMAC-SHA256)
- Professional code architecture with clean, modular design
- Production-ready implementation with proper error handling and logging
- Advanced image processing with edge-based steganography
- Secure QR code generation and decryption with storage abstraction

## QR Code Module Architecture

### Overview
The Secure QR Code module provides an alternative method for sharing encrypted messages through QR codes. Unlike image steganography, QR codes contain only a secure URL pointing to encrypted data stored on the server.

### Key Features
- **URL-Only QR Codes**: QR codes contain only `http://domain/qr/{message_id}` - no sensitive data embedded
- **Server-Side Storage**: Encrypted payloads stored via abstracted storage layer
- **Platform Verification**: QR codes verified to originate from SecureStego
- **Dual Access Methods**: Scan with camera or upload QR image
- **Reused Cryptography**: Uses existing AES-256-GCM and Argon2id services

### Storage Abstraction Layer

The QR module implements a storage abstraction layer to facilitate future database migration:

**Interface**: `StorageProvider` (abstract base class)
- `store_message()` - Store encrypted message
- `retrieve_message()` - Retrieve encrypted message
- `message_exists()` - Check message existence
- `delete_message()` - Delete message
- `get_message_metadata()` - Get metadata without payload

**Current Implementation**: `FileStorageProvider`
- Stores each message as individual JSON file in `storage/messages/`
- File format mirrors future database schema
- Atomic file operations for reliability

**Future Implementation**: `PostgresStorageProvider`
- Replace file storage with PostgreSQL database
- No changes required to controllers or services
- Simply swap the storage provider implementation

### Storage Format

Each message is stored as JSON with the following structure:

```json
{
  "id": "A73DF91E",
  "version": 1,
  "platform": "SecureStego",
  "type": "QR",
  "encryptedPayload": "base64_encoded_encrypted_data",
  "salt": "base64_encoded_salt",
  "iv": "base64_encoded_iv",
  "tag": "base64_encoded_auth_tag",
  "createdAt": "2024-01-01T00:00:00Z",
  "expiresAt": null
}
```

This structure is designed to map directly to a PostgreSQL table schema.

### Migrating to PostgreSQL

To replace file storage with PostgreSQL:

1. **Create PostgreSQL table** matching the storage format:
```sql
CREATE TABLE qr_messages (
    id VARCHAR(8) PRIMARY KEY,
    version INTEGER NOT NULL,
    platform VARCHAR(50) NOT NULL,
    type VARCHAR(20) NOT NULL,
    encrypted_payload TEXT NOT NULL,
    salt TEXT NOT NULL,
    iv TEXT NOT NULL,
    tag TEXT NOT NULL,
    created_at TIMESTAMP NOT NULL,
    expires_at TIMESTAMP
);
```

2. **Implement PostgresStorageProvider**:
```python
class PostgresStorageProvider(StorageProvider):
    def __init__(self, connection_string: str):
        self.connection = psycopg2.connect(connection_string)
    
    def store_message(self, message_id, encrypted_payload, salt, iv, tag, expires_at):
        # INSERT into qr_messages table
        pass
    
    def retrieve_message(self, message_id):
        # SELECT from qr_messages table
        pass
    
    # Implement other methods...
```

3. **Update dependency injection**:
```python
# In qr_service.py or main.py
from app.storage.postgres_storage_provider import PostgresStorageProvider

qr_service = QRService(
    storage_provider=PostgresStorageProvider(DATABASE_URL)
)
```

**No changes required to**:
- QR service logic
- API endpoints
- Frontend code
- Cryptographic services

### QR Security Model

**What QR Codes Contain**:
- Only: `http://domain/qr/{message_id}`
- No: plaintext message, password, encrypted payload

**What is Stored on Server**:
- Encrypted payload (AES-256-GCM)
- Salt (for Argon2id KDF)
- IV (for AES-GCM)
- Metadata (platform, version, timestamps)

**Platform Verification**:
- QR metadata includes HMAC-SHA256 signature
- Verifies QR code originated from SecureStego
- Rejects QR codes from other generators

### QR Workflow Comparison

**Method 1: Camera Scan (Direct Access)**
1. User scans QR code with phone camera
2. Browser opens `http://domain/qr/{messageId}`
3. Frontend extracts messageId from URL
4. Frontend requests message metadata from backend (`GET /api/qr/message/{messageId}`)
5. Backend verifies:
   - Message exists
   - Platform = SecureStego
   - Type = QR
   - Record is valid
6. Frontend displays password entry page
7. User enters password
8. Frontend sends decrypt request (`POST /api/qr/decrypt`)
9. Backend loads encrypted payload from FileStorageProvider
10. Backend decrypts using existing AES-256-GCM and Argon2id services
11. Backend returns plaintext message
12. Frontend displays decrypted message

**Method 2: Upload QR Image**
1. User uploads QR image to website (`/qr/extract`)
2. Backend decodes QR code from image
3. Backend extracts message ID from URL
4. Backend verifies platform signature
5. Frontend displays password entry page
6. User enters password
7. Backend decrypts message
8. Frontend displays decrypted message

Both methods execute the same backend decryption workflow after message ID extraction.

### QR Access Page

The QR Access page (`/qr/:messageId`) provides a secure interface for accessing messages from scanned QR codes.

**Features**:
- Automatic message ID extraction from URL
- Platform verification before password entry
- Clean password-only interface
- Graceful error handling for all scenarios
- Responsive design for mobile and desktop

**Error Handling**:
- **Message not found**: "This secure message does not exist."
- **Wrong password**: "Incorrect password."
- **Corrupted record**: "This message is corrupted."
- **Unsupported QR**: "This QR Code was not generated by SecureStego."
- **Expired message**: "This secure message has expired." (future support)

**Security**:
- Frontend never receives salt, IV, or encrypted payload
- All cryptographic operations performed on backend
- Password sent only to backend for decryption
- Platform verification prevents unauthorized QR codes

### QR Module Folder Structure

```
backend/app/qr/
├── __init__.py              # Module initialization
├── qr_service.py            # Business logic coordinator
├── qr_generator.py          # QR code generation
├── qr_decoder.py            # QR code decoding
└── qr_metadata.py           # Platform verification

backend/app/storage/
├── __init__.py              # Module initialization
├── storage_provider.py      # Abstract interface
└── file_storage_provider.py # File-based implementation
```

## Future Roadmap

### Completed Features
- ✅ Advanced Image Steganography with edge-based LSB
- ✅ AES-256-GCM encryption with Argon2id KDF
- ✅ Platform signature verification
- ✅ Secure QR code generation and decryption
- ✅ Storage abstraction layer for database migration

### Potential Enhancements
- **PostgreSQL Migration**: Replace file storage with PostgreSQL database
- **Message Expiration**: Implement time-based message expiration
- **QR Code Customization**: Add QR code styling options
- **Batch QR Generation**: Generate multiple QR codes at once
- **QR Code Analytics**: Track QR code scans (optional, privacy-focused)
- **Mobile App**: Native mobile app for QR scanning
- **Hybrid Steganography**: Combine image steganography with QR codes
- **Video/Audio QR**: Extend QR support to video and audio messages
