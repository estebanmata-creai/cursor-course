# Value Objects for Users Domain
# Immutable objects representing user concepts

from dataclasses import dataclass
from typing import Optional
from datetime import datetime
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
class FirstName:
    """Value object for user's first name"""
    value: str
    
    def __post_init__(self):
        if not self.value or not self.value.strip():
            raise ValueError("First name cannot be empty")
        if len(self.value) > 50:
            raise ValueError("First name cannot exceed 50 characters")
        
        # Normalize name
        object.__setattr__(self, 'value', self.value.strip().title())


@dataclass(frozen=True)
class LastName:
    """Value object for user's last name"""
    value: str
    
    def __post_init__(self):
        if not self.value or not self.value.strip():
            raise ValueError("Last name cannot be empty")
        if len(self.value) > 50:
            raise ValueError("Last name cannot exceed 50 characters")
        
        # Normalize name
        object.__setattr__(self, 'value', self.value.strip().title())


@dataclass(frozen=True)
class PhoneNumber:
    """Value object for phone number with validation"""
    value: str
    
    def __post_init__(self):
        if not self.value or not self.value.strip():
            raise ValueError("Phone number cannot be empty")
        
        # Remove all non-digit characters for validation
        digits_only = re.sub(r'\D', '', self.value)
        
        if len(digits_only) < 10:
            raise ValueError("Phone number must have at least 10 digits")
        
        if len(digits_only) > 15:
            raise ValueError("Phone number cannot exceed 15 digits")
        
        # Store normalized phone number
        object.__setattr__(self, 'value', digits_only)
    
    def formatted(self) -> str:
        """Return formatted phone number"""
        if len(self.value) == 10:
            return f"({self.value[:3]}) {self.value[3:6]}-{self.value[6:]}"
        elif len(self.value) == 11 and self.value[0] == '1':
            return f"+1 ({self.value[1:4]}) {self.value[4:7]}-{self.value[7:]}"
        else:
            return self.value


@dataclass(frozen=True)
class UserRole:
    """Value object for user role"""
    value: str
    
    def __post_init__(self):
        valid_roles = ['customer', 'admin', 'moderator', 'vendor', 'support']
        if self.value not in valid_roles:
            raise ValueError(f"Invalid role. Must be one of: {', '.join(valid_roles)}")
        
        # Normalize role to lowercase
        object.__setattr__(self, 'value', self.value.lower())
    
    @classmethod
    def customer(cls) -> 'UserRole':
        return cls('customer')
    
    @classmethod
    def admin(cls) -> 'UserRole':
        return cls('admin')
    
    @classmethod
    def moderator(cls) -> 'UserRole':
        return cls('moderator')
    
    @classmethod
    def vendor(cls) -> 'UserRole':
        return cls('vendor')
    
    @classmethod
    def support(cls) -> 'UserRole':
        return cls('support')


@dataclass(frozen=True)
class Address:
    """Value object for user address"""
    street: str
    city: str
    state: str
    postal_code: str
    country: str = "US"
    
    def __post_init__(self):
        if not self.street or not self.street.strip():
            raise ValueError("Street address cannot be empty")
        if not self.city or not self.city.strip():
            raise ValueError("City cannot be empty")
        if not self.state or not self.state.strip():
            raise ValueError("State cannot be empty")
        if not self.postal_code or not self.postal_code.strip():
            raise ValueError("Postal code cannot be empty")
        if not self.country or not self.country.strip():
            raise ValueError("Country cannot be empty")
        
        # Normalize fields
        object.__setattr__(self, 'street', self.street.strip())
        object.__setattr__(self, 'city', self.city.strip().title())
        object.__setattr__(self, 'state', self.state.strip().upper())
        object.__setattr__(self, 'postal_code', self.postal_code.strip().upper())
        object.__setattr__(self, 'country', self.country.strip().upper())
    
    def __str__(self) -> str:
        return f"{self.street}, {self.city}, {self.state} {self.postal_code}, {self.country}"


@dataclass(frozen=True)
class UserPreferences:
    """Value object for user preferences"""
    email_notifications: bool = True
    sms_notifications: bool = False
    marketing_emails: bool = False
    language: str = "en"
    timezone: str = "UTC"
    currency: str = "USD"
    
    def __post_init__(self):
        valid_languages = ['en', 'es', 'fr', 'de', 'it', 'pt', 'zh', 'ja', 'ko']
        if self.language not in valid_languages:
            raise ValueError(f"Invalid language. Must be one of: {', '.join(valid_languages)}")
        
        valid_currencies = ['USD', 'EUR', 'GBP', 'CAD', 'AUD', 'JPY', 'MXN', 'BRL']
        if self.currency not in valid_currencies:
            raise ValueError(f"Invalid currency. Must be one of: {', '.join(valid_currencies)}")
        
        # Normalize values
        object.__setattr__(self, 'language', self.language.lower())
        object.__setattr__(self, 'currency', self.currency.upper())


@dataclass(frozen=True)
class UserStatus:
    """Value object for user status"""
    value: str
    
    def __post_init__(self):
        valid_statuses = ['active', 'inactive', 'suspended', 'pending_verification', 'banned']
        if self.value not in valid_statuses:
            raise ValueError(f"Invalid status. Must be one of: {', '.join(valid_statuses)}")
        
        # Normalize status to lowercase
        object.__setattr__(self, 'value', self.value.lower())
    
    @classmethod
    def active(cls) -> 'UserStatus':
        return cls('active')
    
    @classmethod
    def inactive(cls) -> 'UserStatus':
        return cls('inactive')
    
    @classmethod
    def suspended(cls) -> 'UserStatus':
        return cls('suspended')
    
    @classmethod
    def pending_verification(cls) -> 'UserStatus':
        return cls('pending_verification')
    
    @classmethod
    def banned(cls) -> 'UserStatus':
        return cls('banned')
    
    def is_active(self) -> bool:
        return self.value == 'active'
    
    def can_login(self) -> bool:
        return self.value in ['active', 'pending_verification']
