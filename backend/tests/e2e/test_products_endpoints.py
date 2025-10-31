# E2E Tests for Products Endpoints
# Test critical product endpoints with real HTTP requests

import pytest
from fastapi.testclient import TestClient
from decimal import Decimal
import json

from main import app


@pytest.mark.e2e
@pytest.mark.products
class TestProductsEndpoints:
    """Test Products API endpoints"""
    
    @pytest.fixture
    def client(self):
        return TestClient(app)
    
    @pytest.fixture
    def sample_product_data(self):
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
    
    def test_create_product_success(self, client, sample_product_data):
        """Test successful product creation"""
        # Act
        response = client.post("/products/", json=sample_product_data)
        
        # Assert
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "Test Product"
        assert data["price"] == 99.99
        assert data["currency"] == "USD"
        assert data["stock"] == 10
        assert data["category"] == "Electronics"
        assert data["sku"] == "TEST-001"
        assert data["is_active"] is True
        assert data["is_featured"] is False
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data
    
    def test_create_product_invalid_data(self, client):
        """Test product creation with invalid data"""
        # Arrange
        invalid_data = {
            "name": "",  # Invalid: empty name
            "price": 99.99,
            "currency": "USD",
            "stock": 10,
            "category": "Electronics",
            "category_slug": "electronics",
            "sku": "TEST-001"
        }
        
        # Act
        response = client.post("/products/", json=invalid_data)
        
        # Assert
        assert response.status_code == 400
    
    def test_create_product_duplicate_sku(self, client, sample_product_data):
        """Test product creation with duplicate SKU"""
        # Arrange - Create first product
        client.post("/products/", json=sample_product_data)
        
        # Create second product with same SKU
        duplicate_data = sample_product_data.copy()
        duplicate_data["name"] = "Different Product"
        
        # Act
        response = client.post("/products/", json=duplicate_data)
        
        # Assert
        assert response.status_code == 409
    
    def test_get_product_success(self, client, sample_product_data):
        """Test successful product retrieval"""
        # Arrange - Create product
        create_response = client.post("/products/", json=sample_product_data)
        product_id = create_response.json()["id"]
        
        # Act
        response = client.get(f"/products/{product_id}")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == product_id
        assert data["name"] == "Test Product"
        assert data["price"] == 99.99
        assert data["sku"] == "TEST-001"
    
    def test_get_product_not_found(self, client):
        """Test product retrieval when product not found"""
        # Act
        response = client.get("/products/99999")
        
        # Assert
        assert response.status_code == 404
    
    def test_list_products_success(self, client, sample_product_data):
        """Test successful product listing"""
        # Arrange - Create multiple products
        for i in range(3):
            product_data = sample_product_data.copy()
            product_data["name"] = f"Product {i}"
            product_data["sku"] = f"TEST-{i:03d}"
            client.post("/products/", json=product_data)
        
        # Act
        response = client.get("/products/")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert "products" in data
        assert "total_count" in data
        assert "page" in data
        assert "page_size" in data
        assert "total_pages" in data
        assert "has_next_page" in data
        assert "has_previous_page" in data
        assert len(data["products"]) >= 3
    
    def test_list_products_with_filters(self, client, sample_product_data):
        """Test product listing with filters"""
        # Arrange - Create products in different categories
        electronics_data = sample_product_data.copy()
        electronics_data["category"] = "Electronics"
        electronics_data["sku"] = "ELEC-001"
        client.post("/products/", json=electronics_data)
        
        books_data = sample_product_data.copy()
        books_data["name"] = "Test Book"
        books_data["category"] = "Books"
        books_data["category_slug"] = "books"
        books_data["sku"] = "BOOK-001"
        client.post("/products/", json=books_data)
        
        # Act - Filter by category
        response = client.get("/products/?category=Electronics")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert all(p["category"] == "Electronics" for p in data["products"])
    
    def test_list_products_pagination(self, client, sample_product_data):
        """Test product listing pagination"""
        # Arrange - Create multiple products
        for i in range(5):
            product_data = sample_product_data.copy()
            product_data["name"] = f"Product {i}"
            product_data["sku"] = f"PAG-{i:03d}"
            client.post("/products/", json=product_data)
        
        # Act - Get first page
        response = client.get("/products/?page=1&page_size=2")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["page"] == 1
        assert data["page_size"] == 2
        assert len(data["products"]) == 2
        assert data["has_next_page"] is True
        assert data["has_previous_page"] is False
    
    def test_update_product_success(self, client, sample_product_data):
        """Test successful product update"""
        # Arrange - Create product
        create_response = client.post("/products/", json=sample_product_data)
        product_id = create_response.json()["id"]
        
        update_data = {
            "name": "Updated Product",
            "price": 149.99,
            "description": "Updated description",
            "is_featured": True
        }
        
        # Act
        response = client.put(f"/products/{product_id}", json=update_data)
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == product_id
        assert data["name"] == "Updated Product"
        assert data["price"] == 149.99
        assert data["description"] == "Updated description"
        assert data["is_featured"] is True
    
    def test_update_product_not_found(self, client):
        """Test product update when product not found"""
        # Arrange
        update_data = {"name": "Updated Product"}
        
        # Act
        response = client.put("/products/99999", json=update_data)
        
        # Assert
        assert response.status_code == 404
    
    def test_delete_product_success(self, client, sample_product_data):
        """Test successful product deletion"""
        # Arrange - Create product
        create_response = client.post("/products/", json=sample_product_data)
        product_id = create_response.json()["id"]
        
        # Act
        response = client.delete(f"/products/{product_id}")
        
        # Assert
        assert response.status_code == 204
        
        # Verify product is deleted
        get_response = client.get(f"/products/{product_id}")
        assert get_response.status_code == 404
    
    def test_delete_product_not_found(self, client):
        """Test product deletion when product not found"""
        # Act
        response = client.delete("/products/99999")
        
        # Assert
        assert response.status_code == 404
    
    def test_list_products_search(self, client, sample_product_data):
        """Test product listing with search"""
        # Arrange - Create products with searchable names
        searchable_data = sample_product_data.copy()
        searchable_data["name"] = "Laptop Computer"
        searchable_data["sku"] = "LAPTOP-001"
        client.post("/products/", json=searchable_data)
        
        other_data = sample_product_data.copy()
        other_data["name"] = "Desktop Monitor"
        other_data["sku"] = "MONITOR-001"
        client.post("/products/", json=other_data)
        
        # Act - Search for "Laptop"
        response = client.get("/products/?search=Laptop")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert any("Laptop" in p["name"] for p in data["products"])
    
    def test_list_products_price_range(self, client, sample_product_data):
        """Test product listing with price range filter"""
        # Arrange - Create products with different prices
        cheap_data = sample_product_data.copy()
        cheap_data["name"] = "Cheap Product"
        cheap_data["price"] = 29.99
        cheap_data["sku"] = "CHEAP-001"
        client.post("/products/", json=cheap_data)
        
        expensive_data = sample_product_data.copy()
        expensive_data["name"] = "Expensive Product"
        expensive_data["price"] = 999.99
        expensive_data["sku"] = "EXP-001"
        client.post("/products/", json=expensive_data)
        
        # Act - Filter by price range
        response = client.get("/products/?min_price=50&max_price=200")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert all(50 <= p["price"] <= 200 for p in data["products"])
    
    def test_list_products_featured(self, client, sample_product_data):
        """Test product listing with featured filter"""
        # Arrange - Create featured and non-featured products
        featured_data = sample_product_data.copy()
        featured_data["name"] = "Featured Product"
        featured_data["is_featured"] = True
        featured_data["sku"] = "FEAT-001"
        client.post("/products/", json=featured_data)
        
        regular_data = sample_product_data.copy()
        regular_data["name"] = "Regular Product"
        regular_data["is_featured"] = False
        regular_data["sku"] = "REG-001"
        client.post("/products/", json=regular_data)
        
        # Act - Filter by featured
        response = client.get("/products/?is_featured=true")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert all(p["is_featured"] for p in data["products"])
    
    def test_list_products_active_status(self, client, sample_product_data):
        """Test product listing with active status filter"""
        # Arrange - Create active and inactive products
        active_data = sample_product_data.copy()
        active_data["name"] = "Active Product"
        active_data["is_active"] = True
        active_data["sku"] = "ACT-001"
        client.post("/products/", json=active_data)
        
        inactive_data = sample_product_data.copy()
        inactive_data["name"] = "Inactive Product"
        inactive_data["is_active"] = False
        inactive_data["sku"] = "INACT-001"
        client.post("/products/", json=inactive_data)
        
        # Act - Filter by active status
        response = client.get("/products/?is_active=true")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert all(p["is_active"] for p in data["products"])
    
    def test_products_endpoints_validation(self, client):
        """Test product endpoints with various validation scenarios"""
        # Test invalid price
        invalid_price_data = {
            "name": "Test Product",
            "price": -10.0,  # Invalid: negative price
            "currency": "USD",
            "stock": 10,
            "category": "Electronics",
            "category_slug": "electronics",
            "sku": "INVALID-PRICE"
        }
        response = client.post("/products/", json=invalid_price_data)
        assert response.status_code == 400
        
        # Test invalid stock
        invalid_stock_data = {
            "name": "Test Product",
            "price": 99.99,
            "currency": "USD",
            "stock": -5,  # Invalid: negative stock
            "category": "Electronics",
            "category_slug": "electronics",
            "sku": "INVALID-STOCK"
        }
        response = client.post("/products/", json=invalid_stock_data)
        assert response.status_code == 400
        
        # Test invalid pagination
        response = client.get("/products/?page=0&page_size=0")
        assert response.status_code == 422  # Validation error
        
        # Test invalid page size
        response = client.get("/products/?page_size=1000")  # Too large
        assert response.status_code == 422
