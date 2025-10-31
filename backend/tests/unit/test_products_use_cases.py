# Unit Tests for Products Use Cases
# Test all product use cases with mocking

import pytest
from unittest.mock import AsyncMock, MagicMock
from decimal import Decimal
from datetime import datetime

from src.products.application.use_cases.create_product import CreateProductUseCase
from src.products.application.use_cases.get_product import GetProductUseCase
from src.products.application.use_cases.list_products import ListProductsUseCase
from src.products.application.use_cases.update_product import UpdateProductUseCase
from src.products.application.use_cases.delete_product import DeleteProductUseCase
from src.products.application.dto import (
    ProductCreateRequest, ProductUpdateRequest, ProductListRequest
)
from src.products.domain.entities import Product, ProductListResult
from src.products.domain.value_objects import (
    ProductId, ProductName, Money, Stock, SKU, Category, ProductDescription
)
from src.products.domain.errors import (
    ProductNotFoundError, ProductAlreadyExistsError, InvalidProductDataError
)


@pytest.mark.unit
@pytest.mark.products
class TestCreateProductUseCase:
    """Test CreateProductUseCase"""
    
    @pytest.fixture
    def use_case(self, mock_uow):
        return CreateProductUseCase(mock_uow)
    
    @pytest.fixture
    def valid_request(self):
        return ProductCreateRequest(
            name="Test Product",
            price=Decimal("99.99"),
            currency="USD",
            stock=10,
            min_stock=5,
            max_stock=100,
            category="Electronics",
            category_slug="electronics",
            sku="TEST-001",
            description="Test product description",
            is_active=True,
            is_featured=False
        )
    
    @pytest.mark.asyncio
    async def test_create_product_success(self, use_case, valid_request, mock_uow, mock_products_repository):
        """Test successful product creation"""
        # Arrange
        mock_uow.products = mock_products_repository
        mock_products_repository.exists_by_sku.return_value = False
        
        # Mock the saved product
        saved_product = Product(
            id=ProductId(1),
            name=ProductName("Test Product"),
            price=Money(Decimal("99.99"), "USD"),
            stock=Stock(quantity=10, min_stock=5, max_stock=100),
            category=Category("Electronics", "electronics"),
            sku=SKU("TEST-001"),
            description=ProductDescription("Test product description"),
            is_active=True,
            is_featured=False
        )
        mock_products_repository.save.return_value = saved_product
        
        # Act
        result = await use_case.execute(valid_request)
        
        # Assert
        assert result.id == 1
        assert result.name == "Test Product"
        assert result.price == Decimal("99.99")
        assert result.currency == "USD"
        assert result.stock == 10
        assert result.category == "Electronics"
        assert result.sku == "TEST-001"
        assert result.is_active is True
        assert result.is_featured is False
        
        mock_products_repository.exists_by_sku.assert_called_once()
        mock_products_repository.save.assert_called_once()
        mock_uow.commit.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_create_product_duplicate_sku(self, use_case, valid_request, mock_uow, mock_products_repository):
        """Test product creation with duplicate SKU"""
        # Arrange
        mock_uow.products = mock_products_repository
        mock_products_repository.exists_by_sku.return_value = True
        
        # Act & Assert
        with pytest.raises(ProductAlreadyExistsError):
            await use_case.execute(valid_request)
        
        mock_products_repository.exists_by_sku.assert_called_once()
        mock_products_repository.save.assert_not_called()
        mock_uow.rollback.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_create_product_invalid_data(self, use_case, mock_uow, mock_products_repository):
        """Test product creation with invalid data"""
        # Arrange
        mock_uow.products = mock_products_repository
        invalid_request = ProductCreateRequest(
            name="",  # Invalid: empty name
            price=Decimal("99.99"),
            currency="USD",
            stock=10,
            category="Electronics",
            category_slug="electronics",
            sku="TEST-001"
        )
        
        # Act & Assert
        with pytest.raises(InvalidProductDataError):
            await use_case.execute(invalid_request)
        
        mock_products_repository.exists_by_sku.assert_not_called()
        mock_products_repository.save.assert_not_called()
        mock_uow.rollback.assert_called_once()


