# Data Transfer Objects for Products Application Layer
# DTOs for request/response between application and presentation layers

from dataclasses import dataclass
from typing import Optional, List
from decimal import Decimal
from datetime import datetime
from ..domain.entities import Product


@dataclass
class ProductCreateRequest:
    """Request DTO for creating a product"""
    name: str
    price: Decimal
    currency: str = "USD"
    stock: int = 0
    min_stock: Optional[int] = None
    max_stock: Optional[int] = None
    category: str = ""
    category_slug: str = ""
    sku: str = ""
    description: Optional[str] = None
    is_active: bool = True
    is_featured: bool = False


@dataclass
class ProductUpdateRequest:
    """Request DTO for updating a product"""
    name: Optional[str] = None
    price: Optional[Decimal] = None
    currency: str = "USD"
    stock: Optional[int] = None
    min_stock: Optional[int] = None
    max_stock: Optional[int] = None
    category: Optional[str] = None
    category_slug: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None
    is_featured: Optional[bool] = None


@dataclass
class ProductListRequest:
    """Request DTO for listing products"""
    page: int = 1
    page_size: int = 20
    category: Optional[str] = None
    search: Optional[str] = None
    min_price: Optional[Decimal] = None
    max_price: Optional[Decimal] = None
    currency: str = "USD"
    is_active: Optional[bool] = None
    is_featured: Optional[bool] = None
    is_low_stock: Optional[bool] = None
    is_out_of_stock: Optional[bool] = None


@dataclass
class ProductResponse:
    """Response DTO for product data"""
    id: Optional[int]
    name: str
    price: Decimal
    currency: str
    stock: int
    min_stock: int
    max_stock: Optional[int]
    category: str
    category_slug: str
    sku: str
    description: Optional[str]
    is_active: bool
    is_featured: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    
    @classmethod
    def from_domain(cls, product: Product) -> 'ProductResponse':
        """Create DTO from domain entity"""
        return cls(
            id=product.id.value if product.id else None,
            name=product.name.value,
            price=product.price.amount,
            currency=product.price.currency,
            stock=product.stock.quantity,
            min_stock=product.stock.min_stock,
            max_stock=product.stock.max_stock,
            category=product.category.name,
            category_slug=product.category.slug,
            sku=product.sku.value,
            description=product.description.value,
            is_active=product.is_active,
            is_featured=product.is_featured,
            created_at=product.created_at,
            updated_at=product.updated_at
        )


@dataclass
class ProductListResponse:
    """Response DTO for paginated product list"""
    products: List[ProductResponse]
    total_count: int
    page: int
    page_size: int
    total_pages: int
    has_next_page: bool
    has_previous_page: bool


@dataclass
class ProductSummaryResponse:
    """Response DTO for product summary (minimal data)"""
    id: int
    name: str
    price: Decimal
    currency: str
    category: str
    is_active: bool
    is_featured: bool
    
    @classmethod
    def from_domain(cls, product: Product) -> 'ProductSummaryResponse':
        """Create summary DTO from domain entity"""
        return cls(
            id=product.id.value if product.id else 0,
            name=product.name.value,
            price=product.price.amount,
            currency=product.price.currency,
            category=product.category.name,
            is_active=product.is_active,
            is_featured=product.is_featured
        )