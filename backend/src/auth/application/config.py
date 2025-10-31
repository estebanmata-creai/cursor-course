# JWT Configuration
# Configuration management for JWT and authentication services

import os
from dataclasses import dataclass
from typing import Optional
from pydantic import BaseSettings, Field


class AuthSettings(BaseSettings):
    """Authentication settings from environment variables"""
    
    # JWT Settings
    jwt_secret_key: str = Field(..., env="JWT_SECRET_KEY")
    jwt_algorithm: str = Field(default="HS256", env="JWT_ALGORITHM")
    jwt_access_token_expire_minutes: int = Field(default=15, env="JWT_ACCESS_TOKEN_EXPIRE_MINUTES")
    jwt_refresh_token_expire_days: int = Field(default=7, env="JWT_REFRESH_TOKEN_EXPIRE_DAYS")
    jwt_issuer: str = Field(default="ecommerce-api", env="JWT_ISSUER")
    jwt_audience: str = Field(default="ecommerce-users", env="JWT_AUDIENCE")
    
    # Password Settings
    password_min_length: int = Field(default=8, env="PASSWORD_MIN_LENGTH")
    password_max_length: int = Field(default=128, env="PASSWORD_MAX_LENGTH")
    password_require_uppercase: bool = Field(default=True, env="PASSWORD_REQUIRE_UPPERCASE")
    password_require_lowercase: bool = Field(default=True, env="PASSWORD_REQUIRE_LOWERCASE")
    password_require_digits: bool = Field(default=True, env="PASSWORD_REQUIRE_DIGITS")
    password_require_special_chars: bool = Field(default=True, env="PASSWORD_REQUIRE_SPECIAL_CHARS")
    password_special_chars: str = Field(default="!@#$%^&*(),.?\":{}|<>", env="PASSWORD_SPECIAL_CHARS")
    bcrypt_rounds: int = Field(default=12, env="BCRYPT_ROUNDS")
    
    # Security Settings
    max_login_attempts: int = Field(default=5, env="MAX_LOGIN_ATTEMPTS")
    lockout_duration_minutes: int = Field(default=15, env="LOCKOUT_DURATION_MINUTES")
    session_timeout_minutes: int = Field(default=30, env="SESSION_TIMEOUT_MINUTES")
    
    # CORS Settings
    allowed_origins: list = Field(default=["http://localhost:3000", "http://localhost:5173"], env="ALLOWED_ORIGINS")
    
    class Config:
        env_file = ".env"
        case_sensitive = False


@dataclass
class JWTConfig:
    """JWT configuration class"""
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 15
    refresh_token_expire_days: int = 7
    issuer: str = "ecommerce-api"
    audience: str = "ecommerce-users"
    
    @classmethod
    def from_settings(cls, settings: AuthSettings) -> 'JWTConfig':
        """Create JWTConfig from AuthSettings"""
        return cls(
            secret_key=settings.jwt_secret_key,
            algorithm=settings.jwt_algorithm,
            access_token_expire_minutes=settings.jwt_access_token_expire_minutes,
            refresh_token_expire_days=settings.jwt_refresh_token_expire_days,
            issuer=settings.jwt_issuer,
            audience=settings.jwt_audience
        )


@dataclass
class PasswordConfig:
    """Password configuration class"""
    min_length: int = 8
    max_length: int = 128
    require_uppercase: bool = True
    require_lowercase: bool = True
    require_digits: bool = True
    require_special_chars: bool = True
    special_chars: str = "!@#$%^&*(),.?\":{}|<>"
    bcrypt_rounds: int = 12
    
    @classmethod
    def from_settings(cls, settings: AuthSettings) -> 'PasswordConfig':
        """Create PasswordConfig from AuthSettings"""
        return cls(
            min_length=settings.password_min_length,
            max_length=settings.password_max_length,
            require_uppercase=settings.password_require_uppercase,
            require_lowercase=settings.password_require_lowercase,
            require_digits=settings.password_require_digits,
            require_special_chars=settings.password_require_special_chars,
            special_chars=settings.password_special_chars,
            bcrypt_rounds=settings.bcrypt_rounds
        )


@dataclass
class SecurityConfig:
    """Security configuration class"""
    max_login_attempts: int = 5
    lockout_duration_minutes: int = 15
    session_timeout_minutes: int = 30
    
    @classmethod
    def from_settings(cls, settings: AuthSettings) -> 'SecurityConfig':
        """Create SecurityConfig from AuthSettings"""
        return cls(
            max_login_attempts=settings.max_login_attempts,
            lockout_duration_minutes=settings.lockout_duration_minutes,
            session_timeout_minutes=settings.session_timeout_minutes
        )


def get_auth_settings() -> AuthSettings:
    """Get authentication settings from environment"""
    return AuthSettings()


def get_jwt_config() -> JWTConfig:
    """Get JWT configuration"""
    settings = get_auth_settings()
    return JWTConfig.from_settings(settings)


def get_password_config() -> PasswordConfig:
    """Get password configuration"""
    settings = get_auth_settings()
    return PasswordConfig.from_settings(settings)


def get_security_config() -> SecurityConfig:
    """Get security configuration"""
    settings = get_auth_settings()
    return SecurityConfig.from_settings(settings)


def validate_jwt_secret_key(secret_key: str) -> bool:
    """Validate JWT secret key strength"""
    if not secret_key:
        return False
    
    if len(secret_key) < 32:
        return False
    
    # Check for sufficient entropy (basic check)
    import string
    has_upper = any(c.isupper() for c in secret_key)
    has_lower = any(c.islower() for c in secret_key)
    has_digit = any(c.isdigit() for c in secret_key)
    has_special = any(c in string.punctuation for c in secret_key)
    
    return has_upper and has_lower and has_digit and has_special


def generate_jwt_secret_key() -> str:
    """Generate a secure JWT secret key"""
    import secrets
    import string
    
    # Generate a 64-character secret key
    alphabet = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(alphabet) for _ in range(64))


def create_env_file_template() -> str:
    """Create a template .env file for authentication settings"""
    return """# JWT Configuration
JWT_SECRET_KEY=your-super-secret-jwt-key-here-make-it-long-and-random
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=15
JWT_REFRESH_TOKEN_EXPIRE_DAYS=7
JWT_ISSUER=ecommerce-api
JWT_AUDIENCE=ecommerce-users

# Password Configuration
PASSWORD_MIN_LENGTH=8
PASSWORD_MAX_LENGTH=128
PASSWORD_REQUIRE_UPPERCASE=true
PASSWORD_REQUIRE_LOWERCASE=true
PASSWORD_REQUIRE_DIGITS=true
PASSWORD_REQUIRE_SPECIAL_CHARS=true
PASSWORD_SPECIAL_CHARS=!@#$%^&*(),.?\":{}|<>
BCRYPT_ROUNDS=12

# Security Configuration
MAX_LOGIN_ATTEMPTS=5
LOCKOUT_DURATION_MINUTES=15
SESSION_TIMEOUT_MINUTES=30

# CORS Configuration
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
"""
