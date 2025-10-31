// Analytics Types
// Comprehensive type definitions for analytics and reporting

// ============================================================================
// ANALYTICS EVENT TYPES
// ============================================================================

export interface AnalyticsEvent {
  id: string
  name: string
  properties: Record<string, any>
  timestamp: string
  userId?: number
  sessionId: string
  anonymousId?: string
  source: 'web' | 'mobile' | 'api'
  version: string
  metadata: Record<string, any>
}

export interface PageViewEvent extends AnalyticsEvent {
  name: 'page_view'
  properties: {
    page: string
    title: string
    url: string
    referrer?: string
    duration?: number
  }
}

export interface ProductViewEvent extends AnalyticsEvent {
  name: 'product_view'
  properties: {
    productId: number
    productName: string
    category: string
    brand?: string
    price: number
    currency: string
    variant?: string
  }
}

export interface AddToCartEvent extends AnalyticsEvent {
  name: 'add_to_cart'
  properties: {
    productId: number
    productName: string
    category: string
    brand?: string
    price: number
    currency: string
    quantity: number
    variant?: string
    source: 'product_page' | 'search' | 'recommendation' | 'cross_sell'
  }
}

export interface RemoveFromCartEvent extends AnalyticsEvent {
  name: 'remove_from_cart'
  properties: {
    productId: number
    productName: string
    category: string
    brand?: string
    price: number
    currency: string
    quantity: number
    variant?: string
    reason: 'user_action' | 'stock_unavailable' | 'price_changed' | 'product_unavailable'
  }
}

export interface CheckoutStartedEvent extends AnalyticsEvent {
  name: 'checkout_started'
  properties: {
    cartId: number
    itemCount: number
    totalValue: number
    currency: string
    step: number
  }
}

export interface CheckoutCompletedEvent extends AnalyticsEvent {
  name: 'checkout_completed'
  properties: {
    orderId: number
    orderNumber: string
    totalValue: number
    currency: string
    itemCount: number
    paymentMethod: string
    shippingMethod: string
    completionTime: number
  }
}

export interface OrderCompletedEvent extends AnalyticsEvent {
  name: 'order_completed'
  properties: {
    orderId: number
    orderNumber: string
    totalValue: number
    currency: string
    itemCount: number
    products: Array<{
      productId: number
      productName: string
      category: string
      brand?: string
      price: number
      quantity: number
    }>
  }
}

export interface SearchEvent extends AnalyticsEvent {
  name: 'search'
  properties: {
    query: string
    results: number
    filters: Record<string, any>
    sortBy?: string
    sortOrder?: 'asc' | 'desc'
  }
}

export interface FilterEvent extends AnalyticsEvent {
  name: 'filter'
  properties: {
    filterType: string
    filterValue: any
    results: number
    context: 'search' | 'category' | 'product_list'
  }
}

export interface WishlistEvent extends AnalyticsEvent {
  name: 'wishlist_action'
  properties: {
    action: 'add' | 'remove' | 'view'
    productId: number
    productName: string
    category: string
    brand?: string
    price: number
    currency: string
  }
}

export interface ReviewEvent extends AnalyticsEvent {
  name: 'review_action'
  properties: {
    action: 'create' | 'update' | 'delete' | 'helpful' | 'not_helpful'
    productId: number
    productName: string
    rating: number
    reviewId?: number
  }
}

// ============================================================================
// USER BEHAVIOR TYPES
// ============================================================================

export interface UserSession {
  id: string
  userId?: number
  anonymousId: string
  startTime: string
  endTime?: string
  duration?: number
  pageViews: number
  events: number
  source: 'web' | 'mobile' | 'api'
  device: DeviceInfo
  location: LocationInfo
  referrer?: string
  utm?: UTMParameters
  isActive: boolean
}

export interface DeviceInfo {
  type: 'desktop' | 'mobile' | 'tablet'
  os: string
  browser: string
  version: string
  screen: {
    width: number
    height: number
    resolution: string
  }
}

export interface LocationInfo {
  country: string
  region: string
  city: string
  timezone: string
  coordinates?: {
    latitude: number
    longitude: number
  }
}

export interface UTMParameters {
  source?: string
  medium?: string
  campaign?: string
  term?: string
  content?: string
}

export interface UserJourney {
  userId: number
  sessionId: string
  steps: JourneyStep[]
  startTime: string
  endTime?: string
  duration?: number
  conversion: boolean
  conversionValue?: number
  conversionCurrency?: string
}

export interface JourneyStep {
  step: number
  action: string
  page: string
  timestamp: string
  duration?: number
  properties: Record<string, any>
}

// ============================================================================
// CONVERSION TYPES
// ============================================================================

export interface ConversionFunnel {
  name: string
  steps: FunnelStep[]
  conversionRate: number
  dropOffRate: number
  totalUsers: number
  convertedUsers: number
  averageTime: number
}

