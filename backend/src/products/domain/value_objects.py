# Value Objects for Products Domain
# Immutable objects that represent concepts in the domain

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from typing import Optional
import re


@dataclass(frozen=True)
class Money:
    """Value object for monetary amounts with proper precision handling"""
    amount: Decimal
    currency: str = "USD"
    
    def __post_init__(self):
        if self.amount < 0:
            raise ValueError("Money amount cannot be negative")
        if not self.currency or len(self.currency) != 3:
            raise ValueError("Currency must be a 3-letter code")
        
        # Round to 2 decimal places for currency precision
        object.__setattr__(self, 'amount', self.amount.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
    
    def __str__(self) -> str:
        return f"{self.currency} {self.amount:.2f}"
    
    def __add__(self, other: 'Money') -> 'Money':
        if self.currency != other.currency:
            raise ValueError("Cannot add money with different currencies")
        return Money(self.amount + other.amount, self.currency)
    
    def __sub__(self, other: 'Money') -> 'Money':
        if self.currency != other.currency:
            raise ValueError("Cannot subtract money with different currencies")
        return Money(self.amount - other.amount, self.currency)
    
    def __mul__(self, multiplier: Decimal) -> 'Money':
        return Money(self.amount * multiplier, self.currency)


@dataclass(frozen=True)
class SKU:
    """Value object for Stock Keeping Unit"""
    value: str
    
    def __post_init__(self):
        if not self.value or not self.value.strip():
            raise ValueError("SKU cannot be empty")
        if len(self.value) > 50:
            raise ValueError("SKU cannot exceed 50 characters")
        if not re.match(r'^[A-Z0-9\-_]+$', self.value.upper()):
            raise ValueError("SKU must contain only uppercase letters, numbers, hyphens, and underscores")
        
        # Normalize to uppercase
        object.__setattr__(self, 'value', self.value.upper())


@dataclass(frozen=True)
class Stock:
    """Value object for inventory stock levels"""
    quantity: int
    min_stock: int = 0
    max_stock: Optional[int] = None
    
    def __post_init__(self):
        if self.quantity < 0:
            raise ValueError("Stock quantity cannot be negative")
        if self.min_stock < 0:
            raise ValueError("Minimum stock cannot be negative")
        if self.max_stock is not None and self.max_stock < 0:
            raise ValueError("Maximum stock cannot be negative")
        if self.max_stock is not None and self.min_stock > self.max_stock:
            raise ValueError("Minimum stock cannot be greater than maximum stock")
        if self.quantity < self.min_stock:
            raise ValueError("Current stock is below minimum stock level")
        if self.max_stock is not None and self.quantity > self.max_stock:
            raise ValueError("Current stock exceeds maximum stock level")
    
    def is_low_stock(self) -> bool:
        """Check if stock is below minimum threshold"""
        return self.quantity <= self.min_stock
    
    def is_out_of_stock(self) -> bool:
        """Check if stock is zero"""
        return self.quantity == 0
    
    def can_fulfill(self, requested_quantity: int) -> bool:
        """Check if we can fulfill the requested quantity"""
        return self.quantity >= requested_quantity
    
    def add_stock(self, quantity: int) -> 'Stock':
        """Add stock and return new Stock instance"""
        if quantity <= 0:
            raise ValueError("Cannot add negative or zero stock")
        return Stock(
            quantity=self.quantity + quantity,
            min_stock=self.min_stock,
            max_stock=self.max_stock
        )
    
    def remove_stock(self, quantity: int) -> 'Stock':
        """Remove stock and return new Stock instance"""
        if quantity <= 0:
            raise ValueError("Cannot remove negative or zero stock")
        if quantity > self.quantity:
            raise ValueError("Cannot remove more stock than available")
        return Stock(
            quantity=self.quantity - quantity,
            min_stock=self.min_stock,
            max_stock=self.max_stock
        )


@dataclass(frozen=True)
class ProductId:
    """Value object for Product identifier"""
    value: int
    
    def __post_init__(self):
        if self.value <= 0:
            raise ValueError("Product ID must be positive")


@dataclass(frozen=True)
class Category:
    """Value object for product category"""
    name: str
    slug: str
    
    def __post_init__(self):
        if not self.name or not self.name.strip():
            raise ValueError("Category name cannot be empty")
        if not self.slug or not self.slug.strip():
            raise ValueError("Category slug cannot be empty")
        if not re.match(r'^[a-z0-9\-]+$', self.slug):
            raise ValueError("Category slug must contain only lowercase letters, numbers, and hyphens")
        
        # Normalize slug
        object.__setattr__(self, 'slug', self.slug.lower().strip())


@dataclass(frozen=True)
class ProductName:
    """Value object for product name with validation"""
    value: str
    
    def __post_init__(self):
        if not self.value or not self.value.strip():
            raise ValueError("Product name cannot be empty")
        if len(self.value) > 255:
            raise ValueError("Product name cannot exceed 255 characters")
        
        # Normalize name
        object.__setattr__(self, 'value', self.value.strip())


@dataclass(frozen=True)
class ProductDescription:
    """Value object for product description"""
    value: Optional[str]
    
    def __post_init__(self):
        if self.value is not None and len(self.value) > 1000:
            raise ValueError("Product description cannot exceed 1000 characters")
        
        # Normalize description
        if self.value is not None:
            object.__setattr__(self, 'value', self.value.strip() or None)
