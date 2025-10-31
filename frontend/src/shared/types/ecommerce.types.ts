// E-commerce Core Types
// Comprehensive TypeScript type definitions for the e-commerce platform

// ============================================================================
// CORE ENTITIES
// ============================================================================

// User Types
export interface User {
  id: number
  email: string
  firstName: string
  lastName: string
  displayName?: string
  avatar?: string
  phone?: string
  dateOfBirth?: string
  gender?: 'male' | 'female' | 'other' | 'prefer_not_to_say'
  role: UserRole
  permissions: Permission[]
  isActive: boolean
  isEmailVerified: boolean
  isPhoneVerified: boolean
  lastLoginAt?: string
  preferences: UserPreferences
  addresses: UserAddress[]
  paymentMethods: PaymentMethod[]
  socialAccounts: SocialAccount[]
  createdAt: string
  updatedAt: string
}

export type UserRole = 'customer' | 'admin' | 'moderator' | 'vendor' | 'support'

export interface Permission {
  id: number
  name: string
  resource: string
  action: string
  conditions?: Record<string, any>
  description?: string
}

export interface UserPreferences {
  language: string
  currency: string
  timezone: string
  dateFormat: string
  timeFormat: '12h' | '24h'
  theme: 'light' | 'dark' | 'auto'
  notifications: NotificationPreferences
  privacy: PrivacySettings
  marketing: MarketingPreferences
}

export interface NotificationPreferences {
  email: {
    orderUpdates: boolean
    promotions: boolean
    newsletters: boolean
    security: boolean
    marketing: boolean
  }
  push: {
    orderUpdates: boolean
    promotions: boolean
    security: boolean
  }
  sms: {
    orderUpdates: boolean
    security: boolean
    marketing: boolean
  }
}

export interface PrivacySettings {
  profileVisibility: 'public' | 'private' | 'friends'
  showEmail: boolean
  showPhone: boolean
  showAddress: boolean
  allowDataSharing: boolean
  allowAnalytics: boolean
}

export interface MarketingPreferences {
  emailMarketing: boolean
  smsMarketing: boolean
  pushMarketing: boolean
  personalizedAds: boolean
  thirdPartySharing: boolean
}

export interface UserAddress {
  id: number
  userId: number
  type: 'shipping' | 'billing' | 'both'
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
  isDefault: boolean
  isActive: boolean
  instructions?: string
  createdAt: string
  updatedAt: string
}

export interface PaymentMethod {
  id: number
  userId: number
  type: 'card' | 'bank' | 'paypal' | 'apple_pay' | 'google_pay'
  provider: string
  last4?: string
  brand?: string
  expiryMonth?: number
  expiryYear?: number
  isDefault: boolean
  isActive: boolean
  createdAt: string
  updatedAt: string
}

export interface SocialAccount {
  id: number
  userId: number
  provider: 'google' | 'facebook' | 'twitter' | 'github' | 'apple'
  providerId: string
  email?: string
  name?: string
  avatar?: string
  isActive: boolean
  createdAt: string
  updatedAt: string
}

// ============================================================================
// PRODUCT TYPES
// ============================================================================

export interface Product {
  id: number
  name: string
  description: string
  shortDescription?: string
  price: number
  originalPrice?: number
  discount?: number
  discountPercentage?: number
  category: ProductCategory
  subcategory?: ProductSubcategory
  brand?: ProductBrand
  sku: string
  barcode?: string
  stock: number
  minStock?: number
  maxStock?: number
  weight?: number
  dimensions?: ProductDimensions
  images: ProductImage[]
  specifications: ProductSpecification[]
  attributes: ProductAttribute[]
  variants?: ProductVariant[]
  rating: ProductRating
  reviews: ProductReview[]
  tags: string[]
  isActive: boolean
  isFeatured: boolean
  isDigital: boolean
  isDownloadable: boolean
  downloadLimit?: number
  downloadExpiry?: number
  warranty?: ProductWarranty
  shipping?: ProductShipping
  seo: ProductSEO
  createdAt: string
  updatedAt: string
  publishedAt?: string
}

