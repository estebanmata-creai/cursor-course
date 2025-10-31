# E2E Tests for Users Endpoints
# Test critical user endpoints with real HTTP requests

import pytest
from fastapi.testclient import TestClient
import json

from main import app


@pytest.mark.e2e
@pytest.mark.users
class TestUsersEndpoints:
    """Test Users API endpoints"""
    
    @pytest.fixture
    def client(self):
        return TestClient(app)
    
    @pytest.fixture
    def sample_user_data(self):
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
    
    def test_create_user_success(self, client, sample_user_data):
        """Test successful user creation"""
        # Act
        response = client.post("/users/", json=sample_user_data)
        
        # Assert
        assert response.status_code == 201
        data = response.json()
        assert data["email"] == "test@example.com"
        assert data["first_name"] == "John"
        assert data["last_name"] == "Doe"
        assert data["full_name"] == "John Doe"
        assert data["display_name"] == "John"
        assert data["phone_number"] == "+1234567890"
        assert data["role"] == "customer"
        assert data["status"] == "active"
        assert data["is_verified"] is True
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data
    
    def test_create_user_invalid_email(self, client, sample_user_data):
        """Test user creation with invalid email"""
        # Arrange
        invalid_data = sample_user_data.copy()
        invalid_data["email"] = "invalid-email"  # Invalid email format
        
        # Act
        response = client.post("/users/", json=invalid_data)
        
        # Assert
        assert response.status_code == 422  # Validation error
    
    def test_create_user_duplicate_email(self, client, sample_user_data):
        """Test user creation with duplicate email"""
        # Arrange - Create first user
        client.post("/users/", json=sample_user_data)
        
        # Create second user with same email
        duplicate_data = sample_user_data.copy()
        duplicate_data["first_name"] = "Jane"
        duplicate_data["last_name"] = "Smith"
        
        # Act
        response = client.post("/users/", json=duplicate_data)
        
        # Assert
        assert response.status_code == 409
    
    def test_get_user_by_id_success(self, client, sample_user_data):
        """Test successful user retrieval by ID"""
        # Arrange - Create user
        create_response = client.post("/users/", json=sample_user_data)
        user_id = create_response.json()["id"]
        
        # Act
        response = client.get(f"/users/{user_id}")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == user_id
        assert data["email"] == "test@example.com"
        assert data["first_name"] == "John"
        assert data["last_name"] == "Doe"
    
    def test_get_user_by_email_success(self, client, sample_user_data):
        """Test successful user retrieval by email"""
        # Arrange - Create user
        client.post("/users/", json=sample_user_data)
        
        # Act
        response = client.get("/users/email/test@example.com")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == "test@example.com"
        assert data["first_name"] == "John"
        assert data["last_name"] == "Doe"
    
    def test_get_user_not_found(self, client):
        """Test user retrieval when user not found"""
        # Act
        response = client.get("/users/99999")
        
        # Assert
        assert response.status_code == 404
    
    def test_list_users_success(self, client, sample_user_data):
        """Test successful user listing"""
        # Arrange - Create multiple users
        for i in range(3):
            user_data = sample_user_data.copy()
            user_data["email"] = f"user{i}@example.com"
            user_data["first_name"] = f"User{i}"
            client.post("/users/", json=user_data)
        
        # Act
        response = client.get("/users/")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert "users" in data
        assert "total_count" in data
        assert "page" in data
        assert "page_size" in data
        assert "total_pages" in data
        assert "has_next_page" in data
        assert "has_previous_page" in data
        assert len(data["users"]) >= 3
    
    def test_list_users_with_filters(self, client, sample_user_data):
        """Test user listing with filters"""
        # Arrange - Create users with different roles
        customer_data = sample_user_data.copy()
        customer_data["email"] = "customer@example.com"
        customer_data["role"] = "customer"
        client.post("/users/", json=customer_data)
        
        admin_data = sample_user_data.copy()
        admin_data["email"] = "admin@example.com"
        admin_data["first_name"] = "Admin"
        admin_data["role"] = "admin"
        client.post("/users/", json=admin_data)
        
        # Act - Filter by role
        response = client.get("/users/?role=customer")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert all(p["role"] == "customer" for p in data["users"])
    
    def test_list_users_by_status(self, client, sample_user_data):
        """Test user listing by status"""
        # Arrange - Create active and inactive users
        active_data = sample_user_data.copy()
        active_data["email"] = "active@example.com"
        active_data["status"] = "active"
        client.post("/users/", json=active_data)
        
        inactive_data = sample_user_data.copy()
        inactive_data["email"] = "inactive@example.com"
        inactive_data["first_name"] = "Inactive"
        inactive_data["status"] = "inactive"
        client.post("/users/", json=inactive_data)
        
        # Act - Filter by status
        response = client.get("/users/?status=active")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert all(p["status"] == "active" for p in data["users"])
    
    def test_list_users_by_verification_status(self, client, sample_user_data):
        """Test user listing by verification status"""
        # Arrange - Create verified and unverified users
        verified_data = sample_user_data.copy()
        verified_data["email"] = "verified@example.com"
        verified_data["is_verified"] = True
        client.post("/users/", json=verified_data)
        
        unverified_data = sample_user_data.copy()
        unverified_data["email"] = "unverified@example.com"
        unverified_data["first_name"] = "Unverified"
        unverified_data["is_verified"] = False
        client.post("/users/", json=unverified_data)
        
        # Act - Filter by verification status
        response = client.get("/users/?is_verified=true")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert all(p["is_verified"] for p in data["users"])
    
    def test_list_users_pagination(self, client, sample_user_data):
        """Test user listing pagination"""
        # Arrange - Create multiple users
        for i in range(5):
            user_data = sample_user_data.copy()
            user_data["email"] = f"user{i}@example.com"
            user_data["first_name"] = f"User{i}"
            client.post("/users/", json=user_data)
        
        # Act - Get first page
        response = client.get("/users/?page=1&page_size=2")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["page"] == 1
        assert data["page_size"] == 2
        assert len(data["users"]) == 2
        assert data["has_next_page"] is True
        assert data["has_previous_page"] is False
    
    def test_update_user_success(self, client, sample_user_data):
        """Test successful user update"""
        # Arrange - Create user
        create_response = client.post("/users/", json=sample_user_data)
        user_id = create_response.json()["id"]
        
        update_data = {
            "first_name": "Johnny",
            "last_name": "Smith",
            "is_verified": False
        }
        
        # Act
        response = client.put(f"/users/{user_id}", json=update_data)
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == user_id
        assert data["first_name"] == "Johnny"
        assert data["last_name"] == "Smith"
        assert data["full_name"] == "Johnny Smith"
        assert data["is_verified"] is False
    
    def test_update_user_not_found(self, client):
        """Test user update when user not found"""
        # Arrange
        update_data = {"first_name": "Johnny"}
        
        # Act
        response = client.put("/users/99999", json=update_data)
        
        # Assert
        assert response.status_code == 404
    
    def test_delete_user_success(self, client, sample_user_data):
        """Test successful user deletion"""
        # Arrange - Create user
        create_response = client.post("/users/", json=sample_user_data)
        user_id = create_response.json()["id"]
        
        # Act
        response = client.delete(f"/users/{user_id}")
        
        # Assert
        assert response.status_code == 204
        
        # Verify user is deleted
        get_response = client.get(f"/users/{user_id}")
        assert get_response.status_code == 404
    
    def test_delete_user_not_found(self, client):
        """Test user deletion when user not found"""
        # Act
        response = client.delete("/users/99999")
        
        # Assert
        assert response.status_code == 404
    
    def test_get_user_profile(self, client, sample_user_data):
        """Test getting user profile"""
        # Arrange - Create user
        create_response = client.post("/users/", json=sample_user_data)
        user_id = create_response.json()["id"]
        
        # Act
        response = client.get(f"/users/{user_id}/profile")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert "user" in data
        assert data["user"]["id"] == user_id
        assert "total_orders" in data
        assert "total_spent" in data
        assert "favorite_categories" in data
        assert "last_order_date" in data
    
    def test_get_user_summary(self, client, sample_user_data):
        """Test getting user summary"""
        # Arrange - Create user
        create_response = client.post("/users/", json=sample_user_data)
        user_id = create_response.json()["id"]
        
        # Act
        response = client.get(f"/users/{user_id}/summary")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == user_id
        assert data["email"] == "test@example.com"
        assert data["first_name"] == "John"
        assert data["last_name"] == "Doe"
        assert data["full_name"] == "John Doe"
        assert data["role"] == "customer"
        assert data["status"] == "active"
        assert data["is_verified"] is True
    
    def test_users_endpoints_validation(self, client):
        """Test user endpoints with various validation scenarios"""
        # Test invalid email
        invalid_email_data = {
            "email": "invalid-email",
            "first_name": "John",
            "last_name": "Doe",
            "role": "customer"
        }
        response = client.post("/users/", json=invalid_email_data)
        assert response.status_code == 422
        
        # Test invalid phone number
        invalid_phone_data = {
            "email": "test@example.com",
            "first_name": "John",
            "last_name": "Doe",
            "phone_number": "123",  # Too short
            "role": "customer"
        }
        response = client.post("/users/", json=invalid_phone_data)
        assert response.status_code == 422
        
        # Test invalid role
        invalid_role_data = {
            "email": "test@example.com",
            "first_name": "John",
            "last_name": "Doe",
            "role": "invalid_role",
            "status": "active"
        }
        response = client.post("/users/", json=invalid_role_data)
        assert response.status_code == 422
        
        # Test invalid status
        invalid_status_data = {
            "email": "test@example.com",
            "first_name": "John",
            "last_name": "Doe",
            "role": "customer",
            "status": "invalid_status"
        }
        response = client.post("/users/", json=invalid_status_data)
        assert response.status_code == 422
        
        # Test invalid pagination
        response = client.get("/users/?page=0&page_size=0")
        assert response.status_code == 422
        
        # Test invalid page size
        response = client.get("/users/?page_size=1000")
        assert response.status_code == 422
    
    def test_user_with_complete_data(self, client):
        """Test user creation with complete data including address and preferences"""
        # Arrange
        complete_user_data = {
            "email": "complete@example.com",
            "first_name": "Complete",
            "last_name": "User",
            "phone_number": "+1555123456",
            "role": "customer",
            "status": "active",
            "address": {
                "street": "456 Oak Ave",
                "city": "Los Angeles",
                "state": "CA",
                "postal_code": "90210",
                "country": "US"
            },
            "preferences": {
                "email_notifications": True,
                "sms_notifications": True,
                "marketing_emails": True,
                "language": "es",
                "timezone": "America/Los_Angeles",
                "currency": "USD"
            },
            "is_verified": True
        }
        
        # Act
        response = client.post("/users/", json=complete_user_data)
        
        # Assert
        assert response.status_code == 201
        data = response.json()
        assert data["email"] == "complete@example.com"
        assert data["phone_number"] == "+1555123456"
        assert data["address"]["street"] == "456 Oak Ave"
        assert data["address"]["city"] == "Los Angeles"
        assert data["address"]["state"] == "CA"
        assert data["preferences"]["language"] == "es"
        assert data["preferences"]["timezone"] == "America/Los_Angeles"
        assert data["preferences"]["sms_notifications"] is True
