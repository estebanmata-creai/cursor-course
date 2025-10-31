# JWT Authentication Middleware
# FastAPI middleware for JWT token authentication

from fastapi import Request, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
from typing import Optional, Callable, Dict, Any
import logging

from ...application.services.jwt_service import JWTService, JWTConfig
from ...domain.errors import (
    InvalidTokenError, TokenExpiredError, InvalidCredentialsError
)

logger = logging.getLogger(__name__)


class JWTAuthMiddleware(BaseHTTPMiddleware):
    """Middleware for JWT authentication"""
    
    def __init__(
        self, 
        app, 
        jwt_service: JWTService,
        excluded_paths: Optional[list] = None,
        excluded_methods: Optional[list] = None
    ):
        super().__init__(app)
        self.jwt_service = jwt_service
        self.excluded_paths = excluded_paths or [
            "/", "/health", "/docs", "/redoc", "/openapi.json",
            "/auth/login", "/auth/register", "/auth/refresh"
        ]
        self.excluded_methods = excluded_methods or ["OPTIONS"]
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        """Process request and add authentication context"""
        # Skip authentication for excluded paths and methods
        if self._should_skip_auth(request):
            return await call_next(request)
        
        # Extract and validate token
        try:
            auth_context = await self._extract_auth_context(request)
            if auth_context:
                # Add auth context to request state
                request.state.auth = auth_context
            else:
                # No valid token found
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Authentication required",
                    headers={"WWW-Authenticate": "Bearer"},
                )
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Authentication error: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Authentication failed",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Continue with the request
        response = await call_next(request)
        return response
    
    def _should_skip_auth(self, request: Request) -> bool:
        """Check if authentication should be skipped for this request"""
        # Skip for excluded methods
        if request.method in self.excluded_methods:
            return True
        
        # Skip for excluded paths
        path = request.url.path
        for excluded_path in self.excluded_paths:
            if path.startswith(excluded_path):
                return True
        
        return False
    
    async def _extract_auth_context(self, request: Request) -> Optional[Dict[str, Any]]:
        """Extract and validate authentication context from request"""
        # Get authorization header
        auth_header = request.headers.get("Authorization")
        if not auth_header:
            return None
        
        # Parse Bearer token
        if not auth_header.startswith("Bearer "):
            return None
        
        token = auth_header[7:]  # Remove "Bearer " prefix
        
        try:
            # Verify token
            claims = self.jwt_service.verify_access_token(token)
            
            # Return auth context
            return {
                "user_id": claims.user_id,
                "email": claims.email,
                "token_type": claims.token_type,
                "jti": claims.jti,
                "expires_at": claims.exp,
                "issued_at": claims.iat,
                "is_authenticated": True
            }
            
        except TokenExpiredError:
            logger.warning(f"Expired token for user: {claims.user_id if 'claims' in locals() else 'unknown'}")
            return None
        except InvalidTokenError:
            logger.warning("Invalid token provided")
            return None
        except Exception as e:
            logger.error(f"Token verification error: {str(e)}")
            return None


class JWTBearer(HTTPBearer):
    """HTTP Bearer token extractor for FastAPI dependency injection"""
    
    def __init__(self, jwt_service: JWTService, auto_error: bool = True):
        super().__init__(auto_error=auto_error)
        self.jwt_service = jwt_service
    
    async def __call__(self, request: Request) -> Optional[HTTPAuthorizationCredentials]:
        """Extract and validate Bearer token"""
        credentials = await super().__call__(request)
        
        if not credentials:
            if self.auto_error:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Authentication required",
                    headers={"WWW-Authenticate": "Bearer"},
                )
            return None
        
        try:
            # Verify token
            claims = self.jwt_service.verify_access_token(credentials.credentials)
            
            # Add claims to credentials for use in endpoints
            credentials.claims = claims
            
            return credentials
            
        except TokenExpiredError:
            if self.auto_error:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Token has expired",
                    headers={"WWW-Authenticate": "Bearer"},
                )
            return None
        except InvalidTokenError:
            if self.auto_error:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid token",
                    headers={"WWW-Authenticate": "Bearer"},
                )
            return None
        except Exception as e:
            logger.error(f"Token verification error: {str(e)}")
            if self.auto_error:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Authentication failed",
                    headers={"WWW-Authenticate": "Bearer"},
                )
            return None


class OptionalJWTBearer(HTTPBearer):
    """Optional HTTP Bearer token extractor - doesn't raise errors if no token"""
    
    def __init__(self, jwt_service: JWTService):
        super().__init__(auto_error=False)
        self.jwt_service = jwt_service
    
    async def __call__(self, request: Request) -> Optional[HTTPAuthorizationCredentials]:
        """Extract and validate Bearer token (optional)"""
        credentials = await super().__call__(request)
        
        if not credentials:
            return None
        
        try:
            # Verify token
            claims = self.jwt_service.verify_access_token(credentials.credentials)
            
            # Add claims to credentials
            credentials.claims = claims
            
            return credentials
            
        except (TokenExpiredError, InvalidTokenError):
            # Return None for invalid tokens instead of raising
            return None
        except Exception as e:
            logger.error(f"Token verification error: {str(e)}")
            return None


class AuthContext:
    """Authentication context for request handling"""
    
    def __init__(self, user_id: int, email: str, **kwargs):
        self.user_id = user_id
        self.email = email
        self.is_authenticated = True
        self.claims = kwargs
    
    @classmethod
    def from_request(cls, request: Request) -> Optional['AuthContext']:
        """Create AuthContext from request state"""
        auth_data = getattr(request.state, 'auth', None)
        if not auth_data:
            return None
        
        return cls(
            user_id=auth_data['user_id'],
            email=auth_data['email'],
            **{k: v for k, v in auth_data.items() if k not in ['user_id', 'email']}
        )
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            'user_id': self.user_id,
            'email': self.email,
            'is_authenticated': self.is_authenticated,
            **self.claims
        }


def get_auth_context(request: Request) -> Optional[AuthContext]:
    """Dependency to get authentication context from request"""
    return AuthContext.from_request(request)


def get_current_user_id(request: Request) -> int:
    """Dependency to get current user ID from request"""
    auth_context = AuthContext.from_request(request)
    if not auth_context:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required"
        )
    return auth_context.user_id


def get_current_user_email(request: Request) -> str:
    """Dependency to get current user email from request"""
    auth_context = AuthContext.from_request(request)
    if not auth_context:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required"
        )
    return auth_context.email


def require_auth(request: Request) -> AuthContext:
    """Dependency that requires authentication"""
    auth_context = AuthContext.from_request(request)
    if not auth_context:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required"
        )
    return auth_context


def require_admin(request: Request) -> AuthContext:
    """Dependency that requires admin authentication"""
    auth_context = require_auth(request)
    
    # Check if user has admin role (this would come from user service)
    # For now, we'll just check if the user is authenticated
    # In a real implementation, you'd check user roles/permissions
    
    return auth_context
