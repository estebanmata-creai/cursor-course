# Integration Tests for Products Repository
# Test SQLAlchemy repository implementation with real database

import pytest
from decimal import Decimal
from datetime import datetime

from src.products.infrastructure.repositories.sqlalchemy_product_repository import SQLAlchemyProductRepository
from src.products.domain.entities import Product, ProductSearchCriteria
from src.products.domain.value_objects import (
    ProductId, ProductName, Money, Stock, SKU, Category, ProductDescription
)


@pytest.mark.integration
@pytest.mark.products
class TestSQLAlchemyProductRepository:
    """Test SQLAlchemy Product Repository"""
    
    @pytest.fixture
    def repository(self, test_session):
        return SQLAlchemyProductRepository(test_session)
    
    @pytest.fixture
    def sample_product(self):
        return Product(
            id=None,
            name=ProductName("Test Product"),
            price=Money(Decimal("99.99"), "USD"),
            stock=Stock(quantity=10, min_stock=5, max_stock=100),
            category=Category("Electronics", "electronics"),
            sku=SKU("TEST-001"),
            description=ProductDescription("Test product description"),
            is_active=True,
            is_featured=False
        )
    
    @pytest.mark.asyncio
    async def test_save_create_product(self, repository, sample_product):
        """Test creating a new product"""
        # Act
        saved_product = await repository.save(sample_product)
        
        # Assert
        assert saved_product.id is not None
        assert saved_product.id.value > 0
        assert saved_product.name.value == "Test Product"
        assert saved_product.price.amount == Decimal("99.99")
        assert saved_product.sku.value == "TEST-001"
        assert saved_product.is_active is True
    
    @pytest.mark.asyncio
    async def test_save_update_product(self, repository, sample_product):
        """Test updating an existing product"""
        # Arrange - Create product first
        created_product = await repository.save(sample_product)
        created_product.name = ProductName("Updated Product")
        created_product.price = Money(Decimal("149.99"), "USD")
        created_product.is_featured = True
        
        # Act
        updated_product = await repository.save(created_product)
        
        # Assert
        assert updated_product.id == created_product.id
        assert updated_product.name.value == "Updated Product"
        assert updated_product.price.amount == Decimal("149.99")
        assert updated_product.is_featured is True
    
    @pytest.mark.asyncio
    async def test_get_by_id_success(self, repository, sample_product):
        """Test getting product by ID"""
        # Arrange
        saved_product = await repository.save(sample_product)
        product_id = saved_product.id
        
        # Act
        retrieved_product = await repository.get_by_id(product_id)
        
        # Assert
        assert retrieved_product is not None
        assert retrieved_product.id == product_id
        assert retrieved_product.name.value == "Test Product"
        assert retrieved_product.sku.value == "TEST-001"
    
    @pytest.mark.asyncio
    async def test_get_by_id_not_found(self, repository):
        """Test getting product by non-existent ID"""
        # Arrange
        non_existent_id = ProductId(99999)
        
        # Act
        retrieved_product = await repository.get_by_id(non_existent_id)
        
        # Assert
        assert retrieved_product is None
    
    @pytest.mark.asyncio
    async def test_get_by_sku_success(self, repository, sample_product):
        """Test getting product by SKU"""
        # Arrange
        saved_product = await repository.save(sample_product)
        sku = saved_product.sku
        
        # Act
        retrieved_product = await repository.get_by_sku(sku)
        
        # Assert
        assert retrieved_product is not None
        assert retrieved_product.sku == sku
        assert retrieved_product.name.value == "Test Product"
    
    @pytest.mark.asyncio
    async def test_get_by_sku_not_found(self, repository):
        """Test getting product by non-existent SKU"""
        # Arrange
        non_existent_sku = SKU("NON-EXISTENT")
        
        # Act
        retrieved_product = await repository.get_by_sku(non_existent_sku)
        
        # Assert
        assert retrieved_product is None
    
    @pytest.mark.asyncio
    async def test_list_products_all(self, repository, sample_product):
        """Test listing all products"""
        # Arrange
        await repository.save(sample_product)
        
        # Create another product
        another_product = Product(
            id=None,
            name=ProductName("Another Product"),
            price=Money(Decimal("199.99"), "USD"),
            stock=Stock(quantity=5, min_stock=2, max_stock=50),
            category=Category("Books", "books"),
            sku=SKU("TEST-002"),
            description=ProductDescription("Another product description"),
            is_active=True,
            is_featured=True
        )
        await repository.save(another_product)
        
        # Act
        criteria = ProductSearchCriteria()
        result = await repository.list(criteria, page=1, page_size=10)
        
        # Assert
        assert result.total_count >= 2
        assert len(result.products) >= 2
        assert result.page == 1
        assert result.page_size == 10
        assert result.total_pages >= 1
    
    @pytest.mark.asyncio
    async def test_list_products_by_category(self, repository, sample_product):
        """Test listing products by category"""
        # Arrange
        await repository.save(sample_product)
        
        # Create product in different category
        book_product = Product(
            id=None,
            name=ProductName("Book Product"),
            price=Money(Decimal("29.99"), "USD"),
            stock=Stock(quantity=20, min_stock=5, max_stock=100),
            category=Category("Books", "books"),
            sku=SKU("BOOK-001"),
            description=ProductDescription("Book description"),
            is_active=True,
            is_featured=False
        )
        await repository.save(book_product)
        
        # Act
        criteria = ProductSearchCriteria(category="Electronics")
        result = await repository.list(criteria, page=1, page_size=10)
        
        # Assert
        assert result.total_count >= 1
        assert all(p.category.name == "Electronics" for p in result.products)
    
    @pytest.mark.asyncio
    async def test_list_products_by_price_range(self, repository, sample_product):
        """Test listing products by price range"""
        # Arrange
        await repository.save(sample_product)
        
        # Create expensive product
        expensive_product = Product(
            id=None,
            name=ProductName("Expensive Product"),
            price=Money(Decimal("999.99"), "USD"),
            stock=Stock(quantity=1, min_stock=0, max_stock=10),
            category=Category("Electronics", "electronics"),
            sku=SKU("EXP-001"),
            description=ProductDescription("Expensive product"),
            is_active=True,
            is_featured=True
        )
        await repository.save(expensive_product)
        
        # Act
        criteria = ProductSearchCriteria(
            min_price=Money(Decimal("50.00"), "USD"),
            max_price=Money(Decimal("200.00"), "USD")
        )
        result = await repository.list(criteria, page=1, page_size=10)
        
        # Assert
        assert result.total_count >= 1
        assert all(
            Decimal("50.00") <= p.price.amount <= Decimal("200.00")
            for p in result.products
        )
    
    @pytest.mark.asyncio
    async def test_list_products_by_search_term(self, repository, sample_product):
        """Test listing products by search term"""
        # Arrange
        await repository.save(sample_product)
        
        # Act
        criteria = ProductSearchCriteria(search_term="Test")
        result = await repository.list(criteria, page=1, page_size=10)
        
        # Assert
        assert result.total_count >= 1
        assert any("Test" in p.name.value for p in result.products)
    
    @pytest.mark.asyncio
    async def test_list_products_by_active_status(self, repository, sample_product):
        """Test listing products by active status"""
        # Arrange
        await repository.save(sample_product)
        
        # Create inactive product
        inactive_product = Product(
            id=None,
            name=ProductName("Inactive Product"),
            price=Money(Decimal("49.99"), "USD"),
            stock=Stock(quantity=0, min_stock=0, max_stock=10),
            category=Category("Electronics", "electronics"),
            sku=SKU("INACTIVE-001"),
            description=ProductDescription("Inactive product"),
            is_active=False,
            is_featured=False
        )
        await repository.save(inactive_product)
        
        # Act
        criteria = ProductSearchCriteria(is_active=True)
        result = await repository.list(criteria, page=1, page_size=10)
        
        # Assert
        assert result.total_count >= 1
        assert all(p.is_active for p in result.products)
    
    @pytest.mark.asyncio
    async def test_list_products_pagination(self, repository):
        """Test product listing pagination"""
        # Arrange - Create multiple products
        for i in range(5):
            product = Product(
                id=None,
                name=ProductName(f"Product {i}"),
                price=Money(Decimal(f"{99.99 + i}"), "USD"),
                stock=Stock(quantity=10, min_stock=5, max_stock=100),
                category=Category("Electronics", "electronics"),
                sku=SKU(f"PAG-{i:03d}"),
                description=ProductDescription(f"Product {i} description"),
                is_active=True,
                is_featured=False
            )
            await repository.save(product)
        
        # Act - Get first page
        criteria = ProductSearchCriteria()
        result = await repository.list(criteria, page=1, page_size=2)
        
        # Assert
        assert result.total_count >= 5
        assert len(result.products) == 2
        assert result.page == 1
        assert result.page_size == 2
        assert result.total_pages >= 3
        assert result.has_next_page is True
        assert result.has_previous_page is False
    
    @pytest.mark.asyncio
    async def test_delete_product(self, repository, sample_product):
        """Test deleting a product"""
        # Arrange
        saved_product = await repository.save(sample_product)
        product_id = saved_product.id
        
        # Act
        await repository.delete(product_id)
        
        # Assert
        deleted_product = await repository.get_by_id(product_id)
        assert deleted_product is None
    
    @pytest.mark.asyncio
    async def test_exists_by_sku(self, repository, sample_product):
        """Test checking if product exists by SKU"""
        # Arrange
        await repository.save(sample_product)
        sku = sample_product.sku
        non_existent_sku = SKU("NON-EXISTENT")
        
        # Act
        exists = await repository.exists_by_sku(sku)
        not_exists = await repository.exists_by_sku(non_existent_sku)
        
        # Assert
        assert exists is True
        assert not_exists is False
    
    @pytest.mark.asyncio
    async def test_count_products(self, repository, sample_product):
        """Test counting products"""
        # Arrange
        await repository.save(sample_product)
        
        # Create another product
        another_product = Product(
            id=None,
            name=ProductName("Another Product"),
            price=Money(Decimal("199.99"), "USD"),
            stock=Stock(quantity=5, min_stock=2, max_stock=50),
            category=Category("Books", "books"),
            sku=SKU("TEST-002"),
            description=ProductDescription("Another product description"),
            is_active=True,
            is_featured=True
        )
        await repository.save(another_product)
        
        # Act
        criteria = ProductSearchCriteria()
        count = await repository.count(criteria)
        
        # Assert
        assert count >= 2
    
    @pytest.mark.asyncio
    async def test_get_featured_products(self, repository, sample_product):
        """Test getting featured products"""
        # Arrange
        sample_product.is_featured = True
        await repository.save(sample_product)
        
        # Create non-featured product
        non_featured = Product(
            id=None,
            name=ProductName("Non-Featured Product"),
            price=Money(Decimal("49.99"), "USD"),
            stock=Stock(quantity=10, min_stock=5, max_stock=100),
            category=Category("Electronics", "electronics"),
            sku=SKU("NON-FEATURED-001"),
            description=ProductDescription("Non-featured product"),
            is_active=True,
            is_featured=False
        )
        await repository.save(non_featured)
        
        # Act
        featured_products = await repository.get_featured_products(limit=10)
        
        # Assert
        assert len(featured_products) >= 1
        assert all(p.is_featured for p in featured_products)
    
    @pytest.mark.asyncio
    async def test_get_low_stock_products(self, repository):
        """Test getting low stock products"""
        # Arrange - Create product with low stock
        low_stock_product = Product(
            id=None,
            name=ProductName("Low Stock Product"),
            price=Money(Decimal("99.99"), "USD"),
            stock=Stock(quantity=2, min_stock=5, max_stock=100),  # Below min stock
            category=Category("Electronics", "electronics"),
            sku=SKU("LOW-STOCK-001"),
            description=ProductDescription("Low stock product"),
            is_active=True,
            is_featured=False
        )
        await repository.save(low_stock_product)
        
        # Create product with normal stock
        normal_stock_product = Product(
            id=None,
            name=ProductName("Normal Stock Product"),
            price=Money(Decimal("149.99"), "USD"),
            stock=Stock(quantity=10, min_stock=5, max_stock=100),  # Above min stock
            category=Category("Electronics", "electronics"),
            sku=SKU("NORMAL-STOCK-001"),
            description=ProductDescription("Normal stock product"),
            is_active=True,
            is_featured=False
        )
        await repository.save(normal_stock_product)
        
        # Act
        low_stock_products = await repository.get_low_stock_products(limit=10)
        
        # Assert
        assert len(low_stock_products) >= 1
        assert all(p.stock.is_low_stock() for p in low_stock_products)
    
    @pytest.mark.asyncio
    async def test_search_by_name(self, repository, sample_product):
        """Test searching products by name"""
        # Arrange
        await repository.save(sample_product)
        
        # Act
        search_results = await repository.search_by_name("Test", limit=10)
        
        # Assert
        assert len(search_results) >= 1
        assert any("Test" in p.name.value for p in search_results)
