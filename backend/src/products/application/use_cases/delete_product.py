# Delete Product Use Case
# Application service for deleting products

from ...domain.value_objects import ProductId
from ...domain.repositories import UnitOfWork
from ...domain.errors import ProductNotFoundError


class DeleteProductUseCase:
    """Use case for deleting a product"""
    
    def __init__(self, uow: UnitOfWork):
        self.uow = uow
    
    async def execute(self, product_id: int) -> None:
        """Delete a product by ID"""
        async with self.uow:
            product_id_vo = ProductId(product_id)
            
            # Check if product exists
            product = await self.uow.products.get_by_id(product_id_vo)
            if not product:
                raise ProductNotFoundError(product_id)
            
            # Delete product
            await self.uow.products.delete(product_id_vo)
            await self.uow.commit()
