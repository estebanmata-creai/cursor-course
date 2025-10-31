// Notification Types
// Comprehensive type definitions for notifications and communication

// ============================================================================
// NOTIFICATION TYPES
// ============================================================================

export interface Notification {
  id: string
  type: NotificationType
  title: string
  message: string
  description?: string
  image?: string
  icon?: string
  color?: string
  priority: NotificationPriority
  status: NotificationStatus
  category: NotificationCategory
  recipient: NotificationRecipient
  metadata: Record<string, any>
  actions: NotificationAction[]
  scheduledAt?: string
  sentAt?: string
  readAt?: string
  clickedAt?: string
  expiresAt?: string
  createdAt: string
  updatedAt: string
}

export type NotificationType = 
  | 'info' 
  | 'success' 
  | 'warning' 
  | 'error' 
  | 'promotion' 
  | 'order' 
  | 'security' 
  | 'system'
  | 'email'
  | 'sms'
  | 'push'
  | 'in_app'

export type NotificationPriority = 'low' | 'medium' | 'high' | 'urgent'

export type NotificationStatus = 
  | 'draft' 
  | 'scheduled' 
  | 'sending' 
  | 'sent' 
  | 'delivered' 
  | 'read' 
  | 'clicked' 
  | 'failed' 
  | 'cancelled'

export type NotificationCategory = 
  | 'order' 
  | 'payment' 
  | 'shipping' 
  | 'product' 
  | 'promotion' 
  | 'security' 
  | 'account' 
  | 'system'

export interface NotificationRecipient {
  type: 'user' | 'segment' | 'all'
  userId?: number
  segmentId?: string
  email?: string
  phone?: string
  deviceToken?: string
  preferences: NotificationPreferences
}

export interface NotificationPreferences {
  email: boolean
  sms: boolean
  push: boolean
  inApp: boolean
  frequency: 'immediate' | 'daily' | 'weekly' | 'monthly'
  quietHours: {
    enabled: boolean
    start: string
    end: string
    timezone: string
  }
}

export interface NotificationAction {
  id: string
  label: string
  type: 'primary' | 'secondary' | 'danger' | 'link'
  action: 'navigate' | 'dismiss' | 'custom'
  url?: string
  data?: Record<string, any>
  isEnabled: boolean
}

// ============================================================================
// EMAIL NOTIFICATION TYPES
// ============================================================================

export interface EmailNotification extends Notification {
  type: 'email'
  template: EmailTemplate
  subject: string
  htmlContent: string
  textContent: string
  attachments: EmailAttachment[]
  headers: Record<string, string>
  tracking: EmailTracking
}

export interface EmailTemplate {
  id: string
  name: string
  subject: string
  htmlTemplate: string
  textTemplate: string
  variables: string[]
  isActive: boolean
  createdAt: string
  updatedAt: string
}

export interface EmailAttachment {
  id: string
  filename: string
  contentType: string
  size: number
  url: string
  isInline: boolean
}

export interface EmailTracking {
  openTracking: boolean
  clickTracking: boolean
  unsubscribeTracking: boolean
  pixelUrl?: string
  clickUrls: Record<string, string>
}

// ============================================================================
// SMS NOTIFICATION TYPES
// ============================================================================

export interface SMSNotification extends Notification {
  type: 'sms'
  template: SMSTemplate
  content: string
  from: string
  to: string
  tracking: SMSTracking
}

export interface SMSTemplate {
  id: string
  name: string
  content: string
  variables: string[]
  isActive: boolean
  createdAt: string
  updatedAt: string
}

export interface SMSTracking {
  deliveryTracking: boolean
  readTracking: boolean
  clickTracking: boolean
  webhookUrl?: string
}

// ============================================================================
// PUSH NOTIFICATION TYPES
// ============================================================================

export interface PushNotification extends Notification {
  type: 'push'
  template: PushTemplate
  title: string
  body: string
  data: Record<string, any>
  badge?: number
  sound?: string
  image?: string
  actions: PushAction[]
  targeting: PushTargeting
}

export interface PushTemplate {
  id: string
  name: string
  title: string
  body: string
  variables: string[]
  isActive: boolean
  createdAt: string
  updatedAt: string
}

export interface PushAction {
  id: string
  action: 'custom' | 'navigate' | 'dismiss'
  title: string
  icon?: string
  isDestructive: boolean
  isAuthenticationRequired: boolean
  label: string
  type: 'link' | 'primary' | 'secondary' | 'danger'
  isEnabled: boolean
}

export interface PushTargeting {
  platforms: ('ios' | 'android' | 'web')[]
  devices: string[]
  locations: string[]
  segments: string[]
  custom: Record<string, any>
}

// ============================================================================
// IN-APP NOTIFICATION TYPES
// ============================================================================

export interface InAppNotification extends Notification {
  type: 'in_app'
  template: InAppTemplate
  position: NotificationPosition
  duration: number
  dismissible: boolean
  autoHide: boolean
  styling: NotificationStyling
}

