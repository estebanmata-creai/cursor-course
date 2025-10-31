# Domain Entities for Products
# Core business objects with business logic and invariants

from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime
from .value_objects import (
    ProductId, ProductName, Money, Stock, SKU, Category, 
    ProductDescription
)


@dataclass
class Product:
    """
    Product aggregate root - main entity in the products domain
    Contains business logic and enforces invariants
    """
    id: Optional[ProductId]
    name: ProductName
    price: Money
    stock: Stock
    category: Category
    sku: SKU
    description: ProductDescription
    is_active: bool = True
    is_featured: bool = False
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def __post_init__(self):
        """Validate business rules after initialization"""
        if self.price.amount <= 0:
            raise ValueError("Product price must be greater than zero")
        
        if not self.is_active and self.stock.quantity > 0:
            raise ValueError("Inactive products should not have stock")
    
    def activate(self) -> None:
        """Activate the product"""
        self.is_active = True
    
    def deactivate(self) -> None:
        """Deactivate the product"""
        self.is_active = False
    
    def feature(self) -> None:
        """Mark product as featured"""
        if not self.is_active:
            raise ValueError("Cannot feature an inactive product")
        self.is_featured = True
    
    def unfeature(self) -> None:
        """Remove featured status from product"""
        self.is_featured = False
    
    def update_price(self, new_price: Money) -> None:
        """Update product price with validation"""
        if new_price.amount <= 0:
            raise ValueError("Product price must be greater than zero")
        if new_price.currency != self.price.currency:
            raise ValueError("Cannot change currency of existing product")
        
        self.price = new_price
        self.updated_at = datetime.utcnow()
    
    def update_stock(self, new_stock: Stock) -> None:
        """Update product stock with validation"""
        if not self.is_active and new_stock.quantity > 0:
            raise ValueError("Inactive products should not have stock")
        
        self.stock = new_stock
        self.updated_at = datetime.utcnow()
    
    def add_stock(self, quantity: int) -> None:
        """Add stock to the product"""
        if not self.is_active:
            raise ValueError("Cannot add stock to inactive product")
        
        self.stock = self.stock.add_stock(quantity)
        self.updated_at = datetime.utcnow()
    
    def remove_stock(self, quantity: int) -> None:
        """Remove stock from the product"""
        if not self.is_active:
            raise ValueError("Cannot remove stock from inactive product")
        
        self.stock = self.stock.remove_stock(quantity)
        self.updated_at = datetime.utcnow()
    
    def can_fulfill_order(self, quantity: int) -> bool:
        """Check if product can fulfill an order of given quantity"""
        if not self.is_active:
            return False
        return self.stock.can_fulfill(quantity)
    
    def is_low_stock(self) -> bool:
        """Check if product has low stock"""
        return self.stock.is_low_stock()
    
    def is_out_of_stock(self) -> bool:
        """Check if product is out of stock"""
        return self.stock.is_out_of_stock()
    
    def get_discount_percentage(self, original_price: Money) -> Optional[float]:
        """Calculate discount percentage if product is on sale"""
        if original_price.currency != self.price.currency:
            return None
        if original_price.amount <= self.price.amount:
            return None
        
        discount = original_price.amount - self.price.amount
        return float((discount / original_price.amount) * 100)
    
    def to_dict(self) -> dict:
        """Convert entity to dictionary for serialization"""
        return {
            'id': self.id.value if self.id else None,
            'name': self.name.value,
            'price': float(self.price.amount),
            'currency': self.price.currency,
            'stock': self.stock.quantity,
            'min_stock': self.stock.min_stock,
            'max_stock': self.stock.max_stock,
            'category': self.category.name,
            'category_slug': self.category.slug,
            'sku': self.sku.value,
            'description': self.description.value,
            'is_active': self.is_active,
            'is_featured': self.is_featured,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
        }


@dataclass
class ProductSearchCriteria:
    """Value object for product search criteria"""
    category: Optional[str] = None
    search_term: Optional[str] = None
    min_price: Optional[Money] = None
    max_price: Optional[Money] = None
    is_active: Optional[bool] = None
    is_featured: Optional[bool] = None
    is_low_stock: Optional[bool] = None
    is_out_of_stock: Optional[bool] = None
    
    def __post_init__(self):
        """Validate search criteria"""
        if self.min_price and self.max_price:
            if self.min_price.currency != self.max_price.currency:
                raise ValueError("Min and max price must have same currency")
            if self.min_price.amount > self.max_price.amount:
                raise ValueError("Min price cannot be greater than max price")


@dataclass
class ProductListResult:
    """Value object for paginated product list results"""
    products: List[Product]
    total_count: int
    page: int
    page_size: int
    total_pages: int
    
    @property
    def has_next_page(self) -> bool:
        return self.page < self.total_pages
    
    @property
    def has_previous_page(self) -> bool:
        return self.page > 1
    
    @property
    def is_empty(self) -> bool:
        return len(self.products) == 0