# Unit Tests for Auth Services
# Test JWT and Password services with mocking

import pytest
from unittest.mock import patch, MagicMock
from datetime import datetime, timedelta
from decimal import Decimal

from src.auth.application.services.jwt_service import JWTService, JWTConfig
from src.auth.application.services.password_service import PasswordService, PasswordConfig
from src.auth.domain.value_objects import JWTToken, RefreshToken, HashedPassword
from src.auth.domain.errors import (
    InvalidTokenError, TokenExpiredError, InvalidPasswordError, PasswordTooWeakError
)


@pytest.mark.unit
@pytest.mark.auth
class TestJWTService:
    """Test JWT Service"""
    
    @pytest.fixture
    def jwt_config(self):
        return JWTConfig(
            secret_key="test-secret-key-for-testing-only",
            algorithm="HS256",
            access_token_expire_minutes=15,
            refresh_token_expire_days=7,
            issuer="test-api",
            audience="test-users"
        )
    
    @pytest.fixture
    def jwt_service(self, jwt_config):
        return JWTService(jwt_config)
    
    def test_create_access_token(self, jwt_service):
        """Test access token creation"""
        # Act
        token = jwt_service.create_access_token(
            user_id=1,
            email="test@example.com"
        )
        
        # Assert
        assert isinstance(token, JWTToken)
        assert token.value is not None
        assert len(token.value.split('.')) == 3  # JWT has 3 parts
    
    def test_create_refresh_token(self, jwt_service):
        """Test refresh token creation"""
        # Act
        token = jwt_service.create_refresh_token(
            user_id=1,
            email="test@example.com"
        )
        
        # Assert
        assert isinstance(token, RefreshToken)
        assert token.value is not None
        assert len(token.value.split('.')) == 3  # JWT has 3 parts
    
    def test_create_token_pair(self, jwt_service):
        """Test token pair creation"""
        # Act
        token_pair = jwt_service.create_token_pair(
            user_id=1,
            email="test@example.com"
        )
        
        # Assert
        assert token_pair.access_token is not None
        assert token_pair.refresh_token is not None
        assert token_pair.token_type == "Bearer"
        assert token_pair.access_expires_at > datetime.utcnow()
        assert token_pair.refresh_expires_at > token_pair.access_expires_at
    
    def test_verify_access_token_success(self, jwt_service):
        """Test successful access token verification"""
        # Arrange
        token = jwt_service.create_access_token(
            user_id=1,
            email="test@example.com"
        )
        
        # Act
        claims = jwt_service.verify_access_token(token.value)
        
        # Assert
        assert claims.user_id == 1
        assert claims.email == "test@example.com"
        assert claims.token_type == "access"
        assert claims.jti is not None
        assert not claims.is_expired()
    
    def test_verify_refresh_token_success(self, jwt_service):
        """Test successful refresh token verification"""
        # Arrange
        token = jwt_service.create_refresh_token(
            user_id=1,
            email="test@example.com"
        )
        
        # Act
        claims = jwt_service.verify_refresh_token(token.value)
        
        # Assert
        assert claims.user_id == 1
        assert claims.email == "test@example.com"
        assert claims.token_type == "refresh"
        assert claims.jti is not None
        assert not claims.is_expired()
    
    def test_verify_token_invalid_format(self, jwt_service):
        """Test token verification with invalid format"""
        # Act & Assert
        with pytest.raises(InvalidTokenError):
            jwt_service.verify_token("invalid-token")
    
    def test_verify_token_expired(self, jwt_service):
        """Test token verification with expired token"""
        # Arrange
        # Create a token with very short expiration
        config = JWTConfig(
            secret_key="test-secret-key",
            access_token_expire_minutes=0,  # Expires immediately
            issuer="test-api",
            audience="test-users"
        )
        service = JWTService(config)
        token = service.create_access_token(user_id=1, email="test@example.com")
        
        # Wait a bit to ensure expiration
        import time
        time.sleep(0.1)
        
        # Act & Assert
        with pytest.raises(TokenExpiredError):
            service.verify_access_token(token.value)
    
    def test_verify_access_token_wrong_type(self, jwt_service):
        """Test access token verification with refresh token"""
        # Arrange
        refresh_token = jwt_service.create_refresh_token(
            user_id=1,
            email="test@example.com"
        )
        
        # Act & Assert
        with pytest.raises(InvalidTokenError):
            jwt_service.verify_access_token(refresh_token.value)
    
    def test_verify_refresh_token_wrong_type(self, jwt_service):
        """Test refresh token verification with access token"""
        # Arrange
        access_token = jwt_service.create_access_token(
            user_id=1,
            email="test@example.com"
        )
        
        # Act & Assert
        with pytest.raises(InvalidTokenError):
            jwt_service.verify_refresh_token(access_token.value)
    
    def test_extract_user_id(self, jwt_service):
        """Test user ID extraction from token"""
        # Arrange
        token = jwt_service.create_access_token(
            user_id=123,
            email="test@example.com"
        )
        
        # Act
        user_id = jwt_service.extract_user_id(token.value)
        
        # Assert
        assert user_id == 123
    
    def test_extract_token_type(self, jwt_service):
        """Test token type extraction"""
        # Arrange
        access_token = jwt_service.create_access_token(
            user_id=1,
            email="test@example.com"
        )
        
        # Act
        token_type = jwt_service.extract_token_type(access_token.value)
        
        # Assert
        assert token_type == "access"
    
    def test_is_token_expired(self, jwt_service):
        """Test token expiration check"""
        # Arrange
        token = jwt_service.create_access_token(
            user_id=1,
            email="test@example.com"
        )
        
        # Act
        is_expired = jwt_service.is_token_expired(token.value)
        
        # Assert
        assert is_expired is False
    
    def test_get_token_expiry(self, jwt_service):
        """Test token expiry time extraction"""
        # Arrange
        token = jwt_service.create_access_token(
            user_id=1,
            email="test@example.com"
        )
        
        # Act
        expiry = jwt_service.get_token_expiry(token.value)
        
        # Assert
        assert expiry is not None
        assert expiry > datetime.utcnow()
    
    def test_create_anonymous_token(self, jwt_service):
        """Test anonymous token creation"""
        # Act
        token = jwt_service.create_anonymous_token()
        
        # Assert
        assert isinstance(token, JWTToken)
        assert token.value is not None
        
        # Verify it's an anonymous token
        claims = jwt_service.verify_token(token.value)
        assert claims.user_id == "anonymous"
        assert claims.email == "anonymous@example.com"
    
    def test_create_service_token(self, jwt_service):
        """Test service token creation"""
        # Act
        token = jwt_service.create_service_token("payment-service")
        
        # Assert
        assert isinstance(token, JWTToken)
        assert token.value is not None
        
        # Verify it's a service token
        claims = jwt_service.verify_token(token.value)
        assert claims.user_id == "service:payment-service"
        assert claims.email == "payment-service@service.internal"


