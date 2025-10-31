// Checkout Types
// Comprehensive type definitions for the Checkout feature

// Checkout Session
export interface CheckoutSession {
  id: string
  userId?: number
  sessionId: string
  cart: any // TODO: Define proper Cart type
  customer: CheckoutCustomer
  shipping: CheckoutShipping
  billing: CheckoutBilling
  payment: CheckoutPayment
  order: CheckoutOrder
  status: CheckoutStatus
  expiresAt: string
  createdAt: string
  updatedAt: string
}

// Checkout Customer
export interface CheckoutCustomer {
  id?: number
  email: string
  firstName: string
  lastName: string
  phone?: string
  company?: string
  isGuest: boolean
  marketingConsent: boolean
  termsAccepted: boolean
  privacyAccepted: boolean
}

// Checkout Shipping
export interface CheckoutShipping {
  method: ShippingMethod
  address: ShippingAddress
  options: ShippingOption[]
  selectedOption?: ShippingOption
  estimatedDelivery?: string
  trackingNumber?: string
  instructions?: string
}

// Checkout Billing
export interface CheckoutBilling {
  address: BillingAddress
  sameAsShipping: boolean
  taxId?: string
  companyName?: string
}

// Checkout Payment
export interface CheckoutPayment {
  method: PaymentMethod
  amount: number
  currency: string
  status: PaymentStatus
  transactionId?: string
  gatewayResponse?: Record<string, any>
  refunds: PaymentRefund[]
  createdAt: string
  updatedAt: string
}

// Checkout Order
export interface CheckoutOrder {
  id?: number
  orderNumber?: string
  items: CheckoutOrderItem[]
  subtotal: number
  taxAmount: number
  shippingAmount: number
  discountAmount: number
  totalAmount: number
  currency: string
  notes?: string
  tags: string[]
  metadata: Record<string, any>
}

// Checkout Order Item
export interface CheckoutOrderItem {
  productId: number
  variantId?: number
  quantity: number
  unitPrice: number
  totalPrice: number
  discountAmount: number
  taxAmount: number
  weight?: number
  dimensions?: ProductDimensions
  notes?: string
  metadata: Record<string, any>
}

// Checkout Status
export type CheckoutStatus = 
  | 'pending'
  | 'shipping'
  | 'payment'
  | 'review'
  | 'processing'
  | 'completed'
  | 'cancelled'
  | 'expired'
  | 'failed'

// Shipping Method
export interface ShippingMethod {
  id: number
  name: string
  description?: string
  cost: number
  freeThreshold?: number
  estimatedDays: number
  isActive: boolean
  restrictions?: ShippingRestriction[]
}

// Shipping Option
export interface ShippingOption {
  id: string
  name: string
  description?: string
  cost: number
  estimatedDays: number
  restrictions?: ShippingRestriction[]
  isAvailable: boolean
  reason?: string
}

