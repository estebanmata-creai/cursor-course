# E-commerce TypeScript Types

This directory contains comprehensive TypeScript type definitions for the e-commerce platform. All types are designed to provide strong type safety, excellent developer experience, and maintainability.

## 📁 Structure

```
shared/types/
├── index.ts                 # Central export file
├── ecommerce.types.ts      # Core e-commerce entities
├── checkout.types.ts       # Checkout process types
├── analytics.types.ts      # Analytics and reporting types
├── notification.types.ts   # Notification and communication types
├── common.types.ts         # Common utility types
├── api.types.ts           # API response/request types
├── utils.types.ts         # Utility type helpers
└── README.md              # This documentation
```

## 🏗️ Core Types

### User & Authentication
- `User` - Complete user profile with preferences and addresses
- `UserRole` - User roles (customer, admin, moderator, vendor, support)
- `Permission` - Granular permissions system
- `UserPreferences` - User settings and preferences
- `UserAddress` - Shipping and billing addresses
- `PaymentMethod` - User payment methods
- `SocialAccount` - Social login accounts

### Products
- `Product` - Complete product with variants, images, specifications
- `ProductCategory` - Hierarchical category system
- `ProductBrand` - Brand management
- `ProductVariant` - Product variations (size, color, etc.)
- `ProductImage` - Product images with metadata
- `ProductRating` - Rating and review system
- `ProductReview` - User reviews and ratings

### Cart & Checkout
- `Cart` - Shopping cart with items and calculations
- `CartItem` - Individual cart items with variants
- `AppliedCoupon` - Applied discount coupons
- `ShippingMethod` - Available shipping options
- `CheckoutStep` - Multi-step checkout process
- `CheckoutFormData` - Form data for checkout

### Orders
- `Order` - Complete order with status tracking
- `OrderItem` - Individual order items
- `OrderStatus` - Order lifecycle statuses
- `OrderPayment` - Payment information and status
- `OrderShipping` - Shipping details and tracking
- `OrderTimeline` - Order history and events

### Notifications
- `Notification` - Base notification interface
- `EmailNotification` - Email notifications with templates
- `SMSNotification` - SMS notifications
- `PushNotification` - Push notifications for mobile/web
- `InAppNotification` - In-app notifications
- `NotificationCampaign` - Bulk notification campaigns

### Analytics
- `AnalyticsEvent` - Base analytics event
- `PageViewEvent` - Page view tracking
- `ProductViewEvent` - Product view tracking
- `AddToCartEvent` - Add to cart tracking
- `CheckoutEvent` - Checkout process tracking
- `ConversionFunnel` - Conversion funnel analysis
- `RevenueMetrics` - Revenue and financial metrics

## 🎯 Key Features

### Type Safety
- **Strong typing** for all entities and relationships
- **Generic types** for reusable components
- **Union types** for status enums and categories
- **Discriminated unions** for different notification types

### Developer Experience
- **IntelliSense support** with comprehensive JSDoc comments
- **Type guards** for runtime type checking
- **Utility types** for common transformations
- **Constants** for commonly used values

### Maintainability
- **Modular structure** with clear separation of concerns
- **Consistent naming** conventions across all types
- **Comprehensive documentation** with examples
- **Version control** friendly with clear interfaces

## 📖 Usage Examples

### Basic Usage

```typescript
import { User, Product, Order, Cart } from '@/shared/types'

// Type-safe user creation
const user: User = {
  id: 1,
  email: 'user@example.com',
  firstName: 'John',
  lastName: 'Doe',
  role: 'customer',
  // ... other required fields
}

// Type-safe product handling
const product: Product = {
  id: 1,
  name: 'Laptop',
  price: 999.99,
  category: { /* category data */ },
  // ... other required fields
}
```

### Type Guards

```typescript
import { isUser, isProduct, isOrder } from '@/shared/types'

// Runtime type checking
if (isUser(data)) {
  // data is now typed as User
  console.log(data.email)
}

if (isProduct(item)) {
  // item is now typed as Product
  console.log(item.name)
}
```

