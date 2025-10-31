# SQLAlchemy Product Repository Implementation
# Infrastructure implementation of ProductRepository interface

from typing import List, Optional
from sqlalchemy import select, and_, or_, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from ...domain.entities import Product, ProductSearchCriteria, ProductListResult
from ...domain.value_objects import ProductId, SKU, Money, Stock, ProductName, Category, ProductDescription
from ...domain.repositories import ProductRepository
from ..models import ProductModel
from datetime import datetime


class SQLAlchemyProductRepository(ProductRepository):
    """SQLAlchemy implementation of ProductRepository"""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get_by_id(self, product_id: ProductId) -> Optional[Product]:
        """Get a product by its ID"""
        result = await self.session.execute(
            select(ProductModel).where(ProductModel.id == product_id.value)
        )
        model = result.scalar_one_or_none()
        
        if not model:
            return None
        
        return self._to_domain_entity(model)
    
    async def get_by_sku(self, sku: SKU) -> Optional[Product]:
        """Get a product by its SKU"""
        result = await self.session.execute(
            select(ProductModel).where(ProductModel.sku == sku.value)
        )
        model = result.scalar_one_or_none()
        
        if not model:
            return None
        
        return self._to_domain_entity(model)
    
    async def list(self, criteria: ProductSearchCriteria, page: int = 1, page_size: int = 20) -> ProductListResult:
        """List products with search criteria and pagination"""
        query = select(ProductModel)
        
        # Apply filters
        conditions = []
        
        if criteria.category:
            conditions.append(ProductModel.category == criteria.category)
        
        if criteria.search_term:
            search_pattern = f"%{criteria.search_term}%"
            conditions.append(
                or_(
                    ProductModel.name.ilike(search_pattern),
                    ProductModel.description.ilike(search_pattern)
                )
            )
        
        if criteria.min_price:
            conditions.append(ProductModel.price >= criteria.min_price.amount)
        
        if criteria.max_price:
            conditions.append(ProductModel.price <= criteria.max_price.amount)
        
        if criteria.is_active is not None:
            conditions.append(ProductModel.is_active == criteria.is_active)
        
        if criteria.is_featured is not None:
            conditions.append(ProductModel.is_featured == criteria.is_featured)
        
        if criteria.is_low_stock is not None and criteria.is_low_stock:
            conditions.append(ProductModel.stock <= ProductModel.min_stock)
        
        if criteria.is_out_of_stock is not None and criteria.is_out_of_stock:
            conditions.append(ProductModel.stock == 0)
        
        if conditions:
            query = query.where(and_(*conditions))
        
        # Get total count
        count_query = select(func.count(ProductModel.id))
        if conditions:
            count_query = count_query.where(and_(*conditions))
        
        count_result = await self.session.execute(count_query)
        total_count = count_result.scalar()
        
        # Apply pagination
        offset = (page - 1) * page_size
        query = query.offset(offset).limit(page_size)
        
        # Execute query
        result = await self.session.execute(query)
        models = result.scalars().all()
        
        # Convert to domain entities
        products = [self._to_domain_entity(model) for model in models]
        
        # Calculate pagination info
        total_pages = (total_count + page_size - 1) // page_size
        
        return ProductListResult(
            products=products,
            total_count=total_count,
            page=page,
            page_size=page_size,
            total_pages=total_pages
        )
    
    async def save(self, product: Product) -> Product:
        """Save a product (create or update)"""
        if product.id:
            # Update existing product
            result = await self.session.execute(
                select(ProductModel).where(ProductModel.id == product.id.value)
            )
            model = result.scalar_one_or_none()
            
            if not model:
                raise ValueError(f"Product with ID {product.id.value} not found")
            
            # Update fields
            model.name = product.name.value
            model.price = product.price.amount
            model.currency = product.price.currency
            model.stock = product.stock.quantity
            model.min_stock = product.stock.min_stock
            model.max_stock = product.stock.max_stock
            model.category = product.category.name
            model.category_slug = product.category.slug
            model.sku = product.sku.value
            model.description = product.description.value
            model.is_active = product.is_active
            model.is_featured = product.is_featured
            model.updated_at = datetime.utcnow()
            
            await self.session.flush()
            return self._to_domain_entity(model)
        else:
            # Create new product
            model = ProductModel(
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
                is_featured=product.is_featured
            )
            
            self.session.add(model)
            await self.session.flush()
            
            # Update the domain entity with the new ID
            product.id = ProductId(model.id)
            return product
    
    async def delete(self, product_id: ProductId) -> None:
        """Delete a product by ID"""
        result = await self.session.execute(
            select(ProductModel).where(ProductModel.id == product_id.value)
        )
        model = result.scalar_one_or_none()
        
        if not model:
            raise ValueError(f"Product with ID {product_id.value} not found")
        
        await self.session.delete(model)
    
    async def exists_by_sku(self, sku: SKU) -> bool:
        """Check if a product exists with the given SKU"""
        result = await self.session.execute(
            select(ProductModel.id).where(ProductModel.sku == sku.value)
        )
        return result.scalar_one_or_none() is not None
    
    async def count(self, criteria: ProductSearchCriteria) -> int:
        """Count products matching the criteria"""
        query = select(func.count(ProductModel.id))
        
        conditions = []
        if criteria.category:
            conditions.append(ProductModel.category == criteria.category)
        if criteria.search_term:
            search_pattern = f"%{criteria.search_term}%"
            conditions.append(
                or_(
                    ProductModel.name.ilike(search_pattern),
                    ProductModel.description.ilike(search_pattern)
                )
            )
        if criteria.min_price:
            conditions.append(ProductModel.price >= criteria.min_price.amount)
        if criteria.max_price:
            conditions.append(ProductModel.price <= criteria.max_price.amount)
        if criteria.is_active is not None:
            conditions.append(ProductModel.is_active == criteria.is_active)
        if criteria.is_featured is not None:
            conditions.append(ProductModel.is_featured == criteria.is_featured)
        if criteria.is_low_stock is not None and criteria.is_low_stock:
            conditions.append(ProductModel.stock <= ProductModel.min_stock)
        if criteria.is_out_of_stock is not None and criteria.is_out_of_stock:
            conditions.append(ProductModel.stock == 0)
        
        if conditions:
            query = query.where(and_(*conditions))
        
        result = await self.session.execute(query)
        return result.scalar()
    
    async def get_featured_products(self, limit: int = 10) -> List[Product]:
        """Get featured products"""
        result = await self.session.execute(
            select(ProductModel)
            .where(ProductModel.is_featured == True)
            .where(ProductModel.is_active == True)
            .limit(limit)
        )
        models = result.scalars().all()
        return [self._to_domain_entity(model) for model in models]
    
    async def get_low_stock_products(self, limit: int = 10) -> List[Product]:
        """Get products with low stock"""
        result = await self.session.execute(
            select(ProductModel)
            .where(ProductModel.stock <= ProductModel.min_stock)
            .where(ProductModel.is_active == True)
            .limit(limit)
        )
        models = result.scalars().all()
        return [self._to_domain_entity(model) for model in models]
    
    async def search_by_name(self, search_term: str, limit: int = 20) -> List[Product]:
        """Search products by name"""
        search_pattern = f"%{search_term}%"
        result = await self.session.execute(
            select(ProductModel)
            .where(ProductModel.name.ilike(search_pattern))
            .where(ProductModel.is_active == True)
            .limit(limit)
        )
        models = result.scalars().all()
        return [self._to_domain_entity(model) for model in models]
    
    def _to_domain_entity(self, model: ProductModel) -> Product:
        """Convert SQLAlchemy model to domain entity"""
        return Product(
            id=ProductId(model.id),
            name=ProductName(model.name),
            price=Money(model.price, model.currency),
            stock=Stock(
                quantity=model.stock,
                min_stock=model.min_stock,
                max_stock=model.max_stock
            ),
            category=Category(model.category, model.category_slug),
            sku=SKU(model.sku),
            description=ProductDescription(model.description),
            is_active=model.is_active,
            is_featured=model.is_featured,
            created_at=model.created_at,
            updated_at=model.updated_at
        )
