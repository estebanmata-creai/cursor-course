# Test Helper Utilities
# Common utilities and helpers for testing

import pytest
from typing import Dict, Any, List
from decimal import Decimal
from datetime import datetime
from unittest.mock import AsyncMock, MagicMock

from src.products.domain.entities import Product, ProductListResult
from src.products.domain.value_objects import (
    ProductId, ProductName, Money, Stock, SKU, Category, ProductDescription
)
from src.users.domain.entities import User, UserListResult
from src.users.domain.value_objects import (
    UserId, Email, FirstName, LastName, PhoneNumber, UserRole, 
    UserStatus, Address, UserPreferences
)


class TestDataFactory:
    """Factory for creating test data"""
    
    @staticmethod
    def create_product_data(**kwargs) -> Dict[str, Any]:
        """Create product test data"""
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
    
    @staticmethod
    def create_user_data(**kwargs) -> Dict[str, Any]:
        """Create user test data"""
        defaults = {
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
        defaults.update(kwargs)
        return defaults
    
    @staticmethod
    def create_product_entity(**kwargs) -> Product:
        """Create product domain entity"""
        defaults = {
            "id": ProductId(1),
            "name": ProductName("Test Product"),
            "price": Money(Decimal("99.99"), "USD"),
            "stock": Stock(quantity=10, min_stock=5, max_stock=100),
            "category": Category("Electronics", "electronics"),
            "sku": SKU("TEST-001"),
            "description": ProductDescription("Test product description"),
            "is_active": True,
            "is_featured": False
        }
        defaults.update(kwargs)
        return Product(**defaults)
    
    @staticmethod
    def create_user_entity(**kwargs) -> User:
        """Create user domain entity"""
        defaults = {
            "id": UserId(1),
            "email": Email("test@example.com"),
            "first_name": FirstName("John"),
            "last_name": LastName("Doe"),
            "phone_number": PhoneNumber("+1234567890"),
            "role": UserRole("customer"),
            "status": UserStatus("active"),
            "address": Address(
                street="123 Main St",
                city="New York",
                state="NY",
                postal_code="10001",
                country="US"
            ),
            "preferences": UserPreferences(
                email_notifications=True,
                sms_notifications=False,
                marketing_emails=False,
                language="en",
                timezone="UTC",
                currency="USD"
            ),
            "is_verified": True
        }
        defaults.update(kwargs)
        return User(**defaults)


class MockRepositoryFactory:
    """Factory for creating mock repositories"""
    
    @staticmethod
    def create_products_repository() -> AsyncMock:
        """Create mock products repository"""
        mock_repo = AsyncMock()
        mock_repo.get_by_id.return_value = None
        mock_repo.get_by_sku.return_value = None
        mock_repo.list.return_value = ProductListResult(
            products=[],
            total_count=0,
            page=1,
            page_size=20,
            total_pages=0
        )
        mock_repo.save.return_value = None
        mock_repo.delete.return_value = None
        mock_repo.exists_by_sku.return_value = False
        mock_repo.count.return_value = 0
        mock_repo.get_featured_products.return_value = []
        mock_repo.get_low_stock_products.return_value = []
        mock_repo.search_by_name.return_value = []
        return mock_repo
    
    @staticmethod
    def create_users_repository() -> AsyncMock:
        """Create mock users repository"""
        mock_repo = AsyncMock()
        mock_repo.get_by_id.return_value = None
        mock_repo.get_by_email.return_value = None
        mock_repo.list.return_value = UserListResult(
            users=[],
            total_count=0,
            page=1,
            page_size=20,
            total_pages=0
        )
        mock_repo.save.return_value = None
        mock_repo.delete.return_value = None
        mock_repo.exists_by_email.return_value = False
        mock_repo.count.return_value = 0
        mock_repo.get_active_users.return_value = []
        mock_repo.get_verified_users.return_value = []
        mock_repo.search_by_name.return_value = []
        mock_repo.update_last_login.return_value = None
        mock_repo.get_users_created_after.return_value = []
        mock_repo.get_users_by_role.return_value = []
        return mock_repo


class AssertionHelpers:
    """Helper methods for common assertions"""
    
    @staticmethod
    def assert_product_response(response_data: Dict[str, Any], expected_data: Dict[str, Any]):
        """Assert product response data"""
        assert response_data["name"] == expected_data["name"]
        assert response_data["price"] == expected_data["price"]
        assert response_data["currency"] == expected_data["currency"]
        assert response_data["stock"] == expected_data["stock"]
        assert response_data["category"] == expected_data["category"]
        assert response_data["sku"] == expected_data["sku"]
        assert response_data["is_active"] == expected_data["is_active"]
        assert response_data["is_featured"] == expected_data["is_featured"]
        assert "id" in response_data
        assert "created_at" in response_data
        assert "updated_at" in response_data
    
    @staticmethod
    def assert_user_response(response_data: Dict[str, Any], expected_data: Dict[str, Any]):
        """Assert user response data"""
        assert response_data["email"] == expected_data["email"]
        assert response_data["first_name"] == expected_data["first_name"]
        assert response_data["last_name"] == expected_data["last_name"]
        assert response_data["full_name"] == f"{expected_data['first_name']} {expected_data['last_name']}"
        assert response_data["display_name"] == expected_data["first_name"]
        assert response_data["role"] == expected_data["role"]
        assert response_data["status"] == expected_data["status"]
        assert response_data["is_verified"] == expected_data["is_verified"]
        assert "id" in response_data
        assert "created_at" in response_data
        assert "updated_at" in response_data
    
    @staticmethod
    def assert_pagination_response(response_data: Dict[str, Any], page: int, page_size: int):
        """Assert pagination response data"""
        assert "products" in response_data or "users" in response_data
        assert "total_count" in response_data
        assert response_data["page"] == page
        assert response_data["page_size"] == page_size
        assert "total_pages" in response_data
        assert "has_next_page" in response_data
        assert "has_previous_page" in response_data
    
    @staticmethod
    def assert_error_response(response_data: Dict[str, Any], expected_status: int):
        """Assert error response data"""
        assert "detail" in response_data
        if expected_status == 422:
            assert "detail" in response_data
        elif expected_status == 404:
            assert "detail" in response_data
        elif expected_status == 409:
            assert "detail" in response_data


class DatabaseTestHelpers:
    """Helpers for database testing"""
    
    @staticmethod
    async def cleanup_database(session):
        """Clean up database after tests"""
        # This would be implemented based on your database setup
        pass
    
    @staticmethod
    async def create_test_products(session, count: int = 5) -> List[Product]:
        """Create test products in database"""
        products = []
        for i in range(count):
            product = TestDataFactory.create_product_entity(
                id=ProductId(i + 1),
                name=ProductName(f"Test Product {i + 1}"),
                sku=SKU(f"TEST-{i + 1:03d}")
            )
            products.append(product)
        return products
    
    @staticmethod
    async def create_test_users(session, count: int = 5) -> List[User]:
        """Create test users in database"""
        users = []
        for i in range(count):
            user = TestDataFactory.create_user_entity(
                id=UserId(i + 1),
                email=Email(f"user{i + 1}@example.com"),
                first_name=FirstName(f"User{i + 1}"),
                last_name=LastName("Test")
            )
            users.append(user)
        return users


class PerformanceTestHelpers:
    """Helpers for performance testing"""
    
    @staticmethod
    def measure_execution_time(func, *args, **kwargs):
        """Measure execution time of a function"""
        import time
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        execution_time = end_time - start_time
        return result, execution_time
    
    @staticmethod
    def assert_performance_under_threshold(execution_time: float, threshold_seconds: float):
        """Assert that execution time is under threshold"""
        assert execution_time < threshold_seconds, f"Execution time {execution_time}s exceeded threshold {threshold_seconds}s"


class MockServiceFactory:
    """Factory for creating mock services"""
    
    @staticmethod
    def create_jwt_service():
        """Create mock JWT service"""
        mock_service = AsyncMock()
        mock_service.create_access_token.return_value = MagicMock(value="mock-access-token")
        mock_service.create_refresh_token.return_value = MagicMock(value="mock-refresh-token")
        mock_service.verify_access_token.return_value = MagicMock(
            user_id=1,
            email="test@example.com",
            token_type="access"
        )
        mock_service.verify_refresh_token.return_value = MagicMock(
            user_id=1,
            email="test@example.com",
            token_type="refresh"
        )
        return mock_service
    
    @staticmethod
    def create_password_service():
        """Create mock password service"""
        mock_service = AsyncMock()
        mock_service.hash_password.return_value = MagicMock(value="mock-hashed-password")
        mock_service.verify_password.return_value = True
        mock_service.generate_secure_password.return_value = "MockSecure123!"
        mock_service.generate_password_reset_token.return_value = "mock-reset-token"
        mock_service.generate_verification_code.return_value = "123456"
        return mock_service


# Pytest fixtures that use the helpers
@pytest.fixture
def test_data_factory():
    """Test data factory fixture"""
    return TestDataFactory


@pytest.fixture
def mock_repository_factory():
    """Mock repository factory fixture"""
    return MockRepositoryFactory


@pytest.fixture
def assertion_helpers():
    """Assertion helpers fixture"""
    return AssertionHelpers


@pytest.fixture
def db_test_helpers():
    """Database test helpers fixture"""
    return DatabaseTestHelpers


@pytest.fixture
def performance_helpers():
    """Performance test helpers fixture"""
    return PerformanceTestHelpers


@pytest.fixture
def mock_service_factory():
    """Mock service factory fixture"""
    return MockServiceFactory
