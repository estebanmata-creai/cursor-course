# Products Domain Module
# Exports for domain layer

from .entities import Product, ProductSearchCriteria, ProductListResult
from .value_objects import (
    ProductId, ProductName, Money, Stock, SKU, Category, ProductDescription
)
from .repositories import ProductRepository, UnitOfWork
from .errors import (
    ProductDomainError,
    ProductNotFoundError,
    ProductAlreadyExistsError,
    InvalidProductDataError,
    InsufficientStockError,
    ProductInactiveError,
    InvalidPriceError,
    InvalidStockError,
    DuplicateSKUError,
    CategoryNotFoundError
)

__all__ = [
    # Entities
    "Product",
    "ProductSearchCriteria", 
    "ProductListResult",
    
    # Value Objects
    "ProductId",
    "ProductName",
    "Money",
    "Stock",
    "SKU",
    "Category",
    "ProductDescription",
    
    # Repositories
    "ProductRepository",
    "UnitOfWork",
    
    # Errors
    "ProductDomainError",
    "ProductNotFoundError",
    "ProductAlreadyExistsError",
    "InvalidProductDataError",
    "InsufficientStockError",
    "ProductInactiveError",
    "InvalidPriceError",
    "InvalidStockError",
    "DuplicateSKUError",
    "CategoryNotFoundError",
]