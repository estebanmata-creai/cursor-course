// Common Types
// Comprehensive shared utility types and common interfaces

// Loading States
export interface LoadingState {
  loading: boolean
  error: string | null
  lastUpdated?: string
}

// Error States
export interface ErrorState {
  hasError: boolean
  error: string | null
  errorCode?: string
  timestamp?: string
  details?: Record<string, any>
  stack?: string
}

// Async States
export interface AsyncState<T = any> extends LoadingState {
  data: T | null
  lastFetched?: string
}

// Form States
export interface FormState<T = any> {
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

// Modal States
export interface ModalState {
  isOpen: boolean
  data?: any
  onClose?: () => void
  onConfirm?: (data?: any) => void
  onCancel?: () => void
}

// Drawer States
export interface DrawerState {
  isOpen: boolean
  data?: any
  onClose?: () => void
  onConfirm?: (data?: any) => void
  onCancel?: () => void
}

// Notification Types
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

// Notification Action
export interface NotificationAction {
  label: string
  action: () => void
  type?: 'primary' | 'secondary' | 'danger'
}

// Theme Types
export interface Theme {
  mode: 'light' | 'dark' | 'auto'
  primaryColor: string
  secondaryColor: string
  backgroundColor: string
  surfaceColor: string
  textColor: string
  textSecondaryColor: string
  borderColor: string
  borderRadius: number
  fontFamily: string
  fontSize: {
    xs: string
    sm: string
    base: string
    lg: string
    xl: string
    '2xl': string
    '3xl': string
  }
  spacing: {
    xs: string
    sm: string
    base: string
    lg: string
    xl: string
    '2xl': string
    '3xl': string
  }
  breakpoints: {
    sm: string
    md: string
    lg: string
    xl: string
    '2xl': string
  }
  shadows: {
    sm: string
    base: string
    md: string
    lg: string
    xl: string
  }
  transitions: {
    fast: string
    base: string
    slow: string
  }
}

// Language Types
export interface Language {
  code: string
  name: string
  nativeName: string
  flag: string
  isRTL: boolean
  dateFormat: string
  timeFormat: '12h' | '24h'
  currency: string
  numberFormat: {
    decimal: string
    thousands: string
    precision: number
  }
}

// Currency Types
export interface Currency {
  code: string
  symbol: string
  name: string
  rate: number
  precision: number
  isActive: boolean
  isDefault: boolean
}

// Timezone Types
export interface Timezone {
  name: string
  offset: string
  abbreviation: string
  isDST: boolean
  country: string
  city: string
}

// File Types
export interface FileUpload {
  id: string
  file: File
  name: string
  size: number
  type: string
  url?: string
  progress: number
  status: 'pending' | 'uploading' | 'completed' | 'error'
  error?: string
  metadata?: Record<string, any>
  uploadedAt?: string
}

// Search Types
export interface SearchResult<T = any> {
  items: T[]
  total: number
  query: string
  filters: Record<string, any>
  sortBy?: string
  sortOrder?: 'asc' | 'desc'
  facets?: SearchFacet[]
  suggestions?: string[]
  related?: string[]
}

// Search Facet
export interface SearchFacet {
  name: string
  values: FacetValue[]
  type: 'single' | 'multiple' | 'range' | 'date'
}

// Facet Value
export interface FacetValue {
  value: string
  label: string
  count: number
  selected?: boolean
}

// Filter Types
export interface FilterOption {
  value: string | number
  label: string
  count?: number
  disabled?: boolean
  selected?: boolean
  color?: string
  icon?: string
}

export interface FilterGroup {
  name: string
  key: string
  options: FilterOption[]
  type: 'single' | 'multiple' | 'range' | 'date'
  required?: boolean
  collapsible?: boolean
  collapsed?: boolean
}

// Sort Types
export interface SortOption {
  value: string
  label: string
  direction: 'asc' | 'desc'
  icon?: string
}

// Pagination Types
export interface Pagination {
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

// Breadcrumb Types
export interface Breadcrumb {
  label: string
  path?: string
  icon?: string
  disabled?: boolean
  active?: boolean
}

// Tab Types
export interface Tab {
  key: string
  label: string
  icon?: string
  disabled?: boolean
  badge?: number
  closable?: boolean
  content?: React.ReactNode
}

// Menu Types
export interface MenuItem {
  key: string
  label: string
  icon?: string
  path?: string
  children?: MenuItem[]
  disabled?: boolean
  badge?: number
  permission?: string
  role?: string
  external?: boolean
  target?: string
}

// Status Types
export type Status = 'idle' | 'loading' | 'success' | 'error'

export interface StatusState {
  status: Status
  message?: string
  timestamp?: string
  data?: any
}

// Progress Types
export interface Progress {
  current: number
  total: number
  percentage: number
  label?: string
  description?: string
  indeterminate?: boolean
}

// Stepper Types
export interface StepperStep {
  key: string
  title: string
  description?: string
  icon?: string
  status: 'pending' | 'current' | 'completed' | 'error'
  disabled?: boolean
  optional?: boolean
}

// Wizard Types
export interface WizardStep extends StepperStep {
  content: React.ReactNode
  validation?: () => boolean | Promise<boolean>
  onNext?: () => void | Promise<void>
  onPrev?: () => void | Promise<void>
  onComplete?: () => void | Promise<void>
}

// Timeline Types
export interface TimelineItem {
  id: string
  title: string
  description?: string
  timestamp: string
  status: 'pending' | 'current' | 'completed' | 'error'
  icon?: string
  color?: string
  metadata?: Record<string, any>
}

// Calendar Types
export interface CalendarEvent {
  id: string
  title: string
  description?: string
  start: Date
  end: Date
  allDay?: boolean
  color?: string
  metadata?: Record<string, any>
}

// Chart Types
export interface ChartData {
  labels: string[]
  datasets: ChartDataset[]
}

export interface ChartDataset {
  label: string
  data: number[]
  backgroundColor?: string | string[]
  borderColor?: string | string[]
  borderWidth?: number
  fill?: boolean
  tension?: number
}

// Table Types
export interface TableColumn<T = any> {
  key: string
  title: string
  dataIndex?: keyof T
  render?: (value: any, record: T, index: number) => React.ReactNode
  sorter?: (a: T, b: T) => number
  filter?: boolean
  width?: number | string
  align?: 'left' | 'center' | 'right'
  fixed?: 'left' | 'right'
  ellipsis?: boolean
  sortOrder?: 'ascend' | 'descend'
}

export interface TableProps<T = any> {
  data: T[]
  columns: TableColumn<T>[]
  loading?: boolean
  pagination?: Pagination
  rowKey?: keyof T | ((record: T) => string)
  selection?: {
    type: 'checkbox' | 'radio'
    selectedRowKeys: string[]
    onChange: (selectedRowKeys: string[], selectedRows: T[]) => void
  }
  expandable?: {
    expandedRowKeys: string[]
    onExpandedRowsChange: (expandedRowKeys: string[]) => void
    expandedRowRender: (record: T) => React.ReactNode
  }
  onRow?: (record: T, index: number) => {
    onClick?: (event: React.MouseEvent) => void
    onDoubleClick?: (event: React.MouseEvent) => void
    onContextMenu?: (event: React.MouseEvent) => void
  }
}

// Form Field Types
export interface FormField {
  name: string
  label: string
  type: 'text' | 'email' | 'password' | 'number' | 'tel' | 'url' | 'textarea' | 'select' | 'checkbox' | 'radio' | 'date' | 'file'
  required?: boolean
  placeholder?: string
  description?: string
  validation?: ValidationRule[]
  options?: FormFieldOption[]
  props?: Record<string, any>
}

export interface FormFieldOption {
  value: string | number
  label: string
  disabled?: boolean
}

export interface ValidationRule {
  type: 'required' | 'email' | 'min' | 'max' | 'pattern' | 'custom'
  value?: any
  message: string
  validator?: (value: any) => boolean | Promise<boolean>
}

// Utility Types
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

// Event Types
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

// Analytics Types
export interface AnalyticsEvent {
  name: string
  properties: Record<string, any>
  timestamp: string
  userId?: number
  sessionId: string
  anonymousId?: string
}

export interface AnalyticsPage {
  name: string
  properties: Record<string, any>
  timestamp: string
  userId?: number
  sessionId: string
  anonymousId?: string
}

// Performance Types
export interface PerformanceMetric {
  name: string
  value: number
  unit: string
  timestamp: string
  metadata?: Record<string, any>
}

export interface PerformanceEntry {
  name: string
  startTime: number
  duration: number
  entryType: string
  metadata?: Record<string, any>
}

// Error Types
export interface ErrorBoundaryState {
  hasError: boolean
  error?: Error
  errorInfo?: React.ErrorInfo
}

export interface ErrorReport {
  id: string
  message: string
  stack?: string
  componentStack?: string
  timestamp: string
  userId?: number
  sessionId?: string
  url: string
  userAgent: string
  metadata?: Record<string, any>
}

// Cache Types
export interface CacheEntry<T = any> {
  key: string
  value: T
  timestamp: number
  ttl: number
  tags?: string[]
}

export interface CacheConfig {
  ttl: number
  maxSize: number
  strategy: 'lru' | 'lfu' | 'fifo'
  tags?: string[]
}

// Storage Types
export interface StorageItem<T = any> {
  key: string
  value: T
  timestamp: number
  ttl?: number
}

export interface StorageConfig {
  prefix: string
  ttl: number
  encryption?: boolean
  compression?: boolean
}

// WebSocket Types
export interface WebSocketMessage {
  type: string
  data: any
  timestamp: string
  id?: string
}

export interface WebSocketConfig {
  url: string
  protocols?: string[]
  reconnectInterval?: number
  maxReconnectAttempts?: number
  heartbeatInterval?: number
}

// SSE Types
export interface SSEMessage {
  id?: string
  event?: string
  data: string
  retry?: number
}

export interface SSEConfig {
  url: string
  withCredentials?: boolean
  headers?: Record<string, string>
}

// Worker Types
export interface WorkerMessage {
  type: string
  data: any
  id?: string
}

export interface WorkerConfig {
  script: string
  name?: string
  options?: WorkerOptions
}

// Service Worker Types
export interface ServiceWorkerConfig {
  script: string
  scope: string
  updateCheckInterval?: number
  skipWaiting?: boolean
}

// PWA Types
export interface PWAConfig {
  name: string
  shortName: string
  description: string
  startUrl: string
  display: 'fullscreen' | 'standalone' | 'minimal-ui' | 'browser'
  orientation: 'portrait' | 'landscape' | 'any'
  themeColor: string
  backgroundColor: string
  icons: PWAIcon[]
  screenshots?: PWAScreenshot[]
  categories: string[]
  lang: string
  dir: 'ltr' | 'rtl'
}

export interface PWAIcon {
  src: string
  sizes: string
  type: string
  purpose?: 'any' | 'maskable' | 'monochrome'
}

export interface PWAScreenshot {
  src: string
  sizes: string
  type: string
  form_factor: 'narrow' | 'wide'
  label: string
}