// Cart Types
// Comprehensive type definitions for the Cart feature

// Base Cart Interface
export interface Cart {
  id: number
  userId?: number
  sessionId?: string
  items: CartItem[]
  subtotal: number
  taxAmount: number
  shippingAmount: number
  discountAmount: number
  totalAmount: number
  currency: string
  appliedCoupons: AppliedCoupon[]
  shippingMethod?: ShippingMethod
  billingAddress?: BillingAddress
  shippingAddress?: ShippingAddress
  notes?: string
  metadata: Record<string, any>
  expiresAt?: string
  createdAt: string
  updatedAt: string
}

// Cart Item
export interface CartItem {
  id: number
  cartId: number
  productId: number
  product: CartProduct
  variantId?: number
  variant?: ProductVariant
  quantity: number
  unitPrice: number
  totalPrice: number
  discountAmount: number
  taxAmount: number
  weight?: number
  dimensions?: ProductDimensions
  notes?: string
  metadata: Record<string, any>
  addedAt: string
  updatedAt: string
}

// Cart Product
export interface CartProduct {
  id: number
  name: string
  sku: string
  description?: string
  shortDescription?: string
  image?: string
  images: string[]
  category: string
  brand?: string
  weight?: number
  dimensions?: ProductDimensions
  isDigital: boolean
  isDownloadable: boolean
  stock: number
  isActive: boolean
  isFeatured: boolean
}

// Product Variant
export interface ProductVariant {
  id: number
  sku: string
  name: string
  attributes: Record<string, string>
  image?: string
  stock: number
  isActive: boolean
}

// Product Dimensions
export interface ProductDimensions {
  length: number
  width: number
  height: number
  unit: 'cm' | 'in' | 'mm'
}

// Applied Coupon
export interface AppliedCoupon {
  id: number
  code: string
  type: 'percentage' | 'fixed' | 'free_shipping'
  value: number
  description?: string
  appliedAt: string
  expiresAt?: string
}

// Shipping Method
export interface ShippingMethod {
  id: number
  name: string
  description?: string
  cost: number
  freeThreshold?: number
  estimatedDays: number
  isActive: boolean
}

// Billing Address
export interface BillingAddress {
  firstName: string
  lastName: string
  company?: string
  address1: string
  address2?: string
  city: string
  state: string
  postalCode: string
  country: string
  phone?: string
}

// Shipping Address
export interface ShippingAddress {
  firstName: string
  lastName: string
  company?: string
  address1: string
  address2?: string
  city: string
  state: string
  postalCode: string
  country: string
  phone?: string
  instructions?: string
}

// Cart Summary
export interface CartSummary {
  itemCount: number
  uniqueItems: number
  subtotal: number
  taxAmount: number
  shippingAmount: number
  discountAmount: number
  totalAmount: number
  currency: string
  weight: number
  dimensions?: ProductDimensions
  estimatedDelivery?: string
  freeShippingThreshold?: number
  freeShippingRemaining?: number
}

// Cart Filters
export interface CartFilters {
  inStock?: boolean
  category?: string
  brand?: string
  priceRange?: {
    min: number
    max: number
  }
}

// Cart Search Parameters
export interface CartSearchParams {
  query?: string
  filters?: CartFilters
  sortBy?: CartSortBy
  sortOrder?: 'asc' | 'desc'
}

// Cart Sort Options
export type CartSortBy = 
  | 'addedAt'
  | 'name'
  | 'price'
  | 'quantity'
  | 'total'

// Cart List Response
export interface CartListResponse {
  items: CartItem[]
  summary: CartSummary
  recommendations: CartRecommendation[]
  crossSells: CartCrossSell[]
}

// Cart Recommendation
export interface CartRecommendation {
  productId: number
  product: CartProduct
  reason: 'frequently_bought_together' | 'similar_products' | 'trending' | 'personalized'
  confidence: number
  discount?: number
}

// Cart Cross Sell
export interface CartCrossSell {
  productId: number
  product: CartProduct
  discount?: number
  message?: string
}

// Form Types
export interface AddToCartRequest {
  productId: number
  variantId?: number
  quantity: number
  notes?: string
  metadata?: Record<string, any>
}

export interface UpdateCartItemRequest {
  itemId: number
  quantity: number
  notes?: string
  metadata?: Record<string, any>
}

export interface RemoveFromCartRequest {
  itemId: number
}

export interface ApplyCouponRequest {
  code: string
}

export interface RemoveCouponRequest {
  couponId: number
}

export interface SetShippingMethodRequest {
  methodId: number
}

