# Update User Use Case
# Application service for updating existing users

from typing import Optional
from ...domain.value_objects import UserId, Email, FirstName, LastName, PhoneNumber, UserRole, UserStatus, Address, UserPreferences
from ...domain.repositories import UnitOfWork
from ...domain.errors import UserNotFoundError, InvalidUserDataError
from ..dto import UserUpdateRequest, UserResponse


class UpdateUserUseCase:
    """Use case for updating an existing user"""
    
    def __init__(self, uow: UnitOfWork):
        self.uow = uow
    
    async def execute(self, user_id: int, request: UserUpdateRequest) -> UserResponse:
        """Update a user"""
        async with self.uow:
            # Get existing user
            user_id_vo = UserId(user_id)
            user = await self.uow.users.get_by_id(user_id_vo)
            
            if not user:
                raise UserNotFoundError(str(user_id))
            
            try:
                # Update fields if provided
                if request.first_name is not None:
                    user.first_name = FirstName(request.first_name)
                
                if request.last_name is not None:
                    user.last_name = LastName(request.last_name)
                
                if request.phone_number is not None:
                    user.phone_number = PhoneNumber(request.phone_number)
                
                if request.role is not None:
                    user.role = UserRole(request.role)
                
                if request.status is not None:
                    user.status = UserStatus(request.status)
                
                if request.address is not None:
                    address_data = request.address
                    user.address = Address(
                        street=address_data['street'],
                        city=address_data['city'],
                        state=address_data['state'],
                        postal_code=address_data['postal_code'],
                        country=address_data.get('country', 'US')
                    )
                
                if request.preferences is not None:
                    prefs_data = request.preferences
                    user.preferences = UserPreferences(
                        email_notifications=prefs_data.get('email_notifications', True),
                        sms_notifications=prefs_data.get('sms_notifications', False),
                        marketing_emails=prefs_data.get('marketing_emails', False),
                        language=prefs_data.get('language', 'en'),
                        timezone=prefs_data.get('timezone', 'UTC'),
                        currency=prefs_data.get('currency', 'USD')
                    )
                
                if request.is_verified is not None:
                    if request.is_verified:
                        user.verify_email()
                    else:
                        user.is_verified = False
                        user.email_verified_at = None
                
                # Save updated user
                updated_user = await self.uow.users.save(user)
                await self.uow.commit()
                
                return UserResponse.from_domain(updated_user)
                
            except ValueError as e:
                raise InvalidUserDataError("user_data", str(e), str(e))
            except Exception as e:
                await self.uow.rollback()
                raise
