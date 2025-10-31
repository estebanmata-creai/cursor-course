# Integration Tests for Users Repository
# Test SQLAlchemy repository implementation with real database

import pytest
from datetime import datetime

from src.users.infrastructure.repositories.sqlalchemy_user_repository import SQLAlchemyUserRepository
from src.users.domain.entities import User, UserSearchCriteria
from src.users.domain.value_objects import (
    UserId, Email, FirstName, LastName, PhoneNumber, UserRole, 
    UserStatus, Address, UserPreferences
)


@pytest.mark.integration
@pytest.mark.users
class TestSQLAlchemyUserRepository:
    """Test SQLAlchemy User Repository"""
    
    @pytest.fixture
    def repository(self, test_session):
        return SQLAlchemyUserRepository(test_session)
    
    @pytest.fixture
    def sample_user(self):
        return User(
            id=None,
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
    
    @pytest.mark.asyncio
    async def test_save_create_user(self, repository, sample_user):
        """Test creating a new user"""
        # Act
        saved_user = await repository.save(sample_user)
        
        # Assert
        assert saved_user.id is not None
        assert saved_user.id.value > 0
        assert saved_user.email.value == "test@example.com"
        assert saved_user.first_name.value == "John"
        assert saved_user.last_name.value == "Doe"
        assert saved_user.full_name == "John Doe"
        assert saved_user.display_name == "John"
        assert saved_user.role.value == "customer"
        assert saved_user.status.value == "active"
        assert saved_user.is_verified is True
    
    @pytest.mark.asyncio
    async def test_save_update_user(self, repository, sample_user):
        """Test updating an existing user"""
        # Arrange - Create user first
        created_user = await repository.save(sample_user)
        created_user.first_name = FirstName("Johnny")
        created_user.last_name = LastName("Smith")
        created_user.is_verified = False
        
        # Act
        updated_user = await repository.save(created_user)
        
        # Assert
        assert updated_user.id == created_user.id
        assert updated_user.first_name.value == "Johnny"
        assert updated_user.last_name.value == "Smith"
        assert updated_user.full_name == "Johnny Smith"
        assert updated_user.is_verified is False
    
    @pytest.mark.asyncio
    async def test_get_by_id_success(self, repository, sample_user):
        """Test getting user by ID"""
        # Arrange
        saved_user = await repository.save(sample_user)
        user_id = saved_user.id
        
        # Act
        retrieved_user = await repository.get_by_id(user_id)
        
        # Assert
        assert retrieved_user is not None
        assert retrieved_user.id == user_id
        assert retrieved_user.email.value == "test@example.com"
        assert retrieved_user.first_name.value == "John"
        assert retrieved_user.last_name.value == "Doe"
    
    @pytest.mark.asyncio
    async def test_get_by_id_not_found(self, repository):
        """Test getting user by non-existent ID"""
        # Arrange
        non_existent_id = UserId(99999)
        
        # Act
        retrieved_user = await repository.get_by_id(non_existent_id)
        
        # Assert
        assert retrieved_user is None
    
    @pytest.mark.asyncio
    async def test_get_by_email_success(self, repository, sample_user):
        """Test getting user by email"""
        # Arrange
        saved_user = await repository.save(sample_user)
        email = saved_user.email
        
        # Act
        retrieved_user = await repository.get_by_email(email)
        
        # Assert
        assert retrieved_user is not None
        assert retrieved_user.email == email
        assert retrieved_user.first_name.value == "John"
        assert retrieved_user.last_name.value == "Doe"
    
    @pytest.mark.asyncio
    async def test_get_by_email_not_found(self, repository):
        """Test getting user by non-existent email"""
        # Arrange
        non_existent_email = Email("nonexistent@example.com")
        
        # Act
        retrieved_user = await repository.get_by_email(non_existent_email)
        
        # Assert
        assert retrieved_user is None
    
    @pytest.mark.asyncio
    async def test_list_users_all(self, repository, sample_user):
        """Test listing all users"""
        # Arrange
        await repository.save(sample_user)
        
        # Create another user
        another_user = User(
            id=None,
            email=Email("another@example.com"),
            first_name=FirstName("Jane"),
            last_name=LastName("Smith"),
            phone_number=PhoneNumber("+1987654321"),
            role=UserRole("admin"),
            status=UserStatus("active"),
            is_verified=True
        )
        await repository.save(another_user)
        
        # Act
        criteria = UserSearchCriteria()
        result = await repository.list(criteria, page=1, page_size=10)
        
        # Assert
        assert result.total_count >= 2
        assert len(result.users) >= 2
        assert result.page == 1
        assert result.page_size == 10
        assert result.total_pages >= 1
    
    @pytest.mark.asyncio
    async def test_list_users_by_role(self, repository, sample_user):
        """Test listing users by role"""
        # Arrange
        await repository.save(sample_user)
        
        # Create admin user
        admin_user = User(
            id=None,
            email=Email("admin@example.com"),
            first_name=FirstName("Admin"),
            last_name=LastName("User"),
            role=UserRole("admin"),
            status=UserStatus("active"),
            is_verified=True
        )
        await repository.save(admin_user)
        
        # Act
        criteria = UserSearchCriteria(role="customer")
        result = await repository.list(criteria, page=1, page_size=10)
        
        # Assert
        assert result.total_count >= 1
        assert all(p.role.value == "customer" for p in result.users)
    
    @pytest.mark.asyncio
    async def test_list_users_by_status(self, repository, sample_user):
        """Test listing users by status"""
        # Arrange
        await repository.save(sample_user)
        
        # Create inactive user
        inactive_user = User(
            id=None,
            email=Email("inactive@example.com"),
            first_name=FirstName("Inactive"),
            last_name=LastName("User"),
            role=UserRole("customer"),
            status=UserStatus("inactive"),
            is_verified=False
        )
        await repository.save(inactive_user)
        
        # Act
        criteria = UserSearchCriteria(status="active")
        result = await repository.list(criteria, page=1, page_size=10)
        
        # Assert
        assert result.total_count >= 1
        assert all(p.status.value == "active" for p in result.users)
    
    @pytest.mark.asyncio
    async def test_list_users_by_verification_status(self, repository, sample_user):
        """Test listing users by verification status"""
        # Arrange
        await repository.save(sample_user)
        
        # Create unverified user
        unverified_user = User(
            id=None,
            email=Email("unverified@example.com"),
            first_name=FirstName("Unverified"),
            last_name=LastName("User"),
            role=UserRole("customer"),
            status=UserStatus("pending_verification"),
            is_verified=False
        )
        await repository.save(unverified_user)
        
        # Act
        criteria = UserSearchCriteria(is_verified=True)
        result = await repository.list(criteria, page=1, page_size=10)
        
        # Assert
        assert result.total_count >= 1
        assert all(p.is_verified for p in result.users)
    
    @pytest.mark.asyncio
    async def test_list_users_by_name_search(self, repository, sample_user):
        """Test listing users by name search"""
        # Arrange
        await repository.save(sample_user)
        
        # Create user with different name
        jane_user = User(
            id=None,
            email=Email("jane@example.com"),
            first_name=FirstName("Jane"),
            last_name=LastName("Smith"),
            role=UserRole("customer"),
            status=UserStatus("active"),
            is_verified=True
        )
        await repository.save(jane_user)
        
        # Act
        criteria = UserSearchCriteria(first_name="John")
        result = await repository.list(criteria, page=1, page_size=10)
        
        # Assert
        assert result.total_count >= 1
        assert all("John" in p.first_name.value for p in result.users)
    
    @pytest.mark.asyncio
    async def test_list_users_pagination(self, repository):
        """Test user listing pagination"""
        # Arrange - Create multiple users
        for i in range(5):
            user = User(
                id=None,
                email=Email(f"user{i}@example.com"),
                first_name=FirstName(f"User{i}"),
                last_name=LastName("Test"),
                role=UserRole("customer"),
                status=UserStatus("active"),
                is_verified=True
            )
            await repository.save(user)
        
        # Act - Get first page
        criteria = UserSearchCriteria()
        result = await repository.list(criteria, page=1, page_size=2)
        
        # Assert
        assert result.total_count >= 5
        assert len(result.users) == 2
        assert result.page == 1
        assert result.page_size == 2
        assert result.total_pages >= 3
        assert result.has_next_page is True
        assert result.has_previous_page is False
    
    @pytest.mark.asyncio
    async def test_delete_user(self, repository, sample_user):
        """Test deleting a user"""
        # Arrange
        saved_user = await repository.save(sample_user)
        user_id = saved_user.id
        
        # Act
        await repository.delete(user_id)
        
        # Assert
        deleted_user = await repository.get_by_id(user_id)
        assert deleted_user is None
    
    @pytest.mark.asyncio
    async def test_exists_by_email(self, repository, sample_user):
        """Test checking if user exists by email"""
        # Arrange
        await repository.save(sample_user)
        email = sample_user.email
        non_existent_email = Email("nonexistent@example.com")
        
        # Act
        exists = await repository.exists_by_email(email)
        not_exists = await repository.exists_by_email(non_existent_email)
        
        # Assert
        assert exists is True
        assert not_exists is False
    
    @pytest.mark.asyncio
    async def test_count_users(self, repository, sample_user):
        """Test counting users"""
        # Arrange
        await repository.save(sample_user)
        
        # Create another user
        another_user = User(
            id=None,
            email=Email("another@example.com"),
            first_name=FirstName("Another"),
            last_name=LastName("User"),
            role=UserRole("customer"),
            status=UserStatus("active"),
            is_verified=True
        )
        await repository.save(another_user)
        
        # Act
        criteria = UserSearchCriteria()
        count = await repository.count(criteria)
        
        # Assert
        assert count >= 2
    
    @pytest.mark.asyncio
    async def test_get_active_users(self, repository, sample_user):
        """Test getting active users"""
        # Arrange
        await repository.save(sample_user)
        
        # Create inactive user
        inactive_user = User(
            id=None,
            email=Email("inactive@example.com"),
            first_name=FirstName("Inactive"),
            last_name=LastName("User"),
            role=UserRole("customer"),
            status=UserStatus("inactive"),
            is_verified=False
        )
        await repository.save(inactive_user)
        
        # Act
        active_users = await repository.get_active_users(limit=10)
        
        # Assert
        assert len(active_users) >= 1
        assert all(p.status.value == "active" for p in active_users)
    
    @pytest.mark.asyncio
    async def test_get_verified_users(self, repository, sample_user):
        """Test getting verified users"""
        # Arrange
        await repository.save(sample_user)
        
        # Create unverified user
        unverified_user = User(
            id=None,
            email=Email("unverified@example.com"),
            first_name=FirstName("Unverified"),
            last_name=LastName("User"),
            role=UserRole("customer"),
            status=UserStatus("pending_verification"),
            is_verified=False
        )
        await repository.save(unverified_user)
        
        # Act
        verified_users = await repository.get_verified_users(limit=10)
        
        # Assert
        assert len(verified_users) >= 1
        assert all(p.is_verified for p in verified_users)
    
    @pytest.mark.asyncio
    async def test_search_by_name(self, repository, sample_user):
        """Test searching users by name"""
        # Arrange
        await repository.save(sample_user)
        
        # Act
        search_results = await repository.search_by_name("John", limit=10)
        
        # Assert
        assert len(search_results) >= 1
        assert any("John" in p.first_name.value for p in search_results)
    
    @pytest.mark.asyncio
    async def test_update_last_login(self, repository, sample_user):
        """Test updating user's last login"""
        # Arrange
        saved_user = await repository.save(sample_user)
        user_id = saved_user.id
        
        # Act
        await repository.update_last_login(user_id)
        
        # Assert
        updated_user = await repository.get_by_id(user_id)
        assert updated_user.last_login is not None
        assert updated_user.updated_at is not None
    
    @pytest.mark.asyncio
    async def test_get_users_created_after(self, repository):
        """Test getting users created after a specific date"""
        # Arrange
        now = datetime.utcnow()
        
        # Create user
        user = User(
            id=None,
            email=Email("recent@example.com"),
            first_name=FirstName("Recent"),
            last_name=LastName("User"),
            role=UserRole("customer"),
            status=UserStatus("active"),
            is_verified=True
        )
        await repository.save(user)
        
        # Act
        recent_users = await repository.get_users_created_after(now, limit=10)
        
        # Assert
        assert len(recent_users) >= 1
        assert all(p.created_at >= now for p in recent_users)
    
    @pytest.mark.asyncio
    async def test_get_users_by_role(self, repository, sample_user):
        """Test getting users by role"""
        # Arrange
        await repository.save(sample_user)
        
        # Create admin user
        admin_user = User(
            id=None,
            email=Email("admin@example.com"),
            first_name=FirstName("Admin"),
            last_name=LastName("User"),
            role=UserRole("admin"),
            status=UserStatus("active"),
            is_verified=True
        )
        await repository.save(admin_user)
        
        # Act
        customer_users = await repository.get_users_by_role("customer", limit=10)
        
        # Assert
        assert len(customer_users) >= 1
        assert all(p.role.value == "customer" for p in customer_users)
    
    @pytest.mark.asyncio
    async def test_user_with_address_and_preferences(self, repository):
        """Test user with address and preferences"""
        # Arrange
        user = User(
            id=None,
            email=Email("fulluser@example.com"),
            first_name=FirstName("Full"),
            last_name=LastName("User"),
            phone_number=PhoneNumber("+1555123456"),
            role=UserRole("customer"),
            status=UserStatus("active"),
            address=Address(
                street="456 Oak Ave",
                city="Los Angeles",
                state="CA",
                postal_code="90210",
                country="US"
            ),
            preferences=UserPreferences(
                email_notifications=True,
                sms_notifications=True,
                marketing_emails=True,
                language="es",
                timezone="America/Los_Angeles",
                currency="USD"
            ),
            is_verified=True
        )
        
        # Act
        saved_user = await repository.save(user)
        
        # Assert
        assert saved_user.address is not None
        assert saved_user.address.street == "456 Oak Ave"
        assert saved_user.address.city == "Los Angeles"
        assert saved_user.address.state == "CA"
        assert saved_user.preferences is not None
        assert saved_user.preferences.language == "es"
        assert saved_user.preferences.timezone == "America/Los_Angeles"
        assert saved_user.preferences.sms_notifications is True
