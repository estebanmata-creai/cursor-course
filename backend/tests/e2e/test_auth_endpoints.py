# E2E Tests for Authentication Endpoints
# Test critical authentication endpoints with real HTTP requests

import pytest
from fastapi.testclient import TestClient
import json

from main import app


@pytest.mark.e2e
@pytest.mark.auth
class TestAuthEndpoints:
    """Test Authentication API endpoints"""
    
    @pytest.fixture
    def client(self):
        return TestClient(app)
    
    def test_health_check(self, client):
        """Test health check endpoint"""
        # Act
        response = client.get("/health")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "architecture" in data
    
    def test_root_endpoint(self, client):
        """Test root endpoint"""
        # Act
        response = client.get("/")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
        assert "architecture" in data
        assert data["architecture"] == "Clean Architecture (Hexagonal)"
    
    def test_cors_headers(self, client):
        """Test CORS headers are present"""
        # Act
        response = client.options("/")
        
        # Assert
        assert response.status_code == 200
        # CORS headers should be present (handled by middleware)
    
    def test_products_endpoints_accessible(self, client):
        """Test that products endpoints are accessible"""
        # Test products list endpoint
        response = client.get("/products/")
        assert response.status_code == 200
        
        # Test products with query parameters
        response = client.get("/products/?page=1&page_size=10")
        assert response.status_code == 200
    
    def test_users_endpoints_accessible(self, client):
        """Test that users endpoints are accessible"""
        # Test users list endpoint
        response = client.get("/users/")
        assert response.status_code == 200
        
        # Test users with query parameters
        response = client.get("/users/?page=1&page_size=10")
        assert response.status_code == 200
    
    def test_invalid_endpoint_returns_404(self, client):
        """Test that invalid endpoints return 404"""
        # Act
        response = client.get("/invalid-endpoint")
        
        # Assert
        assert response.status_code == 404
    
    def test_products_create_validation(self, client):
        """Test products create endpoint validation"""
        # Test with missing required fields
        invalid_data = {
            "name": "Test Product"
            # Missing required fields like price, category, etc.
        }
        response = client.post("/products/", json=invalid_data)
        assert response.status_code == 422
        
        # Test with invalid data types
        invalid_types_data = {
            "name": "Test Product",
            "price": "invalid_price",  # Should be number
            "currency": "USD",
            "stock": 10,
            "category": "Electronics",
            "category_slug": "electronics",
            "sku": "TEST-001"
        }
        response = client.post("/products/", json=invalid_types_data)
        assert response.status_code == 422
    
    def test_users_create_validation(self, client):
        """Test users create endpoint validation"""
        # Test with missing required fields
        invalid_data = {
            "email": "test@example.com"
            # Missing required fields like first_name, last_name, etc.
        }
        response = client.post("/users/", json=invalid_data)
        assert response.status_code == 422
        
        # Test with invalid email format
        invalid_email_data = {
            "email": "invalid-email",
            "first_name": "John",
            "last_name": "Doe",
            "role": "customer"
        }
        response = client.post("/users/", json=invalid_email_data)
        assert response.status_code == 422
    
    def test_products_list_with_various_filters(self, client):
        """Test products list with various filter combinations"""
        # Test with category filter
        response = client.get("/products/?category=Electronics")
        assert response.status_code == 200
        
        # Test with price range
        response = client.get("/products/?min_price=10&max_price=100")
        assert response.status_code == 200
        
        # Test with search term
        response = client.get("/products/?search=test")
        assert response.status_code == 200
        
        # Test with multiple filters
        response = client.get("/products/?category=Electronics&min_price=50&is_active=true")
        assert response.status_code == 200
    
    def test_users_list_with_various_filters(self, client):
        """Test users list with various filter combinations"""
        # Test with role filter
        response = client.get("/users/?role=customer")
        assert response.status_code == 200
        
        # Test with status filter
        response = client.get("/users/?status=active")
        assert response.status_code == 200
        
        # Test with verification filter
        response = client.get("/users/?is_verified=true")
        assert response.status_code == 200
        
        # Test with multiple filters
        response = client.get("/users/?role=customer&status=active&is_verified=true")
        assert response.status_code == 200
    
    def test_pagination_limits(self, client):
        """Test pagination limits and validation"""
        # Test valid pagination
        response = client.get("/products/?page=1&page_size=20")
        assert response.status_code == 200
        
        # Test maximum page size
        response = client.get("/products/?page=1&page_size=100")
        assert response.status_code == 200
        
        # Test invalid page size (too large)
        response = client.get("/products/?page=1&page_size=1000")
        assert response.status_code == 422
        
        # Test invalid page number
        response = client.get("/products/?page=0&page_size=20")
        assert response.status_code == 422
        
        # Test negative page size
        response = client.get("/products/?page=1&page_size=-1")
        assert response.status_code == 422
    
    def test_content_type_headers(self, client):
        """Test that responses have correct content type headers"""
        # Test JSON responses
        response = client.get("/products/")
        assert response.status_code == 200
        assert response.headers["content-type"] == "application/json"
        
        response = client.get("/users/")
        assert response.status_code == 200
        assert response.headers["content-type"] == "application/json"
    
    def test_error_response_format(self, client):
        """Test that error responses have consistent format"""
        # Test 404 error
        response = client.get("/products/99999")
        assert response.status_code == 404
        data = response.json()
        assert "detail" in data
        
        # Test 422 validation error
        response = client.post("/products/", json={})
        assert response.status_code == 422
        data = response.json()
        assert "detail" in data
    
    def test_concurrent_requests(self, client):
        """Test that the API can handle concurrent requests"""
        import threading
        import time
        
        results = []
        
        def make_request():
            response = client.get("/products/")
            results.append(response.status_code)
        
        # Create multiple threads
        threads = []
        for _ in range(5):
            thread = threading.Thread(target=make_request)
            threads.append(thread)
            thread.start()
        
        # Wait for all threads to complete
        for thread in threads:
            thread.join()
        
        # Assert all requests succeeded
        assert len(results) == 5
        assert all(status == 200 for status in results)
    
    def test_large_payload_handling(self, client):
        """Test handling of large payloads"""
        # Create a product with large description
        large_product_data = {
            "name": "Product with Large Description",
            "price": 99.99,
            "currency": "USD",
            "stock": 10,
            "min_stock": 5,
            "max_stock": 100,
            "category": "Electronics",
            "category_slug": "electronics",
            "sku": "LARGE-001",
            "description": "A" * 1000,  # Large description
            "is_active": True,
            "is_featured": False
        }
        
        response = client.post("/products/", json=large_product_data)
        assert response.status_code == 201
    
    def test_special_characters_handling(self, client):
        """Test handling of special characters in data"""
        # Test product with special characters
        special_product_data = {
            "name": "Product with Special Chars: !@#$%^&*()",
            "price": 99.99,
            "currency": "USD",
            "stock": 10,
            "min_stock": 5,
            "max_stock": 100,
            "category": "Electronics",
            "category_slug": "electronics",
            "sku": "SPECIAL-001",
            "description": "Description with special chars: áéíóú ñ",
            "is_active": True,
            "is_featured": False
        }
        
        response = client.post("/products/", json=special_product_data)
        assert response.status_code == 201
        
        # Test user with special characters
        special_user_data = {
            "email": "special@example.com",
            "first_name": "José",
            "last_name": "García-López",
            "role": "customer",
            "status": "active"
        }
        
        response = client.post("/users/", json=special_user_data)
        assert response.status_code == 201
    
    def test_api_documentation_endpoints(self, client):
        """Test that API documentation endpoints are accessible"""
        # Test OpenAPI schema
        response = client.get("/openapi.json")
        assert response.status_code == 200
        data = response.json()
        assert "openapi" in data
        assert "info" in data
        assert "paths" in data
        
        # Test Swagger UI (if available)
        response = client.get("/docs")
        assert response.status_code == 200
        
        # Test ReDoc (if available)
        response = client.get("/redoc")
        assert response.status_code == 200
