# List Users Use Case
# Application service for listing users with search and pagination

from typing import Optional
from datetime import datetime
from ...domain.entities import UserSearchCriteria
from ...domain.repositories import UnitOfWork
from ..dto import UserListRequest, UserListResponse, UserResponse


class ListUsersUseCase:
    """Use case for listing users with search criteria"""
    
    def __init__(self, uow: UnitOfWork):
        self.uow = uow
    
    async def execute(self, request: UserListRequest) -> UserListResponse:
        """List users with search criteria and pagination"""
        async with self.uow:
            # Build search criteria
            criteria = UserSearchCriteria(
                email=request.email,
                first_name=request.first_name,
                last_name=request.last_name,
                role=request.role,
                status=request.status,
                is_verified=request.is_verified,
                created_after=request.created_after,
                created_before=request.created_before,
                last_login_after=request.last_login_after,
                last_login_before=request.last_login_before
            )
            
            # Get users from repository
            result = await self.uow.users.list(
                criteria=criteria,
                page=request.page,
                page_size=request.page_size
            )
            
            # Convert to response DTOs
            users = [UserResponse.from_domain(user) for user in result.users]
            
            return UserListResponse(
                users=users,
                total_count=result.total_count,
                page=result.page,
                page_size=result.page_size,
                total_pages=result.total_pages,
                has_next_page=result.has_next_page,
                has_previous_page=result.has_previous_page
            )
