# Users Module - Clean Architecture Implementation

This module implements the Users feature using Clean Architecture (Hexagonal Architecture) principles, providing a robust, maintainable, and testable solution for user management in the e-commerce system.

## 🏗️ Architecture Overview

The module follows Clean Architecture with clear separation of concerns:

```
src/users/
├── domain/                    # Core business logic
│   ├── entities.py           # Domain entities (User, UserProfile)
│   ├── value_objects.py      # Value objects (Email, PhoneNumber, Address, etc.)
│   ├── repositories.py       # Repository interfaces
│   └── errors.py            # Domain-specific errors
├── application/              # Application services
│   ├── dto.py               # Data Transfer Objects
│   └── use_cases/           # Use case implementations
│       ├── create_user.py
│       ├── get_user.py
│       ├── list_users.py
│       ├── update_user.py
│       └── delete_user.py
├── infrastructure/           # External concerns
│   ├── models.py            # SQLAlchemy models
│   ├── database.py          # Database configuration
│   ├── uow.py              # Unit of Work implementation
│   └── repositories/        # Repository implementations
│       └── sqlalchemy_user_repository.py
└── interfaces/              # External interfaces
    └── http/                # HTTP interface
        ├── schemas.py       # Pydantic schemas
        └── router.py        # FastAPI router
```

## 🎯 Key Features

### Domain Layer
- **Value Objects**: Immutable objects representing user concepts (Email, PhoneNumber, Address, UserRole, etc.)
- **Entities**: Core business objects with business logic (User, UserProfile)
- **Repository Interfaces**: Abstract contracts for data access
- **Domain Errors**: Specific error types for business rule violations

### Application Layer
- **Use Cases**: Application services implementing business workflows
- **DTOs**: Data transfer objects for request/response
- **Clean Interfaces**: No dependencies on external frameworks

### Infrastructure Layer
- **SQLAlchemy Models**: Database mapping with proper indexing
- **Repository Implementation**: Concrete implementation of domain interfaces
- **Unit of Work**: Transaction management
- **Database Configuration**: Async session management

### Interface Layer
- **HTTP Router**: FastAPI endpoints with proper validation
- **Pydantic Schemas**: Request/response validation
- **Error Handling**: Proper HTTP status codes and error responses

## 🚀 Usage Examples

### Creating a User
```python
# Use case
use_case = CreateUserUseCase(uow)
request = UserCreateRequest(
    email="user@example.com",
    first_name="John",
    last_name="Doe",
    phone_number="+1234567890",
    role="customer",
    address={
        "street": "123 Main St",
        "city": "New York",
        "state": "NY",
        "postal_code": "10001",
        "country": "US"
    }
)
user = await use_case.execute(request)
```

### Getting a User
```python
# Use case
use_case = GetUserUseCase(uow)
user = await use_case.execute_by_id(user_id)
# or
user = await use_case.execute_by_email("user@example.com")
```

### Listing Users
```python
# Use case
use_case = ListUsersUseCase(uow)
request = UserListRequest(
    page=1,
    page_size=20,
    role="customer",
    status="active"
)
result = await use_case.execute(request)
```

## 🔧 Configuration

### Environment Variables
```bash
DATABASE_URL=sqlite+aiosqlite:///./ecommerce.db
```

### Dependencies
- FastAPI for HTTP interface
- SQLAlchemy for ORM
- Pydantic for validation
- aiosqlite for async SQLite support

## 🧪 Testing

The clean architecture enables easy testing:

1. **Unit Tests**: Test domain logic in isolation
2. **Integration Tests**: Test use cases with in-memory repositories
3. **E2E Tests**: Test HTTP endpoints with test database

## 📈 Benefits

1. **Maintainability**: Clear separation of concerns
2. **Testability**: Easy to mock dependencies
3. **Flexibility**: Easy to change infrastructure without affecting business logic
4. **Type Safety**: Full TypeScript-like type safety with Python
5. **Error Handling**: Proper error propagation and handling
6. **Performance**: Async/await throughout the stack
7. **Security**: Proper input validation and sanitization

## 🔄 Migration from Legacy

The new implementation replaces the legacy code while maintaining API compatibility:

- **Legacy**: Direct SQL queries with string concatenation
- **New**: SQLAlchemy ORM with parameterized queries
- **Legacy**: Basic error handling
- **New**: Comprehensive error handling with proper HTTP status codes
- **Legacy**: Mixed concerns
- **New**: Clean separation of concerns

## 🚀 Next Steps

1. **Add Tests**: Implement comprehensive test suite
2. **Add Logging**: Structured logging throughout the application
3. **Add Caching**: Redis caching for frequently accessed data
4. **Add Monitoring**: Application performance monitoring
5. **Add Documentation**: OpenAPI/Swagger documentation
6. **Add Authentication**: JWT-based authentication integration
7. **Add Rate Limiting**: API rate limiting
8. **Add Validation**: Enhanced input validation
9. **Add Pagination**: Cursor-based pagination for large datasets
10. **Add Search**: Full-text search capabilities

## 📊 Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email VARCHAR(255) NOT NULL UNIQUE,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    phone_number VARCHAR(20) UNIQUE,
    role VARCHAR(20) NOT NULL DEFAULT 'customer',
    status VARCHAR(30) NOT NULL DEFAULT 'pending_verification',
    street VARCHAR(255),
    city VARCHAR(100),
    state VARCHAR(50),
    postal_code VARCHAR(20),
    country VARCHAR(50) DEFAULT 'US',
    preferences JSON,
    is_verified BOOLEAN NOT NULL DEFAULT FALSE,
    email_verified_at DATETIME,
    phone_verified_at DATETIME,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_login DATETIME
);
```

### Indexes
- `idx_users_email` on `email`
- `idx_users_phone` on `phone_number`
- `idx_users_role` on `role`
- `idx_users_status` on `status`
- `idx_users_verified` on `is_verified`
- `idx_users_created_at` on `created_at`
- `idx_users_last_login` on `last_login`
- `idx_users_name` on `first_name, last_name`

## 🔒 Security Features

### Input Validation
- Email format validation
- Phone number format validation
- Role and status validation
- Address validation
- Preferences validation

### Data Protection
- Proper data sanitization
- SQL injection prevention
- Input length limits
- Type validation

### Error Handling
- Specific error types
- Proper HTTP status codes
- Detailed error messages
- Security-conscious error responses

## 📝 API Endpoints

### User Management
- `POST /users` - Create user
- `GET /users/{user_id}` - Get user by ID
- `GET /users/email/{email}` - Get user by email
- `GET /users` - List users with filters
- `PUT /users/{user_id}` - Update user
- `DELETE /users/{user_id}` - Delete user

### User Profile
- `GET /users/{user_id}/profile` - Get user profile
- `GET /users/{user_id}/summary` - Get user summary

### Query Parameters
- `page` - Page number (default: 1)
- `page_size` - Items per page (default: 20, max: 100)
- `email` - Filter by email
- `first_name` - Filter by first name
- `last_name` - Filter by last name
- `role` - Filter by role
- `status` - Filter by status
- `is_verified` - Filter by verification status
- `created_after` - Filter by creation date (after)
- `created_before` - Filter by creation date (before)
- `last_login_after` - Filter by last login (after)
- `last_login_before` - Filter by last login (before)
