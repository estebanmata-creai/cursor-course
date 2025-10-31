# Domain Errors for Users
# Custom exceptions for user-specific error conditions

from typing import Optional


class UserDomainError(Exception):
    """Base exception for user domain errors"""
    pass


class UserNotFoundError(UserDomainError):
    """Raised when a user is not found"""
    
    def __init__(self, identifier: str, message: Optional[str] = None):
        self.identifier = identifier
        if message is None:
            message = f"User not found: {identifier}"
        super().__init__(message)


class UserAlreadyExistsError(UserDomainError):
    """Raised when trying to create a user that already exists"""
    
    def __init__(self, email: str, message: Optional[str] = None):
        self.email = email
        if message is None:
            message = f"User with email {email} already exists"
        super().__init__(message)


class InvalidUserDataError(UserDomainError):
    """Raised when user data is invalid"""
    
    def __init__(self, field: str, value: any, message: Optional[str] = None):
        self.field = field
        self.value = value
        if message is None:
            message = f"Invalid value for {field}: {value}"
        super().__init__(message)


class UserInactiveError(UserDomainError):
    """Raised when trying to perform operations on an inactive user"""
    
    def __init__(self, user_id: int, operation: str, message: Optional[str] = None):
        self.user_id = user_id
        self.operation = operation
        if message is None:
            message = f"Cannot {operation} inactive user {user_id}"
        super().__init__(message)


class UserNotVerifiedError(UserDomainError):
    """Raised when trying to perform operations on an unverified user"""
    
    def __init__(self, user_id: int, operation: str, message: Optional[str] = None):
        self.user_id = user_id
        self.operation = operation
        if message is None:
            message = f"Cannot {operation} unverified user {user_id}"
        super().__init__(message)


class InvalidEmailError(UserDomainError):
    """Raised when email is invalid"""
    
    def __init__(self, email: str, message: Optional[str] = None):
        self.email = email
        if message is None:
            message = f"Invalid email format: {email}"
        super().__init__(message)


class InvalidPhoneNumberError(UserDomainError):
    """Raised when phone number is invalid"""
    
    def __init__(self, phone: str, message: Optional[str] = None):
        self.phone = phone
        if message is None:
            message = f"Invalid phone number format: {phone}"
        super().__init__(message)


class InvalidRoleError(UserDomainError):
    """Raised when user role is invalid"""
    
    def __init__(self, role: str, message: Optional[str] = None):
        self.role = role
        if message is None:
            message = f"Invalid user role: {role}"
        super().__init__(message)


class InvalidStatusError(UserDomainError):
    """Raised when user status is invalid"""
    
    def __init__(self, status: str, message: Optional[str] = None):
        self.status = status
        if message is None:
            message = f"Invalid user status: {status}"
        super().__init__(message)


class DuplicateEmailError(UserDomainError):
    """Raised when trying to create a user with a duplicate email"""
    
    def __init__(self, email: str, message: Optional[str] = None):
        self.email = email
        if message is None:
            message = f"Email {email} is already in use"
        super().__init__(message)


class DuplicatePhoneError(UserDomainError):
    """Raised when trying to create a user with a duplicate phone number"""
    
    def __init__(self, phone: str, message: Optional[str] = None):
        self.phone = phone
        if message is None:
            message = f"Phone number {phone} is already in use"
        super().__init__(message)


class UserSuspendedError(UserDomainError):
    """Raised when trying to perform operations on a suspended user"""
    
    def __init__(self, user_id: int, message: Optional[str] = None):
        self.user_id = user_id
        if message is None:
            message = f"User {user_id} is suspended"
        super().__init__(message)


class UserBannedError(UserDomainError):
    """Raised when trying to perform operations on a banned user"""
    
    def __init__(self, user_id: int, message: Optional[str] = None):
        self.user_id = user_id
        if message is None:
            message = f"User {user_id} is banned"
        super().__init__(message)


class InsufficientPermissionsError(UserDomainError):
    """Raised when user doesn't have sufficient permissions"""
    
    def __init__(self, user_id: int, required_role: str, message: Optional[str] = None):
        self.user_id = user_id
        self.required_role = required_role
        if message is None:
            message = f"User {user_id} does not have required role: {required_role}"
        super().__init__(message)


class UserProfileNotFoundError(UserDomainError):
    """Raised when user profile is not found"""
    
    def __init__(self, user_id: int, message: Optional[str] = None):
        self.user_id = user_id
        if message is None:
            message = f"User profile for user {user_id} not found"
        super().__init__(message)