@pytest.mark.unit
@pytest.mark.auth
class TestPasswordService:
    """Test Password Service"""
    
    @pytest.fixture
    def password_config(self):
        return PasswordConfig(
            min_length=8,
            max_length=128,
            require_uppercase=True,
            require_lowercase=True,
            require_digits=True,
            require_special_chars=True,
            special_chars="!@#$%^&*(),.?\":{}|<>",
            bcrypt_rounds=4  # Lower rounds for faster testing
        )
    
    @pytest.fixture
    def password_service(self, password_config):
        return PasswordService(password_config)
    
    def test_hash_password_success(self, password_service):
        """Test successful password hashing"""
        # Arrange
        password = "TestPassword123!"
        
        # Act
        hashed = password_service.hash_password(password)
        
        # Assert
        assert isinstance(hashed, HashedPassword)
        assert hashed.value is not None
        assert hashed.value.startswith('$2b$')
        assert len(hashed.value) > 50  # Bcrypt hashes are long
    
    def test_verify_password_success(self, password_service):
        """Test successful password verification"""
        # Arrange
        password = "TestPassword123!"
        hashed = password_service.hash_password(password)
        
        # Act
        is_valid = password_service.verify_password(password, hashed)
        
        # Assert
        assert is_valid is True
    
    def test_verify_password_wrong_password(self, password_service):
        """Test password verification with wrong password"""
        # Arrange
        password = "TestPassword123!"
        wrong_password = "WrongPassword123!"
        hashed = password_service.hash_password(password)
        
        # Act
        is_valid = password_service.verify_password(wrong_password, hashed)
        
        # Assert
        assert is_valid is False
    
    def test_verify_password_secure(self, password_service):
        """Test secure password verification"""
        # Arrange
        password = "TestPassword123!"
        hashed = password_service.hash_password(password)
        
        # Act
        is_valid = password_service.verify_password_secure(password, hashed)
        
        # Assert
        assert is_valid is True
    
    def test_hash_password_too_short(self, password_service):
        """Test password hashing with too short password"""
        # Arrange
        password = "Short1!"  # Too short
        
        # Act & Assert
        with pytest.raises(PasswordTooWeakError):
            password_service.hash_password(password)
    
    def test_hash_password_no_uppercase(self, password_service):
        """Test password hashing without uppercase letter"""
        # Arrange
        password = "testpassword123!"  # No uppercase
        
        # Act & Assert
        with pytest.raises(PasswordTooWeakError):
            password_service.hash_password(password)
    
    def test_hash_password_no_lowercase(self, password_service):
        """Test password hashing without lowercase letter"""
        # Arrange
        password = "TESTPASSWORD123!"  # No lowercase
        
        # Act & Assert
        with pytest.raises(PasswordTooWeakError):
            password_service.hash_password(password)
    
    def test_hash_password_no_digits(self, password_service):
        """Test password hashing without digits"""
        # Arrange
        password = "TestPassword!"  # No digits
        
        # Act & Assert
        with pytest.raises(PasswordTooWeakError):
            password_service.hash_password(password)
    
    def test_hash_password_no_special_chars(self, password_service):
        """Test password hashing without special characters"""
        # Arrange
        password = "TestPassword123"  # No special chars
        
        # Act & Assert
        with pytest.raises(PasswordTooWeakError):
            password_service.hash_password(password)
    
    def test_generate_secure_password(self, password_service):
        """Test secure password generation"""
        # Act
        password = password_service.generate_secure_password(length=16)
        
        # Assert
        assert len(password) == 16
        assert any(c.isupper() for c in password)
        assert any(c.islower() for c in password)
        assert any(c.isdigit() for c in password)
        assert any(c in password_service.config.special_chars for c in password)
    
    def test_generate_password_reset_token(self, password_service):
        """Test password reset token generation"""
        # Act
        token = password_service.generate_password_reset_token()
        
        # Assert
        assert token is not None
        assert len(token) > 20  # Should be a long secure token
    
    def test_generate_verification_code(self, password_service):
        """Test verification code generation"""
        # Act
        code = password_service.generate_verification_code(length=6)
        
        # Assert
        assert len(code) == 6
        assert code.isdigit()
    
    def test_get_password_strength_score(self, password_service):
        """Test password strength scoring"""
        # Test cases
        test_cases = [
            ("weak", 20),  # Very weak
            ("Weak123!", 60),  # Medium
            ("StrongPassword123!", 90),  # Strong
            ("VeryStrongPassword123!@#", 100)  # Very strong
        ]
        
        for password, expected_min_score in test_cases:
            score = password_service.get_password_strength_score(password)
            assert score >= expected_min_score
    
    def test_get_password_strength_level(self, password_service):
        """Test password strength level"""
        # Test cases
        test_cases = [
            ("weak", "Very Weak"),
            ("Weak123!", "Medium"),
            ("StrongPassword123!", "Strong"),
            ("VeryStrongPassword123!@#", "Very Strong")
        ]
        
        for password, expected_level in test_cases:
            level = password_service.get_password_strength_level(password)
            assert level == expected_level
    
    def test_needs_rehash(self, password_service):
        """Test password rehashing check"""
        # Arrange
        old_config = PasswordConfig(bcrypt_rounds=4)
        old_service = PasswordService(old_config)
        password = "TestPassword123!"
        old_hashed = old_service.hash_password(password)
        
        # Act
        needs_rehash = password_service.needs_rehash(old_hashed)
        
        # Assert
        assert needs_rehash is True
    
    def test_check_password_breach(self, password_service):
        """Test password breach checking"""
        # Test common passwords
        common_passwords = ["password", "123456", "qwerty"]
        for pwd in common_passwords:
            assert password_service.check_password_breach(pwd) is True
        
        # Test secure passwords
        secure_passwords = ["SecurePassword123!", "MySecretPass456@"]
        for pwd in secure_passwords:
            assert password_service.check_password_breach(pwd) is False
