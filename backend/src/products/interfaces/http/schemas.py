# Pydantic Schemas for Products HTTP Interface
# Request/Response schemas for API endpoints

from pydantic import BaseModel, Field, validator
from typing import Optional, List
from decimal import Decimal
from datetime import datetime


class ProductCreateSchema(BaseModel):
    """Schema for creating a product"""
    name: str = Field(..., min_length=1, max_length=255, description="Product name")
    price: Decimal = Field(..., gt=0, description="Product price")
    currency: str = Field(default="USD", min_length=3, max_length=3, description="Currency code")
    stock: int = Field(default=0, ge=0, description="Stock quantity")
    min_stock: Optional[int] = Field(default=None, ge=0, description="Minimum stock level")
    max_stock: Optional[int] = Field(default=None, ge=0, description="Maximum stock level")
    category: str = Field(..., min_length=1, max_length=100, description="Product category")
    category_slug: str = Field(..., min_length=1, max_length=100, description="Category slug")
    sku: str = Field(..., min_length=1, max_length=50, description="Stock Keeping Unit")
    description: Optional[str] = Field(default=None, max_length=1000, description="Product description")
    is_active: bool = Field(default=True, description="Whether product is active")
    is_featured: bool = Field(default=False, description="Whether product is featured")
    
    @validator('currency')
    def validate_currency(cls, v):
        if not v or len(v) != 3:
            raise ValueError('Currency must be a 3-letter code')
        return v.upper()
    
    @validator('category_slug')
    def validate_category_slug(cls, v):
        if not v.replace('-', '').replace('_', '').isalnum():
            raise ValueError('Category slug must contain only letters, numbers, hyphens, and underscores')
        return v.lower()
    
    @validator('sku')
    def validate_sku(cls, v):
        if not v.replace('-', '').replace('_', '').isalnum():
            raise ValueError('SKU must contain only letters, numbers, hyphens, and underscores')
        return v.upper()


class ProductUpdateSchema(BaseModel):
    """Schema for updating a product"""
    name: Optional[str] = Field(default=None, min_length=1, max_length=255, description="Product name")
    price: Optional[Decimal] = Field(default=None, gt=0, description="Product price")
    currency: str = Field(default="USD", min_length=3, max_length=3, description="Currency code")
    stock: Optional[int] = Field(default=None, ge=0, description="Stock quantity")
    min_stock: Optional[int] = Field(default=None, ge=0, description="Minimum stock level")
    max_stock: Optional[int] = Field(default=None, ge=0, description="Maximum stock level")
    category: Optional[str] = Field(default=None, min_length=1, max_length=100, description="Product category")
    category_slug: Optional[str] = Field(default=None, min_length=1, max_length=100, description="Category slug")
    description: Optional[str] = Field(default=None, max_length=1000, description="Product description")
    is_active: Optional[bool] = Field(default=None, description="Whether product is active")
    is_featured: Optional[bool] = Field(default=None, description="Whether product is featured")
    
    @validator('currency')
    def validate_currency(cls, v):
        if not v or len(v) != 3:
            raise ValueError('Currency must be a 3-letter code')
        return v.upper()
    
    @validator('category_slug')
    def validate_category_slug(cls, v):
        if v is not None and not v.replace('-', '').replace('_', '').isalnum():
            raise ValueError('Category slug must contain only letters, numbers, hyphens, and underscores')
        return v.lower() if v else None


class ProductResponseSchema(BaseModel):
    """Schema for product response"""
    id: Optional[int] = Field(description="Product ID")
    name: str = Field(description="Product name")
    price: Decimal = Field(description="Product price")
    currency: str = Field(description="Currency code")
    stock: int = Field(description="Stock quantity")
    min_stock: int = Field(description="Minimum stock level")
    max_stock: Optional[int] = Field(description="Maximum stock level")
    category: str = Field(description="Product category")
    category_slug: str = Field(description="Category slug")
    sku: str = Field(description="Stock Keeping Unit")
    description: Optional[str] = Field(description="Product description")
    is_active: bool = Field(description="Whether product is active")
    is_featured: bool = Field(description="Whether product is featured")
    created_at: Optional[datetime] = Field(description="Creation timestamp")
    updated_at: Optional[datetime] = Field(description="Last update timestamp")
    
    class Config:
        from_attributes = True


class ProductListQuerySchema(BaseModel):
    """Schema for product list query parameters"""
    page: int = Field(default=1, ge=1, description="Page number")
    page_size: int = Field(default=20, ge=1, le=100, description="Items per page")
    category: Optional[str] = Field(default=None, description="Filter by category")
    search: Optional[str] = Field(default=None, description="Search term")
    min_price: Optional[Decimal] = Field(default=None, ge=0, description="Minimum price")
    max_price: Optional[Decimal] = Field(default=None, ge=0, description="Maximum price")
    currency: str = Field(default="USD", description="Currency for price filters")
    is_active: Optional[bool] = Field(default=None, description="Filter by active status")
    is_featured: Optional[bool] = Field(default=None, description="Filter by featured status")
    is_low_stock: Optional[bool] = Field(default=None, description="Filter by low stock")
    is_out_of_stock: Optional[bool] = Field(default=None, description="Filter by out of stock")
    
    @validator('currency')
    def validate_currency(cls, v):
        if not v or len(v) != 3:
            raise ValueError('Currency must be a 3-letter code')
        return v.upper()


class ProductListResponseSchema(BaseModel):
    """Schema for paginated product list response"""
    products: List[ProductResponseSchema] = Field(description="List of products")
    total_count: int = Field(description="Total number of products")
    page: int = Field(description="Current page number")
    page_size: int = Field(description="Items per page")
    total_pages: int = Field(description="Total number of pages")
    has_next_page: bool = Field(description="Whether there is a next page")
    has_previous_page: bool = Field(description="Whether there is a previous page")


class ErrorResponseSchema(BaseModel):
    """Schema for error responses"""
    error: str = Field(description="Error message")
    detail: Optional[str] = Field(description="Error details")
    code: Optional[str] = Field(description="Error code")
