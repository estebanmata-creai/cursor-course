# HTTP Router for Products
# FastAPI router with clean architecture endpoints

from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from decimal import Decimal

from .schemas import (
    ProductCreateSchema, ProductUpdateSchema, ProductResponseSchema,
    ProductListQuerySchema, ProductListResponseSchema, ErrorResponseSchema
)
from ...application import (
    CreateProductUseCase, GetProductUseCase, ListProductsUseCase,
    UpdateProductUseCase, DeleteProductUseCase
)
from ...application.dto import (
    ProductCreateRequest, ProductUpdateRequest, ProductListRequest
)
from ...domain.repositories import UnitOfWork
from ...domain.errors import (
    ProductNotFoundError, ProductAlreadyExistsError, InvalidProductDataError
)

router = APIRouter(prefix="/products", tags=["Products"])


async def get_uow() -> UnitOfWork:
    """Dependency to get Unit of Work instance"""
    from ...infrastructure.uow import SQLAlchemyUnitOfWork
    from ...infrastructure.database import AsyncSessionLocal
    
    # Create a new session for this request
    session = AsyncSessionLocal()
    return SQLAlchemyUnitOfWork(session)


@router.post("/", response_model=ProductResponseSchema, status_code=201)
async def create_product(
    product_data: ProductCreateSchema,
    uow: UnitOfWork = Depends(get_uow)
):
    """Create a new product"""
    try:
        # Convert schema to DTO
        request = ProductCreateRequest(
            name=product_data.name,
            price=product_data.price,
            currency=product_data.currency,
            stock=product_data.stock,
            min_stock=product_data.min_stock,
            max_stock=product_data.max_stock,
            category=product_data.category,
            category_slug=product_data.category_slug,
            sku=product_data.sku,
            description=product_data.description,
            is_active=product_data.is_active,
            is_featured=product_data.is_featured
        )
        
        # Execute use case
        use_case = CreateProductUseCase(uow)
        result = await use_case.execute(request)
        
        return ProductResponseSchema(**result.__dict__)
        
    except ProductAlreadyExistsError as e:
        raise HTTPException(status_code=409, detail=str(e))
    except InvalidProductDataError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/{product_id}", response_model=ProductResponseSchema)
async def get_product(
    product_id: int,
    uow: UnitOfWork = Depends(get_uow)
):
    """Get a product by ID"""
    try:
        use_case = GetProductUseCase(uow)
        result = await use_case.execute(product_id)
        
        return ProductResponseSchema(**result.__dict__)
        
    except ProductNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/", response_model=ProductListResponseSchema)
async def list_products(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
    category: Optional[str] = Query(None, description="Filter by category"),
    search: Optional[str] = Query(None, description="Search term"),
    min_price: Optional[Decimal] = Query(None, ge=0, description="Minimum price"),
    max_price: Optional[Decimal] = Query(None, ge=0, description="Maximum price"),
    currency: str = Query("USD", description="Currency for price filters"),
    is_active: Optional[bool] = Query(None, description="Filter by active status"),
    is_featured: Optional[bool] = Query(None, description="Filter by featured status"),
    is_low_stock: Optional[bool] = Query(None, description="Filter by low stock"),
    is_out_of_stock: Optional[bool] = Query(None, description="Filter by out of stock"),
    uow: UnitOfWork = Depends(get_uow)
):
    """List products with search and pagination"""
    try:
        # Convert query parameters to DTO
        request = ProductListRequest(
            page=page,
            page_size=page_size,
            category=category,
            search=search,
            min_price=min_price,
            max_price=max_price,
            currency=currency,
            is_active=is_active,
            is_featured=is_featured,
            is_low_stock=is_low_stock,
            is_out_of_stock=is_out_of_stock
        )
        
        # Execute use case
        use_case = ListProductsUseCase(uow)
        result = await use_case.execute(request)
        
        return ProductListResponseSchema(
            products=[ProductResponseSchema(**product.__dict__) for product in result.products],
            total_count=result.total_count,
            page=result.page,
            page_size=result.page_size,
            total_pages=result.total_pages,
            has_next_page=result.has_next_page,
            has_previous_page=result.has_previous_page
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.put("/{product_id}", response_model=ProductResponseSchema)
async def update_product(
    product_id: int,
    product_data: ProductUpdateSchema,
    uow: UnitOfWork = Depends(get_uow)
):
    """Update a product"""
    try:
        # Convert schema to DTO
        request = ProductUpdateRequest(
            name=product_data.name,
            price=product_data.price,
            currency=product_data.currency,
            stock=product_data.stock,
            min_stock=product_data.min_stock,
            max_stock=product_data.max_stock,
            category=product_data.category,
            category_slug=product_data.category_slug,
            description=product_data.description,
            is_active=product_data.is_active,
            is_featured=product_data.is_featured
        )
        
        # Execute use case
        use_case = UpdateProductUseCase(uow)
        result = await use_case.execute(product_id, request)
        
        return ProductResponseSchema(**result.__dict__)
        
    except ProductNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except InvalidProductDataError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.delete("/{product_id}", status_code=204)
async def delete_product(
    product_id: int,
    uow: UnitOfWork = Depends(get_uow)
):
    """Delete a product"""
    try:
        use_case = DeleteProductUseCase(uow)
        await use_case.execute(product_id)
        
    except ProductNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")
