# Create Product Use Case
# Application service for creating new products

from typing import Optional
from decimal import Decimal
from ..dto import ProductCreateRequest, ProductResponse
from ...domain.entities import Product
from ...domain.value_objects import (
    ProductName, Money, Stock, SKU, Category, ProductDescription
)
from ...domain.repositories import UnitOfWork
from ...domain.errors import ProductAlreadyExistsError, InvalidProductDataError


class CreateProductUseCase:
    """Use case for creating a new product"""
    
    def __init__(self, uow: UnitOfWork):
        self.uow = uow
    
    async def execute(self, request: ProductCreateRequest) -> ProductResponse:
        """Create a new product"""
        async with self.uow:
            # Check if product with same SKU already exists
            sku = SKU(request.sku)
            if await self.uow.products.exists_by_sku(sku):
                raise ProductAlreadyExistsError(sku.value)
            
            # Create value objects
            try:
                name = ProductName(request.name)
                price = Money(Decimal(str(request.price)), request.currency)
                stock = Stock(
                    quantity=request.stock,
                    min_stock=request.min_stock or 0,
                    max_stock=request.max_stock
                )
                category = Category(request.category, request.category_slug)
                description = ProductDescription(request.description)
                
                # Create product entity
                product = Product(
                    id=None,  # Will be set by repository
                    name=name,
                    price=price,
                    stock=stock,
                    category=category,
                    sku=sku,
                    description=description,
                    is_active=request.is_active,
                    is_featured=request.is_featured
                )
                
                # Save product
                saved_product = await self.uow.products.save(product)
                await self.uow.commit()
                
                return ProductResponse.from_domain(saved_product)
                
            except ValueError as e:
                raise InvalidProductDataError("product_data", str(e), str(e))
            except Exception as e:
                await self.uow.rollback()
                raise
