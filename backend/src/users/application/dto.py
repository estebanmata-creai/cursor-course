# Data Transfer Objects for Users Application Layer
# DTOs for request/response between application and presentation layers

from dataclasses import dataclass
from typing import Optional, List, Dict, Any
from datetime import datetime
from ..domain.entities import User


@dataclass
class UserCreateRequest:
    """Request DTO for creating a user"""
    email: str
    first_name: str
    last_name: str
    phone_number: Optional[str] = None
    role: str = "customer"
    status: str = "pending_verification"
    address: Optional[Dict[str, str]] = None
    preferences: Optional[Dict[str, Any]] = None
    is_verified: bool = False


@dataclass
class UserUpdateRequest:
    """Request DTO for updating a user"""
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone_number: Optional[str] = None
    role: Optional[str] = None
    status: Optional[str] = None
    address: Optional[Dict[str, str]] = None
    preferences: Optional[Dict[str, Any]] = None
    is_verified: Optional[bool] = None


@dataclass
class UserListRequest:
    """Request DTO for listing users"""
    page: int = 1
    page_size: int = 20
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


@dataclass
class UserResponse:
    """Response DTO for user data"""
    id: Optional[int]
    email: str
    first_name: str
    last_name: str
    full_name: str
    display_name: str
    phone_number: Optional[str]
    phone_formatted: Optional[str]
    role: str
    status: str
    address: Optional[Dict[str, str]]
    preferences: Optional[Dict[str, Any]]
    is_verified: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    last_login: Optional[datetime]
    email_verified_at: Optional[datetime]
    phone_verified_at: Optional[datetime]
    
    @classmethod
    def from_domain(cls, user: User) -> 'UserResponse':
        """Create DTO from domain entity"""
        return cls(
            id=user.id.value if user.id else None,
            email=user.email.value,
            first_name=user.first_name.value,
            last_name=user.last_name.value,
            full_name=user.full_name,
            display_name=user.display_name,
            phone_number=user.phone_number.value if user.phone_number else None,
            phone_formatted=user.phone_number.formatted() if user.phone_number else None,
            role=user.role.value,
            status=user.status.value,
            address={
                'street': user.address.street,
                'city': user.address.city,
                'state': user.address.state,
                'postal_code': user.address.postal_code,
                'country': user.address.country,
                'formatted': str(user.address)
            } if user.address else None,
            preferences={
                'email_notifications': user.preferences.email_notifications,
                'sms_notifications': user.preferences.sms_notifications,
                'marketing_emails': user.preferences.marketing_emails,
                'language': user.preferences.language,
                'timezone': user.preferences.timezone,
                'currency': user.preferences.currency
            } if user.preferences else None,
            is_verified=user.is_verified,
            created_at=user.created_at,
            updated_at=user.updated_at,
            last_login=user.last_login,
            email_verified_at=user.email_verified_at,
            phone_verified_at=user.phone_verified_at
        )


@dataclass
class UserListResponse:
    """Response DTO for paginated user list"""
    users: List[UserResponse]
    total_count: int
    page: int
    page_size: int
    total_pages: int
    has_next_page: bool
    has_previous_page: bool


@dataclass
class UserSummaryResponse:
    """Response DTO for user summary (minimal data)"""
    id: int
    email: str
    first_name: str
    last_name: str
    full_name: str
    role: str
    status: str
    is_verified: bool
    
    @classmethod
    def from_domain(cls, user: User) -> 'UserSummaryResponse':
        """Create summary DTO from domain entity"""
        return cls(
            id=user.id.value if user.id else 0,
            email=user.email.value,
            first_name=user.first_name.value,
            last_name=user.last_name.value,
            full_name=user.full_name,
            role=user.role.value,
            status=user.status.value,
            is_verified=user.is_verified
        )


@dataclass
class UserProfileResponse:
    """Response DTO for user profile with additional data"""
    user: UserResponse
    total_orders: int
    total_spent: float
    favorite_categories: List[str]
    last_order_date: Optional[datetime]
    
    @classmethod
    def from_domain(cls, user: User, total_orders: int = 0, total_spent: float = 0.0, 
                   favorite_categories: List[str] = None, last_order_date: Optional[datetime] = None) -> 'UserProfileResponse':
        """Create profile DTO from domain entity and additional data"""
        return cls(
            user=UserResponse.from_domain(user),
            total_orders=total_orders,
            total_spent=total_spent,
            favorite_categories=favorite_categories or [],
            last_order_date=last_order_date
        )
