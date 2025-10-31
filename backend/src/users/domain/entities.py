# Domain Entities for Users
# Core business objects with user logic and invariants

from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime
from .value_objects import (
    UserId, Email, FirstName, LastName, PhoneNumber, UserRole, 
    Address, UserPreferences, UserStatus
)


@dataclass
class User:
    """
    User aggregate root - main entity in the users domain
    Contains user information and business logic
    """
    id: Optional[UserId]
    email: Email
    first_name: FirstName
    last_name: LastName
    phone_number: Optional[PhoneNumber] = None
    role: UserRole = None
    status: UserStatus = None
    address: Optional[Address] = None
    preferences: Optional[UserPreferences] = None
    is_verified: bool = False
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    last_login: Optional[datetime] = None
    email_verified_at: Optional[datetime] = None
    phone_verified_at: Optional[datetime] = None
    
    def __post_init__(self):
        """Validate business rules after initialization"""
        if self.role is None:
            self.role = UserRole.customer()
        
        if self.status is None:
            self.status = UserStatus.pending_verification()
        
        if self.preferences is None:
            self.preferences = UserPreferences()
        
        # Business rule: verified users must have active status
        if self.is_verified and not self.status.is_active():
            raise ValueError("Verified users must have active status")
    
    @property
    def full_name(self) -> str:
        """Get user's full name"""
        return f"{self.first_name.value} {self.last_name.value}"
    
    @property
    def display_name(self) -> str:
        """Get user's display name (first name only)"""
        return self.first_name.value
    
    def activate(self) -> None:
        """Activate the user account"""
        self.status = UserStatus.active()
        self.updated_at = datetime.utcnow()
    
    def deactivate(self) -> None:
        """Deactivate the user account"""
        self.status = UserStatus.inactive()
        self.updated_at = datetime.utcnow()
    
    def suspend(self) -> None:
        """Suspend the user account"""
        self.status = UserStatus.suspended()
        self.updated_at = datetime.utcnow()
    
    def ban(self) -> None:
        """Ban the user account"""
        self.status = UserStatus.banned()
        self.updated_at = datetime.utcnow()
    
    def verify_email(self) -> None:
        """Mark user's email as verified"""
        if not self.status.is_active():
            raise ValueError("Cannot verify email for inactive user")
        
        self.is_verified = True
        self.email_verified_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    def verify_phone(self) -> None:
        """Mark user's phone as verified"""
        if not self.status.is_active():
            raise ValueError("Cannot verify phone for inactive user")
        
        self.phone_verified_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    def update_last_login(self) -> None:
        """Update last login timestamp"""
        self.last_login = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    def can_login(self) -> bool:
        """Check if user can login"""
        return self.status.can_login() and self.is_verified
    
    def is_admin(self) -> bool:
        """Check if user is admin"""
        return self.role.value == 'admin'
    
    def is_customer(self) -> bool:
        """Check if user is customer"""
        return self.role.value == 'customer'
    
    def is_vendor(self) -> bool:
        """Check if user is vendor"""
        return self.role.value == 'vendor'
    
    def has_role(self, role: str) -> bool:
        """Check if user has specific role"""
        return self.role.value == role.lower()
    
    def update_address(self, address: Address) -> None:
        """Update user's address"""
        self.address = address
        self.updated_at = datetime.utcnow()
    
    def update_preferences(self, preferences: UserPreferences) -> None:
        """Update user's preferences"""
        self.preferences = preferences
        self.updated_at = datetime.utcnow()
    
    def update_phone(self, phone_number: PhoneNumber) -> None:
        """Update user's phone number"""
        self.phone_number = phone_number
        self.phone_verified_at = None  # Reset verification when phone changes
        self.updated_at = datetime.utcnow()
    
    def to_dict(self) -> dict:
        """Convert entity to dictionary for serialization"""
        return {
            'id': self.id.value if self.id else None,
            'email': self.email.value,
            'first_name': self.first_name.value,
            'last_name': self.last_name.value,
            'full_name': self.full_name,
            'display_name': self.display_name,
            'phone_number': self.phone_number.value if self.phone_number else None,
            'phone_formatted': self.phone_number.formatted() if self.phone_number else None,
            'role': self.role.value,
            'status': self.status.value,
            'address': {
                'street': self.address.street,
                'city': self.address.city,
                'state': self.address.state,
                'postal_code': self.address.postal_code,
                'country': self.address.country,
                'formatted': str(self.address)
            } if self.address else None,
            'preferences': {
                'email_notifications': self.preferences.email_notifications,
                'sms_notifications': self.preferences.sms_notifications,
                'marketing_emails': self.preferences.marketing_emails,
                'language': self.preferences.language,
                'timezone': self.preferences.timezone,
                'currency': self.preferences.currency
            } if self.preferences else None,
            'is_verified': self.is_verified,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'last_login': self.last_login.isoformat() if self.last_login else None,
            'email_verified_at': self.email_verified_at.isoformat() if self.email_verified_at else None,
            'phone_verified_at': self.phone_verified_at.isoformat() if self.phone_verified_at else None,
        }


@dataclass
class UserSearchCriteria:
    """Value object for user search criteria"""
    email: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    role: Optional[str] = None
    status: Optional[str] = None
    is_verified: Optional[bool] = None
    created_after: Optional[datetime] = None
    created_before: Optional[datetime] = None
    last_login_after: Optional[datetime] = None
    last_login_before: Optional[datetime] = None
    
    def __post_init__(self):
        """Validate search criteria"""
        if self.created_after and self.created_before:
            if self.created_after > self.created_before:
                raise ValueError("Created after date cannot be after created before date")
        
        if self.last_login_after and self.last_login_before:
            if self.last_login_after > self.last_login_before:
                raise ValueError("Last login after date cannot be after last login before date")


@dataclass
class UserListResult:
    """Value object for paginated user list results"""
    users: List[User]
    total_count: int
    page: int
    page_size: int
    total_pages: int
    
    @property
    def has_next_page(self) -> bool:
        return self.page < self.total_pages
    
    @property
    def has_previous_page(self) -> bool:
        return self.page > 1
    
    @property
    def is_empty(self) -> bool:
        return len(self.users) == 0


@dataclass
class UserProfile:
    """Value object for user profile information"""
    user: User
    total_orders: int = 0
    total_spent: float = 0.0
    favorite_categories: List[str] = None
    last_order_date: Optional[datetime] = None
    
    def __post_init__(self):
        if self.favorite_categories is None:
            self.favorite_categories = []
    
    def to_dict(self) -> dict:
        """Convert profile to dictionary"""
        return {
            'user': self.user.to_dict(),
            'total_orders': self.total_orders,
            'total_spent': self.total_spent,
            'favorite_categories': self.favorite_categories,
            'last_order_date': self.last_order_date.isoformat() if self.last_order_date else None
        }
