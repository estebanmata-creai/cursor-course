// Order Types
// Comprehensive type definitions for the Orders feature

// Base Order Interface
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

// Order User
export interface OrderUser {
  id: number
  email: string
  firstName: string
  lastName: string
  phone?: string
  company?: string
}

// Order Item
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

// Order Product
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

// Product Variant
export interface ProductVariant {
  id: number
  sku: string
  name: string
  attributes: Record<string, string>
  image?: string
}

// Product Dimensions
export interface ProductDimensions {
  length: number
  width: number
  height: number
  unit: 'cm' | 'in' | 'mm'
}

// Order Status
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

// Order Status History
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

// Order Payment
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
  paymentId: number
  amount: number
  reason: string
  status: 'pending' | 'completed' | 'failed'
  transactionId?: string
  gatewayResponse?: Record<string, any>
  createdAt: string
  processedAt?: string
}

// Order Shipping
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

// Shipping Status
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

// Shipping Package
export interface ShippingPackage {
  id: number
  trackingNumber: string
  weight: number
  dimensions: ProductDimensions
  items: number[]
  status: ShippingStatus
  events: ShippingEvent[]
}

// Shipping Event
export interface ShippingEvent {
  id: number
  status: ShippingStatus
  description: string
  location?: string
  timestamp: string
  metadata?: Record<string, any>
}

// Order Billing
export interface OrderBilling {
  id: number
  orderId: number
  address: BillingAddress
  taxId?: string
  companyName?: string
  createdAt: string
  updatedAt: string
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

// Order Timeline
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

// Order Filters
export interface OrderFilters {
  status?: OrderStatus[]
  paymentStatus?: PaymentStatus[]
  shippingStatus?: ShippingStatus[]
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

// Order Search Parameters
export interface OrderSearchParams {
  query?: string
  filters?: OrderFilters
  sortBy?: OrderSortBy
  sortOrder?: 'asc' | 'desc'
  page?: number
  limit?: number
}

// Order Sort Options
export type OrderSortBy = 
  | 'orderNumber'
  | 'createdAt'
  | 'updatedAt'
  | 'totalAmount'
  | 'status'
  | 'customerName'

// Order List Response
export interface OrderListResponse {
  orders: Order[]
  total: number
  page: number
  limit: number
  totalPages: number
  hasNext: boolean
  hasPrev: boolean
  summary: OrderSummary
}

// Order Summary
export interface OrderSummary {
  totalOrders: number
  totalRevenue: number
  averageOrderValue: number
  statusCounts: Record<OrderStatus, number>
  paymentStatusCounts: Record<PaymentStatus, number>
  shippingStatusCounts: Record<ShippingStatus, number>
}

// Form Types
export interface CreateOrderRequest {
  userId: number
  items: CreateOrderItemRequest[]
  shippingAddress: ShippingAddress
  billingAddress: BillingAddress
  paymentMethodId: number
  shippingMethodId: number
  notes?: string
  tags?: string[]
  metadata?: Record<string, any>
}

export interface CreateOrderItemRequest {
  productId: number
  variantId?: number
  quantity: number
  unitPrice: number
  notes?: string
  metadata?: Record<string, any>
}

export interface UpdateOrderRequest {
  status?: OrderStatus
  notes?: string
  internalNotes?: string
  tags?: string[]
  metadata?: Record<string, any>
}

export interface CancelOrderRequest {
  reason: string
  refundAmount?: number
  notes?: string
}

// Order State
export interface OrdersState {
  items: Order[]
  currentOrder: Order | null
  loading: boolean
  error: string | null
  filters: OrderFilters
  searchQuery: string
  sortBy: OrderSortBy
  sortOrder: 'asc' | 'desc'
  pagination: {
    page: number
    limit: number
    total: number
    totalPages: number
  }
  summary: OrderSummary | null
}

// Order Actions
export interface OrderActions {
  fetchOrders: (params?: OrderSearchParams) => Promise<void>
  fetchOrderById: (id: number) => Promise<void>
  createOrder: (order: CreateOrderRequest) => Promise<void>
  updateOrder: (id: number, order: UpdateOrderRequest) => Promise<void>
  cancelOrder: (id: number, data: CancelOrderRequest) => Promise<void>
  setFilters: (filters: OrderFilters) => void
  setSearchQuery: (query: string) => void
  setSortBy: (sortBy: OrderSortBy) => void
  setSortOrder: (order: 'asc' | 'desc') => void
  setPage: (page: number) => void
  setLimit: (limit: number) => void
  clearFilters: () => void
  resetState: () => void
}

// Order Analytics
export interface OrderAnalytics {
  totalOrders: number
  totalRevenue: number
  averageOrderValue: number
  conversionRate: number
  topProducts: Array<{
    productId: number
    productName: string
    quantity: number
    revenue: number
  }>
  statusDistribution: Record<OrderStatus, number>
  monthlyTrends: Array<{
    month: string
    orders: number
    revenue: number
  }>
}

// Order Export
export interface OrderExportRequest {
  format: 'csv' | 'xlsx' | 'pdf'
  filters?: OrderFilters
  fields?: string[]
  dateRange?: {
    from: string
    to: string
  }
}

export interface OrderExportResponse {
  downloadUrl: string
  expiresAt: string
  fileSize: number
}
