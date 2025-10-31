// Checkout Types
// Comprehensive type definitions for the checkout process

import { User, Product, CartItem, ShippingAddress, BillingAddress, PaymentMethod, ShippingMethod } from './ecommerce.types'

// ============================================================================
// CHECKOUT PROCESS TYPES
// ============================================================================

export interface CheckoutStep {
  id: string
  title: string
  description?: string
  isCompleted: boolean
  isActive: boolean
  isDisabled: boolean
  component: React.ComponentType<any>
  validation?: () => boolean | Promise<boolean>
  onNext?: () => void | Promise<void>
  onPrev?: () => void | Promise<void>
  onComplete?: () => void | Promise<void>
}

export interface CheckoutState {
  currentStep: number
  steps: CheckoutStep[]
  isCompleted: boolean
  isLoading: boolean
  error: string | null
  data: CheckoutData
  validation: CheckoutValidation
}

export interface CheckoutData {
  user?: User
  items: CartItem[]
  shippingAddress?: ShippingAddress
  billingAddress?: BillingAddress
  paymentMethod?: PaymentMethod
  shippingMethod?: ShippingMethod
  appliedCoupons: AppliedCoupon[]
  notes?: string
  metadata: Record<string, any>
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

export interface CheckoutValidation {
  isValid: boolean
  errors: ValidationError[]
  warnings: ValidationWarning[]
  stepValidations: Record<string, boolean>
}

export interface ValidationError {
  field: string
  message: string
  code: string
  severity: 'error' | 'warning'
}

export interface ValidationWarning {
  field: string
  message: string
  code: string
}

// ============================================================================
// CHECKOUT SUMMARY TYPES
// ============================================================================

export interface CheckoutSummary {
  items: CheckoutItem[]
  subtotal: number
  taxAmount: number
  shippingAmount: number
  discountAmount: number
  totalAmount: number
  currency: string
  weight: number
  itemCount: number
  uniqueItems: number
  estimatedDelivery?: string
  freeShippingThreshold?: number
  freeShippingRemaining?: number
}

export interface CheckoutItem {
  id: number
  product: Product
  variant?: ProductVariant
  quantity: number
  unitPrice: number
  totalPrice: number
  discountAmount: number
  taxAmount: number
  weight?: number
  isAvailable: boolean
  availabilityMessage?: string
}

export interface ProductVariant {
  id: number
  sku: string
  name: string
  attributes: Record<string, string>
  image?: string
  stock: number
  isActive: boolean
}

// ============================================================================
// PAYMENT TYPES
// ============================================================================

export interface PaymentIntent {
  id: string
  amount: number
  currency: string
  status: PaymentIntentStatus
  clientSecret: string
  paymentMethodId?: string
  metadata: Record<string, any>
  createdAt: string
  updatedAt: string
}

export type PaymentIntentStatus = 
  | 'requires_payment_method'
  | 'requires_confirmation'
  | 'requires_action'
  | 'processing'
  | 'succeeded'
  | 'canceled'

export interface PaymentMethodData {
  type: 'card' | 'bank' | 'paypal' | 'apple_pay' | 'google_pay'
  card?: CardData
  bank?: BankData
  paypal?: PayPalData
  applePay?: ApplePayData
  googlePay?: GooglePayData
}

export interface CardData {
  number: string
  expiryMonth: number
  expiryYear: number
  cvc: string
  name: string
  brand?: string
}

export interface BankData {
  accountNumber: string
  routingNumber: string
  accountType: 'checking' | 'savings'
  name: string
}

export interface PayPalData {
  email: string
  payerId: string
}

export interface ApplePayData {
  paymentToken: string
  billingContact: ContactInfo
  shippingContact: ContactInfo
}

export interface GooglePayData {
  paymentToken: string
  billingAddress: AddressInfo
  shippingAddress: AddressInfo
}

export interface ContactInfo {
  firstName: string
  lastName: string
  phone?: string
  email?: string
  address: AddressInfo
}

export interface AddressInfo {
  line1: string
  line2?: string
  city: string
  state: string
  postalCode: string
  country: string
}

// ============================================================================
// SHIPPING TYPES
// ============================================================================

export interface ShippingOption {
  id: number
  name: string
  description?: string
  cost: number
  freeThreshold?: number
  estimatedDays: number
  isActive: boolean
  restrictions?: ShippingRestriction[]
  zones?: ShippingZone[]
}

export interface ShippingRestriction {
  type: 'weight' | 'dimensions' | 'product_type' | 'location'
  value: any
  operator: 'equals' | 'greater_than' | 'less_than' | 'contains' | 'in'
}

export interface ShippingZone {
  id: number
  name: string
  countries: string[]
  states?: string[]
  cities?: string[]
  postalCodes?: string[]
  cost: number
  freeThreshold?: number
  estimatedDays: number
}

export interface ShippingCalculation {
  method: ShippingOption
  cost: number
  estimatedDays: number
  restrictions: ShippingRestriction[]
  isAvailable: boolean
  availabilityMessage?: string
}

// ============================================================================
// TAX TYPES
// ============================================================================

export interface TaxCalculation {
  rate: number
  amount: number
  type: 'sales' | 'vat' | 'gst' | 'hst'
  jurisdiction: string
  description?: string
  isInclusive: boolean
}

export interface TaxSettings {
  enabled: boolean
  inclusive: boolean
  rates: TaxRate[]
  exemptions: TaxExemption[]
  rules: TaxRule[]
}

export interface TaxRate {
  id: number
  name: string
  rate: number
  type: 'percentage' | 'fixed'
  jurisdiction: string
  isActive: boolean
  conditions: TaxCondition[]
}

export interface TaxExemption {
  id: number
  name: string
  type: 'product' | 'category' | 'user' | 'location'
  value: any
  isActive: boolean
}

export interface TaxRule {
  id: number
  name: string
  priority: number
  conditions: TaxCondition[]
  actions: TaxAction[]
  isActive: boolean
}

export interface TaxCondition {
  type: 'location' | 'product' | 'category' | 'user' | 'amount'
  field: string
  operator: 'equals' | 'not_equals' | 'in' | 'not_in' | 'greater_than' | 'less_than'
  value: any
}

export interface TaxAction {
  type: 'apply_rate' | 'exempt' | 'override_rate'
  value: any
  description?: string
}

// ============================================================================
// COUPON TYPES
// ============================================================================

export interface CouponValidation {
  isValid: boolean
  coupon?: Coupon
  discountAmount: number
  message?: string
  errors: string[]
}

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

// ============================================================================
// CHECKOUT FORM TYPES
// ============================================================================

export interface CheckoutFormData {
  // Personal Information
  email: string
  phone?: string
  
