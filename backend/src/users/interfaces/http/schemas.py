# Pydantic Schemas for Users HTTP Interface
# Request/Response schemas for API endpoints

from pydantic import BaseModel, Field, validator, EmailStr
from typing import Optional, List, Dict, Any
from datetime import datetime


class AddressSchema(BaseModel):
    """Schema for user address"""
    street: str = Field(..., min_length=1, max_length=255, description="Street address")
    city: str = Field(..., min_length=1, max_length=100, description="City")
    state: str = Field(..., min_length=1, max_length=50, description="State")
    postal_code: str = Field(..., min_length=1, max_length=20, description="Postal code")
    country: str = Field(default="US", min_length=2, max_length=50, description="Country code")
    
    @validator('country')
    def validate_country(cls, v):
        return v.upper()


class PreferencesSchema(BaseModel):
    """Schema for user preferences"""
    email_notifications: bool = Field(default=True, description="Email notifications enabled")
    sms_notifications: bool = Field(default=False, description="SMS notifications enabled")
    marketing_emails: bool = Field(default=False, description="Marketing emails enabled")
    language: str = Field(default="en", min_length=2, max_length=5, description="Language code")
    timezone: str = Field(default="UTC", description="Timezone")
    currency: str = Field(default="USD", min_length=3, max_length=3, description="Currency code")
    
    @validator('language')
    def validate_language(cls, v):
        valid_languages = ['en', 'es', 'fr', 'de', 'it', 'pt', 'zh', 'ja', 'ko']
        if v not in valid_languages:
            raise ValueError(f'Language must be one of: {", ".join(valid_languages)}')
        return v.lower()
    
    @validator('currency')
    def validate_currency(cls, v):
        valid_currencies = ['USD', 'EUR', 'GBP', 'CAD', 'AUD', 'JPY', 'MXN', 'BRL']
        if v not in valid_currencies:
            raise ValueError(f'Currency must be one of: {", ".join(valid_currencies)}')
        return v.upper()


class UserCreateSchema(BaseModel):
    """Schema for creating a user"""
    email: EmailStr = Field(..., description="User email address")
    first_name: str = Field(..., min_length=1, max_length=50, description="First name")
    last_name: str = Field(..., min_length=1, max_length=50, description="Last name")
    phone_number: Optional[str] = Field(default=None, min_length=10, max_length=20, description="Phone number")
    role: str = Field(default="customer", description="User role")
    status: str = Field(default="pending_verification", description="User status")
    address: Optional[AddressSchema] = Field(default=None, description="User address")
    preferences: Optional[PreferencesSchema] = Field(default=None, description="User preferences")
    is_verified: bool = Field(default=False, description="Email verification status")
    
    @validator('role')
    def validate_role(cls, v):
        valid_roles = ['customer', 'admin', 'moderator', 'vendor', 'support']
        if v not in valid_roles:
            raise ValueError(f'Role must be one of: {", ".join(valid_roles)}')
        return v.lower()
    
    @validator('status')
    def validate_status(cls, v):
        valid_statuses = ['active', 'inactive', 'suspended', 'pending_verification', 'banned']
        if v not in valid_statuses:
            raise ValueError(f'Status must be one of: {", ".join(valid_statuses)}')
        return v.lower()
    
    @validator('phone_number')
    def validate_phone(cls, v):
        if v is None:
            return v
        
        # Remove all non-digit characters
        digits = ''.join(filter(str.isdigit, v))
        
        if len(digits) < 10:
            raise ValueError('Phone number must have at least 10 digits')
        
        if len(digits) > 15:
            raise ValueError('Phone number cannot exceed 15 digits')
        
        return v


