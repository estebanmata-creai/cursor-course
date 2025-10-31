# Authentication Domain Module
# Exports for domain layer

from .entities import User, TokenPair, AuthSession, LoginAttempt
from .value_objects import (
    UserId, Email, Password, HashedPassword, JWTToken, RefreshToken,
    TokenExpiration, TokenType, JWTClaims
)
from .errors import (
    AuthDomainError,
    UserNotFoundError,
    UserAlreadyExistsError,
    InvalidCredentialsError,
    UserInactiveError,
    UserNotVerifiedError,
    InvalidTokenError,
    TokenExpiredError,
    TokenRevokedError,
    InvalidPasswordError,
    PasswordTooWeakError,
    InvalidEmailError,
    SessionExpiredError,
    SessionNotFoundError,
    TooManyLoginAttemptsError,
    AccountLockedError,
    RefreshTokenNotFoundError,
    RefreshTokenExpiredError
)

__all__ = [
    # Entities
    "User",
    "TokenPair",
    "AuthSession",
    "LoginAttempt",
    
    # Value Objects
    "UserId",
    "Email",
    "Password",
    "HashedPassword",
    "JWTToken",
    "RefreshToken",
    "TokenExpiration",
    "TokenType",
    "JWTClaims",
    
    # Errors
    "AuthDomainError",
    "UserNotFoundError",
    "UserAlreadyExistsError",
    "InvalidCredentialsError",
    "UserInactiveError",
    "UserNotVerifiedError",
    "InvalidTokenError",
    "TokenExpiredError",
    "TokenRevokedError",
    "InvalidPasswordError",
    "PasswordTooWeakError",
    "InvalidEmailError",
    "SessionExpiredError",
    "SessionNotFoundError",
    "TooManyLoginAttemptsError",
    "AccountLockedError",
    "RefreshTokenNotFoundError",
    "RefreshTokenExpiredError",
]
