# Delete User Use Case
# Application service for deleting users

from ...domain.value_objects import UserId
from ...domain.repositories import UnitOfWork
from ...domain.errors import UserNotFoundError


class DeleteUserUseCase:
    """Use case for deleting a user"""
    
    def __init__(self, uow: UnitOfWork):
        self.uow = uow
    
    async def execute(self, user_id: int) -> None:
        """Delete a user by ID"""
        async with self.uow:
            user_id_vo = UserId(user_id)
            
            # Check if user exists
            user = await self.uow.users.get_by_id(user_id_vo)
            if not user:
                raise UserNotFoundError(str(user_id))
            
            # Delete user
            await self.uow.users.delete(user_id_vo)
            await self.uow.commit()
