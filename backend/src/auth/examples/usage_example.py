# JWT Authentication Service Usage Example
# Example demonstrating how to use the JWT authentication service

import os
import sys
from datetime import datetime

# Add the parent directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from src.auth.application import (
    get_jwt_service, get_password_service, 
    generate_jwt_secret_key, create_env_file_template
)


def main():
    """Main example function"""
    print("🔐 JWT Authentication Service Example")
    print("=" * 50)
    
    # 1. Generate a secret key (for demonstration)
    print("\n1. Generating JWT Secret Key:")
    secret_key = generate_jwt_secret_key()
    print(f"Secret Key: {secret_key[:20]}...")
    
    # 2. Create environment file template
    print("\n2. Creating .env template:")
    env_template = create_env_file_template()
    print("Environment template created (see .env.example)")
    
    # 3. JWT Service Example
    print("\n3. JWT Service Operations:")
    
    # Set environment variable for demo
    os.environ["JWT_SECRET_KEY"] = secret_key
    
    try:
        jwt_service = get_jwt_service()
        
        # Create tokens
        user_id = 123
        email = "user@example.com"
        print(f"Creating tokens for user {user_id} ({email})")
        
        token_pair = jwt_service.create_token_pair(user_id, email)
        print(f"Access Token: {token_pair.access_token.value[:50]}...")
        print(f"Refresh Token: {token_pair.refresh_token.value[:50]}...")
        print(f"Access Expires: {token_pair.access_expires_at}")
        print(f"Refresh Expires: {token_pair.refresh_expires_at}")
        
        # Verify access token
        print("\nVerifying access token:")
        claims = jwt_service.verify_access_token(token_pair.access_token.value)
        print(f"User ID: {claims.user_id}")
        print(f"Email: {claims.email}")
        print(f"Token Type: {claims.token_type}")
        print(f"Expires: {claims.exp}")
        print(f"JTI: {claims.jti}")
        
        # Check token expiry
        print(f"Is Expired: {claims.is_expired()}")
        print(f"Time Until Expiry: {claims.time_until_expiry()}")
        
    except Exception as e:
        print(f"JWT Service Error: {e}")
    
    # 4. Password Service Example
    print("\n4. Password Service Operations:")
    
    try:
        password_service = get_password_service()
        
        # Test password
        password = "SecurePassword123!"
        print(f"Testing password: {password}")
        
        # Hash password
        hashed = password_service.hash_password(password)
        print(f"Hashed Password: {hashed.value[:50]}...")
        
        # Verify password
        is_valid = password_service.verify_password(password, hashed)
        print(f"Password Valid: {is_valid}")
        
        # Check password strength
        strength_score = password_service.get_password_strength_score(password)
        strength_level = password_service.get_password_strength_level(password)
        print(f"Password Strength: {strength_level} ({strength_score}/100)")
        
        # Generate secure password
        secure_password = password_service.generate_secure_password(length=16)
        print(f"Generated Secure Password: {secure_password}")
        
        # Generate verification code
        code = password_service.generate_verification_code(length=6)
        print(f"Verification Code: {code}")
        
    except Exception as e:
        print(f"Password Service Error: {e}")
    
    # 5. Token Operations Example
    print("\n5. Advanced Token Operations:")
    
    try:
        jwt_service = get_jwt_service()
        
        # Create token with additional claims
        additional_claims = {
            "role": "admin",
            "permissions": ["read", "write", "delete"],
            "department": "engineering"
        }
        
        token_with_claims = jwt_service.create_access_token(
            user_id, email, additional_claims
        )
        print(f"Token with claims: {token_with_claims.value[:50]}...")
        
        # Verify and extract claims
        claims = jwt_service.verify_access_token(token_with_claims.value)
        print(f"Role: {claims.claims.get('role', 'N/A')}")
        print(f"Permissions: {claims.claims.get('permissions', 'N/A')}")
        
        # Create anonymous token
        anonymous_token = jwt_service.create_anonymous_token()
        print(f"Anonymous Token: {anonymous_token.value[:50]}...")
        
        # Create service token
        service_token = jwt_service.create_service_token("payment-service")
        print(f"Service Token: {service_token.value[:50]}...")
        
    except Exception as e:
        print(f"Advanced Token Operations Error: {e}")
    
    print("\n✅ Example completed successfully!")
    print("\nTo use in your FastAPI application:")
    print("1. Set JWT_SECRET_KEY environment variable")
    print("2. Import and use get_jwt_service() and get_password_service()")
    print("3. Add JWTAuthMiddleware to your FastAPI app")
    print("4. Use require_auth dependency in protected routes")


if __name__ == "__main__":
    main()
