# Unit Tests for Users Use Cases
# Test all user use cases with mocking

import pytest
from unittest.mock import AsyncMock, MagicMock
from datetime import datetime

from src.users.application.use_cases.create_user import CreateUserUseCase
from src.users.application.use_cases.get_user import GetUserUseCase
from src.users.application.use_cases.list_users import ListUsersUseCase
from src.users.application.use_cases.update_user import UpdateUserUseCase
from src.users.application.use_cases.delete_user import DeleteUserUseCase
from src.users.application.dto import (
    UserCreateRequest, UserUpdateRequest, UserListRequest
)
from src.users.domain.entities import User, UserListResult
from src.users.domain.value_objects import (
    UserId, Email, FirstName, LastName, PhoneNumber, UserRole, 
    UserStatus, Address, UserPreferences
)
from src.users.domain.errors import (
    UserNotFoundError, UserAlreadyExistsError, InvalidUserDataError
)


@pytest.mark.unit
@pytest.mark.users
class TestCreateUserUseCase:
    """Test CreateUserUseCase"""
    
    @pytest.fixture
    def use_case(self, mock_uow):
        return CreateUserUseCase(mock_uow)
    
    @pytest.fixture
    def valid_request(self):
        return UserCreateRequest(
            email="test@example.com",
            first_name="John",
            last_name="Doe",
            phone_number="+1234567890",
            role="customer",
            status="active",
            address={
                "street": "123 Main St",
                "city": "New York",
                "state": "NY",
                "postal_code": "10001",
                "country": "US"
            },
            preferences={
                "email_notifications": True,
                "sms_notifications": False,
                "marketing_emails": False,
                "language": "en",
                "timezone": "UTC",
                "currency": "USD"
            },
            is_verified=True
        )
    
    @pytest.mark.asyncio
    async def test_create_user_success(self, use_case, valid_request, mock_uow, mock_users_repository):
        """Test successful user creation"""
        # Arrange
        mock_uow.users = mock_users_repository
        mock_users_repository.exists_by_email.return_value = False
        
        # Mock the saved user
        saved_user = User(
            id=UserId(1),
            email=Email("test@example.com"),
            first_name=FirstName("John"),
            last_name=LastName("Doe"),
            phone_number=PhoneNumber("+1234567890"),
            role=UserRole("customer"),
            status=UserStatus("active"),
            address=Address(
                street="123 Main St",
                city="New York",
                state="NY",
                postal_code="10001",
                country="US"
            ),
            preferences=UserPreferences(
                email_notifications=True,
                sms_notifications=False,
                marketing_emails=False,
                language="en",
                timezone="UTC",
                currency="USD"
            ),
            is_verified=True
        )
        mock_users_repository.save.return_value = saved_user
        
        # Act
        result = await use_case.execute(valid_request)
        
        # Assert
        assert result.id == 1
        assert result.email == "test@example.com"
        assert result.first_name == "John"
        assert result.last_name == "Doe"
        assert result.full_name == "John Doe"
        assert result.display_name == "John"
        assert result.phone_number == "+1234567890"
        assert result.role == "customer"
        assert result.status == "active"
        assert result.is_verified is True
        
        mock_users_repository.exists_by_email.assert_called_once()
        mock_users_repository.save.assert_called_once()
        mock_uow.commit.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_create_user_duplicate_email(self, use_case, valid_request, mock_uow, mock_users_repository):
        """Test user creation with duplicate email"""
        # Arrange
        mock_uow.users = mock_users_repository
        mock_users_repository.exists_by_email.return_value = True
        
        # Act & Assert
        with pytest.raises(UserAlreadyExistsError):
            await use_case.execute(valid_request)
        
        mock_users_repository.exists_by_email.assert_called_once()
        mock_users_repository.save.assert_not_called()
        mock_uow.rollback.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_create_user_invalid_data(self, use_case, mock_uow, mock_users_repository):
        """Test user creation with invalid data"""
        # Arrange
        mock_uow.users = mock_users_repository
        invalid_request = UserCreateRequest(
            email="invalid-email",  # Invalid email format
            first_name="John",
            last_name="Doe",
            role="customer"
        )
        
        # Act & Assert
        with pytest.raises(InvalidUserDataError):
            await use_case.execute(invalid_request)
        
        mock_users_repository.exists_by_email.assert_not_called()
        mock_users_repository.save.assert_not_called()
        mock_uow.rollback.assert_called_once()