@pytest.mark.unit
@pytest.mark.products
class TestGetProductUseCase:
    """Test GetProductUseCase"""
    
    @pytest.fixture
    def use_case(self, mock_uow):
        return GetProductUseCase(mock_uow)
    
    @pytest.mark.asyncio
    async def test_get_product_success(self, use_case, mock_uow, mock_products_repository):
        """Test successful product retrieval"""
        # Arrange
        mock_uow.products = mock_products_repository
        product = Product(
            id=ProductId(1),
            name=ProductName("Test Product"),
            price=Money(Decimal("99.99"), "USD"),
            stock=Stock(quantity=10, min_stock=5, max_stock=100),
            category=Category("Electronics", "electronics"),
            sku=SKU("TEST-001"),
            description=ProductDescription("Test product description"),
            is_active=True,
            is_featured=False
        )
        mock_products_repository.get_by_id.return_value = product
        
        # Act
        result = await use_case.execute(1)
        
        # Assert
        assert result.id == 1
        assert result.name == "Test Product"
        assert result.price == Decimal("99.99")
        assert result.currency == "USD"
        mock_products_repository.get_by_id.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_get_product_not_found(self, use_case, mock_uow, mock_products_repository):
        """Test product retrieval when product not found"""
        # Arrange
        mock_uow.products = mock_products_repository
        mock_products_repository.get_by_id.return_value = None
        
        # Act & Assert
        with pytest.raises(ProductNotFoundError):
            await use_case.execute(1)
        
        mock_products_repository.get_by_id.assert_called_once()


@pytest.mark.unit
@pytest.mark.products
class TestListProductsUseCase:
    """Test ListProductsUseCase"""
    
    @pytest.fixture
    def use_case(self, mock_uow):
        return ListProductsUseCase(mock_uow)
    
    @pytest.mark.asyncio
    async def test_list_products_success(self, use_case, mock_uow, mock_products_repository):
        """Test successful product listing"""
        # Arrange
        mock_uow.products = mock_products_repository
        products = [
            Product(
                id=ProductId(1),
                name=ProductName("Product 1"),
                price=Money(Decimal("99.99"), "USD"),
                stock=Stock(quantity=10, min_stock=5, max_stock=100),
                category=Category("Electronics", "electronics"),
                sku=SKU("TEST-001"),
                description=ProductDescription("Test product 1"),
                is_active=True,
                is_featured=False
            ),
            Product(
                id=ProductId(2),
                name=ProductName("Product 2"),
                price=Money(Decimal("199.99"), "USD"),
                stock=Stock(quantity=5, min_stock=2, max_stock=50),
                category=Category("Electronics", "electronics"),
                sku=SKU("TEST-002"),
                description=ProductDescription("Test product 2"),
                is_active=True,
                is_featured=True
            )
        ]
        result = ProductListResult(
            products=products,
            total_count=2,
            page=1,
            page_size=20,
            total_pages=1
        )
        mock_products_repository.list.return_value = result
        
        request = ProductListRequest(
            page=1,
            page_size=20,
            category="Electronics"
        )
        
        # Act
        response = await use_case.execute(request)
        
        # Assert
        assert len(response.products) == 2
        assert response.total_count == 2
        assert response.page == 1
        assert response.page_size == 20
        assert response.total_pages == 1
        assert response.has_next_page is False
        assert response.has_previous_page is False
        
        mock_products_repository.list.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_list_products_empty(self, use_case, mock_uow, mock_products_repository):
        """Test product listing with no results"""
        # Arrange
        mock_uow.products = mock_products_repository
        result = ProductListResult(
            products=[],
            total_count=0,
            page=1,
            page_size=20,
            total_pages=0
        )
        mock_products_repository.list.return_value = result
        
        request = ProductListRequest(page=1, page_size=20)
        
        # Act
        response = await use_case.execute(request)
        
        # Assert
        assert len(response.products) == 0
        assert response.total_count == 0
        assert response.is_empty is True