export interface SetAddressRequest {
  type: 'billing' | 'shipping'
  address: BillingAddress | ShippingAddress
}

// Cart State
export interface CartState {
  cart: Cart | null
  items: CartItem[]
  summary: CartSummary | null
  loading: boolean
  error: string | null
  filters: CartFilters
  searchQuery: string
  sortBy: CartSortBy
  sortOrder: 'asc' | 'desc'
  recommendations: CartRecommendation[]
  crossSells: CartCrossSell[]
  shippingMethods: ShippingMethod[]
  selectedShippingMethod?: ShippingMethod
  billingAddress?: BillingAddress
  shippingAddress?: ShippingAddress
}

// Cart Actions
export interface CartActions {
  fetchCart: () => Promise<void>
  addToCart: (item: AddToCartRequest) => Promise<void>
  updateCartItem: (itemId: number, data: UpdateCartItemRequest) => Promise<void>
  removeFromCart: (itemId: number) => Promise<void>
  clearCart: () => Promise<void>
  applyCoupon: (code: string) => Promise<void>
  removeCoupon: (couponId: number) => Promise<void>
  setShippingMethod: (methodId: number) => Promise<void>
  setBillingAddress: (address: BillingAddress) => Promise<void>
  setShippingAddress: (address: ShippingAddress) => Promise<void>
  setFilters: (filters: CartFilters) => void
  setSearchQuery: (query: string) => void
  setSortBy: (sortBy: CartSortBy) => void
  setSortOrder: (order: 'asc' | 'desc') => void
  clearFilters: () => void
  resetState: () => void
}

// Cart Persistence
export interface CartPersistence {
  saveToLocalStorage: () => void
  loadFromLocalStorage: () => void
  clearLocalStorage: () => void
  syncWithServer: () => Promise<void>
  mergeCarts: (localCart: Cart, serverCart: Cart) => Cart
}

// Cart Validation
export interface CartValidation {
  validateItem: (item: CartItem) => ValidationResult
  validateCart: (cart: Cart) => ValidationResult
  checkStock: (item: CartItem) => Promise<ValidationResult>
  checkPricing: (cart: Cart) => Promise<ValidationResult>
  checkShipping: (cart: Cart, address: ShippingAddress) => Promise<ValidationResult>
}

// Validation Result
export interface ValidationResult {
  isValid: boolean
  errors: ValidationError[]
  warnings: ValidationWarning[]
}

// Validation Error
export interface ValidationError {
  field: string
  message: string
  code: string
  severity: 'error' | 'warning'
}

// Validation Warning
export interface ValidationWarning {
  field: string
  message: string
  code: string
}

// Cart Analytics
export interface CartAnalytics {
  addToCartEvents: AddToCartEvent[]
  removeFromCartEvents: RemoveFromCartEvent[]
  cartAbandonmentEvents: CartAbandonmentEvent[]
  conversionEvents: ConversionEvent[]
}

// Add to Cart Event
export interface AddToCartEvent {
  productId: number
  variantId?: number
  quantity: number
  price: number
  timestamp: string
  sessionId: string
  userId?: number
  source: 'product_page' | 'search' | 'recommendation' | 'cross_sell'
}

// Remove from Cart Event
export interface RemoveFromCartEvent {
  productId: number
  variantId?: number
  quantity: number
  price: number
  timestamp: string
  sessionId: string
  userId?: number
  reason: 'user_action' | 'stock_unavailable' | 'price_changed' | 'product_unavailable'
}

// Cart Abandonment Event
export interface CartAbandonmentEvent {
  cartId: number
  userId?: number
  sessionId: string
  itemCount: number
  totalValue: number
  abandonedAt: string
  lastActivity: string
  recoveryAttempts: number
}

// Conversion Event
export interface ConversionEvent {
  cartId: number
  orderId: number
  userId?: number
  sessionId: string
  itemCount: number
  totalValue: number
  conversionTime: number
  timestamp: string
}

// Cart Recovery
export interface CartRecovery {
  cartId: number
  userId?: number
  sessionId: string
  email?: string
  phone?: string
  recoveryToken: string
  expiresAt: string
  attempts: number
  lastAttempt?: string
  recovered: boolean
  recoveredAt?: string
}

// Cart Export
export interface CartExportRequest {
  format: 'csv' | 'xlsx' | 'json'
  filters?: CartFilters
  fields?: string[]
  dateRange?: {
    from: string
    to: string
  }
}

export interface CartExportResponse {
  downloadUrl: string
  expiresAt: string
  fileSize: number
}
