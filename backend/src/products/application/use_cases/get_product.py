# Get Product Use Case
# Application service for retrieving a single product

from ...domain.value_objects import ProductId
from ...domain.repositories import UnitOfWork
from ...domain.errors import ProductNotFoundError
from ..dto import ProductResponse


class GetProductUseCase:
    """Use case for getting a product by ID"""
    
    def __init__(self, uow: UnitOfWork):
        self.uow = uow
    
    async def execute(self, product_id: int) -> ProductResponse:
        """Get a product by ID"""
        async with self.uow:
            product_id_vo = ProductId(product_id)
            product = await self.uow.products.get_by_id(product_id_vo)
            
            if not product:
                raise ProductNotFoundError(product_id)
            
            return ProductResponse.from_domain(product)