### Generic Types

```typescript
import { ApiResponse, PaginationMeta } from '@/shared/types'

// Generic API response
const response: ApiResponse<Product[]> = {
  success: true,
  data: products,
  meta: {
    pagination: {
      page: 1,
      limit: 20,
      total: 100,
      totalPages: 5,
      hasNext: true,
      hasPrev: false
    }
  }
}
```

### Form Types

```typescript
import { LoginFormData, RegisterFormData, CheckoutFormData } from '@/shared/types'

// Type-safe form handling
const loginForm: LoginFormData = {
  email: 'user@example.com',
  password: 'password123',
  rememberMe: true
}

const checkoutForm: CheckoutFormData = {
  shippingAddress: {
    firstName: 'John',
    lastName: 'Doe',
    address1: '123 Main St',
    city: 'New York',
    state: 'NY',
    postalCode: '10001',
    country: 'US'
  },
  // ... other required fields
}
```

## 🔧 Utility Types

### Common Transformations

```typescript
import { Optional, Required, DeepPartial, NonNullable } from '@/shared/types'

// Make specific fields optional
type PartialUser = Optional<User, 'phone' | 'dateOfBirth'>

// Make specific fields required
type RequiredUser = Required<User, 'email' | 'firstName'>

// Deep partial for nested objects
type PartialProduct = DeepPartial<Product>

// Remove null/undefined
type SafeString = NonNullable<string | null | undefined>
```

### Branded Types

```typescript
import { BrandedString, BrandedNumber } from '@/shared/types'

// Branded types for type safety
type UserID = BrandedNumber<'UserID'>
type Email = BrandedString<'Email'>

// Prevents mixing up different ID types
const userId: UserID = 123 as UserID
const email: Email = 'user@example.com' as Email
```

## 📊 Analytics Types

### Event Tracking

```typescript
import { AnalyticsEvent, ProductViewEvent, AddToCartEvent } from '@/shared/types'

// Type-safe analytics events
const productView: ProductViewEvent = {
  id: 'evt_123',
  name: 'product_view',
  properties: {
    productId: 1,
    productName: 'Laptop',
    category: 'Electronics',
    price: 999.99,
    currency: 'USD'
  },
  timestamp: new Date().toISOString(),
  sessionId: 'sess_123',
  source: 'web',
  version: '1.0.0',
  metadata: {}
}
```

### Conversion Tracking

```typescript
import { ConversionFunnel, FunnelStep } from '@/shared/types'

const funnel: ConversionFunnel = {
  name: 'Purchase Funnel',
  steps: [
    {
      name: 'Product View',
      users: 1000,
      conversionRate: 1.0,
      dropOffRate: 0.0,
      averageTime: 30
    },
    {
      name: 'Add to Cart',
      users: 200,
      conversionRate: 0.2,
      dropOffRate: 0.8,
      averageTime: 60
    }
  ],
  conversionRate: 0.05,
  dropOffRate: 0.95,
  totalUsers: 1000,
  convertedUsers: 50,
  averageTime: 300
}
```

## 🔔 Notification Types

### Email Notifications

```typescript
import { EmailNotification, EmailTemplate } from '@/shared/types'

const emailNotification: EmailNotification = {
  id: 'notif_123',
  type: 'email',
  title: 'Order Confirmation',
  message: 'Your order has been confirmed',
  template: {
    id: 'template_123',
    name: 'Order Confirmation',
    subject: 'Order #{{orderNumber}} Confirmed',
    htmlTemplate: '<h1>Order Confirmed</h1>',
    textTemplate: 'Order Confirmed',
    variables: ['orderNumber', 'customerName'],
    isActive: true,
    createdAt: new Date().toISOString(),
    updatedAt: new Date().toISOString()
  },
  subject: 'Order #12345 Confirmed',
  htmlContent: '<h1>Order Confirmed</h1>',
  textContent: 'Order Confirmed',
  attachments: [],
  headers: {},
  tracking: {
    openTracking: true,
    clickTracking: true,
    unsubscribeTracking: true
  },
  priority: 'medium',
  status: 'sent',
  category: 'order',
  recipient: {
    type: 'user',
    userId: 123,
    preferences: {
      email: true,
      sms: false,
      push: true,
      inApp: true,
      frequency: 'immediate',
      quietHours: {
        enabled: false,
        start: '22:00',
        end: '08:00',
        timezone: 'UTC'
      }
    }
  },
  metadata: {},
  actions: [],
  sentAt: new Date().toISOString(),
  createdAt: new Date().toISOString(),
  updatedAt: new Date().toISOString()
}
```

