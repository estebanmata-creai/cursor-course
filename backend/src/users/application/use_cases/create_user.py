# Create User Use Case
# Application service for creating new users

from typing import Optional
from ..dto import UserCreateRequest, UserResponse
from ...domain.entities import User
from ...domain.value_objects import (
    Email, FirstName, LastName, PhoneNumber, UserRole, 
    Address, UserPreferences, UserStatus
)
from ...domain.repositories import UnitOfWork
from ...domain.errors import UserAlreadyExistsError, InvalidUserDataError


class CreateUserUseCase:
    """Use case for creating a new user"""
    
    def __init__(self, uow: UnitOfWork):
        self.uow = uow
    
    async def execute(self, request: UserCreateRequest) -> UserResponse:
        """Create a new user"""
        async with self.uow:
            # Check if user with same email already exists
            email = Email(request.email)
            if await self.uow.users.exists_by_email(email):
                raise UserAlreadyExistsError(email.value)
            
            # Create value objects
            try:
                first_name = FirstName(request.first_name)
                last_name = LastName(request.last_name)
                phone_number = PhoneNumber(request.phone_number) if request.phone_number else None
                role = UserRole(request.role) if request.role else UserRole.customer()
                status = UserStatus(request.status) if request.status else UserStatus.pending_verification()
                
                # Create address if provided
                address = None
                if request.address:
                    address = Address(
                        street=request.address['street'],
                        city=request.address['city'],
                        state=request.address['state'],
                        postal_code=request.address['postal_code'],
                        country=request.address.get('country', 'US')
                    )
                
                # Create preferences if provided
                preferences = None
                if request.preferences:
                    prefs = request.preferences
                    preferences = UserPreferences(
                        email_notifications=prefs.get('email_notifications', True),
                        sms_notifications=prefs.get('sms_notifications', False),
                        marketing_emails=prefs.get('marketing_emails', False),
                        language=prefs.get('language', 'en'),
                        timezone=prefs.get('timezone', 'UTC'),
                        currency=prefs.get('currency', 'USD')
                    )
                
                # Create user entity
                user = User(
                    id=None,  # Will be set by repository
                    email=email,
                    first_name=first_name,
                    last_name=last_name,
                    phone_number=phone_number,
                    role=role,
                    status=status,
                    address=address,
                    preferences=preferences,
                    is_verified=request.is_verified or False
                )
                
                # Save user
                saved_user = await self.uow.users.save(user)
                await self.uow.commit()
                
                return UserResponse.from_domain(saved_user)
                
            except ValueError as e:
                raise InvalidUserDataError("user_data", str(e), str(e))
            except Exception as e:
                await self.uow.rollback()
                raise
