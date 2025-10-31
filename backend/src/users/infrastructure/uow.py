# Unit of Work Implementation for Users
# Infrastructure implementation of UnitOfWork interface

from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from ...domain.repositories import UnitOfWork, UserRepository
from .repositories.sqlalchemy_user_repository import SQLAlchemyUserRepository


class SQLAlchemyUnitOfWork(UnitOfWork):
    """SQLAlchemy implementation of UnitOfWork"""
    
    def __init__(self, session: AsyncSession):
        self._session = session
        self._users: Optional[UserRepository] = None
        self._committed = False
    
    @property
    def users(self) -> UserRepository:
        """Get the users repository"""
        if self._users is None:
            self._users = SQLAlchemyUserRepository(self._session)
        return self._users
    
    async def __aenter__(self):
        """Async context manager entry"""
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit with transaction handling"""
        if exc_type is not None:
            # Exception occurred, rollback
            await self.rollback()
        elif not self._committed:
            # No exception and not committed, commit
            await self.commit()
    
    async def commit(self) -> None:
        """Commit the current transaction"""
        if not self._committed:
            await self._session.commit()
            self._committed = True
    
    async def rollback(self) -> None:
        """Rollback the current transaction"""
        if not self._committed:
            await self._session.rollback()
            self._committed = True