export interface ProductCategory {
  id: number
  name: string
  slug: string
  description?: string
  image?: string
  icon?: string
  parentId?: number
  level: number
  path: string
  isActive: boolean
  sortOrder: number
  seo: CategorySEO
  createdAt: string
  updatedAt: string
}

export interface ProductSubcategory {
  id: number
  name: string
  slug: string
  description?: string
  categoryId: number
  isActive: boolean
  sortOrder: number
  createdAt: string
  updatedAt: string
}

export interface ProductBrand {
  id: number
  name: string
  slug: string
  description?: string
  logo?: string
  website?: string
  isActive: boolean
  sortOrder: number
  createdAt: string
  updatedAt: string
}

export interface ProductImage {
  id: number
  productId: number
  url: string
  alt: string
  title?: string
  caption?: string
  isPrimary: boolean
  order: number
  size: number
  width: number
  height: number
  format: string
  createdAt: string
}

export interface ProductDimensions {
  length: number
  width: number
  height: number
  unit: 'cm' | 'in' | 'mm'
}

export interface ProductSpecification {
  id: number
  name: string
  value: string
  unit?: string
  type: 'text' | 'number' | 'boolean' | 'date'
  group?: string
  isRequired: boolean
  sortOrder: number
}

export interface ProductAttribute {
  id: number
  name: string
  value: string
  type: 'color' | 'size' | 'material' | 'style' | 'custom'
  isVariant: boolean
  sortOrder: number
}

export interface ProductVariant {
  id: number
  productId: number
  sku: string
  name: string
  price: number
  originalPrice?: number
  stock: number
  attributes: Record<string, string>
  images: ProductImage[]
  isActive: boolean
  createdAt: string
  updatedAt: string
}

export interface ProductRating {
  average: number
  count: number
  distribution: {
    5: number
    4: number
    3: number
    2: number
    1: number
  }
}

export interface ProductReview {
  id: number
  productId: number
  userId: number
  userName: string
  userAvatar?: string
  rating: number
  title: string
  comment: string
  isVerified: boolean
  isHelpful: number
  isNotHelpful: number
  images?: string[]
  createdAt: string
  updatedAt: string
}

export interface ProductWarranty {
  type: 'manufacturer' | 'seller' | 'extended'
  duration: number
  unit: 'days' | 'months' | 'years'
  description?: string
  terms?: string
}

export interface ProductShipping {
  weight: number
  dimensions: ProductDimensions
  freeShipping: boolean
  shippingClass?: string
  handlingTime: number
  restrictions?: string[]
}

export interface ProductSEO {
  title?: string
  description?: string
  keywords?: string[]
  canonicalUrl?: string
  ogImage?: string
}

export interface CategorySEO {
  title?: string
  description?: string
  keywords?: string[]
  canonicalUrl?: string
}

// ============================================================================
// CART TYPES
// ============================================================================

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

export interface AppliedCoupon {
  id: number
  code: string
  type: 'percentage' | 'fixed' | 'free_shipping'
  value: number
  description?: string
  appliedAt: string
  expiresAt?: string
}

export interface ShippingMethod {
  id: number
  name: string
  description?: string
  cost: number
  freeThreshold?: number
  estimatedDays: number
  isActive: boolean
}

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

// ============================================================================
// ORDER TYPES
// ============================================================================

export interface Order {
  id: number
  orderNumber: string
  userId: number
  user: OrderUser
  items: OrderItem[]
  status: OrderStatus
  statusHistory: OrderStatusHistory[]
  subtotal: number
  taxAmount: number
  shippingAmount: number
  discountAmount: number
  totalAmount: number
  currency: string
  payment: OrderPayment
  shipping: OrderShipping
  billing: OrderBilling
  notes?: string
  internalNotes?: string
  tags: string[]
  metadata: Record<string, any>
  timeline: OrderTimeline[]
  createdAt: string
  updatedAt: string
  completedAt?: string
  cancelledAt?: string
}

