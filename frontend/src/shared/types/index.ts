// Shared Types - Central Export
// Comprehensive TypeScript type definitions for the e-commerce platform

// ============================================================================
// CORE TYPES - SELECTIVE EXPORTS TO AVOID CONFLICTS
// ============================================================================

// E-commerce core types (main business types)
export type {
  User,
  Product,
  Order,
  Cart,
  CartItem,
  ProductCategory,
  ProductBrand,
  ProductRating,
  ProductReview,
  OrderItem,
  PaymentMethod,
  ShippingAddress,
  BillingAddress
} from './ecommerce.types'

// Common utility types (avoiding duplicates)
export type {
  LoadingState
} from './common.types'

// API types (avoiding duplicates)
export type {
  ApiError,
  PaginationMeta
} from './api.types'

// Utility types (avoiding duplicates)
export type {
  State,
  AsyncState,
  EventHandler,
  EventMap,
  EventTarget
} from './utils.types'

// ============================================================================
// FEATURE-SPECIFIC TYPES
// ============================================================================

// Checkout process types
export type {
  CheckoutFormData,
  AppliedCoupon,
  Coupon,
  ValidationError
} from './checkout.types'

// Analytics and reporting types
export type {
  CampaignAudience,
  DeviceInfo,
  LocationInfo
} from './analytics.types'

// Notification and communication types
export type {
  Notification,
  NotificationPriority,
  NotificationStatus,
  EmailNotification,
  SMSNotification,
  PushNotification,
  InAppNotification
} from './notification.types'

// ============================================================================
// RE-EXPORTED FEATURE TYPES
// ============================================================================

// Note: Feature types are already exported through ecommerce.types
// No need to re-export to avoid conflicts

// ============================================================================
// TYPE UTILITIES
// ============================================================================

// Type guards
export const isUser = (obj: any): obj is import('./ecommerce.types').User => {
  return obj && typeof obj.id === 'number' && typeof obj.email === 'string'
}

export const isProduct = (obj: any): obj is import('./ecommerce.types').Product => {
  return obj && typeof obj.id === 'number' && typeof obj.name === 'string'
}

export const isOrder = (obj: any): obj is import('./ecommerce.types').Order => {
  return obj && typeof obj.id === 'number' && typeof obj.orderNumber === 'string'
}

export const isCart = (obj: any): obj is import('./ecommerce.types').Cart => {
  return obj && typeof obj.id === 'number' && Array.isArray(obj.items)
}

// Type predicates
export const isEmailNotification = (notification: any): notification is import('./notification.types').EmailNotification => {
  return notification.type === 'email'
}

export const isSMSNotification = (notification: any): notification is import('./notification.types').SMSNotification => {
  return notification.type === 'sms'
}

export const isPushNotification = (notification: any): notification is import('./notification.types').PushNotification => {
  return notification.type === 'push'
}

export const isInAppNotification = (notification: any): notification is import('./notification.types').InAppNotification => {
  return notification.type === 'in_app'
}

// ============================================================================
// COMMON TYPE ALIASES
// ============================================================================

// Common ID types
export type ID = number | string
export type UUID = string
export type Timestamp = string

// Common status types
export type Status = 'active' | 'inactive' | 'pending' | 'completed' | 'cancelled' | 'failed'
export type LoadingStatus = 'idle' | 'loading' | 'success' | 'error'

// Common response types
export type ApiResponse<T = any> = {
  success: boolean
  data: T
  message?: string
  errors?: Array<{
    field?: string
    message: string
    code: string
  }>
  meta?: {
    pagination?: {
      page: number
      limit: number
      total: number
      totalPages: number
      hasNext: boolean
      hasPrev: boolean
    }
    filters?: Record<string, any>
    facets?: Record<string, any>
  }
}

// Common form types
export type FormState<T = any> = {
  values: T
  errors: Partial<Record<keyof T, string>>
  touched: Partial<Record<keyof T, boolean>>
  isSubmitting: boolean
  isValid: boolean
  isDirty: boolean
  isPristine: boolean
  submitCount: number
  lastSubmitted?: string
}