export interface InAppTemplate {
  id: string
  name: string
  template: string
  variables: string[]
  isActive: boolean
  createdAt: string
  updatedAt: string
}

export interface NotificationPosition {
  vertical: 'top' | 'center' | 'bottom'
  horizontal: 'left' | 'center' | 'right'
  offset: {
    x: number
    y: number
  }
}

export interface NotificationStyling {
  backgroundColor: string
  textColor: string
  borderColor: string
  borderRadius: number
  shadow: boolean
  animation: 'slide' | 'fade' | 'bounce' | 'none'
}

// ============================================================================
// NOTIFICATION CAMPAIGN TYPES
// ============================================================================

export interface NotificationCampaign {
  id: string
  name: string
  description?: string
  type: NotificationType
  status: CampaignStatus
  schedule: CampaignSchedule
  audience: CampaignAudience
  content: CampaignContent
  tracking: CampaignTracking
  results: CampaignResults
  createdAt: string
  updatedAt: string
}

export type CampaignStatus = 
  | 'draft' 
  | 'scheduled' 
  | 'running' 
  | 'paused' 
  | 'completed' 
  | 'cancelled'

export interface CampaignSchedule {
  startDate: string
  endDate?: string
  timezone: string
  frequency: 'once' | 'daily' | 'weekly' | 'monthly'
  time: string
  days?: number[]
  isActive: boolean
}

export interface CampaignAudience {
  type: 'all' | 'segment' | 'custom'
  segments: string[]
  filters: AudienceFilter[]
  size: number
  estimatedReach: number
}

export interface AudienceFilter {
  field: string
  operator: 'equals' | 'not_equals' | 'contains' | 'in' | 'not_in' | 'greater_than' | 'less_than'
  value: any
}

export interface CampaignContent {
  subject?: string
  title: string
  message: string
  description?: string
  image?: string
  actions: NotificationAction[]
  template: string
  variables: Record<string, any>
}

export interface CampaignTracking {
  openTracking: boolean
  clickTracking: boolean
  conversionTracking: boolean
  pixelUrl?: string
  webhookUrl?: string
}

export interface CampaignResults {
  sent: number
  delivered: number
  opened: number
  clicked: number
  converted: number
  unsubscribed: number
  bounced: number
  failed: number
  openRate: number
  clickRate: number
  conversionRate: number
  unsubscribeRate: number
  bounceRate: number
}

// ============================================================================
// NOTIFICATION TEMPLATE TYPES
// ============================================================================

export interface NotificationTemplate {
  id: string
  name: string
  description?: string
  type: NotificationType
  category: NotificationCategory
  channels: NotificationChannel[]
  content: TemplateContent
  variables: TemplateVariable[]
  isActive: boolean
  isDefault: boolean
  createdAt: string
  updatedAt: string
}

export type NotificationChannel = 'email' | 'sms' | 'push' | 'in_app'

export interface TemplateContent {
  email?: EmailTemplateContent
  sms?: SMSTemplateContent
  push?: PushTemplateContent
  inApp?: InAppTemplateContent
}

export interface EmailTemplateContent {
  subject: string
  htmlTemplate: string
  textTemplate: string
  attachments: string[]
}

export interface SMSTemplateContent {
  content: string
  from: string
}

export interface PushTemplateContent {
  title: string
  body: string
  image?: string
  actions: string[]
}

export interface InAppTemplateContent {
  title: string
  message: string
  image?: string
  actions: string[]
  position: NotificationPosition
  styling: NotificationStyling
}

export interface TemplateVariable {
  name: string
  type: 'string' | 'number' | 'boolean' | 'date' | 'object' | 'array'
  description?: string
  isRequired: boolean
  defaultValue?: any
  validation?: VariableValidation
}

export interface VariableValidation {
  minLength?: number
  maxLength?: number
  pattern?: string
  min?: number
  max?: number
  enum?: any[]
}

// ============================================================================
// NOTIFICATION PREFERENCES TYPES
// ============================================================================

export interface UserNotificationPreferences {
  userId: number
  global: GlobalNotificationPreferences
  categories: CategoryNotificationPreferences[]
  channels: ChannelNotificationPreferences[]
  quietHours: QuietHours
  createdAt: string
  updatedAt: string
}

export interface GlobalNotificationPreferences {
  enabled: boolean
  frequency: 'immediate' | 'daily' | 'weekly' | 'monthly'
  digest: boolean
  digestTime: string
  digestDays: number[]
}

export interface CategoryNotificationPreferences {
  category: NotificationCategory
  enabled: boolean
  channels: {
    email: boolean
    sms: boolean
    push: boolean
    inApp: boolean
  }
  frequency: 'immediate' | 'daily' | 'weekly' | 'monthly'
}

export interface ChannelNotificationPreferences {
  channel: NotificationChannel
  enabled: boolean
  address?: string
  verified: boolean
  verifiedAt?: string
}