export interface OrderUser {
  id: number
  email: string
  firstName: string
  lastName: string
  phone?: string
  company?: string
}

export interface OrderItem {
  id: number
  orderId: number
  productId: number
  product: OrderProduct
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
  createdAt: string
  updatedAt: string
}

export interface OrderProduct {
  id: number
  name: string
  sku: string
  description?: string
  image?: string
  category: string
  brand?: string
  weight?: number
  dimensions?: ProductDimensions
  isDigital: boolean
  isDownloadable: boolean
}

export type OrderStatus = 
  | 'pending'
  | 'confirmed'
  | 'processing'
  | 'shipped'
  | 'delivered'
  | 'cancelled'
  | 'refunded'
  | 'partially_refunded'
  | 'failed'
  | 'on_hold'

export interface OrderStatusHistory {
  id: number
  orderId: number
  status: OrderStatus
  previousStatus?: OrderStatus
  reason?: string
  notes?: string
  userId?: number
  userName?: string
  timestamp: string
  metadata?: Record<string, any>
}

export interface OrderPayment {
  id: number
  orderId: number
  method: PaymentMethod
  status: PaymentStatus
  amount: number
  currency: string
  transactionId?: string
  gatewayResponse?: Record<string, any>
  refunds: PaymentRefund[]
  createdAt: string
  updatedAt: string
}

export type PaymentStatus = 
  | 'pending'
  | 'processing'
  | 'completed'
  | 'failed'
  | 'cancelled'
  | 'refunded'
  | 'partially_refunded'

export interface PaymentRefund {
  id: number
  paymentId: number
  amount: number
  reason: string
  status: 'pending' | 'completed' | 'failed'
  transactionId?: string
  gatewayResponse?: Record<string, any>
  createdAt: string
  processedAt?: string
}

export interface OrderShipping {
  id: number
  orderId: number
  method: ShippingMethod
  status: ShippingStatus
  trackingNumber?: string
  trackingUrl?: string
  carrier?: string
  service?: string
  estimatedDelivery?: string
  actualDelivery?: string
  address: ShippingAddress
  packages: ShippingPackage[]
  createdAt: string
  updatedAt: string
}

export type ShippingStatus = 
  | 'pending'
  | 'preparing'
  | 'shipped'
  | 'in_transit'
  | 'out_for_delivery'
  | 'delivered'
  | 'failed_delivery'
  | 'returned'
  | 'cancelled'

export interface ShippingPackage {
  id: number
  trackingNumber: string
  weight: number
  dimensions: ProductDimensions
  items: number[]
  status: ShippingStatus
  events: ShippingEvent[]
}

export interface ShippingEvent {
  id: number
  status: ShippingStatus
  description: string
  location?: string
  timestamp: string
  metadata?: Record<string, any>
}

export interface OrderBilling {
  id: number
  orderId: number
  address: BillingAddress
  taxId?: string
  companyName?: string
  createdAt: string
  updatedAt: string
}

export interface OrderTimeline {
  id: number
  orderId: number
  type: 'status_change' | 'payment' | 'shipping' | 'note' | 'system'
  title: string
  description: string
  timestamp: string
  userId?: number
  userName?: string
  metadata?: Record<string, any>
}

// ============================================================================
// COUPON & DISCOUNT TYPES
// ============================================================================

export interface Coupon {
  id: number
  code: string
  name: string
  description?: string
  type: 'percentage' | 'fixed' | 'free_shipping'
  value: number
  minimumAmount?: number
  maximumDiscount?: number
  usageLimit?: number
  usageCount: number
  usageLimitPerUser?: number
  isActive: boolean
  startsAt: string
  expiresAt?: string
  applicableProducts?: number[]
  applicableCategories?: number[]
  applicableUsers?: number[]
  metadata: Record<string, any>
  createdAt: string
  updatedAt: string
}