@pytest.mark.unit
@pytest.mark.users
class TestGetUserUseCase:
    """Test GetUserUseCase"""
    
    @pytest.fixture
    def use_case(self, mock_uow):
        return GetUserUseCase(mock_uow)
    
    @pytest.mark.asyncio
    async def test_get_user_by_id_success(self, use_case, mock_uow, mock_users_repository):
        """Test successful user retrieval by ID"""
        # Arrange
        mock_uow.users = mock_users_repository
        user = User(
            id=UserId(1),
            email=Email("test@example.com"),
            first_name=FirstName("John"),
            last_name=LastName("Doe"),
            role=UserRole("customer"),
            status=UserStatus("active"),
            is_verified=True
        )
        mock_users_repository.get_by_id.return_value = user
        
        # Act
        result = await use_case.execute_by_id(1)
        
        # Assert
        assert result.id == 1
        assert result.email == "test@example.com"
        assert result.first_name == "John"
        assert result.last_name == "Doe"
        assert result.role == "customer"
        assert result.status == "active"
        mock_users_repository.get_by_id.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_get_user_by_email_success(self, use_case, mock_uow, mock_users_repository):
        """Test successful user retrieval by email"""
        # Arrange
        mock_uow.users = mock_users_repository
        user = User(
            id=UserId(1),
            email=Email("test@example.com"),
            first_name=FirstName("John"),
            last_name=LastName("Doe"),
            role=UserRole("customer"),
            status=UserStatus("active"),
            is_verified=True
        )
        mock_users_repository.get_by_email.return_value = user
        
        # Act
        result = await use_case.execute_by_email("test@example.com")
        
        # Assert
        assert result.id == 1
        assert result.email == "test@example.com"
        assert result.first_name == "John"
        assert result.last_name == "Doe"
        mock_users_repository.get_by_email.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_get_user_by_id_not_found(self, use_case, mock_uow, mock_users_repository):
        """Test user retrieval when user not found by ID"""
        # Arrange
        mock_uow.users = mock_users_repository
        mock_users_repository.get_by_id.return_value = None
        
        # Act & Assert
        with pytest.raises(UserNotFoundError):
            await use_case.execute_by_id(1)
        
        mock_users_repository.get_by_id.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_get_user_by_email_not_found(self, use_case, mock_uow, mock_users_repository):
        """Test user retrieval when user not found by email"""
        # Arrange
        mock_uow.users = mock_users_repository
        mock_users_repository.get_by_email.return_value = None
        
        # Act & Assert
        with pytest.raises(UserNotFoundError):
            await use_case.execute_by_email("test@example.com")
        
        mock_users_repository.get_by_email.assert_called_once()


@pytest.mark.unit
@pytest.mark.users
class TestListUsersUseCase:
    """Test ListUsersUseCase"""
    
    @pytest.fixture
    def use_case(self, mock_uow):
        return ListUsersUseCase(mock_uow)
    
    @pytest.mark.asyncio
    async def test_list_users_success(self, use_case, mock_uow, mock_users_repository):
        """Test successful user listing"""
        # Arrange
        mock_uow.users = mock_users_repository
        users = [
            User(
                id=UserId(1),
                email=Email("user1@example.com"),
                first_name=FirstName("John"),
                last_name=LastName("Doe"),
                role=UserRole("customer"),
                status=UserStatus("active"),
                is_verified=True
            ),
            User(
                id=UserId(2),
                email=Email("user2@example.com"),
                first_name=FirstName("Jane"),
                last_name=LastName("Smith"),
                role=UserRole("admin"),
                status=UserStatus("active"),
                is_verified=True
            )
        ]
        result = UserListResult(
            users=users,
            total_count=2,
            page=1,
            page_size=20,
            total_pages=1
        )
        mock_users_repository.list.return_value = result
        
        request = UserListRequest(
            page=1,
            page_size=20,
            role="customer"
        )
        
        # Act
        response = await use_case.execute(request)
        
        # Assert
        assert len(response.users) == 2
        assert response.total_count == 2
        assert response.page == 1
        assert response.page_size == 20
        assert response.total_pages == 1
        assert response.has_next_page is False
        assert response.has_previous_page is False
        
        mock_users_repository.list.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_list_users_empty(self, use_case, mock_uow, mock_users_repository):
        """Test user listing with no results"""
        # Arrange
        mock_uow.users = mock_users_repository
        result = UserListResult(
            users=[],
            total_count=0,
            page=1,
            page_size=20,
            total_pages=0
        )
        mock_users_repository.list.return_value = result
        
        request = UserListRequest(page=1, page_size=20)
        
        # Act
        response = await use_case.execute(request)
        
        # Assert
        assert len(response.users) == 0
        assert response.total_count == 0
        assert response.is_empty is True


