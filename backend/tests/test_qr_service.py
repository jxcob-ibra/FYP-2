"""
Tests for QR Service

This module tests the QR service functionality including:
- QR code creation
- QR message decryption
- QR code decoding from images
- Message metadata retrieval
"""

import pytest
import base64
from io import BytesIO
from PIL import Image
from app.qr.qr_service import QRService
from app.storage.file_storage_provider import FileStorageProvider
from app.qr.qr_generator import qr_generator
from app.qr.qr_decoder import qr_decoder


class TestQRService:
    """Test suite for QR service operations."""
    
    @pytest.fixture
    def qr_service(self):
        """Create a QR service instance for testing."""
        return QRService()
    
    @pytest.fixture
    def sample_message(self):
        """Sample message for testing."""
        return "This is a secret message for QR code testing."
    
    @pytest.fixture
    def sample_password(self):
        """Sample password for testing."""
        return "SecurePassword123!"
    
    @pytest.fixture
    def sample_base_url(self):
        """Sample base URL for testing."""
        return "http://localhost:3000"
    
    def test_create_secure_qr_success(self, qr_service, sample_message, sample_password, sample_base_url):
        """Test successful QR code creation."""
        result = qr_service.create_secure_qr(
            message=sample_message,
            password=sample_password,
            base_url=sample_base_url
        )
        
        assert result is not None
        assert 'qr_code' in result
        assert 'message_id' in result
        assert 'url' in result
        assert len(result['message_id']) == 8  # 8-character hex
        assert sample_base_url in result['url']
        assert result['message_id'] in result['url']
        
        # Verify QR code is valid base64
        qr_bytes = base64.b64decode(result['qr_code'])
        assert len(qr_bytes) > 0
    
    def test_create_secure_qr_empty_message(self, qr_service, sample_password, sample_base_url):
        """Test QR creation with empty message."""
        with pytest.raises(ValueError):
            qr_service.create_secure_qr(
                message="",
                password=sample_password,
                base_url=sample_base_url
            )
    
    def test_create_secure_qr_empty_password(self, qr_service, sample_message, sample_base_url):
        """Test QR creation with empty password."""
        with pytest.raises(ValueError):
            qr_service.create_secure_qr(
                message=sample_message,
                password="",
                base_url=sample_base_url
            )
    
    def test_decrypt_qr_message_success(self, qr_service, sample_message, sample_password, sample_base_url):
        """Test successful QR message decryption."""
        # First create a QR code
        create_result = qr_service.create_secure_qr(
            message=sample_message,
            password=sample_password,
            base_url=sample_base_url
        )
        
        message_id = create_result['message_id']
        
        # Then decrypt it
        decrypt_result = qr_service.decrypt_qr_message(
            message_id=message_id,
            password=sample_password
        )
        
        assert decrypt_result is not None
        assert decrypt_result['success'] is True
        assert decrypt_result['message'] == sample_message
    
    def test_decrypt_qr_message_wrong_password(self, qr_service, sample_message, sample_password, sample_base_url):
        """Test QR decryption with wrong password."""
        # First create a QR code
        create_result = qr_service.create_secure_qr(
            message=sample_message,
            password=sample_password,
            base_url=sample_base_url
        )
        
        message_id = create_result['message_id']
        
        # Try to decrypt with wrong password
        with pytest.raises(ValueError):
            qr_service.decrypt_qr_message(
                message_id=message_id,
                password="WrongPassword123!"
            )
    
    def test_decrypt_qr_message_not_found(self, qr_service, sample_password):
        """Test QR decryption with non-existent message ID."""
        with pytest.raises(ValueError):
            qr_service.decrypt_qr_message(
                message_id="NONEXIST",
                password=sample_password
            )
    
    def test_get_qr_metadata_success(self, qr_service, sample_message, sample_password, sample_base_url):
        """Test successful QR metadata retrieval."""
        # First create a QR code
        create_result = qr_service.create_secure_qr(
            message=sample_message,
            password=sample_password,
            base_url=sample_base_url
        )
        
        message_id = create_result['message_id']
        
        # Get metadata
        metadata = qr_service.get_qr_metadata(message_id)
        
        assert metadata is not None
        assert metadata['id'] == message_id
        assert metadata['version'] == 1
        assert metadata['platform'] == 'SecureStego'
        assert metadata['type'] == 'QR'
        assert 'createdAt' in metadata
        assert 'encryptedPayload' not in metadata  # Should not contain sensitive data
    
    def test_get_qr_metadata_not_found(self, qr_service):
        """Test QR metadata retrieval with non-existent message ID."""
        metadata = qr_service.get_qr_metadata("NONEXIST")
        assert metadata is None
    
    def test_verify_qr_message_exists(self, qr_service, sample_message, sample_password, sample_base_url):
        """Test QR message existence check."""
        # First create a QR code
        create_result = qr_service.create_secure_qr(
            message=sample_message,
            password=sample_password,
            base_url=sample_base_url
        )
        
        message_id = create_result['message_id']
        
        # Check existence
        exists = qr_service.verify_qr_message_exists(message_id)
        assert exists is True
        
        # Check non-existent message
        non_existent = qr_service.verify_qr_message_exists("NONEXIST")
        assert non_existent is False


