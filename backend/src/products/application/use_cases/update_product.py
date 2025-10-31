# Update Product Use Case
# Application service for updating existing products

from typing import Optional
from decimal import Decimal
from ...domain.value_objects import ProductId, Money, Stock, Category, ProductName, ProductDescription
from ...domain.repositories import UnitOfWork
from ...domain.errors import ProductNotFoundError, InvalidProductDataError
from ..dto import ProductUpdateRequest, ProductResponse


class UpdateProductUseCase:
    """Use case for updating an existing product"""
    
    def __init__(self, uow: UnitOfWork):
        self.uow = uow
    
    async def execute(self, product_id: int, request: ProductUpdateRequest) -> ProductResponse:
        """Update a product"""
        async with self.uow:
            # Get existing product
            product_id_vo = ProductId(product_id)
            product = await self.uow.products.get_by_id(product_id_vo)
            
            if not product:
                raise ProductNotFoundError(product_id)
            
            try:
                # Update fields if provided
                if request.name is not None:
                    product.name = ProductName(request.name)
                
                if request.price is not None:
                    product.price = Money(Decimal(str(request.price)), request.currency)
                
                if request.stock is not None:
                    product.stock = Stock(
                        quantity=request.stock,
                        min_stock=request.min_stock or product.stock.min_stock,
                        max_stock=request.max_stock or product.stock.max_stock
                    )
                
                if request.category is not None:
                    product.category = Category(request.category, request.category_slug)
                
                if request.description is not None:
                    product.description = ProductDescription(request.description)
                
                if request.is_active is not None:
                    if request.is_active:
                        product.activate()
                    else:
                        product.deactivate()
                
                if request.is_featured is not None:
                    if request.is_featured:
                        product.feature()
                    else:
                        product.unfeature()
                
                # Save updated product
                updated_product = await self.uow.products.save(product)
                await self.uow.commit()
                
                return ProductResponse.from_domain(updated_product)
                
            except ValueError as e:
                raise InvalidProductDataError("product_data", str(e), str(e))
            except Exception as e:
                await self.uow.rollback()
                raise