export interface FunnelStep {
  name: string
  users: number
  conversionRate: number
  dropOffRate: number
  averageTime: number
  nextStep?: string
}

export interface ConversionGoal {
  id: string
  name: string
  type: 'purchase' | 'signup' | 'newsletter' | 'download' | 'custom'
  value?: number
  currency?: string
  conditions: ConversionCondition[]
  isActive: boolean
  createdAt: string
  updatedAt: string
}

export interface ConversionCondition {
  event: string
  properties: Record<string, any>
  operator: 'equals' | 'contains' | 'greater_than' | 'less_than' | 'in' | 'not_in'
}

// ============================================================================
// REVENUE ANALYTICS TYPES
// ============================================================================

export interface RevenueMetrics {
  totalRevenue: number
  averageOrderValue: number
  revenuePerUser: number
  conversionRate: number
  cartAbandonmentRate: number
  refundRate: number
  period: {
    start: string
    end: string
  }
  currency: string
}

export interface RevenueBreakdown {
  byProduct: ProductRevenue[]
  byCategory: CategoryRevenue[]
  byChannel: ChannelRevenue[]
  byTime: TimeRevenue[]
  byGeography: GeographyRevenue[]
}

export interface ProductRevenue {
  productId: number
  productName: string
  revenue: number
  orders: number
  averageOrderValue: number
  conversionRate: number
}

export interface CategoryRevenue {
  categoryId: number
  categoryName: string
  revenue: number
  orders: number
  averageOrderValue: number
  conversionRate: number
}

export interface ChannelRevenue {
  channel: string
  revenue: number
  orders: number
  averageOrderValue: number
  conversionRate: number
  traffic: number
}

export interface TimeRevenue {
  period: string
  revenue: number
  orders: number
  averageOrderValue: number
  conversionRate: number
}

export interface GeographyRevenue {
  country: string
  region?: string
  revenue: number
  orders: number
  averageOrderValue: number
  conversionRate: number
}

// ============================================================================
// PRODUCT ANALYTICS TYPES
// ============================================================================

export interface ProductAnalytics {
  productId: number
  productName: string
  views: number
  addToCarts: number
  purchases: number
  revenue: number
  conversionRate: number
  cartToPurchaseRate: number
  averageRating: number
  reviewCount: number
  returnRate: number
  period: {
    start: string
    end: string
  }
}

export interface ProductPerformance {
  productId: number
  productName: string
  metrics: {
    views: number
    addToCarts: number
    purchases: number
    revenue: number
    conversionRate: number
    cartToPurchaseRate: number
  }
  trends: {
    views: TrendData[]
    addToCarts: TrendData[]
    purchases: TrendData[]
    revenue: TrendData[]
  }
  competitors: CompetitorData[]
}

export interface TrendData {
  period: string
  value: number
  change: number
  changePercentage: number
}

export interface CompetitorData {
  name: string
  price: number
  rating: number
  reviewCount: number
  availability: boolean
  lastUpdated: string
}

// ============================================================================
// CUSTOMER ANALYTICS TYPES
// ============================================================================

export interface CustomerAnalytics {
  totalCustomers: number
  newCustomers: number
  returningCustomers: number
  activeCustomers: number
  churnedCustomers: number
  customerLifetimeValue: number
  averageOrderFrequency: number
  averageOrderValue: number
  retentionRate: number
  churnRate: number
  period: {
    start: string
    end: string
  }
}

export interface CustomerSegment {
  id: string
  name: string
  description: string
  criteria: SegmentCriteria[]
  customerCount: number
  revenue: number
  averageOrderValue: number
  conversionRate: number
  retentionRate: number
  isActive: boolean
  createdAt: string
  updatedAt: string
}

export interface SegmentCriteria {
  field: string
  operator: 'equals' | 'not_equals' | 'greater_than' | 'less_than' | 'contains' | 'in' | 'not_in'
  value: any
  weight?: number
}

export interface CustomerCohort {
  cohort: string
  customers: number
  retention: number[]
  revenue: number[]
  averageOrderValue: number[]
  conversionRate: number[]
}

// ============================================================================
// MARKETING ANALYTICS TYPES
// ============================================================================

export interface MarketingCampaign {
  id: string
  name: string
  type: 'email' | 'sms' | 'push' | 'social' | 'search' | 'display' | 'affiliate'
  status: 'draft' | 'scheduled' | 'active' | 'paused' | 'completed' | 'cancelled'
  startDate: string
  endDate?: string
  budget: number
  spent: number
  currency: string
  metrics: CampaignMetrics
  audience: CampaignAudience
  creative: CampaignCreative
  createdAt: string
  updatedAt: string
}

export interface CampaignMetrics {
  impressions: number
  clicks: number
  conversions: number
  revenue: number
  cost: number
  ctr: number
  conversionRate: number
  roas: number
  cpa: number
  cpc: number
  cpm: number
}

