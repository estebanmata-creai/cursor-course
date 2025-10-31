# HTTP Router for Users
# FastAPI router with clean architecture endpoints

from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from datetime import datetime

from ..schemas import (
    UserCreateSchema, UserUpdateSchema, UserResponseSchema,
    UserListQuerySchema, UserListResponseSchema, UserSummarySchema,
    UserProfileSchema, ErrorResponseSchema
)
from ...application.use_cases import (
    CreateUserUseCase, GetUserUseCase, ListUsersUseCase,
    UpdateUserUseCase, DeleteUserUseCase
)
from ...application.dto import (
    UserCreateRequest, UserUpdateRequest, UserListRequest
)
from ...domain.repositories import UnitOfWork
from ...domain.errors import (
    UserNotFoundError, UserAlreadyExistsError, InvalidUserDataError
)

router = APIRouter(prefix="/users", tags=["Users"])


def get_uow() -> UnitOfWork:
    """Dependency to get Unit of Work instance"""
    # This would be injected via dependency injection container
    # For now, we'll create a simple implementation
    from ...infrastructure.uow import SQLAlchemyUnitOfWork
    from ...infrastructure.database import get_async_session
    
    # This is a simplified version - in real implementation,
    # you'd use a proper DI container
    session = get_async_session()
    return SQLAlchemyUnitOfWork(session)


@router.post("/", response_model=UserResponseSchema, status_code=201)
async def create_user(
    user_data: UserCreateSchema,
    uow: UnitOfWork = Depends(get_uow)
):
    """Create a new user"""
    try:
        # Convert schema to DTO
        request = UserCreateRequest(
            email=user_data.email,
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            phone_number=user_data.phone_number,
            role=user_data.role,
            status=user_data.status,
            address=user_data.address.dict() if user_data.address else None,
            preferences=user_data.preferences.dict() if user_data.preferences else None,
            is_verified=user_data.is_verified
        )
        
        # Execute use case
        use_case = CreateUserUseCase(uow)
        result = await use_case.execute(request)
        
        return UserResponseSchema(**result.__dict__)
        
    except UserAlreadyExistsError as e:
        raise HTTPException(status_code=409, detail=str(e))
    except InvalidUserDataError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/{user_id}", response_model=UserResponseSchema)
async def get_user(
    user_id: int,
    uow: UnitOfWork = Depends(get_uow)
):
    """Get a user by ID"""
    try:
        use_case = GetUserUseCase(uow)
        result = await use_case.execute_by_id(user_id)
        
        return UserResponseSchema(**result.__dict__)
        
    except UserNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/email/{email}", response_model=UserResponseSchema)
async def get_user_by_email(
    email: str,
    uow: UnitOfWork = Depends(get_uow)
):
    """Get a user by email"""
    try:
        use_case = GetUserUseCase(uow)
        result = await use_case.execute_by_email(email)
        
        return UserResponseSchema(**result.__dict__)
        
    except UserNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/", response_model=UserListResponseSchema)
async def list_users(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
    email: Optional[str] = Query(None, description="Filter by email"),
    first_name: Optional[str] = Query(None, description="Filter by first name"),
    last_name: Optional[str] = Query(None, description="Filter by last name"),
    role: Optional[str] = Query(None, description="Filter by role"),
    status: Optional[str] = Query(None, description="Filter by status"),
    is_verified: Optional[bool] = Query(None, description="Filter by verification status"),
    created_after: Optional[datetime] = Query(None, description="Filter by creation date (after)"),
    created_before: Optional[datetime] = Query(None, description="Filter by creation date (before)"),
    last_login_after: Optional[datetime] = Query(None, description="Filter by last login (after)"),
    last_login_before: Optional[datetime] = Query(None, description="Filter by last login (before)"),
    uow: UnitOfWork = Depends(get_uow)
):
    """List users with search and pagination"""
    try:
        # Convert query parameters to DTO
        request = UserListRequest(
            page=page,
            page_size=page_size,
            email=email,
            first_name=first_name,
            last_name=last_name,
            role=role,
            status=status,
            is_verified=is_verified,
            created_after=created_after,
            created_before=created_before,
            last_login_after=last_login_after,
            last_login_before=last_login_before
        )
        
        # Execute use case
        use_case = ListUsersUseCase(uow)
        result = await use_case.execute(request)
        
        return UserListResponseSchema(
            users=[UserResponseSchema(**user.__dict__) for user in result.users],
            total_count=result.total_count,
            page=result.page,
            page_size=result.page_size,
            total_pages=result.total_pages,
            has_next_page=result.has_next_page,
            has_previous_page=result.has_previous_page
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.put("/{user_id}", response_model=UserResponseSchema)
async def update_user(
    user_id: int,
    user_data: UserUpdateSchema,
    uow: UnitOfWork = Depends(get_uow)
):
    """Update a user"""
    try:
        # Convert schema to DTO
        request = UserUpdateRequest(
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            phone_number=user_data.phone_number,
            role=user_data.role,
            status=user_data.status,
            address=user_data.address.dict() if user_data.address else None,
            preferences=user_data.preferences.dict() if user_data.preferences else None,
            is_verified=user_data.is_verified
        )
        
        # Execute use case
        use_case = UpdateUserUseCase(uow)
        result = await use_case.execute(user_id, request)
        
        return UserResponseSchema(**result.__dict__)
        
    except UserNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except InvalidUserDataError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.delete("/{user_id}", status_code=204)
async def delete_user(
    user_id: int,
    uow: UnitOfWork = Depends(get_uow)
):
    """Delete a user"""
    try:
        use_case = DeleteUserUseCase(uow)
        await use_case.execute(user_id)
        
    except UserNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/{user_id}/profile", response_model=UserProfileSchema)
async def get_user_profile(
    user_id: int,
    uow: UnitOfWork = Depends(get_uow)
):
    """Get user profile with additional data"""
    try:
        # Get user
        use_case = GetUserUseCase(uow)
        user_result = await use_case.execute_by_id(user_id)
        
        # In a real implementation, you would fetch additional data from other services
        # For now, we'll return mock data
        profile_data = {
            'total_orders': 0,
            'total_spent': 0.0,
            'favorite_categories': [],
            'last_order_date': None
        }
        
        return UserProfileSchema(
            user=UserResponseSchema(**user_result.__dict__),
            **profile_data
        )
        
    except UserNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/{user_id}/summary", response_model=UserSummarySchema)
async def get_user_summary(
    user_id: int,
    uow: UnitOfWork = Depends(get_uow)
):
    """Get user summary (minimal data)"""
    try:
        use_case = GetUserUseCase(uow)
        result = await use_case.execute_by_id(user_id)
        
        return UserSummarySchema(
            id=result.id,
            email=result.email,
            first_name=result.first_name,
            last_name=result.last_name,
            full_name=result.full_name,
            role=result.role,
            status=result.status,
            is_verified=result.is_verified
        )
        
    except UserNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")