@pytest.mark.unit
@pytest.mark.users
class TestUpdateUserUseCase:
    """Test UpdateUserUseCase"""
    
    @pytest.fixture
    def use_case(self, mock_uow):
        return UpdateUserUseCase(mock_uow)
    
    @pytest.mark.asyncio
    async def test_update_user_success(self, use_case, mock_uow, mock_users_repository):
        """Test successful user update"""
        # Arrange
        mock_uow.users = mock_users_repository
        existing_user = User(
            id=UserId(1),
            email=Email("test@example.com"),
            first_name=FirstName("John"),
            last_name=LastName("Doe"),
            role=UserRole("customer"),
            status=UserStatus("active"),
            is_verified=True
        )
        mock_users_repository.get_by_id.return_value = existing_user
        
        updated_user = User(
            id=UserId(1),
            email=Email("test@example.com"),
            first_name=FirstName("Johnny"),
            last_name=LastName("Doe"),
            role=UserRole("customer"),
            status=UserStatus("active"),
            is_verified=True
        )
        mock_users_repository.save.return_value = updated_user
        
        request = UserUpdateRequest(
            first_name="Johnny",
            is_verified=True
        )
        
        # Act
        result = await use_case.execute(1, request)
        
        # Assert
        assert result.id == 1
        assert result.first_name == "Johnny"
        assert result.is_verified is True
        
        mock_users_repository.get_by_id.assert_called_once()
        mock_users_repository.save.assert_called_once()
        mock_uow.commit.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_update_user_not_found(self, use_case, mock_uow, mock_users_repository):
        """Test user update when user not found"""
        # Arrange
        mock_uow.users = mock_users_repository
        mock_users_repository.get_by_id.return_value = None
        
        request = UserUpdateRequest(first_name="Johnny")
        
        # Act & Assert
        with pytest.raises(UserNotFoundError):
            await use_case.execute(1, request)
        
        mock_users_repository.get_by_id.assert_called_once()
        mock_users_repository.save.assert_not_called()
        mock_uow.rollback.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_update_user_invalid_data(self, use_case, mock_uow, mock_users_repository):
        """Test user update with invalid data"""
        # Arrange
        mock_uow.users = mock_users_repository
        existing_user = User(
            id=UserId(1),
            email=Email("test@example.com"),
            first_name=FirstName("John"),
            last_name=LastName("Doe"),
            role=UserRole("customer"),
            status=UserStatus("active"),
            is_verified=True
        )
        mock_users_repository.get_by_id.return_value = existing_user
        
        request = UserUpdateRequest(
            first_name="",  # Invalid: empty name
            last_name="Doe"
        )
        
        # Act & Assert
        with pytest.raises(InvalidUserDataError):
            await use_case.execute(1, request)
        
        mock_users_repository.get_by_id.assert_called_once()
        mock_users_repository.save.assert_not_called()
        mock_uow.rollback.assert_called_once()


@pytest.mark.unit
@pytest.mark.users
class TestDeleteUserUseCase:
    """Test DeleteUserUseCase"""
    
    @pytest.fixture
    def use_case(self, mock_uow):
        return DeleteUserUseCase(mock_uow)
    
    @pytest.mark.asyncio
    async def test_delete_user_success(self, use_case, mock_uow, mock_users_repository):
        """Test successful user deletion"""
        # Arrange
        mock_uow.users = mock_users_repository
        existing_user = User(
            id=UserId(1),
            email=Email("test@example.com"),
            first_name=FirstName("John"),
            last_name=LastName("Doe"),
            role=UserRole("customer"),
            status=UserStatus("active"),
            is_verified=True
        )
        mock_users_repository.get_by_id.return_value = existing_user
        
        # Act
        await use_case.execute(1)
        
        # Assert
        mock_users_repository.get_by_id.assert_called_once()
        mock_users_repository.delete.assert_called_once()
        mock_uow.commit.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_delete_user_not_found(self, use_case, mock_uow, mock_users_repository):
        """Test user deletion when user not found"""
        # Arrange
        mock_uow.users = mock_users_repository
        mock_users_repository.get_by_id.return_value = None
        
        # Act & Assert
        with pytest.raises(UserNotFoundError):
            await use_case.execute(1)
        
        mock_users_repository.get_by_id.assert_called_once()
        mock_users_repository.delete.assert_not_called()
        mock_uow.rollback.assert_called_once()