export interface Discount {
  id: number
  name: string
  description?: string
  type: 'percentage' | 'fixed' | 'free_shipping'
  value: number
  conditions: DiscountCondition[]
  isActive: boolean
  startsAt: string
  expiresAt?: string
  usageLimit?: number
  usageCount: number
  metadata: Record<string, any>
  createdAt: string
  updatedAt: string
}

export interface DiscountCondition {
  type: 'minimum_amount' | 'minimum_quantity' | 'product_category' | 'user_segment' | 'time_based'
  value: any
  operator: 'equals' | 'greater_than' | 'less_than' | 'contains' | 'in'
}

// ============================================================================
// WISHLIST TYPES
// ============================================================================

export interface Wishlist {
  id: number
  userId: number
  name: string
  description?: string
  isPublic: boolean
  items: WishlistItem[]
  createdAt: string
  updatedAt: string
}

export interface WishlistItem {
  id: number
  wishlistId: number
  productId: number
  product: Product
  variantId?: number
  variant?: ProductVariant
  notes?: string
  priority: 'low' | 'medium' | 'high'
  addedAt: string
  updatedAt: string
}

// ============================================================================
// REVIEW & RATING TYPES
// ============================================================================

export interface Review {
  id: number
  productId: number
  userId: number
  user: ReviewUser
  orderId?: number
  rating: number
  title: string
  comment: string
  images: ReviewImage[]
  isVerified: boolean
  isHelpful: number
  isNotHelpful: number
  isApproved: boolean
  isFeatured: boolean
  response?: ReviewResponse
  metadata: Record<string, any>
  createdAt: string
  updatedAt: string
}

export interface ReviewUser {
  id: number
  firstName: string
  lastName: string
  avatar?: string
  isVerified: boolean
}

export interface ReviewImage {
  id: number
  reviewId: number
  url: string
  alt: string
  order: number
  createdAt: string
}

export interface ReviewResponse {
  id: number
  reviewId: number
  userId: number
  userName: string
  comment: string
  createdAt: string
  updatedAt: string
}

// ============================================================================
// SEARCH & FILTER TYPES
// ============================================================================

export interface SearchFilters {
  category?: string
  subcategory?: string
  brand?: string
  minPrice?: number
  maxPrice?: number
  rating?: number
  inStock?: boolean
  isFeatured?: boolean
  isDigital?: boolean
  tags?: string[]
  attributes?: Record<string, string[]>
  dateRange?: {
    from: string
    to: string
  }
}

export interface SearchParams {
  query?: string
  filters?: SearchFilters
  sortBy?: string
  sortOrder?: 'asc' | 'desc'
  page?: number
  limit?: number
  facets?: string[]
}

export interface SearchResult<T = any> {
  items: T[]
  total: number
  query: string
  filters: SearchFilters
  sortBy?: string
  sortOrder?: 'asc' | 'desc'
  facets?: SearchFacet[]
  suggestions?: string[]
  related?: string[]
}

export interface SearchFacet {
  name: string
  values: FacetValue[]
  type: 'single' | 'multiple' | 'range' | 'date'
}

export interface FacetValue {
  value: string
  label: string
  count: number
  selected?: boolean
}

// ============================================================================
// API RESPONSE TYPES
// ============================================================================

export interface ApiResponse<T = any> {
  success: boolean
  data: T
  message?: string
  errors?: ApiError[]
  meta?: ApiMeta
}

export interface ApiError {
  field?: string
  message: string
  code: string
  details?: Record<string, any>
}

export interface ApiMeta {
  pagination?: PaginationMeta
  filters?: Record<string, any>
  facets?: Record<string, any>
  total?: number
  page?: number
  limit?: number
  hasNext?: boolean
  hasPrev?: boolean
}

export interface PaginationMeta {
  page: number
  limit: number
  total: number
  totalPages: number
  hasNext: boolean
  hasPrev: boolean
  nextPage?: number
  prevPage?: number
  startIndex: number
  endIndex: number
}

// ============================================================================
// FORM TYPES
// ============================================================================

