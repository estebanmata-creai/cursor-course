# JWT Service for Authentication
# Service for creating, verifying, and managing JWT tokens

import jwt
import secrets
import uuid
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from dataclasses import dataclass

from ...domain.value_objects import (
    UserId, Email, JWTToken, RefreshToken, TokenExpiration, 
    TokenType, JWTClaims
)
from ...domain.entities import TokenPair
from ...domain.errors import (
    InvalidTokenError, TokenExpiredError, InvalidCredentialsError
)


@dataclass
class JWTConfig:
    """Configuration for JWT service"""
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 15
    refresh_token_expire_days: int = 7
    issuer: str = "ecommerce-api"
    audience: str = "ecommerce-users"


class JWTService:
    """Service for JWT token operations"""
    
    def __init__(self, config: JWTConfig):
        self.config = config
    
    def create_access_token(
        self, 
        user_id: int, 
        email: str, 
        additional_claims: Optional[Dict[str, Any]] = None
    ) -> JWTToken:
        """Create an access token for a user"""
        now = datetime.utcnow()
        expires_at = now + timedelta(minutes=self.config.access_token_expire_minutes)
        
        # Create JWT claims
        claims = {
            "sub": str(user_id),  # Subject (user ID)
            "email": email,
            "token_type": "access",
            "exp": expires_at,
            "iat": now,
            "jti": str(uuid.uuid4()),  # JWT ID for tracking
            "iss": self.config.issuer,
            "aud": self.config.audience,
        }
        
        # Add additional claims if provided
        if additional_claims:
            claims.update(additional_claims)
        
        # Create JWT token
        token = jwt.encode(claims, self.config.secret_key, algorithm=self.config.algorithm)
        
        return JWTToken(token)
    
    def create_refresh_token(
        self, 
        user_id: int, 
        email: str,
        additional_claims: Optional[Dict[str, Any]] = None
    ) -> RefreshToken:
        """Create a refresh token for a user"""
        now = datetime.utcnow()
        expires_at = now + timedelta(days=self.config.refresh_token_expire_days)
        
        # Create JWT claims for refresh token
        claims = {
            "sub": str(user_id),
            "email": email,
            "token_type": "refresh",
            "exp": expires_at,
            "iat": now,
            "jti": str(uuid.uuid4()),
            "iss": self.config.issuer,
            "aud": self.config.audience,
        }
        
        # Add additional claims if provided
        if additional_claims:
            claims.update(additional_claims)
        
        # Create JWT token
        token = jwt.encode(claims, self.config.secret_key, algorithm=self.config.algorithm)
        
        return RefreshToken(token)
    
    def create_token_pair(
        self, 
        user_id: int, 
        email: str,
        additional_claims: Optional[Dict[str, Any]] = None
    ) -> TokenPair:
        """Create both access and refresh tokens"""
        access_token = self.create_access_token(user_id, email, additional_claims)
        refresh_token = self.create_refresh_token(user_id, email, additional_claims)
        
        now = datetime.utcnow()
        access_expires_at = now + timedelta(minutes=self.config.access_token_expire_minutes)
        refresh_expires_at = now + timedelta(days=self.config.refresh_token_expire_days)
        
        return TokenPair(
            access_token=access_token,
            refresh_token=refresh_token,
            access_expires_at=access_expires_at,
            refresh_expires_at=refresh_expires_at
        )
    
    def verify_token(self, token: str) -> JWTClaims:
        """Verify and decode a JWT token"""
        try:
            # Decode the token
            payload = jwt.decode(
                token, 
                self.config.secret_key, 
                algorithms=[self.config.algorithm],
                audience=self.config.audience,
                issuer=self.config.issuer
            )
            
            # Validate required claims
            required_claims = ["sub", "email", "token_type", "exp", "iat", "jti"]
            for claim in required_claims:
                if claim not in payload:
                    raise InvalidTokenError(f"Missing required claim: {claim}")
            
            # Convert exp and iat to datetime objects
            exp_datetime = datetime.fromtimestamp(payload["exp"])
            iat_datetime = datetime.fromtimestamp(payload["iat"])
            
            # Create JWTClaims object
            claims = JWTClaims(
                user_id=int(payload["sub"]),
                email=payload["email"],
                token_type=payload["token_type"],
                exp=exp_datetime,
                iat=iat_datetime,
                jti=payload["jti"]
            )
            
            # Check if token is expired
            if claims.is_expired():
                raise TokenExpiredError(claims.token_type)
            
            return claims
            
        except jwt.ExpiredSignatureError:
            raise TokenExpiredError("token")
        except jwt.InvalidTokenError as e:
            raise InvalidTokenError("token", f"Invalid token: {str(e)}")
        except ValueError as e:
            raise InvalidTokenError("token", f"Token validation error: {str(e)}")
        except Exception as e:
            raise InvalidTokenError("token", f"Unexpected error: {str(e)}")
    
    def verify_access_token(self, token: str) -> JWTClaims:
        """Verify an access token specifically"""
        claims = self.verify_token(token)
        
        if claims.token_type != "access":
            raise InvalidTokenError("access", "Token is not an access token")
        
        return claims
    
    def verify_refresh_token(self, token: str) -> JWTClaims:
        """Verify a refresh token specifically"""
        claims = self.verify_token(token)
        
        if claims.token_type != "refresh":
            raise InvalidTokenError("refresh", "Token is not a refresh token")
        
        return claims
    
    def extract_user_id(self, token: str) -> int:
        """Extract user ID from token without full verification"""
        try:
            # Decode without verification to get claims
            payload = jwt.decode(token, options={"verify_signature": False})
            return int(payload["sub"])
        except (KeyError, ValueError, jwt.InvalidTokenError):
            raise InvalidTokenError("token", "Cannot extract user ID from token")
    
    def extract_token_type(self, token: str) -> str:
        """Extract token type from token without full verification"""
        try:
            # Decode without verification to get claims
            payload = jwt.decode(token, options={"verify_signature": False})
            return payload.get("token_type", "unknown")
        except jwt.InvalidTokenError:
            raise InvalidTokenError("token", "Cannot extract token type from token")
    
    def is_token_expired(self, token: str) -> bool:
        """Check if token is expired without full verification"""
        try:
            # Decode without verification to get exp claim
            payload = jwt.decode(token, options={"verify_signature": False})
            exp_timestamp = payload.get("exp")
            
            if not exp_timestamp:
                return True
            
            exp_datetime = datetime.fromtimestamp(exp_timestamp)
            return datetime.utcnow() >= exp_datetime
            
        except (KeyError, ValueError, jwt.InvalidTokenError):
            return True
    
    def get_token_expiry(self, token: str) -> Optional[datetime]:
        """Get token expiry time without full verification"""
        try:
            # Decode without verification to get exp claim
            payload = jwt.decode(token, options={"verify_signature": False})
            exp_timestamp = payload.get("exp")
            
            if not exp_timestamp:
                return None
            
            return datetime.fromtimestamp(exp_timestamp)
            
        except (KeyError, ValueError, jwt.InvalidTokenError):
            return None
    
    def generate_jti(self) -> str:
        """Generate a unique JWT ID"""
        return str(uuid.uuid4())
    
    def create_anonymous_token(self) -> JWTToken:
        """Create a token for anonymous users (limited access)"""
        now = datetime.utcnow()
        expires_at = now + timedelta(minutes=5)  # Short expiry for anonymous users
        
        claims = {
            "sub": "anonymous",
            "email": "anonymous@example.com",
            "token_type": "access",
            "exp": expires_at,
            "iat": now,
            "jti": str(uuid.uuid4()),
            "iss": self.config.issuer,
            "aud": self.config.audience,
            "anonymous": True,
        }
        
        token = jwt.encode(claims, self.config.secret_key, algorithm=self.config.algorithm)
        return JWTToken(token)
    
    def create_service_token(self, service_name: str) -> JWTToken:
        """Create a token for service-to-service communication"""
        now = datetime.utcnow()
        expires_at = now + timedelta(hours=24)  # Long expiry for service tokens
        
        claims = {
            "sub": f"service:{service_name}",
            "email": f"{service_name}@service.internal",
            "token_type": "service",
            "exp": expires_at,
            "iat": now,
            "jti": str(uuid.uuid4()),
            "iss": self.config.issuer,
            "aud": self.config.audience,
            "service": service_name,
        }
        
        token = jwt.encode(claims, self.config.secret_key, algorithm=self.config.algorithm)
        return JWTToken(token)
