# Domain Entities for Authentication
# Core business objects with authentication logic

from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime
from .value_objects import (
    UserId, Email, HashedPassword, JWTToken, RefreshToken, 
    TokenExpiration, TokenType, JWTClaims
)


@dataclass
class User:
    """
    User aggregate root - main entity in the authentication domain
    Contains user information and authentication logic
    """
    id: Optional[UserId]
    email: Email
    hashed_password: HashedPassword
    is_active: bool = True
    is_verified: bool = False
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    last_login: Optional[datetime] = None
    
    def __post_init__(self):
        """Validate business rules after initialization"""
        if not self.is_active and self.is_verified:
            raise ValueError("Inactive users cannot be verified")
    
    def activate(self) -> None:
        """Activate the user account"""
        self.is_active = True
        self.updated_at = datetime.utcnow()
    
    def deactivate(self) -> None:
        """Deactivate the user account"""
        self.is_active = False
        self.updated_at = datetime.utcnow()
    
    def verify(self) -> None:
        """Mark user as verified"""
        if not self.is_active:
            raise ValueError("Cannot verify inactive user")
        self.is_verified = True
        self.updated_at = datetime.utcnow()
    
    def update_last_login(self) -> None:
        """Update last login timestamp"""
        self.last_login = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    def can_login(self) -> bool:
        """Check if user can login"""
        return self.is_active and self.is_verified
    
    def to_dict(self) -> dict:
        """Convert entity to dictionary for serialization"""
        return {
            'id': self.id.value if self.id else None,
            'email': self.email.value,
            'is_active': self.is_active,
            'is_verified': self.is_verified,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'last_login': self.last_login.isoformat() if self.last_login else None,
        }


@dataclass
class TokenPair:
    """
    Value object representing a pair of access and refresh tokens
    """
    access_token: JWTToken
    refresh_token: RefreshToken
    access_expires_at: datetime
    refresh_expires_at: datetime
    token_type: str = "Bearer"
    
    def __post_init__(self):
        """Validate token pair"""
        if self.access_expires_at <= datetime.utcnow():
            raise ValueError("Access token expiration must be in the future")
        
        if self.refresh_expires_at <= datetime.utcnow():
            raise ValueError("Refresh token expiration must be in the future")
        
        if self.refresh_expires_at <= self.access_expires_at:
            raise ValueError("Refresh token must expire after access token")
    
    def is_access_expired(self) -> bool:
        """Check if access token is expired"""
        return datetime.utcnow() >= self.access_expires_at
    
    def is_refresh_expired(self) -> bool:
        """Check if refresh token is expired"""
        return datetime.utcnow() >= self.refresh_expires_at
    
    def time_until_access_expiry(self) -> timedelta:
        """Get time remaining until access token expiry"""
        return self.access_expires_at - datetime.utcnow()
    
    def time_until_refresh_expiry(self) -> timedelta:
        """Get time remaining until refresh token expiry"""
        return self.refresh_expires_at - datetime.utcnow()
    
    def to_dict(self) -> dict:
        """Convert to dictionary for API response"""
        return {
            'access_token': self.access_token.value,
            'refresh_token': self.refresh_token.value,
            'token_type': self.token_type,
            'expires_in': int(self.time_until_access_expiry().total_seconds()),
            'refresh_expires_in': int(self.time_until_refresh_expiry().total_seconds())
        }


@dataclass
class AuthSession:
    """
    Entity representing an authentication session
    Tracks user login sessions and token usage
    """
    id: Optional[str]
    user_id: UserId
    access_token: JWTToken
    refresh_token: RefreshToken
    created_at: datetime
    expires_at: datetime
    is_active: bool = True
    last_used: Optional[datetime] = None
    user_agent: Optional[str] = None
    ip_address: Optional[str] = None
    
    def __post_init__(self):
        """Validate session"""
        if self.expires_at <= self.created_at:
            raise ValueError("Session expiration must be after creation time")
    
    def is_expired(self) -> bool:
        """Check if session is expired"""
        return datetime.utcnow() >= self.expires_at
    
    def is_valid(self) -> bool:
        """Check if session is valid (active and not expired)"""
        return self.is_active and not self.is_expired()
    
    def update_last_used(self) -> None:
        """Update last used timestamp"""
        self.last_used = datetime.utcnow()
    
    def deactivate(self) -> None:
        """Deactivate the session"""
        self.is_active = False
    
    def extend_session(self, new_expires_at: datetime) -> None:
        """Extend session expiration"""
        if new_expires_at <= datetime.utcnow():
            raise ValueError("New expiration must be in the future")
        self.expires_at = new_expires_at
        self.updated_at = datetime.utcnow()
    
    def to_dict(self) -> dict:
        """Convert to dictionary for serialization"""
        return {
            'id': self.id,
            'user_id': self.user_id.value,
            'created_at': self.created_at.isoformat(),
            'expires_at': self.expires_at.isoformat(),
            'is_active': self.is_active,
            'last_used': self.last_used.isoformat() if self.last_used else None,
            'user_agent': self.user_agent,
            'ip_address': self.ip_address,
        }


@dataclass
class LoginAttempt:
    """
    Entity representing a login attempt
    Used for security monitoring and rate limiting
    """
    id: Optional[str]
    email: Email
    ip_address: str
    user_agent: Optional[str]
    success: bool
    failure_reason: Optional[str] = None
    attempted_at: datetime = None
    
    def __post_init__(self):
        """Validate login attempt"""
        if self.attempted_at is None:
            object.__setattr__(self, 'attempted_at', datetime.utcnow())
        
        if not self.success and not self.failure_reason:
            raise ValueError("Failed login attempts must have a failure reason")
    
    def to_dict(self) -> dict:
        """Convert to dictionary for serialization"""
        return {
            'id': self.id,
            'email': self.email.value,
            'ip_address': self.ip_address,
            'user_agent': self.user_agent,
            'success': self.success,
            'failure_reason': self.failure_reason,
            'attempted_at': self.attempted_at.isoformat(),
        }
