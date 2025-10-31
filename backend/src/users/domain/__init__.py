# Users Domain Module
# Exports for domain layer

from .entities import User, UserSearchCriteria, UserListResult, UserProfile
from .value_objects import (
    UserId, Email, FirstName, LastName, PhoneNumber, UserRole,
    Address, UserPreferences, UserStatus
)
from .repositories import UserRepository, UnitOfWork
from .errors import (
    UserDomainError,
    UserNotFoundError,
    UserAlreadyExistsError,
    InvalidUserDataError,
    UserInactiveError,
    UserNotVerifiedError,
    InvalidEmailError,
    InvalidPhoneNumberError,
    InvalidRoleError,
    InvalidStatusError,
    DuplicateEmailError,
    DuplicatePhoneError,
    UserSuspendedError,
    UserBannedError,
    InsufficientPermissionsError,
    UserProfileNotFoundError
)

__all__ = [
    # Entities
    "User",
    "UserSearchCriteria",
    "UserListResult",
    "UserProfile",
    
    # Value Objects
    "UserId",
    "Email",
    "FirstName",
    "LastName",
    "PhoneNumber",
    "UserRole",
    "Address",
    "UserPreferences",
    "UserStatus",
    
    # Repositories
    "UserRepository",
    "UnitOfWork",
    
    # Errors
    "UserDomainError",
    "UserNotFoundError",
    "UserAlreadyExistsError",
    "InvalidUserDataError",
    "UserInactiveError",
    "UserNotVerifiedError",
    "InvalidEmailError",
    "InvalidPhoneNumberError",
    "InvalidRoleError",
    "InvalidStatusError",
    "DuplicateEmailError",
    "DuplicatePhoneError",
    "UserSuspendedError",
    "UserBannedError",
    "InsufficientPermissionsError",
    "UserProfileNotFoundError",
]
