# List Products Use Case
# Application service for listing products with search and pagination

from typing import Optional
from decimal import Decimal
from ...domain.entities import ProductSearchCriteria
from ...domain.value_objects import Money
from ...domain.repositories import UnitOfWork
from ..dto import ProductListRequest, ProductListResponse, ProductResponse


class ListProductsUseCase:
    """Use case for listing products with search criteria"""
    
    def __init__(self, uow: UnitOfWork):
        self.uow = uow
    
    async def execute(self, request: ProductListRequest) -> ProductListResponse:
        """List products with search criteria and pagination"""
        async with self.uow:
            # Build search criteria
            criteria = ProductSearchCriteria(
                category=request.category,
                search_term=request.search,
                min_price=Money(Decimal(str(request.min_price)), request.currency) if request.min_price else None,
                max_price=Money(Decimal(str(request.max_price)), request.currency) if request.max_price else None,
                is_active=request.is_active,
                is_featured=request.is_featured,
                is_low_stock=request.is_low_stock,
                is_out_of_stock=request.is_out_of_stock
            )
            
            # Get products from repository
            result = await self.uow.products.list(
                criteria=criteria,
                page=request.page,
                page_size=request.page_size
            )
            
            # Convert to response DTOs
            products = [ProductResponse.from_domain(product) for product in result.products]
            
            return ProductListResponse(
                products=products,
                total_count=result.total_count,
                page=result.page,
                page_size=result.page_size,
                total_pages=result.total_pages,
                has_next_page=result.has_next_page,
                has_previous_page=result.has_previous_page
            )