class TestQRGenerator:
    """Test suite for QR generator."""
    
    def test_generate_qr_code_success(self):
        """Test successful QR code generation."""
        url = "http://localhost:3000/qr/A73DF91E"
        qr_bytes = qr_generator.generate_qr_code(url)
        
        assert qr_bytes is not None
        assert len(qr_bytes) > 0
        
        # Verify it's a valid PNG
        try:
            img = Image.open(BytesIO(qr_bytes))
            assert img.format == 'PNG'
        except Exception:
            pytest.fail("Generated QR code is not a valid PNG image")
    
    def test_generate_qr_code_empty_url(self):
        """Test QR generation with empty URL."""
        with pytest.raises(ValueError):
            qr_generator.generate_qr_code("")
    
    def test_generate_qr_url_success(self):
        """Test successful QR URL generation."""
        base_url = "http://localhost:3000"
        message_id = "A73DF91E"
        
        url = qr_generator.generate_qr_url(base_url, message_id)
        
        assert url == f"{base_url}/qr/{message_id}"
    
    def test_generate_qr_url_empty_base(self):
        """Test QR URL generation with empty base URL."""
        with pytest.raises(ValueError):
            qr_generator.generate_qr_url("", "A73DF91E")
    
    def test_generate_qr_url_empty_message_id(self):
        """Test QR URL generation with empty message ID."""
        with pytest.raises(ValueError):
            qr_generator.generate_qr_url("http://localhost:3000", "")


class TestQRDecoder:
    """Test suite for QR decoder."""
    
    def test_validate_qr_url_valid(self):
        """Test validation of valid QR URL."""
        valid_url = "http://localhost:3000/qr/A73DF91E"
        assert qr_decoder.validate_qr_url(valid_url) is True
    
    def test_validate_qr_url_invalid(self):
        """Test validation of invalid QR URL."""
        invalid_urls = [
            "http://example.com/other/A73DF91E",
            "http://localhost:3000/qr/",
            "not-a-url",
            "http://localhost:3000/qr/invalid",
        ]
        
        for url in invalid_urls:
            assert qr_decoder.validate_qr_url(url) is False
    
    def test_extract_message_id_valid_url(self):
        """Test message ID extraction from valid URL."""
        url = "http://localhost:3000/qr/A73DF91E"
        message_id = qr_decoder.extract_message_id_from_url(url)
        
        assert message_id == "A73DF91E"
    
    def test_extract_message_id_invalid_url(self):
        """Test message ID extraction from invalid URL."""
        url = "http://example.com/other/A73DF91E"
        message_id = qr_decoder.extract_message_id_from_url(url)
        
        assert message_id is None


