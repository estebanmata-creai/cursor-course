# Test Configuration and Fixtures
# Global test configuration and shared fixtures

import asyncio
import os
import pytest
import tempfile
from typing import AsyncGenerator, Generator
from unittest.mock import AsyncMock, MagicMock
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.pool import StaticPool

# Set test environment
os.environ["TESTING"] = "true"
os.environ["DATABASE_URL"] = "postgresql+asyncpg://ecommerce_test_user:ecommerce_test_password@localhost:5432/ecommerce_test"

from src.products.infrastructure.models import Base as ProductsBase
from src.users.infrastructure.models import Base as UsersBase
from src.auth.application.services import JWTService, PasswordService
from src.auth.application.config import JWTConfig, PasswordConfig


@pytest.fixture(scope="session")
def event_loop() -> Generator[asyncio.AbstractEventLoop, None, None]:
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session")
async def test_engine():
    """Create test database engine."""
    engine = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        echo=False,
        poolclass=StaticPool,
        connect_args={"check_same_thread": False}
    )
    
    # Create all tables
    async with engine.begin() as conn:
        await conn.run_sync(ProductsBase.metadata.create_all)
        await conn.run_sync(UsersBase.metadata.create_all)
    
    yield engine
    
    # Clean up
    await engine.dispose()


@pytest.fixture
async def test_session(test_engine) -> AsyncGenerator[AsyncSession, None]:
    """Create test database session."""
    async_session = async_sessionmaker(
        test_engine,
        class_=AsyncSession,
        expire_on_commit=False
    )
    
    async with async_session() as session:
        yield session
        await session.rollback()


@pytest.fixture
def jwt_config() -> JWTConfig:
    """Create JWT configuration for testing."""
    return JWTConfig(
        secret_key="test-secret-key-for-testing-only",
        algorithm="HS256",
        access_token_expire_minutes=15,
        refresh_token_expire_days=7,
        issuer="test-api",
        audience="test-users"
    )


@pytest.fixture
def password_config() -> PasswordConfig:
    """Create password configuration for testing."""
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
def jwt_service(jwt_config) -> JWTService:
    """Create JWT service for testing."""
    return JWTService(jwt_config)


@pytest.fixture
def password_service(password_config) -> PasswordService:
    """Create password service for testing."""
    return PasswordService(password_config)


@pytest.fixture
def mock_uow():
    """Create mock Unit of Work."""
    uow = AsyncMock()
    uow.__aenter__ = AsyncMock(return_value=uow)
    uow.__aexit__ = AsyncMock(return_value=None)
    uow.commit = AsyncMock()
    uow.rollback = AsyncMock()
    return uow


@pytest.fixture
def mock_products_repository():
    """Create mock products repository."""
    return AsyncMock()


@pytest.fixture
def mock_users_repository():
    """Create mock users repository."""
    return AsyncMock()


@pytest.fixture
def mock_auth_context():
    """Create mock authentication context."""
    return {
        "user_id": 1,
        "email": "test@example.com",
        "token_type": "access",
        "jti": "test-jti",
        "expires_at": "2024-12-31T23:59:59",
        "issued_at": "2024-01-01T00:00:00",
        "is_authenticated": True
    }


@pytest.fixture
def sample_product_data():
    """Sample product data for testing."""
    return {
        "name": "Test Product",
        "price": 99.99,
        "currency": "USD",
        "stock": 10,
        "min_stock": 5,
        "max_stock": 100,
        "category": "Electronics",
        "category_slug": "electronics",
        "sku": "TEST-001",
        "description": "Test product description",
        "is_active": True,
        "is_featured": False
    }


@pytest.fixture
def sample_user_data():
    """Sample user data for testing."""
    return {
        "email": "test@example.com",
        "first_name": "John",
        "last_name": "Doe",
        "phone_number": "+1234567890",
        "role": "customer",
        "status": "active",
        "address": {
            "street": "123 Main St",
            "city": "New York",
            "state": "NY",
            "postal_code": "10001",
            "country": "US"
        },
        "preferences": {
            "email_notifications": True,
            "sms_notifications": False,
            "marketing_emails": False,
            "language": "en",
            "timezone": "UTC",
            "currency": "USD"
        },
        "is_verified": True
    }


@pytest.fixture
def sample_jwt_token(jwt_service):
    """Create sample JWT token for testing."""
    return jwt_service.create_access_token(
        user_id=1,
        email="test@example.com"
    )


@pytest.fixture
def sample_hashed_password(password_service):
    """Create sample hashed password for testing."""
    return password_service.hash_password("TestPassword123!")


# Test data factories
@pytest.fixture
def product_factory():
    """Factory for creating test products."""
    def _create_product(**kwargs):
        defaults = {
            "name": "Test Product",
            "price": 99.99,
            "currency": "USD",
            "stock": 10,
            "min_stock": 5,
            "max_stock": 100,
            "category": "Electronics",
            "category_slug": "electronics",
            "sku": "TEST-001",
            "description": "Test product description",
            "is_active": True,
            "is_featured": False
        }
        defaults.update(kwargs)
        return defaults
    return _create_product


@pytest.fixture
def user_factory():
    """Factory for creating test users."""
    def _create_user(**kwargs):
        defaults = {
            "email": "test@example.com",
            "first_name": "John",
            "last_name": "Doe",
            "phone_number": "+1234567890",
            "role": "customer",
            "status": "active",
            "is_verified": True
        }
        defaults.update(kwargs)
        return defaults
    return _create_user


# Async test utilities
@pytest.fixture
def async_client():
    """Create async HTTP client for testing."""
    from fastapi.testclient import TestClient
    from main import app
    return TestClient(app)


# Database utilities
@pytest.fixture
async def clean_database(test_session):
    """Clean database before each test."""
    # This will be implemented per test module
    pass


# Mock utilities
@pytest.fixture
def mock_external_service():
    """Mock external service calls."""
    return AsyncMock()


# Test markers
def pytest_configure(config):
    """Configure pytest markers."""
    config.addinivalue_line("markers", "unit: Unit tests")
    config.addinivalue_line("markers", "integration: Integration tests")
    config.addinivalue_line("markers", "e2e: End-to-end tests")
    config.addinivalue_line("markers", "slow: Slow tests")
    config.addinivalue_line("markers", "auth: Authentication tests")
    config.addinivalue_line("markers", "products: Product tests")
    config.addinivalue_line("markers", "users: User tests")
