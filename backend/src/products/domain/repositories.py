# Repository Interfaces for Products Domain
# Abstract interfaces that define contracts for data access

from abc import ABC, abstractmethod
from typing import List, Optional
from .entities import Product, ProductSearchCriteria, ProductListResult
from .value_objects import ProductId, SKU


class ProductRepository(ABC):
    """Abstract repository interface for Product aggregate"""
    
    @abstractmethod
    async def get_by_id(self, product_id: ProductId) -> Optional[Product]:
        """Get a product by its ID"""
        pass
    
    @abstractmethod
    async def get_by_sku(self, sku: SKU) -> Optional[Product]:
        """Get a product by its SKU"""
        pass
    
    @abstractmethod
    async def list(self, criteria: ProductSearchCriteria, page: int = 1, page_size: int = 20) -> ProductListResult:
        """List products with search criteria and pagination"""
        pass
    
    @abstractmethod
    async def save(self, product: Product) -> Product:
        """Save a product (create or update)"""
        pass
    
    @abstractmethod
    async def delete(self, product_id: ProductId) -> None:
        """Delete a product by ID"""
        pass
    
    @abstractmethod
    async def exists_by_sku(self, sku: SKU) -> bool:
        """Check if a product exists with the given SKU"""
        pass
    
    @abstractmethod
    async def count(self, criteria: ProductSearchCriteria) -> int:
        """Count products matching the criteria"""
        pass
    
    @abstractmethod
    async def get_featured_products(self, limit: int = 10) -> List[Product]:
        """Get featured products"""
        pass
    
    @abstractmethod
    async def get_low_stock_products(self, limit: int = 10) -> List[Product]:
        """Get products with low stock"""
        pass
    
    @abstractmethod
    async def search_by_name(self, search_term: str, limit: int = 20) -> List[Product]:
        """Search products by name"""
        pass


class UnitOfWork(ABC):
    """Abstract Unit of Work interface for transaction management"""
    
    @property
    @abstractmethod
    def products(self) -> ProductRepository:
        """Get the products repository"""
        pass
    
    @abstractmethod
    async def __aenter__(self):
        """Async context manager entry"""
        pass
    
    @abstractmethod
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit with transaction handling"""
        pass
    
    @abstractmethod
    async def commit(self) -> None:
        """Commit the current transaction"""
        pass
    
    @abstractmethod
    async def rollback(self) -> None:
        """Rollback the current transaction"""
        pass