export interface QuietHours {
  enabled: boolean
  start: string
  end: string
  timezone: string
  days: number[]
  exceptions: QuietHoursException[]
}

export interface QuietHoursException {
  date: string
  start: string
  end: string
  reason: string
}

// ============================================================================
// NOTIFICATION ANALYTICS TYPES
// ============================================================================

export interface NotificationAnalytics {
  totalSent: number
  totalDelivered: number
  totalOpened: number
  totalClicked: number
  totalConverted: number
  totalUnsubscribed: number
  totalBounced: number
  totalFailed: number
  openRate: number
  clickRate: number
  conversionRate: number
  unsubscribeRate: number
  bounceRate: number
  failureRate: number
  period: {
    start: string
    end: string
  }
}

export interface NotificationMetrics {
  byType: Record<NotificationType, NotificationAnalytics>
  byCategory: Record<NotificationCategory, NotificationAnalytics>
  byChannel: Record<NotificationChannel, NotificationAnalytics>
  byTime: TimeSeriesMetrics[]
  byUser: UserNotificationMetrics[]
}

export interface TimeSeriesMetrics {
  period: string
  sent: number
  delivered: number
  opened: number
  clicked: number
  converted: number
  unsubscribed: number
  bounced: number
  failed: number
}

export interface UserNotificationMetrics {
  userId: number
  totalSent: number
  totalOpened: number
  totalClicked: number
  totalConverted: number
  openRate: number
  clickRate: number
  conversionRate: number
  lastActivity: string
}

// ============================================================================
// NOTIFICATION DELIVERY TYPES
// ============================================================================

export interface NotificationDelivery {
  id: string
  notificationId: string
  recipient: NotificationRecipient
  channel: NotificationChannel
  status: DeliveryStatus
  attempts: number
  maxAttempts: number
  scheduledAt: string
  sentAt?: string
  deliveredAt?: string
  readAt?: string
  clickedAt?: string
  failedAt?: string
  errorMessage?: string
  metadata: Record<string, any>
  createdAt: string
  updatedAt: string
}

export type DeliveryStatus = 
  | 'pending' 
  | 'sending' 
  | 'sent' 
  | 'delivered' 
  | 'read' 
  | 'clicked' 
  | 'failed' 
  | 'bounced' 
  | 'unsubscribed'

export interface DeliveryAttempt {
  id: string
  deliveryId: string
  attempt: number
  status: DeliveryStatus
  response: DeliveryResponse
  timestamp: string
  duration: number
  errorMessage?: string
}

export interface DeliveryResponse {
  success: boolean
  messageId?: string
  status: string
  statusCode: number
  headers: Record<string, string>
  body: string
  metadata: Record<string, any>
}

// ============================================================================
// NOTIFICATION WEBHOOK TYPES
// ============================================================================

export interface NotificationWebhook {
  id: string
  name: string
  url: string
  events: WebhookEvent[]
  headers: Record<string, string>
  isActive: boolean
  secret?: string
  retryPolicy: RetryPolicy
  createdAt: string
  updatedAt: string
}

export type WebhookEvent = 
  | 'notification.sent' 
  | 'notification.delivered' 
  | 'notification.opened' 
  | 'notification.clicked' 
  | 'notification.failed' 
  | 'notification.bounced' 
  | 'notification.unsubscribed'

export interface RetryPolicy {
  maxAttempts: number
  backoffStrategy: 'linear' | 'exponential'
  initialDelay: number
  maxDelay: number
  jitter: boolean
}

export interface WebhookPayload {
  event: WebhookEvent
  notification: Notification
  delivery: NotificationDelivery
  timestamp: string
  signature?: string
}

// ============================================================================
// NOTIFICATION QUEUE TYPES
// ============================================================================

export interface NotificationQueue {
  id: string
  name: string
  description?: string
  type: 'immediate' | 'scheduled' | 'batch'
  status: QueueStatus
  settings: QueueSettings
  metrics: QueueMetrics
  createdAt: string
  updatedAt: string
}

export type QueueStatus = 'active' | 'paused' | 'stopped' | 'error'

export interface QueueSettings {
  maxRetries: number
  retryDelay: number
  batchSize: number
  batchInterval: number
  priority: number
  timeout: number
  concurrency: number
}

export interface QueueMetrics {
  totalQueued: number
  totalProcessed: number
  totalFailed: number
  averageProcessingTime: number
  queueSize: number
  processingRate: number
  errorRate: number
}

export interface QueueJob {
  id: string
  queueId: string
  type: string
  data: any
  priority: number
  attempts: number
  maxAttempts: number
  status: JobStatus
  scheduledAt: string
  startedAt?: string
  completedAt?: string
  failedAt?: string
  error?: string
  result?: any
  createdAt: string
  updatedAt: string
}

export type JobStatus = 'pending' | 'running' | 'completed' | 'failed' | 'cancelled'
