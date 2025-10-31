# SQLAlchemy Models for Users Infrastructure
# Database models that map to domain entities

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, Index, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from datetime import datetime

Base = declarative_base()


class UserModel(Base):
    """SQLAlchemy model for User table"""
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String(255), nullable=False, unique=True, index=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    phone_number = Column(String(20), nullable=True, unique=True, index=True)
    role = Column(String(20), nullable=False, default='customer')
    status = Column(String(30), nullable=False, default='pending_verification')
    
    # Address fields
    street = Column(String(255), nullable=True)
    city = Column(String(100), nullable=True)
    state = Column(String(50), nullable=True)
    postal_code = Column(String(20), nullable=True)
    country = Column(String(50), nullable=True, default='US')
    
    # Preferences stored as JSON
    preferences = Column(JSON, nullable=True)
    
    # Verification and status fields
    is_verified = Column(Boolean, nullable=False, default=False)
    email_verified_at = Column(DateTime, nullable=True)
    phone_verified_at = Column(DateTime, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, nullable=False, default=func.now())
    updated_at = Column(DateTime, nullable=False, default=func.now(), onupdate=func.now())
    last_login = Column(DateTime, nullable=True)
    
    # Indexes for better query performance
    __table_args__ = (
        Index('idx_users_email', 'email'),
        Index('idx_users_phone', 'phone_number'),
        Index('idx_users_role', 'role'),
        Index('idx_users_status', 'status'),
        Index('idx_users_verified', 'is_verified'),
        Index('idx_users_created_at', 'created_at'),
        Index('idx_users_last_login', 'last_login'),
        Index('idx_users_name', 'first_name', 'last_name'),
    )
    
    def to_dict(self) -> dict:
        """Convert model to dictionary"""
        return {
            'id': self.id,
            'email': self.email,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'phone_number': self.phone_number,
            'role': self.role,
            'status': self.status,
            'street': self.street,
            'city': self.city,
            'state': self.state,
            'postal_code': self.postal_code,
            'country': self.country,
            'preferences': self.preferences,
            'is_verified': self.is_verified,
            'email_verified_at': self.email_verified_at,
            'phone_verified_at': self.phone_verified_at,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
            'last_login': self.last_login,
        }
    
    def get_full_name(self) -> str:
        """Get user's full name"""
        return f"{self.first_name} {self.last_name}"
    
    def get_display_name(self) -> str:
        """Get user's display name"""
        return self.first_name
    
    def is_active(self) -> bool:
        """Check if user is active"""
        return self.status == 'active'
    
    def can_login(self) -> bool:
        """Check if user can login"""
        return self.status in ['active', 'pending_verification'] and self.is_verified
    
    def is_admin(self) -> bool:
        """Check if user is admin"""
        return self.role == 'admin'
    
    def is_customer(self) -> bool:
        """Check if user is customer"""
        return self.role == 'customer'
    
    def is_vendor(self) -> bool:
        """Check if user is vendor"""
        return self.role == 'vendor'
    
    def has_role(self, role: str) -> bool:
        """Check if user has specific role"""
        return self.role == role.lower()
    
    def get_formatted_phone(self) -> str:
        """Get formatted phone number"""
        if not self.phone_number:
            return None
        
        phone = self.phone_number.replace('-', '').replace('(', '').replace(')', '').replace(' ', '')
        
        if len(phone) == 10:
            return f"({phone[:3]}) {phone[3:6]}-{phone[6:]}"
        elif len(phone) == 11 and phone[0] == '1':
            return f"+1 ({phone[1:4]}) {phone[4:7]}-{phone[7:]}"
        else:
            return phone
    
    def get_formatted_address(self) -> str:
        """Get formatted address"""
        if not all([self.street, self.city, self.state, self.postal_code]):
            return None
        
        return f"{self.street}, {self.city}, {self.state} {self.postal_code}, {self.country}"
    
    def get_preferences(self) -> dict:
        """Get user preferences with defaults"""
        if not self.preferences:
            return {
                'email_notifications': True,
                'sms_notifications': False,
                'marketing_emails': False,
                'language': 'en',
                'timezone': 'UTC',
                'currency': 'USD'
            }
        return self.preferences
    
    def update_preferences(self, preferences: dict) -> None:
        """Update user preferences"""
        current_prefs = self.get_preferences()
        current_prefs.update(preferences)
        self.preferences = current_prefs
    
    def verify_email(self) -> None:
        """Mark email as verified"""
        self.is_verified = True
        self.email_verified_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    def verify_phone(self) -> None:
        """Mark phone as verified"""
        self.phone_verified_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    def update_last_login(self) -> None:
        """Update last login timestamp"""
        self.last_login = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    def activate(self) -> None:
        """Activate user account"""
        self.status = 'active'
        self.updated_at = datetime.utcnow()
    
    def deactivate(self) -> None:
        """Deactivate user account"""
        self.status = 'inactive'
        self.updated_at = datetime.utcnow()
    
    def suspend(self) -> None:
        """Suspend user account"""
        self.status = 'suspended'
        self.updated_at = datetime.utcnow()
    
    def ban(self) -> None:
        """Ban user account"""
        self.status = 'banned'
        self.updated_at = datetime.utcnow()
