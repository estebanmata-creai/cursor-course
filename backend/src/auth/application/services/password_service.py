# Password Service for Authentication
# Service for hashing and verifying passwords using bcrypt

import bcrypt
import secrets
import string
from typing import Optional
from dataclasses import dataclass

from ...domain.value_objects import Password, HashedPassword
from ...domain.errors import (
    InvalidPasswordError, PasswordTooWeakError, InvalidCredentialsError
)


@dataclass
class PasswordConfig:
    """Configuration for password service"""
    min_length: int = 8
    max_length: int = 128
    require_uppercase: bool = True
    require_lowercase: bool = True
    require_digits: bool = True
    require_special_chars: bool = True
    special_chars: str = "!@#$%^&*(),.?\":{}|<>"
    bcrypt_rounds: int = 12  # Higher rounds = more secure but slower


class PasswordService:
    """Service for password operations using bcrypt"""
    
    def __init__(self, config: PasswordConfig = None):
        self.config = config or PasswordConfig()
    
    def hash_password(self, password: str) -> HashedPassword:
        """Hash a password using bcrypt"""
        try:
            # Validate password strength
            self._validate_password_strength(password)
            
            # Convert password to bytes
            password_bytes = password.encode('utf-8')
            
            # Generate salt
            salt = bcrypt.gensalt(rounds=self.config.bcrypt_rounds)
            
            # Hash password with salt
            hashed = bcrypt.hashpw(password_bytes, salt)
            
            # Convert back to string
            hashed_str = hashed.decode('utf-8')
            
            return HashedPassword(hashed_str)
            
        except ValueError as e:
            raise InvalidPasswordError(str(e))
        except Exception as e:
            raise InvalidPasswordError(f"Error hashing password: {str(e)}")
    
    def verify_password(self, password: str, hashed_password: HashedPassword) -> bool:
        """Verify a password against its hash"""
        try:
            # Convert inputs to bytes
            password_bytes = password.encode('utf-8')
            hashed_bytes = hashed_password.value.encode('utf-8')
            
            # Verify password
            return bcrypt.checkpw(password_bytes, hashed_bytes)
            
        except Exception as e:
            raise InvalidCredentialsError(f"Error verifying password: {str(e)}")
    
    def verify_password_secure(self, password: str, hashed_password: HashedPassword) -> bool:
        """Verify password with additional security checks"""
        try:
            # Basic verification
            is_valid = self.verify_password(password, hashed_password)
            
            if not is_valid:
                return False
            
            # Additional security checks could be added here
            # For example, checking against common passwords, etc.
            
            return True
            
        except Exception as e:
            raise InvalidCredentialsError(f"Error in secure password verification: {str(e)}")
    
    def generate_secure_password(self, length: int = 16) -> str:
        """Generate a secure random password"""
        if length < self.config.min_length:
            length = self.config.min_length
        if length > self.config.max_length:
            length = self.config.max_length
        
        # Character sets
        lowercase = string.ascii_lowercase
        uppercase = string.ascii_uppercase
        digits = string.digits
        special = self.config.special_chars
        
        # Ensure at least one character from each required set
        password_chars = []
        
        if self.config.require_lowercase:
            password_chars.append(secrets.choice(lowercase))
        if self.config.require_uppercase:
            password_chars.append(secrets.choice(uppercase))
        if self.config.require_digits:
            password_chars.append(secrets.choice(digits))
        if self.config.require_special_chars:
            password_chars.append(secrets.choice(special))
        
        # Fill remaining length with random characters from all sets
        all_chars = lowercase + uppercase + digits + special
        remaining_length = length - len(password_chars)
        
        for _ in range(remaining_length):
            password_chars.append(secrets.choice(all_chars))
        
        # Shuffle the password
        secrets.SystemRandom().shuffle(password_chars)
        
        return ''.join(password_chars)
    
    def generate_password_reset_token(self) -> str:
        """Generate a secure token for password reset"""
        return secrets.token_urlsafe(32)
    
    def generate_verification_code(self, length: int = 6) -> str:
        """Generate a numeric verification code"""
        return ''.join(secrets.choice(string.digits) for _ in range(length))
    
    def _validate_password_strength(self, password: str) -> None:
        """Validate password strength according to configuration"""
        if not password:
            raise PasswordTooWeakError("Password cannot be empty")
        
        if len(password) < self.config.min_length:
            raise PasswordTooWeakError(
                f"Password must be at least {self.config.min_length} characters long"
            )
        
        if len(password) > self.config.max_length:
            raise PasswordTooWeakError(
                f"Password cannot exceed {self.config.max_length} characters"
            )
        
        if self.config.require_uppercase and not any(c.isupper() for c in password):
            raise PasswordTooWeakError("Password must contain at least one uppercase letter")
        
        if self.config.require_lowercase and not any(c.islower() for c in password):
            raise PasswordTooWeakError("Password must contain at least one lowercase letter")
        
        if self.config.require_digits and not any(c.isdigit() for c in password):
            raise PasswordTooWeakError("Password must contain at least one digit")
        
        if self.config.require_special_chars and not any(c in self.config.special_chars for c in password):
            raise PasswordTooWeakError(
                f"Password must contain at least one special character: {self.config.special_chars}"
            )
    
    def check_password_breach(self, password: str) -> bool:
        """Check if password appears in common breach databases
        This is a placeholder - in production, you'd integrate with services like HaveIBeenPwned
        """
        # Common weak passwords that should be rejected
        common_passwords = {
            "password", "123456", "123456789", "qwerty", "abc123",
            "password123", "admin", "letmein", "welcome", "monkey",
            "1234567890", "password1", "123123", "dragon", "master"
        }
        
        return password.lower() in common_passwords
    
    def get_password_strength_score(self, password: str) -> int:
        """Calculate password strength score (0-100)"""
        score = 0
        
        # Length score (max 40 points)
        length_score = min(len(password) * 2, 40)
        score += length_score
        
        # Character variety score (max 60 points)
        variety_score = 0
        
        if any(c.islower() for c in password):
            variety_score += 10
        if any(c.isupper() for c in password):
            variety_score += 10
        if any(c.isdigit() for c in password):
            variety_score += 10
        if any(c in self.config.special_chars for c in password):
            variety_score += 10
        
        # Bonus for longer passwords with more variety
        if len(password) >= 12:
            variety_score += 20
        
        score += min(variety_score, 60)
        
        return min(score, 100)
    
    def get_password_strength_level(self, password: str) -> str:
        """Get password strength level as string"""
        score = self.get_password_strength_score(password)
        
        if score < 30:
            return "Very Weak"
        elif score < 50:
            return "Weak"
        elif score < 70:
            return "Medium"
        elif score < 90:
            return "Strong"
        else:
            return "Very Strong"
    
    def needs_rehash(self, hashed_password: HashedPassword) -> bool:
        """Check if password needs to be rehashed (e.g., due to increased rounds)"""
        try:
            # Extract rounds from bcrypt hash
            # bcrypt hash format: $2b$rounds$salt+hash
            parts = hashed_password.value.split('$')
            if len(parts) < 3:
                return True
            
            rounds = int(parts[2])
            return rounds < self.config.bcrypt_rounds
            
        except (ValueError, IndexError):
            return True
