# Frontend Architecture - Feature-Based Structure

## 📁 Project Structure

```
frontend/src/
├── app/                          # Application layer
│   ├── providers/               # Global providers
│   ├── router/                  # Routing configuration
│   ├── store/                   # Global state management
│   └── config/                  # App configuration
│
├── features/                    # Feature modules
│   ├── Products/                # Products feature
│   ├── Auth/                    # Authentication feature
│   ├── Cart/                    # Shopping cart feature
│   ├── Orders/                  # Orders feature
│   └── [other features]/
│
├── shared/                      # Shared utilities
│   ├── components/              # Reusable UI components
│   ├── hooks/                   # Shared hooks
│   ├── services/                # Shared services
│   ├── store/                   # Global store
│   ├── types/                   # Shared types
│   ├── utils/                   # Utility functions
│   └── styles/                  # Global styles
│
└── pages/                       # Page components
```

## 🏗️ Architecture Principles

### 1. Feature-Based Organization
- Each feature is **self-contained** with its own logic
- **Public API** through `index.ts` files
- **Unidirectional dependencies** (features don't depend on each other)

### 2. Separation of Concerns
- **Components**: UI and presentation only
- **Hooks**: Business logic and state management
- **Services**: API communication
- **Store**: State management
- **Types**: Type definitions
- **Utils**: Helper functions

### 3. Scalability
- **Lazy loading** of features
- **Code splitting** automatic
- **Tree shaking** optimized
- **Bundle analysis** integrated

## 📦 Feature Structure

Each feature follows this structure:

```
features/[FeatureName]/
├── components/          # UI components
├── hooks/              # Custom hooks
├── services/           # API services
├── store/              # State management
├── types/              # Type definitions
├── utils/              # Utility functions
└── index.ts            # Public API
```

## 🔧 Shared Components

### UI Components
- `Button` - Customizable button component
- `Input` - Form input component
- `Modal` - Modal dialog component
- `Loading` - Loading states component

### Layout Components
- `Header` - Application header
- `Footer` - Application footer
- `Sidebar` - Navigation sidebar
- `Layout` - Main layout wrapper

### Form Components
- `FormField` - Form field wrapper
- `FormError` - Error display component
- `FormSubmit` - Submit button component

## 🎣 Shared Hooks

- `useLocalStorage` - Local storage management
- `useDebounce` - Debounced values
- `useIntersection` - Intersection observer
- `useAsync` - Async operations
- `usePrevious` - Previous value tracking
- `useToggle` - Boolean state toggle

## 🛠️ Shared Services

### API Services
- `apiClient` - HTTP client with interceptors
- `setupInterceptors` - Request/response interceptors

### Storage Services
- `localStorageService` - Local storage wrapper
- `sessionStorageService` - Session storage wrapper

### Analytics Services
- `analyticsService` - Analytics tracking
- `trackEvent` - Event tracking

## 📝 Shared Types

### API Types
- `ApiResponse<T>` - Generic API response
- `ApiError` - Error response structure
- `PaginationParams` - Pagination parameters

### Common Types
- `LoadingState` - Loading state interface
- `ErrorState` - Error state interface
- `AsyncState<T>` - Async operation state

## 🧰 Shared Utils

### Formatters
- `formatCurrency` - Currency formatting
- `formatDate` - Date formatting
- `formatNumber` - Number formatting
- `formatFileSize` - File size formatting

### Validators
- `validateEmail` - Email validation
- `validatePhone` - Phone validation
- `validatePassword` - Password validation
- `validateRequired` - Required field validation

### Helpers
- `debounce` - Debounce function
- `throttle` - Throttle function
- `capitalize` - Text capitalization
- `truncate` - Text truncation
- `generateId` - ID generation
- `deepClone` - Deep object cloning

## 🚀 Getting Started

### 1. Import from Features
```typescript
import { ProductCard, useProducts } from '@features/Products'
import { useAuth } from '@features/Auth'
import { useCart } from '@features/Cart'
```

### 2. Import from Shared
```typescript
import { Button, Loading } from '@shared/components'
import { useLocalStorage, useDebounce } from '@shared/hooks'
import { formatCurrency, validateEmail } from '@shared/utils'
```

### 3. Use App Configuration
```typescript
import { config } from '@app/config/env'
import { ROUTES } from '@app/config/constants'
```

## 📋 Best Practices

### 1. Feature Development
- Keep features **independent**
- Use **public API** through index.ts
- **Don't import** from other features directly
- Use **shared utilities** for common functionality

### 2. Component Development
- Use **TypeScript** for all components
- Implement **error boundaries**
- Add **loading states**
- Use **React.memo** for performance

### 3. State Management
- Use **Redux Toolkit** for complex state
- Use **local state** for simple cases
- Implement **persistence** where needed
- Use **selectors** for derived state

### 4. API Integration
- Use **typed API clients**
- Implement **error handling**
- Add **loading states**
- Use **caching** where appropriate

## 🔍 Code Examples

### Feature Component
```typescript
// features/Products/components/ProductCard.tsx
import React from 'react'
import { Product } from '../types/product.types'
import { formatCurrency } from '@shared/utils/formatters'

interface ProductCardProps {
  product: Product
  onAddToCart: (id: number) => void
}

export const ProductCard: React.FC<ProductCardProps> = ({ product, onAddToCart }) => {
  return (
    <div>
      <h3>{product.name}</h3>
      <p>{formatCurrency(product.price)}</p>
      <button onClick={() => onAddToCart(product.id)}>
        Add to Cart
      </button>
    </div>
  )
}
```

### Custom Hook
```typescript
// features/Products/hooks/useProducts.ts
import { useState, useEffect } from 'react'
import { productsApi } from '../services/productsApi'
import { Product } from '../types/product.types'

export const useProducts = () => {
  const [products, setProducts] = useState<Product[]>([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    const fetchProducts = async () => {
      setLoading(true)
      try {
        const data = await productsApi.getProducts()
        setProducts(data)
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    fetchProducts()
  }, [])

  return { products, loading, error }
}
```

### Service
```typescript
// features/Products/services/productsApi.ts
import { apiClient } from '@shared/services/api/client'
import { Product, ProductListResponse } from '../types/product.types'

export const productsApi = {
  getProducts: async (): Promise<Product[]> => {
    return apiClient.get<Product[]>('/products')
  },
  
  getProductById: async (id: number): Promise<Product> => {
    return apiClient.get<Product>(`/products/${id}`)
  },
  
  searchProducts: async (query: string): Promise<ProductListResponse> => {
    return apiClient.get<ProductListResponse>(`/products/search?q=${query}`)
  }
}
```

## 🎯 Next Steps

1. **Implement Features** - Start with Products and Auth
2. **Add Testing** - Unit tests for components and hooks
3. **Optimize Performance** - Add memoization and lazy loading
4. **Add Documentation** - JSDoc comments for all public APIs
5. **Implement CI/CD** - Automated testing and deployment

## 📚 Resources

- [React Documentation](https://reactjs.org/docs)
- [TypeScript Handbook](https://www.typescriptlang.org/docs)
- [Redux Toolkit](https://redux-toolkit.js.org/)
- [Ant Design](https://ant.design/)
- [React Router](https://reactrouter.com/)
