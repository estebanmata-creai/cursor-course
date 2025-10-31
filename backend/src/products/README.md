# Products Module - Clean Architecture Implementation

This module implements the Products feature using Clean Architecture (Hexagonal Architecture) principles, providing a robust, maintainable, and testable solution.

## 🏗️ Architecture Overview

The module follows Clean Architecture with clear separation of concerns:

```
src/products/
├── domain/                    # Core business logic
│   ├── entities.py           # Domain entities (Product, ProductListResult)
│   ├── value_objects.py      # Value objects (Money, SKU, Stock, etc.)
│   ├── repositories.py       # Repository interfaces
│   └── errors.py            # Domain-specific errors
├── application/              # Application services
│   ├── dto.py               # Data Transfer Objects
│   └── use_cases/           # Use case implementations
│       ├── create_product.py
│       ├── get_product.py
│       ├── list_products.py
│       ├── update_product.py
│       └── delete_product.py
├── infrastructure/           # External concerns
│   ├── models.py            # SQLAlchemy models
│   ├── database.py          # Database configuration
│   ├── uow.py              # Unit of Work implementation
│   └── repositories/        # Repository implementations
│       └── sqlalchemy_product_repository.py
└── interfaces/              # External interfaces
    └── http/                # HTTP interface
        ├── schemas.py       # Pydantic schemas
        └── router.py        # FastAPI router
```

## 🎯 Key Features

### Domain Layer
- **Value Objects**: Immutable objects representing domain concepts (Money, SKU, Stock)
- **Entities**: Core business objects with business logic (Product)
- **Repository Interfaces**: Abstract contracts for data access
- **Domain Errors**: Specific error types for business rule violations

### Application Layer
- **Use Cases**: Application services implementing business workflows
- **DTOs**: Data transfer objects for request/response
- **Clean Interfaces**: No dependencies on external frameworks

### Infrastructure Layer
- **SQLAlchemy Models**: Database mapping
- **Repository Implementation**: Concrete implementation of domain interfaces
- **Unit of Work**: Transaction management
- **Database Configuration**: Async session management

### Interface Layer
- **HTTP Router**: FastAPI endpoints
- **Pydantic Schemas**: Request/response validation
- **Error Handling**: Proper HTTP status codes and error responses

## 🚀 Usage Examples

### Creating a Product
```python
# Use case
use_case = CreateProductUseCase(uow)
request = ProductCreateRequest(
    name="Laptop",
    price=Decimal("999.99"),
    currency="USD",
    stock=10,
    category="Electronics",
    category_slug="electronics",
    sku="LAPTOP-001"
)
product = await use_case.execute(request)
```

### Listing Products
```python
# Use case
use_case = ListProductsUseCase(uow)
request = ProductListRequest(
    page=1,
    page_size=20,
    category="Electronics",
    search="laptop"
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
6. **Add Authentication**: JWT-based authentication
7. **Add Rate Limiting**: API rate limiting
8. **Add Validation**: Enhanced input validation
9. **Add Pagination**: Cursor-based pagination for large datasets
10. **Add Search**: Full-text search capabilities
