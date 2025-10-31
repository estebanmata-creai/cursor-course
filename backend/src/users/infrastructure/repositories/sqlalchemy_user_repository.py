# SQLAlchemy User Repository Implementation
# Infrastructure implementation of UserRepository interface

from typing import List, Optional
from sqlalchemy import select, and_, or_, func, desc, asc
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from ...domain.entities import User, UserSearchCriteria, UserListResult, UserProfile
from ...domain.value_objects import (
    UserId, Email, FirstName, LastName, PhoneNumber, UserRole, 
    Address, UserPreferences, UserStatus
)
from ...domain.repositories import UserRepository
from ..models import UserModel
from datetime import datetime


class SQLAlchemyUserRepository(UserRepository):
    """SQLAlchemy implementation of UserRepository"""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get_by_id(self, user_id: UserId) -> Optional[User]:
        """Get a user by their ID"""
        result = await self.session.execute(
            select(UserModel).where(UserModel.id == user_id.value)
        )
        model = result.scalar_one_or_none()
        
        if not model:
            return None
        
        return self._to_domain_entity(model)
    
    async def get_by_email(self, email: Email) -> Optional[User]:
        """Get a user by their email address"""
        result = await self.session.execute(
            select(UserModel).where(UserModel.email == email.value)
        )
        model = result.scalar_one_or_none()
        
        if not model:
            return None
        
        return self._to_domain_entity(model)
    
    async def list(self, criteria: UserSearchCriteria, page: int = 1, page_size: int = 20) -> UserListResult:
        """List users with search criteria and pagination"""
        query = select(UserModel)
        
        # Apply filters
        conditions = []
        
        if criteria.email:
            conditions.append(UserModel.email.ilike(f"%{criteria.email}%"))
        
        if criteria.first_name:
            conditions.append(UserModel.first_name.ilike(f"%{criteria.first_name}%"))
        
        if criteria.last_name:
            conditions.append(UserModel.last_name.ilike(f"%{criteria.last_name}%"))
        
        if criteria.role:
            conditions.append(UserModel.role == criteria.role)
        
        if criteria.status:
            conditions.append(UserModel.status == criteria.status)
        
        if criteria.is_verified is not None:
            conditions.append(UserModel.is_verified == criteria.is_verified)
        
        if criteria.created_after:
            conditions.append(UserModel.created_at >= criteria.created_after)
        
        if criteria.created_before:
            conditions.append(UserModel.created_at <= criteria.created_before)
        
        if criteria.last_login_after:
            conditions.append(UserModel.last_login >= criteria.last_login_after)
        
        if criteria.last_login_before:
            conditions.append(UserModel.last_login <= criteria.last_login_before)
        
        if conditions:
            query = query.where(and_(*conditions))
        
        # Get total count
        count_query = select(func.count(UserModel.id))
        if conditions:
            count_query = count_query.where(and_(*conditions))
        
        count_result = await self.session.execute(count_query)
        total_count = count_result.scalar()
        
        # Apply pagination
        offset = (page - 1) * page_size
        query = query.offset(offset).limit(page_size)
        
        # Order by created_at desc
        query = query.order_by(desc(UserModel.created_at))
        
        # Execute query
        result = await self.session.execute(query)
        models = result.scalars().all()
        
        # Convert to domain entities
        users = [self._to_domain_entity(model) for model in models]
        
        # Calculate pagination info
        total_pages = (total_count + page_size - 1) // page_size
        
        return UserListResult(
            users=users,
            total_count=total_count,
            page=page,
            page_size=page_size,
            total_pages=total_pages
        )
    
    async def save(self, user: User) -> User:
        """Save a user (create or update)"""
        if user.id:
            # Update existing user
            result = await self.session.execute(
                select(UserModel).where(UserModel.id == user.id.value)
            )
            model = result.scalar_one_or_none()
            
            if not model:
                raise ValueError(f"User with ID {user.id.value} not found")
            
            # Update fields
            model.email = user.email.value
            model.first_name = user.first_name.value
            model.last_name = user.last_name.value
            model.phone_number = user.phone_number.value if user.phone_number else None
            model.role = user.role.value
            model.status = user.status.value
            model.is_verified = user.is_verified
            model.email_verified_at = user.email_verified_at
            model.phone_verified_at = user.phone_verified_at
            model.last_login = user.last_login
            model.updated_at = datetime.utcnow()
            
            # Update address
            if user.address:
                model.street = user.address.street
                model.city = user.address.city
                model.state = user.address.state
                model.postal_code = user.address.postal_code
                model.country = user.address.country
            else:
                model.street = None
                model.city = None
                model.state = None
                model.postal_code = None
                model.country = None
            
            # Update preferences
            if user.preferences:
                model.preferences = {
                    'email_notifications': user.preferences.email_notifications,
                    'sms_notifications': user.preferences.sms_notifications,
                    'marketing_emails': user.preferences.marketing_emails,
                    'language': user.preferences.language,
                    'timezone': user.preferences.timezone,
                    'currency': user.preferences.currency
                }
            else:
                model.preferences = None
            
            await self.session.flush()
            return self._to_domain_entity(model)
        else:
            # Create new user
            model = UserModel(
                email=user.email.value,
                first_name=user.first_name.value,
                last_name=user.last_name.value,
                phone_number=user.phone_number.value if user.phone_number else None,
                role=user.role.value,
                status=user.status.value,
                is_verified=user.is_verified,
                email_verified_at=user.email_verified_at,
                phone_verified_at=user.phone_verified_at,
                last_login=user.last_login
            )
            
            # Set address
            if user.address:
                model.street = user.address.street
                model.city = user.address.city
                model.state = user.address.state
                model.postal_code = user.address.postal_code
                model.country = user.address.country
            
            # Set preferences
            if user.preferences:
                model.preferences = {
                    'email_notifications': user.preferences.email_notifications,
                    'sms_notifications': user.preferences.sms_notifications,
                    'marketing_emails': user.preferences.marketing_emails,
                    'language': user.preferences.language,
                    'timezone': user.preferences.timezone,
                    'currency': user.preferences.currency
                }
            
            self.session.add(model)
            await self.session.flush()
            
            # Update the domain entity with the new ID
            user.id = UserId(model.id)
            return user
    
    async def delete(self, user_id: UserId) -> None:
        """Delete a user by ID"""
        result = await self.session.execute(
            select(UserModel).where(UserModel.id == user_id.value)
        )
        model = result.scalar_one_or_none()
        
        if not model:
            raise ValueError(f"User with ID {user_id.value} not found")
        
        await self.session.delete(model)
    
    async def exists_by_email(self, email: Email) -> bool:
        """Check if a user exists with the given email"""
        result = await self.session.execute(
            select(UserModel.id).where(UserModel.email == email.value)
        )
        return result.scalar_one_or_none() is not None
    
    async def count(self, criteria: UserSearchCriteria) -> int:
        """Count users matching the criteria"""
        query = select(func.count(UserModel.id))
        
        conditions = []
        if criteria.email:
            conditions.append(UserModel.email.ilike(f"%{criteria.email}%"))
        if criteria.first_name:
            conditions.append(UserModel.first_name.ilike(f"%{criteria.first_name}%"))
        if criteria.last_name:
            conditions.append(UserModel.last_name.ilike(f"%{criteria.last_name}%"))
        if criteria.role:
            conditions.append(UserModel.role == criteria.role)
        if criteria.status:
            conditions.append(UserModel.status == criteria.status)
        if criteria.is_verified is not None:
            conditions.append(UserModel.is_verified == criteria.is_verified)
        if criteria.created_after:
            conditions.append(UserModel.created_at >= criteria.created_after)
        if criteria.created_before:
            conditions.append(UserModel.created_at <= criteria.created_before)
        if criteria.last_login_after:
            conditions.append(UserModel.last_login >= criteria.last_login_after)
        if criteria.last_login_before:
            conditions.append(UserModel.last_login <= criteria.last_login_before)
        
        if conditions:
            query = query.where(and_(*conditions))
        
        result = await self.session.execute(query)
        return result.scalar()
    
    async def get_active_users(self, limit: int = 10) -> List[User]:
        """Get active users"""
        result = await self.session.execute(
            select(UserModel)
            .where(UserModel.status == 'active')
            .order_by(desc(UserModel.created_at))
            .limit(limit)
        )
        models = result.scalars().all()
        return [self._to_domain_entity(model) for model in models]
    
    async def get_verified_users(self, limit: int = 10) -> List[User]:
        """Get verified users"""
        result = await self.session.execute(
            select(UserModel)
            .where(UserModel.is_verified == True)
            .order_by(desc(UserModel.created_at))
            .limit(limit)
        )
        models = result.scalars().all()
        return [self._to_domain_entity(model) for model in models]
    
    async def search_by_name(self, search_term: str, limit: int = 20) -> List[User]:
        """Search users by name"""
        search_pattern = f"%{search_term}%"
        result = await self.session.execute(
            select(UserModel)
            .where(
                or_(
                    UserModel.first_name.ilike(search_pattern),
                    UserModel.last_name.ilike(search_pattern)
                )
            )
            .order_by(desc(UserModel.created_at))
            .limit(limit)
        )
        models = result.scalars().all()
        return [self._to_domain_entity(model) for model in models]
    
    async def update_last_login(self, user_id: UserId) -> None:
        """Update user's last login timestamp"""
        result = await self.session.execute(
            select(UserModel).where(UserModel.id == user_id.value)
        )
        model = result.scalar_one_or_none()
        
        if not model:
            raise ValueError(f"User with ID {user_id.value} not found")
        
        model.update_last_login()
        await self.session.flush()
    
    async def get_users_created_after(self, date: datetime, limit: int = 20) -> List[User]:
        """Get users created after a specific date"""
        result = await self.session.execute(
            select(UserModel)
            .where(UserModel.created_at >= date)
            .order_by(desc(UserModel.created_at))
            .limit(limit)
        )
        models = result.scalars().all()
        return [self._to_domain_entity(model) for model in models]
    
    async def get_users_by_role(self, role: str, limit: int = 20) -> List[User]:
        """Get users by role"""
        result = await self.session.execute(
            select(UserModel)
            .where(UserModel.role == role)
            .order_by(desc(UserModel.created_at))
            .limit(limit)
        )
        models = result.scalars().all()
        return [self._to_domain_entity(model) for model in models]
    
    def _to_domain_entity(self, model: UserModel) -> User:
        """Convert SQLAlchemy model to domain entity"""
        # Create value objects
        user_id = UserId(model.id)
        email = Email(model.email)
        first_name = FirstName(model.first_name)
        last_name = LastName(model.last_name)
        phone_number = PhoneNumber(model.phone_number) if model.phone_number else None
        role = UserRole(model.role)
        status = UserStatus(model.status)
        
        # Create address if exists
        address = None
        if model.street and model.city and model.state and model.postal_code:
            address = Address(
                street=model.street,
                city=model.city,
                state=model.state,
                postal_code=model.postal_code,
                country=model.country or 'US'
            )
        
        # Create preferences if exists
        preferences = None
        if model.preferences:
            prefs = model.preferences
            preferences = UserPreferences(
                email_notifications=prefs.get('email_notifications', True),
                sms_notifications=prefs.get('sms_notifications', False),
                marketing_emails=prefs.get('marketing_emails', False),
                language=prefs.get('language', 'en'),
                timezone=prefs.get('timezone', 'UTC'),
                currency=prefs.get('currency', 'USD')
            )
        
        return User(
            id=user_id,
            email=email,
            first_name=first_name,
            last_name=last_name,
            phone_number=phone_number,
            role=role,
            status=status,
            address=address,
            preferences=preferences,
            is_verified=model.is_verified,
            created_at=model.created_at,
            updated_at=model.updated_at,
            last_login=model.last_login,
            email_verified_at=model.email_verified_at,
            phone_verified_at=model.phone_verified_at
        )