class TestFileStorageProvider:
    """Test suite for file storage provider."""
    
    @pytest.fixture
    def storage_provider(self, tmp_path):
        """Create a storage provider with temporary directory."""
        return FileStorageProvider(base_path=str(tmp_path))
    
    @pytest.fixture
    def sample_encrypted_data(self):
        """Sample encrypted data for testing."""
        return base64.b64encode(b"encrypted_message_data").decode('utf-8')
    
    @pytest.fixture
    def sample_salt(self):
        """Sample salt for testing."""
        return base64.b64encode(b"salt_data_16bytes").decode('utf-8')
    
    @pytest.fixture
    def sample_iv(self):
        """Sample IV for testing."""
        return base64.b64encode(b"iv_data_12byt").decode('utf-8')
    
    @pytest.fixture
    def sample_tag(self):
        """Sample tag for testing."""
        return base64.b64encode(b"tag_data_16bytes").decode('utf-8')
    
    def test_store_message_success(self, storage_provider, sample_encrypted_data, sample_salt, sample_iv, sample_tag):
        """Test successful message storage."""
        message_id = "TEST1234"
        
        result = storage_provider.store_message(
            message_id=message_id,
            encrypted_payload=sample_encrypted_data,
            salt=sample_salt,
            iv=sample_iv,
            tag=sample_tag
        )
        
        assert result is not None
        assert result['id'] == message_id
        assert result['version'] == 1
        assert result['platform'] == 'SecureStego'
        assert result['type'] == 'QR'
    
    def test_store_message_duplicate(self, storage_provider, sample_encrypted_data, sample_salt, sample_iv, sample_tag):
        """Test storing duplicate message ID."""
        message_id = "TEST1234"
        
        # Store first message
        storage_provider.store_message(
            message_id=message_id,
            encrypted_payload=sample_encrypted_data,
            salt=sample_salt,
            iv=sample_iv,
            tag=sample_tag
        )
        
        # Try to store duplicate
        with pytest.raises(Exception):  # StorageError
            storage_provider.store_message(
                message_id=message_id,
                encrypted_payload=sample_encrypted_data,
                salt=sample_salt,
                iv=sample_iv,
                tag=sample_tag
            )
    
    def test_retrieve_message_success(self, storage_provider, sample_encrypted_data, sample_salt, sample_iv, sample_tag):
        """Test successful message retrieval."""
        message_id = "TEST1234"
        
        # Store message
        storage_provider.store_message(
            message_id=message_id,
            encrypted_payload=sample_encrypted_data,
            salt=sample_salt,
            iv=sample_iv,
            tag=sample_tag
        )
        
        # Retrieve message
        retrieved = storage_provider.retrieve_message(message_id)
        
        assert retrieved is not None
        assert retrieved['id'] == message_id
        assert retrieved['encryptedPayload'] == sample_encrypted_data
        assert retrieved['salt'] == sample_salt
        assert retrieved['iv'] == sample_iv
    
    def test_retrieve_message_not_found(self, storage_provider):
        """Test retrieving non-existent message."""
        retrieved = storage_provider.retrieve_message("NONEXIST")
        assert retrieved is None
    
    def test_message_exists_true(self, storage_provider, sample_encrypted_data, sample_salt, sample_iv, sample_tag):
        """Test message existence check for existing message."""
        message_id = "TEST1234"
        
        # Store message
        storage_provider.store_message(
            message_id=message_id,
            encrypted_payload=sample_encrypted_data,
            salt=sample_salt,
            iv=sample_iv,
            tag=sample_tag
        )
        
        # Check existence
        exists = storage_provider.message_exists(message_id)
        assert exists is True
    
    def test_message_exists_false(self, storage_provider):
        """Test message existence check for non-existent message."""
        exists = storage_provider.message_exists("NONEXIST")
        assert exists is False
    
    def test_delete_message_success(self, storage_provider, sample_encrypted_data, sample_salt, sample_iv, sample_tag):
        """Test successful message deletion."""
        message_id = "TEST1234"
        
        # Store message
        storage_provider.store_message(
            message_id=message_id,
            encrypted_payload=sample_encrypted_data,
            salt=sample_salt,
            iv=sample_iv,
            tag=sample_tag
        )
        
        # Delete message
        deleted = storage_provider.delete_message(message_id)
        assert deleted is True
        
        # Verify it's gone
        exists = storage_provider.message_exists(message_id)
        assert exists is False
    
    def test_delete_message_not_found(self, storage_provider):
        """Test deleting non-existent message."""
        deleted = storage_provider.delete_message("NONEXIST")
        assert deleted is False
    
    def test_get_message_metadata_success(self, storage_provider, sample_encrypted_data, sample_salt, sample_iv, sample_tag):
        """Test successful metadata retrieval."""
        message_id = "TEST1234"
        
        # Store message
        storage_provider.store_message(
            message_id=message_id,
            encrypted_payload=sample_encrypted_data,
            salt=sample_salt,
            iv=sample_iv,
            tag=sample_tag
        )
        
        # Get metadata
        metadata = storage_provider.get_message_metadata(message_id)
        
        assert metadata is not None
        assert metadata['id'] == message_id
        assert 'encryptedPayload' not in metadata  # Should not contain sensitive data
    
    def test_generate_message_id(self, storage_provider):
        """Test message ID generation."""
        message_id = storage_provider.generate_message_id()
        
        assert message_id is not None
        assert len(message_id) == 8
        assert message_id.isalnum()
        assert message_id.isupper()