class UserUpdateSchema(BaseModel):
    """Schema for updating a user"""
    first_name: Optional[str] = Field(default=None, min_length=1, max_length=50, description="First name")
    last_name: Optional[str] = Field(default=None, min_length=1, max_length=50, description="Last name")
    phone_number: Optional[str] = Field(default=None, min_length=10, max_length=20, description="Phone number")
    role: Optional[str] = Field(default=None, description="User role")
    status: Optional[str] = Field(default=None, description="User status")
    address: Optional[AddressSchema] = Field(default=None, description="User address")
    preferences: Optional[PreferencesSchema] = Field(default=None, description="User preferences")
    is_verified: Optional[bool] = Field(default=None, description="Email verification status")
    
    @validator('role')
    def validate_role(cls, v):
        if v is None:
            return v
        valid_roles = ['customer', 'admin', 'moderator', 'vendor', 'support']
        if v not in valid_roles:
            raise ValueError(f'Role must be one of: {", ".join(valid_roles)}')
        return v.lower()
    
    @validator('status')
    def validate_status(cls, v):
        if v is None:
            return v
        valid_statuses = ['active', 'inactive', 'suspended', 'pending_verification', 'banned']
        if v not in valid_statuses:
            raise ValueError(f'Status must be one of: {", ".join(valid_statuses)}')
        return v.lower()
    
    @validator('phone_number')
    def validate_phone(cls, v):
        if v is None:
            return v
        
        # Remove all non-digit characters
        digits = ''.join(filter(str.isdigit, v))
        
        if len(digits) < 10:
            raise ValueError('Phone number must have at least 10 digits')
        
        if len(digits) > 15:
            raise ValueError('Phone number cannot exceed 15 digits')
        
        return v


class UserListQuerySchema(BaseModel):
    """Schema for user list query parameters"""
    page: int = Field(default=1, ge=1, description="Page number")
    page_size: int = Field(default=20, ge=1, le=100, description="Items per page")
    email: Optional[str] = Field(default=None, description="Filter by email")
    first_name: Optional[str] = Field(default=None, description="Filter by first name")
    last_name: Optional[str] = Field(default=None, description="Filter by last name")
    role: Optional[str] = Field(default=None, description="Filter by role")
    status: Optional[str] = Field(default=None, description="Filter by status")
    is_verified: Optional[bool] = Field(default=None, description="Filter by verification status")
    created_after: Optional[datetime] = Field(default=None, description="Filter by creation date (after)")
    created_before: Optional[datetime] = Field(default=None, description="Filter by creation date (before)")
    last_login_after: Optional[datetime] = Field(default=None, description="Filter by last login (after)")
    last_login_before: Optional[datetime] = Field(default=None, description="Filter by last login (before)")


class UserResponseSchema(BaseModel):
    """Schema for user response"""
    id: Optional[int] = Field(description="User ID")
    email: str = Field(description="Email address")
    first_name: str = Field(description="First name")
    last_name: str = Field(description="Last name")
    full_name: str = Field(description="Full name")
    display_name: str = Field(description="Display name")
    phone_number: Optional[str] = Field(description="Phone number")
    phone_formatted: Optional[str] = Field(description="Formatted phone number")
    role: str = Field(description="User role")
    status: str = Field(description="User status")
    address: Optional[Dict[str, str]] = Field(description="User address")
    preferences: Optional[Dict[str, Any]] = Field(description="User preferences")
    is_verified: bool = Field(description="Email verification status")
    created_at: Optional[datetime] = Field(description="Creation timestamp")
    updated_at: Optional[datetime] = Field(description="Last update timestamp")
    last_login: Optional[datetime] = Field(description="Last login timestamp")
    email_verified_at: Optional[datetime] = Field(description="Email verification timestamp")
    phone_verified_at: Optional[datetime] = Field(description="Phone verification timestamp")
    
    class Config:
        from_attributes = True


class UserListResponseSchema(BaseModel):
    """Schema for paginated user list response"""
    users: List[UserResponseSchema] = Field(description="List of users")
    total_count: int = Field(description="Total number of users")
    page: int = Field(description="Current page number")
    page_size: int = Field(description="Items per page")
    total_pages: int = Field(description="Total number of pages")
    has_next_page: bool = Field(description="Whether there is a next page")
    has_previous_page: bool = Field(description="Whether there is a previous page")


class UserSummarySchema(BaseModel):
    """Schema for user summary response"""
    id: int = Field(description="User ID")
    email: str = Field(description="Email address")
    first_name: str = Field(description="First name")
    last_name: str = Field(description="Last name")
    full_name: str = Field(description="Full name")
    role: str = Field(description="User role")
    status: str = Field(description="User status")
    is_verified: bool = Field(description="Email verification status")


class UserProfileSchema(BaseModel):
    """Schema for user profile response"""
    user: UserResponseSchema = Field(description="User information")
    total_orders: int = Field(description="Total number of orders")
    total_spent: float = Field(description="Total amount spent")
    favorite_categories: List[str] = Field(description="Favorite product categories")
    last_order_date: Optional[datetime] = Field(description="Last order date")


class ErrorResponseSchema(BaseModel):
    """Schema for error responses"""
    error: str = Field(description="Error message")
    detail: Optional[str] = Field(description="Error details")
    code: Optional[str] = Field(description="Error code")
