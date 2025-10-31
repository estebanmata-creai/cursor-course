# Repository Interfaces for Users Domain
# Abstract interfaces that define contracts for user data access

from abc import ABC, abstractmethod
from typing import List, Optional
from .entities import User, UserSearchCriteria, UserListResult
from .value_objects import UserId, Email


class UserRepository(ABC):
    """Abstract repository interface for User aggregate"""
    
    @abstractmethod
    async def get_by_id(self, user_id: UserId) -> Optional[User]:
        """Get a user by their ID"""
        pass
    
    @abstractmethod
    async def get_by_email(self, email: Email) -> Optional[User]:
        """Get a user by their email address"""
        pass
    
    @abstractmethod
    async def list(self, criteria: UserSearchCriteria, page: int = 1, page_size: int = 20) -> UserListResult:
        """List users with search criteria and pagination"""
        pass
    
    @abstractmethod
    async def save(self, user: User) -> User:
        """Save a user (create or update)"""
        pass
    
    @abstractmethod
    async def delete(self, user_id: UserId) -> None:
        """Delete a user by ID"""
        pass
    
    @abstractmethod
    async def exists_by_email(self, email: Email) -> bool:
        """Check if a user exists with the given email"""
        pass
    
    @abstractmethod
    async def count(self, criteria: UserSearchCriteria) -> int:
        """Count users matching the criteria"""
        pass
    
    @abstractmethod
    async def get_active_users(self, limit: int = 10) -> List[User]:
        """Get active users"""
        pass
    
    @abstractmethod
    async def get_verified_users(self, limit: int = 10) -> List[User]:
        """Get verified users"""
        pass
    
    @abstractmethod
    async def search_by_name(self, search_term: str, limit: int = 20) -> List[User]:
        """Search users by name"""
        pass
    
    @abstractmethod
    async def update_last_login(self, user_id: UserId) -> None:
        """Update user's last login timestamp"""
        pass
    
    @abstractmethod
    async def get_users_created_after(self, date, limit: int = 20) -> List[User]:
        """Get users created after a specific date"""
        pass
    
    @abstractmethod
    async def get_users_by_role(self, role: str, limit: int = 20) -> List[User]:
        """Get users by role"""
        pass


class UnitOfWork(ABC):
    """Abstract Unit of Work interface for transaction management"""
    
    @property
    @abstractmethod
    def users(self) -> UserRepository:
        """Get the users repository"""
        pass
    
    @abstractmethod
    async def __aenter__(self):
        """Async context manager entry"""
        pass
    
    @abstractmethod
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit with transaction handling"""
        pass
    
    @abstractmethod
    async def commit(self) -> None:
        """Commit the current transaction"""
        pass
    
    @abstractmethod
    async def rollback(self) -> None:
        """Rollback the current transaction"""
        pass