export interface LoginFormData {
  email: string
  password: string
  rememberMe: boolean
}

export interface RegisterFormData {
  email: string
  password: string
  confirmPassword: string
  firstName: string
  lastName: string
  phone: string
  dateOfBirth: string
  gender: 'male' | 'female' | 'other' | 'prefer_not_to_say'
  acceptTerms: boolean
  acceptMarketing: boolean
}

export interface ProfileFormData {
  firstName: string
  lastName: string
  displayName: string
  phone: string
  dateOfBirth: string
  gender: 'male' | 'female' | 'other' | 'prefer_not_to_say'
  avatar: string
}

export interface CheckoutFormData {
  shippingAddress: ShippingAddress
  billingAddress: BillingAddress
  paymentMethod: PaymentMethod
  shippingMethod: ShippingMethod
  notes?: string
  acceptTerms: boolean
}

// ============================================================================
// STATE MANAGEMENT TYPES
// ============================================================================

export interface AppState {
  auth: AuthState
  products: ProductsState
  cart: CartState
  orders: OrdersState
  wishlist: WishlistState
  ui: UIState
}

export interface AuthState {
  user: User | null
  isAuthenticated: boolean
  loading: boolean
  error: string | null
  token: string | null
  refreshToken: string | null
  expiresAt: number | null
  permissions: Permission[]
  preferences: UserPreferences | null
}

export interface ProductsState {
  items: Product[]
  currentProduct: Product | null
  categories: ProductCategory[]
  brands: ProductBrand[]
  loading: boolean
  error: string | null
  filters: SearchFilters
  searchQuery: string
  sortBy: string
  sortOrder: 'asc' | 'desc'
  pagination: PaginationMeta
  facets: Record<string, any>
}

export interface CartState {
  cart: Cart | null
  items: CartItem[]
  loading: boolean
  error: string | null
  shippingMethods: ShippingMethod[]
  selectedShippingMethod?: ShippingMethod
  billingAddress?: BillingAddress
  shippingAddress?: ShippingAddress
}

export interface OrdersState {
  items: Order[]
  currentOrder: Order | null
  loading: boolean
  error: string | null
  filters: Record<string, any>
  searchQuery: string
  sortBy: string
  sortOrder: 'asc' | 'desc'
  pagination: PaginationMeta
}

export interface WishlistState {
  wishlists: Wishlist[]
  currentWishlist: Wishlist | null
  loading: boolean
  error: string | null
}

export interface UIState {
  theme: 'light' | 'dark' | 'auto'
  language: string
  currency: string
  notifications: Notification[]
  modals: ModalState[]
  loading: boolean
  sidebarOpen: boolean
  mobileMenuOpen: boolean
}

export interface Notification {
  id: string
  type: 'success' | 'error' | 'warning' | 'info'
  title: string
  message: string
  description?: string
  duration?: number
  timestamp: string
  actions?: NotificationAction[]
  closable?: boolean
  persistent?: boolean
}

export interface NotificationAction {
  label: string
  action: () => void
  type?: 'primary' | 'secondary' | 'danger'
}

export interface ModalState {
  id: string
  isOpen: boolean
  component: React.ComponentType<any>
  props?: Record<string, any>
  onClose?: () => void
  onConfirm?: (data?: any) => void
  onCancel?: () => void
}

// ============================================================================
// UTILITY TYPES
// ============================================================================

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

// ============================================================================
// EVENT TYPES
// ============================================================================

export interface BaseEvent {
  id: string
  type: string
  timestamp: string
  source: string
  metadata?: Record<string, any>
}

export interface UserEvent extends BaseEvent {
  userId: number
  sessionId: string
  ipAddress?: string
  userAgent?: string
}

export interface SystemEvent extends BaseEvent {
  component: string
  level: 'debug' | 'info' | 'warn' | 'error'
  message: string
  stack?: string
}

export interface AnalyticsEvent {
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

// Note: Common types are already exported through shared/types/index.ts
// No need to re-export to avoid conflicts
