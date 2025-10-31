# Value Objects for Authentication Domain
# Immutable objects representing authentication concepts

from dataclasses import dataclass
from typing import Optional
from datetime import datetime, timedelta
import re


@dataclass(frozen=True)
class UserId:
    """Value object for User identifier"""
    value: int
    
    def __post_init__(self):
        if self.value <= 0:
            raise ValueError("User ID must be positive")


@dataclass(frozen=True)
class Email:
    """Value object for email address with validation"""
    value: str
    
    def __post_init__(self):
        if not self.value or not self.value.strip():
            raise ValueError("Email cannot be empty")
        
        # Basic email validation regex
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, self.value):
            raise ValueError("Invalid email format")
        
        # Normalize email to lowercase
        object.__setattr__(self, 'value', self.value.lower().strip())


@dataclass(frozen=True)
class Password:
    """Value object for password with validation"""
    value: str
    
    def __post_init__(self):
        if not self.value or len(self.value) < 8:
            raise ValueError("Password must be at least 8 characters long")
        
        if len(self.value) > 128:
            raise ValueError("Password cannot exceed 128 characters")
        
        # Check for at least one uppercase letter
        if not re.search(r'[A-Z]', self.value):
            raise ValueError("Password must contain at least one uppercase letter")
        
        # Check for at least one lowercase letter
        if not re.search(r'[a-z]', self.value):
            raise ValueError("Password must contain at least one lowercase letter")
        
        # Check for at least one digit
        if not re.search(r'\d', self.value):
            raise ValueError("Password must contain at least one digit")
        
        # Check for at least one special character
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', self.value):
            raise ValueError("Password must contain at least one special character")


@dataclass(frozen=True)
class HashedPassword:
    """Value object for hashed password"""
    value: str
    
    def __post_init__(self):
        if not self.value or not self.value.strip():
            raise ValueError("Hashed password cannot be empty")
        
        # Basic validation for bcrypt hash format
        if not self.value.startswith('$2b$'):
            raise ValueError("Invalid password hash format")


@dataclass(frozen=True)
class JWTToken:
    """Value object for JWT token"""
    value: str
    
    def __post_init__(self):
        if not self.value or not self.value.strip():
            raise ValueError("JWT token cannot be empty")
        
        # Basic JWT format validation (3 parts separated by dots)
        parts = self.value.split('.')
        if len(parts) != 3:
            raise ValueError("Invalid JWT token format")


@dataclass(frozen=True)
class RefreshToken:
    """Value object for refresh token"""
    value: str
    
    def __post_init__(self):
        if not self.value or not self.value.strip():
            raise ValueError("Refresh token cannot be empty")
        
        # Refresh tokens should be longer and more secure
        if len(self.value) < 32:
            raise ValueError("Refresh token must be at least 32 characters long")


@dataclass(frozen=True)
class TokenExpiration:
    """Value object for token expiration time"""
    expires_at: datetime
    
    def __post_init__(self):
        if self.expires_at <= datetime.utcnow():
            raise ValueError("Token expiration must be in the future")
    
    def is_expired(self) -> bool:
        """Check if token is expired"""
        return datetime.utcnow() >= self.expires_at
    
    def time_until_expiry(self) -> timedelta:
        """Get time remaining until expiry"""
        return self.expires_at - datetime.utcnow()
    
    @classmethod
    def from_minutes(cls, minutes: int) -> 'TokenExpiration':
        """Create expiration from minutes from now"""
        return cls(datetime.utcnow() + timedelta(minutes=minutes))
    
    @classmethod
    def from_hours(cls, hours: int) -> 'TokenExpiration':
        """Create expiration from hours from now"""
        return cls(datetime.utcnow() + timedelta(hours=hours))
    
    @classmethod
    def from_days(cls, days: int) -> 'TokenExpiration':
        """Create expiration from days from now"""
        return cls(datetime.utcnow() + timedelta(days=days))


@dataclass(frozen=True)
class TokenType:
    """Value object for token type"""
    value: str
    
    def __post_init__(self):
        if self.value not in ['access', 'refresh']:
            raise ValueError("Token type must be 'access' or 'refresh'")
    
    @classmethod
    def access(cls) -> 'TokenType':
        return cls('access')
    
    @classmethod
    def refresh(cls) -> 'TokenType':
        return cls('refresh')


@dataclass(frozen=True)
class JWTClaims:
    """Value object for JWT claims"""
    user_id: int
    email: str
    token_type: str
    exp: datetime
    iat: datetime
    jti: str  # JWT ID for token tracking
    
    def __post_init__(self):
        if self.user_id <= 0:
            raise ValueError("User ID must be positive")
        
        if not self.email or not self.email.strip():
            raise ValueError("Email cannot be empty")
        
        if self.token_type not in ['access', 'refresh']:
            raise ValueError("Token type must be 'access' or 'refresh'")
        
        if self.exp <= self.iat:
            raise ValueError("Expiration time must be after issued time")
        
        if not self.jti or not self.jti.strip():
            raise ValueError("JWT ID cannot be empty")
    
    def is_expired(self) -> bool:
        """Check if token is expired"""
        return datetime.utcnow() >= self.exp
    
    def time_until_expiry(self) -> timedelta:
        """Get time remaining until expiry"""
        return self.exp - datetime.utcnow()