  // Shipping Address
  shippingAddress: ShippingAddressForm
  
  // Billing Address
  billingAddress: BillingAddressForm
  sameAsShipping: boolean
  
  // Payment
  paymentMethod: PaymentMethodForm
  
  // Shipping
  shippingMethod: ShippingMethodForm
  
  // Additional
  notes?: string
  acceptTerms: boolean
  acceptMarketing?: boolean
}

export interface ShippingAddressForm {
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

export interface BillingAddressForm {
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

export interface PaymentMethodForm {
  type: 'card' | 'bank' | 'paypal' | 'apple_pay' | 'google_pay'
  card?: CardFormData
  bank?: BankFormData
  paypal?: PayPalFormData
  applePay?: ApplePayFormData
  googlePay?: GooglePayFormData
}

export interface CardFormData {
  number: string
  expiryMonth: number
  expiryYear: number
  cvc: string
  name: string
  saveForFuture: boolean
}

export interface BankFormData {
  accountNumber: string
  routingNumber: string
  accountType: 'checking' | 'savings'
  name: string
  saveForFuture: boolean
}

export interface PayPalFormData {
  email: string
  saveForFuture: boolean
}

export interface ApplePayFormData {
  saveForFuture: boolean
}

export interface GooglePayFormData {
  saveForFuture: boolean
}

export interface ShippingMethodForm {
  methodId: number
  estimatedDays: number
  cost: number
}

// ============================================================================
// CHECKOUT ACTIONS TYPES
// ============================================================================

export interface CheckoutActions {
  // Step Management
  nextStep: () => void
  prevStep: () => void
  goToStep: (step: number) => void
  completeCheckout: () => Promise<void>
  
  // Data Management
  updateShippingAddress: (address: ShippingAddress) => void
  updateBillingAddress: (address: BillingAddress) => void
  updatePaymentMethod: (method: PaymentMethod) => void
  updateShippingMethod: (method: ShippingMethod) => void
  applyCoupon: (code: string) => Promise<CouponValidation>
  removeCoupon: (couponId: number) => void
  
  // Validation
  validateStep: (step: number) => Promise<boolean>
  validateAllSteps: () => Promise<boolean>
  
  // State Management
  resetCheckout: () => void
  clearError: () => void
}

// ============================================================================
// CHECKOUT HOOK TYPES
// ============================================================================

export interface UseCheckoutReturn {
  state: CheckoutState
  actions: CheckoutActions
  summary: CheckoutSummary
  validation: CheckoutValidation
  isLoading: boolean
  error: string | null
}

// ============================================================================
// CHECKOUT COMPONENT PROPS
// ============================================================================

export interface CheckoutStepProps {
  data: CheckoutData
  onUpdate: (data: Partial<CheckoutData>) => void
  onNext: () => void
  onPrev: () => void
  isLoading: boolean
  error: string | null
}

export interface CheckoutSummaryProps {
  summary: CheckoutSummary
  items: CheckoutItem[]
  onRemoveItem: (itemId: number) => void
  onUpdateQuantity: (itemId: number, quantity: number) => void
}

export interface PaymentFormProps {
  paymentMethod: PaymentMethodForm
  onUpdate: (method: PaymentMethodForm) => void
  isLoading: boolean
  error: string | null
}

export interface AddressFormProps {
  address: ShippingAddressForm | BillingAddressForm
  onUpdate: (address: ShippingAddressForm | BillingAddressForm) => void
  isLoading: boolean
  error: string | null
}

// ============================================================================
// CHECKOUT ANALYTICS TYPES
// ============================================================================

export interface CheckoutAnalytics {
  stepCompletions: StepCompletionEvent[]
  formAbandonments: FormAbandonmentEvent[]
  paymentAttempts: PaymentAttemptEvent[]
  checkoutCompletions: CheckoutCompletionEvent[]
}

export interface StepCompletionEvent {
  stepId: string
  stepName: string
  completionTime: number
  timestamp: string
  userId?: number
  sessionId: string
}

export interface FormAbandonmentEvent {
  stepId: string
  formData: Partial<CheckoutFormData>
  abandonmentReason: string
  timestamp: string
  userId?: number
  sessionId: string
}

export interface PaymentAttemptEvent {
  paymentMethod: string
  amount: number
  currency: string
  success: boolean
  errorMessage?: string
  timestamp: string
  userId?: number
  sessionId: string
}

export interface CheckoutCompletionEvent {
  orderId: number
  totalAmount: number
  currency: string
  itemCount: number
  completionTime: number
  timestamp: string
  userId?: number
  sessionId: string
}
