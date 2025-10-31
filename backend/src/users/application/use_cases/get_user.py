# Get User Use Case
# Application service for retrieving a single user

from ...domain.value_objects import UserId, Email
from ...domain.repositories import UnitOfWork
from ...domain.errors import UserNotFoundError
from ..dto import UserResponse


class GetUserUseCase:
    """Use case for getting a user by ID or email"""
    
    def __init__(self, uow: UnitOfWork):
        self.uow = uow
    
    async def execute_by_id(self, user_id: int) -> UserResponse:
        """Get a user by ID"""
        async with self.uow:
            user_id_vo = UserId(user_id)
            user = await self.uow.users.get_by_id(user_id_vo)
            
            if not user:
                raise UserNotFoundError(str(user_id))
            
            return UserResponse.from_domain(user)
    
    async def execute_by_email(self, email: str) -> UserResponse:
        """Get a user by email"""
        async with self.uow:
            email_vo = Email(email)
            user = await self.uow.users.get_by_email(email_vo)
            
            if not user:
                raise UserNotFoundError(email)
            
            return UserResponse.from_domain(user)