@pytest.mark.unit
@pytest.mark.products
class TestUpdateProductUseCase:
    """Test UpdateProductUseCase"""
    
    @pytest.fixture
    def use_case(self, mock_uow):
        return UpdateProductUseCase(mock_uow)
    
    @pytest.mark.asyncio
    async def test_update_product_success(self, use_case, mock_uow, mock_products_repository):
        """Test successful product update"""
        # Arrange
        mock_uow.products = mock_products_repository
        existing_product = Product(
            id=ProductId(1),
            name=ProductName("Original Product"),
            price=Money(Decimal("99.99"), "USD"),
            stock=Stock(quantity=10, min_stock=5, max_stock=100),
            category=Category("Electronics", "electronics"),
            sku=SKU("TEST-001"),
            description=ProductDescription("Original description"),
            is_active=True,
            is_featured=False
        )
        mock_products_repository.get_by_id.return_value = existing_product
        
        updated_product = Product(
            id=ProductId(1),
            name=ProductName("Updated Product"),
            price=Money(Decimal("149.99"), "USD"),
            stock=Stock(quantity=15, min_stock=5, max_stock=100),
            category=Category("Electronics", "electronics"),
            sku=SKU("TEST-001"),
            description=ProductDescription("Updated description"),
            is_active=True,
            is_featured=True
        )
        mock_products_repository.save.return_value = updated_product
        
        request = ProductUpdateRequest(
            name="Updated Product",
            price=Decimal("149.99"),
            description="Updated description",
            is_featured=True
        )
        
        # Act
        result = await use_case.execute(1, request)
        
        # Assert
        assert result.id == 1
        assert result.name == "Updated Product"
        assert result.price == Decimal("149.99")
        assert result.is_featured is True
        
        mock_products_repository.get_by_id.assert_called_once()
        mock_products_repository.save.assert_called_once()
        mock_uow.commit.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_update_product_not_found(self, use_case, mock_uow, mock_products_repository):
        """Test product update when product not found"""
        # Arrange
        mock_uow.products = mock_products_repository
        mock_products_repository.get_by_id.return_value = None
        
        request = ProductUpdateRequest(name="Updated Product")
        
        # Act & Assert
        with pytest.raises(ProductNotFoundError):
            await use_case.execute(1, request)
        
        mock_products_repository.get_by_id.assert_called_once()
        mock_products_repository.save.assert_not_called()
        mock_uow.rollback.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_update_product_invalid_data(self, use_case, mock_uow, mock_products_repository):
        """Test product update with invalid data"""
        # Arrange
        mock_uow.products = mock_products_repository
        existing_product = Product(
            id=ProductId(1),
            name=ProductName("Original Product"),
            price=Money(Decimal("99.99"), "USD"),
            stock=Stock(quantity=10, min_stock=5, max_stock=100),
            category=Category("Electronics", "electronics"),
            sku=SKU("TEST-001"),
            description=ProductDescription("Original description"),
            is_active=True,
            is_featured=False
        )
        mock_products_repository.get_by_id.return_value = existing_product
        
        request = ProductUpdateRequest(
            name="",  # Invalid: empty name
            price=Decimal("149.99")
        )
        
        # Act & Assert
        with pytest.raises(InvalidProductDataError):
            await use_case.execute(1, request)
        
        mock_products_repository.get_by_id.assert_called_once()
        mock_products_repository.save.assert_not_called()
        mock_uow.rollback.assert_called_once()


@pytest.mark.unit
@pytest.mark.products
class TestDeleteProductUseCase:
    """Test DeleteProductUseCase"""
    
    @pytest.fixture
    def use_case(self, mock_uow):
        return DeleteProductUseCase(mock_uow)
    
    @pytest.mark.asyncio
    async def test_delete_product_success(self, use_case, mock_uow, mock_products_repository):
        """Test successful product deletion"""
        # Arrange
        mock_uow.products = mock_products_repository
        existing_product = Product(
            id=ProductId(1),
            name=ProductName("Test Product"),
            price=Money(Decimal("99.99"), "USD"),
            stock=Stock(quantity=10, min_stock=5, max_stock=100),
            category=Category("Electronics", "electronics"),
            sku=SKU("TEST-001"),
            description=ProductDescription("Test product description"),
            is_active=True,
            is_featured=False
        )
        mock_products_repository.get_by_id.return_value = existing_product
        
        # Act
        await use_case.execute(1)
        
        # Assert
        mock_products_repository.get_by_id.assert_called_once()
        mock_products_repository.delete.assert_called_once()
        mock_uow.commit.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_delete_product_not_found(self, use_case, mock_uow, mock_products_repository):
        """Test product deletion when product not found"""
        # Arrange
        mock_uow.products = mock_products_repository
        mock_products_repository.get_by_id.return_value = None
        
        # Act & Assert
        with pytest.raises(ProductNotFoundError):
            await use_case.execute(1)
        
        mock_products_repository.get_by_id.assert_called_once()
        mock_products_repository.delete.assert_not_called()
        mock_uow.rollback.assert_called_once()