## 🛒 Checkout Types

### Multi-step Checkout

```typescript
import { CheckoutStep, CheckoutState, CheckoutData } from '@/shared/types'

const checkoutSteps: CheckoutStep[] = [
  {
    id: 'shipping',
    title: 'Shipping Information',
    description: 'Enter your shipping address',
    isCompleted: false,
    isActive: true,
    isDisabled: false,
    component: ShippingForm,
    validation: () => validateShipping(),
    onNext: () => nextStep(),
    onPrev: () => prevStep(),
    onComplete: () => completeStep()
  },
  {
    id: 'payment',
    title: 'Payment Method',
    description: 'Choose your payment method',
    isCompleted: false,
    isActive: false,
    isDisabled: true,
    component: PaymentForm,
    validation: () => validatePayment(),
    onNext: () => nextStep(),
    onPrev: () => prevStep(),
    onComplete: () => completeStep()
  }
]
```

## 🎨 Best Practices

### 1. Use Type Guards
Always use type guards for runtime type checking:

```typescript
if (isUser(data)) {
  // data is now typed as User
  console.log(data.email)
}
```

### 2. Leverage Utility Types
Use utility types for common transformations:

```typescript
type CreateUserRequest = Omit<User, 'id' | 'createdAt' | 'updatedAt'>
type UpdateUserRequest = Partial<CreateUserRequest>
```

### 3. Use Discriminated Unions
For different notification types:

```typescript
function handleNotification(notification: Notification) {
  switch (notification.type) {
    case 'email':
      // notification is now EmailNotification
      console.log(notification.subject)
      break
    case 'sms':
      // notification is now SMSNotification
      console.log(notification.content)
      break
  }
}
```

### 4. Use Generic Types
For reusable components:

```typescript
interface ApiResponse<T> {
  success: boolean
  data: T
  message?: string
}

const productResponse: ApiResponse<Product[]> = await fetchProducts()
const userResponse: ApiResponse<User> = await fetchUser()
```

## 🔄 Migration Guide

### From JavaScript to TypeScript

1. **Start with basic types**: Begin with simple interfaces
2. **Add type guards**: Implement runtime type checking
3. **Use utility types**: Leverage built-in TypeScript utilities
4. **Add generics**: Make components reusable
5. **Implement discriminated unions**: For complex type hierarchies

### Updating Existing Types

1. **Use versioning**: Tag type changes with versions
2. **Maintain backward compatibility**: Use optional fields for new properties
3. **Deprecate gradually**: Mark old types as deprecated
4. **Provide migration guides**: Document breaking changes

## 📚 Additional Resources

- [TypeScript Handbook](https://www.typescriptlang.org/docs/)
- [TypeScript Utility Types](https://www.typescriptlang.org/docs/handbook/utility-types.html)
- [Type Guards](https://www.typescriptlang.org/docs/handbook/advanced-types.html#type-guards-and-differentiating-types)
- [Discriminated Unions](https://www.typescriptlang.org/docs/handbook/advanced-types.html#discriminated-unions)

## 🤝 Contributing

When adding new types:

1. **Follow naming conventions**: Use PascalCase for interfaces, camelCase for properties
2. **Add JSDoc comments**: Document all public interfaces
3. **Include examples**: Provide usage examples in comments
4. **Update exports**: Add new types to the index file
5. **Write tests**: Create type tests for complex types

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.