// Shipping Restriction
export interface ShippingRestriction {
  type: 'weight' | 'dimensions' | 'location' | 'product'
  operator: 'lt' | 'lte' | 'gt' | 'gte' | 'eq' | 'ne' | 'in' | 'nin'
  value: any
  message: string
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

// Payment Method
export interface PaymentMethod {
  id: number
  type: 'card' | 'bank' | 'paypal' | 'apple_pay' | 'google_pay' | 'stripe' | 'square'
  provider: string
  last4?: string
  brand?: string
  expiryMonth?: number
  expiryYear?: number
  isDefault: boolean
  isActive: boolean
}

// Payment Status
export type PaymentStatus = 
  | 'pending'
  | 'processing'
  | 'completed'
  | 'failed'
  | 'cancelled'
  | 'refunded'
  | 'partially_refunded'

// Payment Refund
export interface PaymentRefund {
  id: number
  amount: number
  reason: string
  status: 'pending' | 'completed' | 'failed'
  transactionId?: string
  gatewayResponse?: Record<string, any>
  createdAt: string
  processedAt?: string
}

// Product Dimensions
export interface ProductDimensions {
  length: number
  width: number
  height: number
  unit: 'cm' | 'in' | 'mm'
}

// Checkout Step
export interface CheckoutStep {
  id: string
  title: string
  description?: string
  status: 'pending' | 'current' | 'completed' | 'error'
  required: boolean
  optional: boolean
  disabled: boolean
  error?: string
  warning?: string
  data?: any
}

// Checkout Validation
export interface CheckoutValidation {
  isValid: boolean
  errors: CheckoutValidationError[]
  warnings: CheckoutValidationWarning[]
  step: string
  field?: string
}

// Checkout Validation Error
export interface CheckoutValidationError {
  field: string
  message: string
  code: string
  severity: 'error' | 'warning'
}

// Checkout Validation Warning
export interface CheckoutValidationWarning {
  field: string
  message: string
  code: string
}

// Checkout Summary
export interface CheckoutSummary {
  itemCount: number
  subtotal: number
  taxAmount: number
  shippingAmount: number
  discountAmount: number
  totalAmount: number
  currency: string
  weight: number
  estimatedDelivery?: string
  freeShippingThreshold?: number
  freeShippingRemaining?: number
}

// Checkout Coupon
export interface CheckoutCoupon {
  id: number
  code: string
  type: 'percentage' | 'fixed' | 'free_shipping'
  value: number
  description?: string
  minimumAmount?: number
  maximumDiscount?: number
  isActive: boolean
  expiresAt?: string
  usageLimit?: number
  usedCount: number
}

// Checkout Tax
export interface CheckoutTax {
  id: number
  name: string
  rate: number
  amount: number
  type: 'sales' | 'vat' | 'gst' | 'custom'
  isInclusive: boolean
  description?: string
}

// Checkout Discount
export interface CheckoutDiscount {
  id: number
  type: 'coupon' | 'promotion' | 'loyalty' | 'bulk'
  code?: string
  description: string
  amount: number
  percentage?: number
  minimumAmount?: number
  maximumDiscount?: number
  isActive: boolean
  expiresAt?: string
}

// Checkout Form Data
export interface CheckoutFormData {
  customer: CheckoutCustomerFormData
  shipping: CheckoutShippingFormData
  billing: CheckoutBillingFormData
  payment: CheckoutPaymentFormData
  order: CheckoutOrderFormData
}

// Checkout Customer Form Data
export interface CheckoutCustomerFormData {
  email: string
  firstName: string
  lastName: string
  phone: string
  company: string
  isGuest: boolean
  marketingConsent: boolean
  termsAccepted: boolean
  privacyAccepted: boolean
}

// Checkout Shipping Form Data
export interface CheckoutShippingFormData {
  methodId: number
  address: ShippingAddressFormData
  options: ShippingOptionFormData[]
  selectedOptionId?: string
  instructions: string
}

// Checkout Billing Form Data
export interface CheckoutBillingFormData {
  address: BillingAddressFormData
  sameAsShipping: boolean
  taxId: string
  companyName: string
}

// Checkout Payment Form Data
export interface CheckoutPaymentFormData {
  methodId: number
  amount: number
  currency: string
  notes: string
}

// Checkout Order Form Data
export interface CheckoutOrderFormData {
  notes: string
  tags: string[]
  metadata: Record<string, any>
}

// Shipping Address Form Data
export interface ShippingAddressFormData {
  firstName: string
  lastName: string
  company: string
  address1: string
  address2: string
  city: string
  state: string
  postalCode: string
  country: string
  phone: string
  instructions: string
}

// Billing Address Form Data
export interface BillingAddressFormData {
  firstName: string
  lastName: string
  company: string
  address1: string
  address2: string
  city: string
  state: string
  postalCode: string
  country: string
  phone: string
}

// Shipping Option Form Data
export interface ShippingOptionFormData {
  id: string
  name: string
  description: string
  cost: number
  estimatedDays: number
  isAvailable: boolean
  reason: string
}

// Checkout State
export interface CheckoutState {
  session: CheckoutSession | null
  steps: CheckoutStep[]
  currentStep: string
  summary: CheckoutSummary | null
  validation: CheckoutValidation | null
  loading: boolean
  error: string | null
  shippingMethods: ShippingMethod[]
  paymentMethods: PaymentMethod[]
  coupons: CheckoutCoupon[]
  taxes: CheckoutTax[]
  discounts: CheckoutDiscount[]
  formData: CheckoutFormData
}

// Checkout Actions
export interface CheckoutActions {
  initializeCheckout: (cartId: string) => Promise<void>
  updateCustomer: (customer: CheckoutCustomerFormData) => Promise<void>
  updateShipping: (shipping: CheckoutShippingFormData) => Promise<void>
  updateBilling: (billing: CheckoutBillingFormData) => Promise<void>
  updatePayment: (payment: CheckoutPaymentFormData) => Promise<void>
  updateOrder: (order: CheckoutOrderFormData) => Promise<void>
  validateStep: (step: string) => Promise<CheckoutValidation>
  proceedToNextStep: () => Promise<void>
  goToPreviousStep: () => Promise<void>
  goToStep: (stepId: string) => Promise<void>
  applyCoupon: (code: string) => Promise<void>
  removeCoupon: (couponId: number) => Promise<void>
  calculateShipping: (address: ShippingAddress) => Promise<void>
  calculateTax: (address: BillingAddress) => Promise<void>
  processPayment: () => Promise<void>
  completeCheckout: () => Promise<void>
  cancelCheckout: () => Promise<void>
  clearError: () => void
  resetState: () => void
}

// Checkout Analytics
export interface CheckoutAnalytics {
  sessionId: string
  userId?: number
  steps: CheckoutStepAnalytics[]
  events: CheckoutEvent[]
  metrics: CheckoutMetrics
  conversion: CheckoutConversion
}

// Checkout Step Analytics
export interface CheckoutStepAnalytics {
  stepId: string
  title: string
  status: CheckoutStatus
  timeSpent: number
  attempts: number
  errors: number
  warnings: number
  completedAt?: string
  abandonedAt?: string
}

// Checkout Event
export interface CheckoutEvent {
  type: string
  step: string
  timestamp: string
  data?: Record<string, any>
  userId?: number
  sessionId: string
}

// Checkout Metrics
export interface CheckoutMetrics {
  totalTime: number
  stepCount: number
  errorCount: number
  warningCount: number
  fieldErrors: Record<string, number>
  stepTimes: Record<string, number>
  conversionRate: number
  abandonmentRate: number
}

// Checkout Conversion
export interface CheckoutConversion {
  started: number
  completed: number
  abandoned: number
  failed: number
  rate: number
  averageTime: number
  averageSteps: number
  topAbandonmentStep: string
  topAbandonmentReason: string
}

// Checkout Export
export interface CheckoutExportRequest {
  format: 'csv' | 'xlsx' | 'json'
  filters?: CheckoutFilters
  fields?: string[]
  dateRange?: {
    from: string
    to: string
  }
}

export interface CheckoutExportResponse {
  downloadUrl: string
  expiresAt: string
  fileSize: number
}

// Checkout Filters
export interface CheckoutFilters {
  status?: CheckoutStatus[]
  dateRange?: {
    from: string
    to: string
  }
  amountRange?: {
    min: number
    max: number
  }
  customer?: string
  tags?: string[]
}

// Checkout Search Parameters
export interface CheckoutSearchParams {
  query?: string
  filters?: CheckoutFilters
  sortBy?: CheckoutSortBy
  sortOrder?: 'asc' | 'desc'
  page?: number
  limit?: number
}

// Checkout Sort Options
export type CheckoutSortBy = 
  | 'createdAt'
  | 'updatedAt'
  | 'totalAmount'
  | 'status'
  | 'customerName'

// Checkout List Response
export interface CheckoutListResponse {
  sessions: CheckoutSession[]
  total: number
  page: number
  limit: number
  totalPages: number
  hasNext: boolean
  hasPrev: boolean
  summary: CheckoutSummary
}
