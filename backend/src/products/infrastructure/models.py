# SQLAlchemy Models for Products Infrastructure
# Database models that map to domain entities

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Numeric, Text, Index
from sqlalchemy.sql import func
from datetime import datetime
from .database import Base


class ProductModel(Base):
    """SQLAlchemy model for Product table"""
    __tablename__ = 'products'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    price = Column(Numeric(10, 2), nullable=False)  # Using DECIMAL for money precision
    currency = Column(String(3), nullable=False, default='USD')
    stock = Column(Integer, nullable=False, default=0)
    min_stock = Column(Integer, nullable=False, default=0)
    max_stock = Column(Integer, nullable=True)
    category = Column(String(100), nullable=False)
    category_slug = Column(String(100), nullable=False)
    sku = Column(String(50), nullable=False, unique=True)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, nullable=False, default=True)
    is_featured = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, nullable=False, default=func.now())
    updated_at = Column(DateTime, nullable=False, default=func.now(), onupdate=func.now())
    
    # Indexes for better query performance
    __table_args__ = (
        Index('idx_products_category', 'category'),
        Index('idx_products_price', 'price'),
        Index('idx_products_active', 'is_active'),
        Index('idx_products_featured', 'is_featured'),
        Index('idx_products_sku', 'sku'),
        Index('idx_products_stock', 'stock'),
        Index('idx_products_created_at', 'created_at'),
    )
    
    def to_dict(self) -> dict:
        """Convert model to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'price': float(self.price),
            'currency': self.currency,
            'stock': self.stock,
            'min_stock': self.min_stock,
            'max_stock': self.max_stock,
            'category': self.category,
            'category_slug': self.category_slug,
            'sku': self.sku,
            'description': self.description,
            'is_active': self.is_active,
            'is_featured': self.is_featured,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
        }