// Common modal types
export type ModalState = {
  isOpen: boolean
  data?: any
  onClose?: () => void
  onConfirm?: (data?: any) => void
  onCancel?: () => void
}

// Common drawer types
export type DrawerState = {
  isOpen: boolean
  data?: any
  onClose?: () => void
  onConfirm?: (data?: any) => void
  onCancel?: () => void
}

// ============================================================================
// CONSTANTS
// ============================================================================

// Common constants
export const DEFAULT_PAGE_SIZE = 20
export const MAX_PAGE_SIZE = 100
export const DEFAULT_CURRENCY = 'USD'
export const DEFAULT_LANGUAGE = 'en'
export const DEFAULT_TIMEZONE = 'UTC'

// Status constants
export const ORDER_STATUSES = [
  'pending',
  'confirmed',
  'processing',
  'shipped',
  'delivered',
  'cancelled',
  'refunded',
  'partially_refunded',
  'failed',
  'on_hold'
] as const

export const PAYMENT_STATUSES = [
  'pending',
  'processing',
  'completed',
  'failed',
  'cancelled',
  'refunded',
  'partially_refunded'
] as const

export const SHIPPING_STATUSES = [
  'pending',
  'preparing',
  'shipped',
  'in_transit',
  'out_for_delivery',
  'delivered',
  'failed_delivery',
  'returned',
  'cancelled'
] as const

export const USER_ROLES = [
  'customer',
  'admin',
  'moderator',
  'vendor',
  'support'
] as const

export const NOTIFICATION_TYPES = [
  'info',
  'success',
  'warning',
  'error',
  'promotion',
  'order',
  'security',
  'system'
] as const

export const NOTIFICATION_CATEGORIES = [
  'order',
  'payment',
  'shipping',
  'product',
  'promotion',
  'security',
  'account',
  'system'
] as const

// ============================================================================
// TYPE HELPERS
// ============================================================================

// Extract types from arrays
export type OrderStatus = typeof ORDER_STATUSES[number]
export type PaymentStatus = typeof PAYMENT_STATUSES[number]
export type ShippingStatus = typeof SHIPPING_STATUSES[number]
export type UserRole = typeof USER_ROLES[number]
export type NotificationType = typeof NOTIFICATION_TYPES[number]
export type NotificationCategory = typeof NOTIFICATION_CATEGORIES[number]

// Utility types for better type safety
export type NonEmptyArray<T> = [T, ...T[]]
export type Optional<T, K extends keyof T> = Omit<T, K> & Partial<Pick<T, K>>
export type Required<T, K extends keyof T> = T & { [P in K]-?: T[P] }
export type PartialBy<T, K extends keyof T> = Omit<T, K> & Partial<Pick<T, K>>
export type PickBy<T, K extends keyof T> = Pick<T, K>
export type OmitBy<T, K extends keyof T> = Omit<T, K>
export type NonNullable<T> = T extends null | undefined ? never : T
export type DeepPartial<T> = {
  [P in keyof T]?: T[P] extends object ? DeepPartial<T[P]> : T[P]
}
export type DeepRequired<T> = {
  [P in keyof T]-?: T[P] extends object ? DeepRequired<T[P]> : T[P]
}
export type Brand<T, B> = T & { __brand: B }
export type BrandedString<B> = Brand<string, B>
export type BrandedNumber<B> = Brand<number, B>

// Event types
export type BaseEvent = {
  id: string
  type: string
  timestamp: string
  source: string
  metadata?: Record<string, any>
}

export type UserEvent = BaseEvent & {
  userId: number
  sessionId: string
  ipAddress?: string
  userAgent?: string
}

export type SystemEvent = BaseEvent & {
  component: string
  level: 'debug' | 'info' | 'warn' | 'error'
  message: string
  stack?: string
}

export type AnalyticsEvent = {
  name: string
  properties: Record<string, any>
  timestamp: string
  userId?: number
  sessionId: string
  anonymousId?: string
}

// ============================================================================
// EXPORT ALL TYPES
// ============================================================================

// This file serves as the central export point for all types
// Import from here to get access to all type definitions