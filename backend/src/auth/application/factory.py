# Authentication Service Factory
# Factory for creating authentication services with proper configuration

from .config import get_jwt_config, get_password_config, get_security_config
from .services import JWTService, PasswordService


class AuthServiceFactory:
    """Factory for creating authentication services"""
    
    @staticmethod
    def create_jwt_service() -> JWTService:
        """Create JWT service with configuration"""
        config = get_jwt_config()
        return JWTService(config)
    
    @staticmethod
    def create_password_service() -> PasswordService:
        """Create password service with configuration"""
        config = get_password_config()
        return PasswordService(config)
    
    @staticmethod
    def create_auth_services() -> tuple[JWTService, PasswordService]:
        """Create both JWT and password services"""
        jwt_service = AuthServiceFactory.create_jwt_service()
        password_service = AuthServiceFactory.create_password_service()
        return jwt_service, password_service


# Global service instances (singleton pattern)
_jwt_service: JWTService = None
_password_service: PasswordService = None


def get_jwt_service() -> JWTService:
    """Get JWT service instance (singleton)"""
    global _jwt_service
    if _jwt_service is None:
        _jwt_service = AuthServiceFactory.create_jwt_service()
    return _jwt_service


def get_password_service() -> PasswordService:
    """Get password service instance (singleton)"""
    global _password_service
    if _password_service is None:
        _password_service = AuthServiceFactory.create_password_service()
    return _password_service


def reset_services():
    """Reset service instances (useful for testing)"""
    global _jwt_service, _password_service
    _jwt_service = None
    _password_service = None
