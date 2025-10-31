# JWT Authentication Service

A complete JWT authentication service for the e-commerce backend using PyJWT and bcrypt, following Clean Architecture principles.

## 🏗️ Architecture

The authentication service is organized following Clean Architecture:

```
src/auth/
├── domain/                    # Core business logic
│   ├── entities.py           # Domain entities (User, TokenPair, AuthSession)
│   ├── value_objects.py      # Value objects (Email, Password, JWTToken, etc.)
│   └── errors.py            # Domain-specific errors
├── application/              # Application services
│   ├── config.py            # Configuration management
│   ├── factory.py           # Service factory
│   └── services/            # Service implementations
│       ├── jwt_service.py   # JWT token operations
│       └── password_service.py # Password hashing/verification
└── interfaces/              # External interfaces
    └── http/                # HTTP interface
        └── middleware.py    # FastAPI middleware
```

## 🚀 Features

### JWT Service
- ✅ Create access and refresh tokens
- ✅ Verify and decode tokens
- ✅ Token expiration handling
- ✅ Custom claims support
- ✅ Anonymous and service tokens
- ✅ Token type validation

### Password Service
- ✅ Secure password hashing with bcrypt
- ✅ Password strength validation
- ✅ Secure password generation
- ✅ Password breach checking
- ✅ Strength scoring system

### Middleware
- ✅ FastAPI authentication middleware
- ✅ Optional and required authentication
- ✅ Request context injection
- ✅ Error handling and logging

### Configuration
- ✅ Environment-based configuration
- ✅ Secure secret key generation
- ✅ Configurable token expiration
- ✅ Password policy configuration

## 🔧 Configuration

### Environment Variables

Create a `.env` file with the following variables:

```env
# JWT Configuration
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
```

### Generate Secret Key

```python
from src.auth.application.config import generate_jwt_secret_key

# Generate a secure secret key
secret_key = generate_jwt_secret_key()
print(f"JWT_SECRET_KEY={secret_key}")
```

## 📖 Usage Examples

### Basic JWT Operations

```python
from src.auth.application import get_jwt_service, get_password_service

# Get services
jwt_service = get_jwt_service()
password_service = get_password_service()

# Create tokens
user_id = 123
email = "user@example.com"
token_pair = jwt_service.create_token_pair(user_id, email)

# Verify token
claims = jwt_service.verify_access_token(token_pair.access_token.value)
print(f"User ID: {claims.user_id}")
print(f"Email: {claims.email}")

# Hash password
password = "SecurePassword123!"
hashed = password_service.hash_password(password)

# Verify password
is_valid = password_service.verify_password(password, hashed)
```

### FastAPI Integration

```python
from fastapi import FastAPI, Depends
from src.auth.interfaces.http.middleware import (
    JWTAuthMiddleware, get_auth_context, require_auth
)
from src.auth.application import get_jwt_service

app = FastAPI()

# Add JWT middleware
jwt_service = get_jwt_service()
app.add_middleware(JWTAuthMiddleware, jwt_service=jwt_service)

@app.get("/protected")
async def protected_route(auth: AuthContext = Depends(require_auth)):
    return {
        "message": "This is a protected route",
        "user_id": auth.user_id,
        "email": auth.email
    }

@app.get("/optional")
async def optional_route(auth: AuthContext = Depends(get_auth_context)):
    if auth:
        return {"message": f"Hello {auth.email}"}
    return {"message": "Hello anonymous user"}
```

### Password Operations

```python
from src.auth.application import get_password_service

password_service = get_password_service()

# Generate secure password
secure_password = password_service.generate_secure_password(length=16)
print(f"Generated password: {secure_password}")

# Check password strength
strength_score = password_service.get_password_strength_score("MyPassword123!")
strength_level = password_service.get_password_strength_level("MyPassword123!")
print(f"Strength: {strength_level} ({strength_score}/100)")

# Generate verification code
code = password_service.generate_verification_code(length=6)
print(f"Verification code: {code}")
```

## 🔒 Security Features

### Token Security
- **Secure Secret Keys**: Configurable secret key with validation
- **Token Expiration**: Configurable access and refresh token expiration
- **Token Types**: Separate access and refresh tokens
- **JWT Claims**: Standardized claims with validation
- **Token Revocation**: Support for token blacklisting

### Password Security
- **Bcrypt Hashing**: Industry-standard password hashing
- **Configurable Rounds**: Adjustable bcrypt rounds for security
- **Strength Validation**: Comprehensive password strength checking
- **Breach Detection**: Basic password breach checking
- **Secure Generation**: Cryptographically secure password generation

### Middleware Security
- **Request Validation**: Automatic token validation
- **Error Handling**: Proper HTTP status codes
- **Logging**: Security event logging
- **Context Injection**: Safe request context management

## 🧪 Testing

### Unit Tests

```python
import pytest
from src.auth.application import get_jwt_service, get_password_service

def test_jwt_token_creation():
    jwt_service = get_jwt_service()
    token_pair = jwt_service.create_token_pair(123, "test@example.com")
    
    assert token_pair.access_token.value is not None
    assert token_pair.refresh_token.value is not None

def test_password_hashing():
    password_service = get_password_service()
    password = "TestPassword123!"
    
    hashed = password_service.hash_password(password)
    assert password_service.verify_password(password, hashed)
```

### Integration Tests

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_protected_route():
    # Test without token
    response = client.get("/protected")
    assert response.status_code == 401
    
    # Test with valid token
    # (Implementation would depend on your auth setup)
```

## 📊 Monitoring and Logging

The service includes comprehensive logging for security events:

- Token creation and verification
- Password operations
- Authentication failures
- Security violations
- Performance metrics

## 🔄 Migration and Deployment

### Environment Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

3. Generate secret key:
```python
from src.auth.application.config import generate_jwt_secret_key
print(generate_jwt_secret_key())
```

### Production Considerations

- Use strong, unique secret keys
- Enable HTTPS in production
- Configure proper CORS settings
- Set up monitoring and alerting
- Regular security audits
- Token rotation policies

## 🚀 Next Steps

1. **User Management**: Integrate with user database
2. **Role-Based Access**: Add RBAC support
3. **Token Blacklisting**: Implement token revocation
4. **Rate Limiting**: Add rate limiting for auth endpoints
5. **Multi-Factor Auth**: Add MFA support
6. **Social Login**: Add OAuth providers
7. **Audit Logging**: Enhanced security logging
8. **Session Management**: Advanced session handling