export interface CampaignAudience {
  size: number
  demographics: {
    age: Record<string, number>
    gender: Record<string, number>
    location: Record<string, number>
  }
  interests: string[]
  behaviors: string[]
  segments: string[]
}

export interface CampaignCreative {
  title: string
  description: string
  image?: string
  video?: string
  cta: string
  landingPage: string
  variants: CreativeVariant[]
}

export interface CreativeVariant {
  id: string
  title: string
  description: string
  image?: string
  video?: string
  cta: string
  performance: {
    impressions: number
    clicks: number
    conversions: number
    ctr: number
    conversionRate: number
  }
}

// ============================================================================
// REPORTING TYPES
// ============================================================================

export interface Report {
  id: string
  name: string
  description?: string
  type: 'dashboard' | 'analytics' | 'revenue' | 'product' | 'customer' | 'marketing' | 'custom'
  status: 'draft' | 'scheduled' | 'generated' | 'failed'
  schedule?: ReportSchedule
  filters: ReportFilters
  metrics: ReportMetric[]
  visualizations: ReportVisualization[]
  recipients: ReportRecipient[]
  createdAt: string
  updatedAt: string
  lastGenerated?: string
}

export interface ReportSchedule {
  frequency: 'daily' | 'weekly' | 'monthly' | 'quarterly' | 'yearly'
  time: string
  timezone: string
  isActive: boolean
}

export interface ReportFilters {
  dateRange: {
    start: string
    end: string
  }
  dimensions: string[]
  segments: string[]
  channels: string[]
  products: number[]
  categories: number[]
  custom: Record<string, any>
}

export interface ReportMetric {
  id: string
  name: string
  type: 'number' | 'percentage' | 'currency' | 'duration'
  value: number
  change: number
  changePercentage: number
  format: string
  description?: string
}

export interface ReportVisualization {
  id: string
  type: 'line' | 'bar' | 'pie' | 'table' | 'metric' | 'funnel' | 'cohort'
  title: string
  data: any[]
  config: Record<string, any>
  position: {
    x: number
    y: number
    width: number
    height: number
  }
}

export interface ReportRecipient {
  type: 'email' | 'webhook' | 'slack' | 'teams'
  address: string
  format: 'pdf' | 'excel' | 'csv' | 'json'
  isActive: boolean
}

// ============================================================================
// DASHBOARD TYPES
// ============================================================================

export interface Dashboard {
  id: string
  name: string
  description?: string
  type: 'overview' | 'revenue' | 'products' | 'customers' | 'marketing' | 'custom'
  widgets: DashboardWidget[]
  layout: DashboardLayout
  filters: DashboardFilters
  isPublic: boolean
  isDefault: boolean
  permissions: DashboardPermissions
  createdAt: string
  updatedAt: string
}

export interface DashboardWidget {
  id: string
  type: 'metric' | 'chart' | 'table' | 'funnel' | 'cohort' | 'map' | 'custom'
  title: string
  data: any
  config: Record<string, any>
  position: {
    x: number
    y: number
    width: number
    height: number
  }
  refreshInterval?: number
  isVisible: boolean
}

export interface DashboardLayout {
  columns: number
  rows: number
  gap: number
  padding: number
  responsive: boolean
}

export interface DashboardFilters {
  dateRange: {
    start: string
    end: string
  }
  segments: string[]
  channels: string[]
  products: number[]
  categories: number[]
  custom: Record<string, any>
}

export interface DashboardPermissions {
  view: string[]
  edit: string[]
  share: string[]
  admin: string[]
}

// ============================================================================
// ALERT TYPES
// ============================================================================

export interface Alert {
  id: string
  name: string
  description?: string
  type: 'metric' | 'anomaly' | 'threshold' | 'custom'
  condition: AlertCondition
  threshold: AlertThreshold
  notification: AlertNotification
  isActive: boolean
  lastTriggered?: string
  createdAt: string
  updatedAt: string
}

export interface AlertCondition {
  metric: string
  operator: 'equals' | 'not_equals' | 'greater_than' | 'less_than' | 'greater_than_or_equal' | 'less_than_or_equal'
  value: number
  timeWindow: number
  aggregation: 'sum' | 'avg' | 'min' | 'max' | 'count'
}

export interface AlertThreshold {
  value: number
  tolerance: number
  cooldown: number
}

export interface AlertNotification {
  channels: ('email' | 'sms' | 'push' | 'webhook' | 'slack')[]
  recipients: string[]
  template: string
  isEnabled: boolean
}

// ============================================================================
// EXPORT TYPES
// ============================================================================

export interface AnalyticsExport {
  format: 'csv' | 'excel' | 'json' | 'pdf'
  data: any[]
  filters: Record<string, any>
  dateRange: {
    start: string
    end: string
  }
  fields: string[]
  isScheduled: boolean
  schedule?: {
    frequency: 'daily' | 'weekly' | 'monthly'
    time: string
    timezone: string
  }
  recipients: string[]
  createdAt: string
  expiresAt?: string
}
