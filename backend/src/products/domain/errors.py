# Domain Errors for Products
# Custom exceptions for domain-specific error conditions

from typing import Optional


class ProductDomainError(Exception):
    """Base exception for product domain errors"""
    pass


class ProductNotFoundError(ProductDomainError):
    """Raised when a product is not found"""
    
    def __init__(self, product_id: int, message: Optional[str] = None):
        self.product_id = product_id
        if message is None:
            message = f"Product with ID {product_id} not found"
        super().__init__(message)


class ProductAlreadyExistsError(ProductDomainError):
    """Raised when trying to create a product that already exists"""
    
    def __init__(self, sku: str, message: Optional[str] = None):
        self.sku = sku
        if message is None:
            message = f"Product with SKU {sku} already exists"
        super().__init__(message)


class InvalidProductDataError(ProductDomainError):
    """Raised when product data is invalid"""
    
    def __init__(self, field: str, value: any, message: Optional[str] = None):
        self.field = field
        self.value = value
        if message is None:
            message = f"Invalid value for {field}: {value}"
        super().__init__(message)


class InsufficientStockError(ProductDomainError):
    """Raised when there's not enough stock to fulfill a request"""
    
    def __init__(self, requested_quantity: int, available_quantity: int, message: Optional[str] = None):
        self.requested_quantity = requested_quantity
        self.available_quantity = available_quantity
        if message is None:
            message = f"Insufficient stock: requested {requested_quantity}, available {available_quantity}"
        super().__init__(message)


class ProductInactiveError(ProductDomainError):
    """Raised when trying to perform operations on an inactive product"""
    
    def __init__(self, product_id: int, operation: str, message: Optional[str] = None):
        self.product_id = product_id
        self.operation = operation
        if message is None:
            message = f"Cannot {operation} inactive product {product_id}"
        super().__init__(message)


class InvalidPriceError(ProductDomainError):
    """Raised when price is invalid"""
    
    def __init__(self, price: any, message: Optional[str] = None):
        self.price = price
        if message is None:
            message = f"Invalid price: {price}"
        super().__init__(message)


class InvalidStockError(ProductDomainError):
    """Raised when stock data is invalid"""
    
    def __init__(self, stock: any, message: Optional[str] = None):
        self.stock = stock
        if message is None:
            message = f"Invalid stock: {stock}"
        super().__init__(message)


class DuplicateSKUError(ProductDomainError):
    """Raised when trying to create a product with a duplicate SKU"""
    
    def __init__(self, sku: str, message: Optional[str] = None):
        self.sku = sku
        if message is None:
            message = f"SKU {sku} already exists"
        super().__init__(message)


class CategoryNotFoundError(ProductDomainError):
    """Raised when a category is not found"""
    
    def __init__(self, category: str, message: Optional[str] = None):
        self.category = category
        if message is None:
            message = f"Category {category} not found"
        super().__init__(message)
