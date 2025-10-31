# Domain Errors for Authentication
# Custom exceptions for authentication-specific error conditions

from typing import Optional


class AuthDomainError(Exception):
    """Base exception for authentication domain errors"""
    pass


class UserNotFoundError(AuthDomainError):
    """Raised when a user is not found"""
    
    def __init__(self, email: str, message: Optional[str] = None):
        self.email = email
        if message is None:
            message = f"User with email {email} not found"
        super().__init__(message)


class UserAlreadyExistsError(AuthDomainError):
    """Raised when trying to create a user that already exists"""
    
    def __init__(self, email: str, message: Optional[str] = None):
        self.email = email
        if message is None:
            message = f"User with email {email} already exists"
        super().__init__(message)


class InvalidCredentialsError(AuthDomainError):
    """Raised when login credentials are invalid"""
    
    def __init__(self, message: Optional[str] = None):
        if message is None:
            message = "Invalid email or password"
        super().__init__(message)


class UserInactiveError(AuthDomainError):
    """Raised when trying to authenticate an inactive user"""
    
    def __init__(self, email: str, message: Optional[str] = None):
        self.email = email
        if message is None:
            message = f"User {email} is inactive"
        super().__init__(message)


class UserNotVerifiedError(AuthDomainError):
    """Raised when trying to authenticate an unverified user"""
    
    def __init__(self, email: str, message: Optional[str] = None):
        self.email = email
        if message is None:
            message = f"User {email} is not verified"
        super().__init__(message)


class InvalidTokenError(AuthDomainError):
    """Raised when a JWT token is invalid"""
    
    def __init__(self, token_type: str = "token", message: Optional[str] = None):
        self.token_type = token_type
        if message is None:
            message = f"Invalid {token_type}"
        super().__init__(message)


class TokenExpiredError(AuthDomainError):
    """Raised when a JWT token is expired"""
    
    def __init__(self, token_type: str = "token", message: Optional[str] = None):
        self.token_type = token_type
        if message is None:
            message = f"{token_type} has expired"
        super().__init__(message)


class TokenRevokedError(AuthDomainError):
    """Raised when a JWT token has been revoked"""
    
    def __init__(self, token_type: str = "token", message: Optional[str] = None):
        self.token_type = token_type
        if message is None:
            message = f"{token_type} has been revoked"
        super().__init__(message)


class InvalidPasswordError(AuthDomainError):
    """Raised when password is invalid"""
    
    def __init__(self, message: Optional[str] = None):
        if message is None:
            message = "Invalid password"
        super().__init__(message)


class PasswordTooWeakError(AuthDomainError):
    """Raised when password doesn't meet strength requirements"""
    
    def __init__(self, message: Optional[str] = None):
        if message is None:
            message = "Password does not meet strength requirements"
        super().__init__(message)


class InvalidEmailError(AuthDomainError):
    """Raised when email is invalid"""
    
    def __init__(self, email: str, message: Optional[str] = None):
        self.email = email
        if message is None:
            message = f"Invalid email format: {email}"
        super().__init__(message)


class SessionExpiredError(AuthDomainError):
    """Raised when authentication session is expired"""
    
    def __init__(self, message: Optional[str] = None):
        if message is None:
            message = "Authentication session has expired"
        super().__init__(message)


class SessionNotFoundError(AuthDomainError):
    """Raised when authentication session is not found"""
    
    def __init__(self, session_id: str, message: Optional[str] = None):
        self.session_id = session_id
        if message is None:
            message = f"Session {session_id} not found"
        super().__init__(message)


class TooManyLoginAttemptsError(AuthDomainError):
    """Raised when too many login attempts have been made"""
    
    def __init__(self, email: str, attempts: int, message: Optional[str] = None):
        self.email = email
        self.attempts = attempts
        if message is None:
            message = f"Too many login attempts for {email}. {attempts} attempts made."
        super().__init__(message)


class AccountLockedError(AuthDomainError):
    """Raised when account is locked due to security reasons"""
    
    def __init__(self, email: str, message: Optional[str] = None):
        self.email = email
        if message is None:
            message = f"Account {email} is locked"
        super().__init__(message)


class RefreshTokenNotFoundError(AuthDomainError):
    """Raised when refresh token is not found"""
    
    def __init__(self, message: Optional[str] = None):
        if message is None:
            message = "Refresh token not found"
        super().__init__(message)


class RefreshTokenExpiredError(AuthDomainError):
    """Raised when refresh token is expired"""
    
    def __init__(self, message: Optional[str] = None):
        if message is None:
            message = "Refresh token has expired"
        super().__init__(message)
