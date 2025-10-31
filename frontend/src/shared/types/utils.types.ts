// Utility Types
// Advanced TypeScript utility types for the e-commerce project

// Basic Utility Types
export type Optional<T, K extends keyof T> = Omit<T, K> & Partial<Pick<T, K>>
export type Required<T, K extends keyof T> = T & { [P in K]-?: T[P] }
export type PartialBy<T, K extends keyof T> = Omit<T, K> & Partial<Pick<T, K>>
export type PickBy<T, K extends keyof T> = Pick<T, K>
export type OmitBy<T, K extends keyof T> = Omit<T, K>
export type NonNullable<T> = T extends null | undefined ? never : T

// Deep Utility Types
export type DeepPartial<T> = {
  [P in keyof T]?: T[P] extends object ? DeepPartial<T[P]> : T[P]
}
export type DeepRequired<T> = {
  [P in keyof T]-?: T[P] extends object ? DeepRequired<T[P]> : T[P]
}
export type DeepReadonly<T> = {
  readonly [P in keyof T]: T[P] extends object ? DeepReadonly<T[P]> : T[P]
}
export type DeepMutable<T> = {
  -readonly [P in keyof T]: T[P] extends object ? DeepMutable<T[P]> : T[P]
}

// Branded Types for Type Safety
export type Brand<T, B> = T & { __brand: B }
export type BrandedString<B> = Brand<string, B>
export type BrandedNumber<B> = Brand<number, B>

// Common Branded Types
export type Email = BrandedString<'Email'>
export type Phone = BrandedString<'Phone'>
export type URL = BrandedString<'URL'>
export type UUID = BrandedString<'UUID'>
export type Currency = BrandedNumber<'Currency'>
export type Percentage = BrandedNumber<'Percentage'>

// Function Utility Types
export type AsyncFunction<T extends any[], R> = (...args: T) => Promise<R>
export type VoidFunction<T extends any[]> = (...args: T) => void
export type Predicate<T> = (value: T) => boolean
export type Mapper<T, U> = (value: T) => U
export type Reducer<T, U> = (accumulator: U, current: T) => U

// Array Utility Types
export type Head<T extends any[]> = T extends [infer H, ...any[]] ? H : never
export type Tail<T extends any[]> = T extends [any, ...infer T] ? T : never
export type Last<T extends any[]> = T extends [...any[], infer L] ? L : never
export type First<T extends any[]> = T extends [infer F, ...any[]] ? F : never

// Object Utility Types
export type Keys<T> = keyof T
export type Values<T> = T[keyof T]
export type Entries<T> = { [K in keyof T]: [K, T[K]] }[keyof T][]
export type KeyOf<T> = keyof T
export type ValueOf<T> = T[keyof T]

// Conditional Types
export type If<C extends boolean, T, F> = C extends true ? T : F
export type IsArray<T> = T extends any[] ? true : false
export type IsObject<T> = T extends object ? T extends any[] ? false : true : false
export type IsFunction<T> = T extends Function ? true : false
export type IsString<T> = T extends string ? true : false
export type IsNumber<T> = T extends number ? true : false
export type IsBoolean<T> = T extends boolean ? true : false

// String Utility Types
export type Capitalize<S extends string> = S extends `${infer F}${infer R}` ? `${Uppercase<F>}${R}` : S
export type Uncapitalize<S extends string> = S extends `${infer F}${infer R}` ? `${Lowercase<F>}${R}` : S
export type CamelCase<S extends string> = S extends `${infer P1}_${infer P2}${infer P3}` ? `${P1}${Capitalize<CamelCase<`${P2}${P3}`>>}` : S
export type SnakeCase<S extends string> = S extends `${infer P1}${infer P2}` ? P2 extends Uncapitalize<P2> ? `${Uncapitalize<P1>}_${SnakeCase<Uncapitalize<P2>>}` : `${Uncapitalize<P1>}${SnakeCase<Uncapitalize<P2>>}` : S

// Union Utility Types
export type UnionToIntersection<U> = (U extends any ? (k: U) => void : never) extends (k: infer I) => void ? I : never
export type UnionToTuple<T> = UnionToIntersection<T extends any ? () => T : never> extends () => infer R ? R : never
export type UnionToArray<T> = T extends any ? T[] : never

// Tuple Utility Types
export type TupleToUnion<T extends readonly any[]> = T[number]
export type TupleToObject<T extends readonly string[]> = { [K in T[number]]: K }
export type TupleLength<T extends readonly any[]> = T['length']

// Record Utility Types
export type RecordKeys<T> = keyof T
export type RecordValues<T> = T[keyof T]
export type RecordEntries<T> = { [K in keyof T]: [K, T[K]] }[keyof T][]

// Function Parameter Types
export type Parameters<T extends (...args: any) => any> = T extends (...args: infer P) => any ? P : never
export type ReturnType<T extends (...args: any) => any> = T extends (...args: any) => infer R ? R : never
export type ThisParameterType<T> = T extends (this: infer U, ...args: any[]) => any ? U : never
export type OmitThisParameter<T> = T extends (this: any, ...args: infer P) => infer R ? (...args: P) => R : T

// Promise Utility Types
export type PromiseType<T> = T extends Promise<infer U> ? U : T
export type Awaited<T> = T extends Promise<infer U> ? U : T
export type PromiseConstructorType<T> = T extends PromiseConstructor ? T : never

// React Utility Types
export type ReactNode = React.ReactNode
export type ReactElement = React.ReactElement
export type ReactComponent<T = any> = React.ComponentType<T>
export type ReactProps<T> = T extends React.ComponentType<infer P> ? P : never
export type ReactRef<T> = T extends React.Ref<infer R> ? R : never

// Form Utility Types
export type FormData<T> = { [K in keyof T]: T[K] }
export type FormErrors<T> = { [K in keyof T]?: string }
export type FormTouched<T> = { [K in keyof T]?: boolean }
export type FormValues<T> = { [K in keyof T]: T[K] }

// API Utility Types
export type ApiEndpoint<T = any, R = any> = {
  method: 'GET' | 'POST' | 'PUT' | 'PATCH' | 'DELETE'
  path: string
  params?: T
  response?: R
}
export type ApiRequest<T> = T extends ApiEndpoint<infer P, any> ? P : never
export type ApiResponse<T> = T extends ApiEndpoint<any, infer R> ? R : never

// State Utility Types
export type State<T> = {
  data: T | null
  loading: boolean
  error: string | null
}
export type AsyncState<T> = State<T> & {
  lastFetched?: string
  isStale?: boolean
}

// Event Utility Types
export type EventHandler<T = any> = (event: T) => void
export type EventMap<T> = { [K in keyof T]: EventHandler<T[K]> }
export type EventTarget<T> = { [K in keyof T]: EventHandler<T[K]> }

// Validation Utility Types
export type ValidationRule<T = any> = {
  type: string
  value?: any
  message: string
  validator?: (value: T) => boolean | Promise<boolean>
}
export type ValidationResult<T = any> = {
  isValid: boolean
  errors: { [K in keyof T]?: string }
  warnings?: { [K in keyof T]?: string }
}

// Pagination Utility Types
export type PaginationParams = {
  page: number
  limit: number
  offset: number
}
export type PaginationMeta = {
  page: number
  limit: number
  total: number
  totalPages: number
  hasNext: boolean
  hasPrev: boolean
}

// Filter Utility Types
export type FilterOption<T = any> = {
  value: T
  label: string
  count?: number
  disabled?: boolean
  selected?: boolean
}
export type FilterGroup<T = any> = {
  name: string
  key: string
  options: FilterOption<T>[]
  type: 'single' | 'multiple' | 'range' | 'date'
}

// Sort Utility Types
export type SortOption = {
  value: string
  label: string
  direction: 'asc' | 'desc'
}
export type SortParams = {
  sortBy: string
  sortOrder: 'asc' | 'desc'
}

// Search Utility Types
export type SearchParams = {
  query?: string
  filters?: Record<string, any>
  sort?: SortParams
  pagination?: PaginationParams
}
export type SearchResult<T = any> = {
  items: T[]
  total: number
  query: string
  filters: Record<string, any>
  sort: SortParams
  pagination: PaginationMeta
}

// Cache Utility Types
export type CacheEntry<T = any> = {
  key: string
  value: T
  timestamp: number
  ttl: number
  tags?: string[]
}
export type CacheConfig = {
  ttl: number
  maxSize: number
  strategy: 'lru' | 'lfu' | 'fifo'
  tags?: string[]
}

// Storage Utility Types
export type StorageItem<T = any> = {
  key: string
  value: T
  timestamp: number
  ttl?: number
}
export type StorageConfig = {
  prefix: string
  ttl: number
  encryption?: boolean
  compression?: boolean
}

// WebSocket Utility Types
export type WebSocketMessage<T = any> = {
  type: string
  data: T
  timestamp: string
  id?: string
}
export type WebSocketConfig = {
  url: string
  protocols?: string[]
  reconnectInterval?: number
  maxReconnectAttempts?: number
}

// Worker Utility Types
export type WorkerMessage<T = any> = {
  type: string
  data: T
  id?: string
}
export type WorkerConfig = {
  script: string
  name?: string
  options?: WorkerOptions
}

// Performance Utility Types
export type PerformanceMetric = {
  name: string
  value: number
  unit: string
  timestamp: string
}
export type PerformanceEntry = {
  name: string
  startTime: number
  duration: number
  entryType: string
}

// Analytics Utility Types
export type AnalyticsEvent<T = any> = {
  name: string
  properties: T
  timestamp: string
  userId?: number
  sessionId: string
}
export type AnalyticsPage<T = any> = {
  name: string
  properties: T
  timestamp: string
  userId?: number
  sessionId: string
}

// Error Utility Types
export type ErrorBoundaryState = {
  hasError: boolean
  error?: Error
  errorInfo?: React.ErrorInfo
}
export type ErrorReport = {
  id: string
  message: string
  stack?: string
  timestamp: string
  userId?: number
  sessionId?: string
  url: string
  userAgent: string
}

// Theme Utility Types
export type ThemeMode = 'light' | 'dark' | 'auto'
export type ThemeColor = string
export type ThemeSpacing = string | number
export type ThemeBreakpoint = string | number

// Component Utility Types
export type ComponentProps<T> = T extends React.ComponentType<infer P> ? P : never
export type ComponentRef<T> = T extends React.Ref<infer R> ? R : never
export type ComponentChildren = React.ReactNode
export type ComponentClassName = string
export type ComponentStyle = React.CSSProperties

// Hook Utility Types
export type HookReturn<T> = T extends (...args: any[]) => infer R ? R : never
export type HookParameters<T> = T extends (...args: infer P) => any ? P : never
export type HookState<T> = T extends (...args: any[]) => infer R ? R : never

// Store Utility Types
export type StoreState<T> = T
export type StoreAction<T> = T
export type StoreReducer<T, A> = (state: T, action: A) => T
export type StoreSelector<T, R> = (state: T) => R
export type StoreDispatch<A> = (action: A) => void

// Router Utility Types
export type RouteParams<T> = T extends string ? { [K in T]: string } : never
export type RouteQuery<T> = T extends string ? { [K in T]: string } : never
export type RoutePath<T> = T extends string ? T : never
export type RouteComponent<T> = T extends React.ComponentType<infer P> ? P : never

// Form Utility Types
export type FormField<T> = {
  name: keyof T
  type: string
  required?: boolean
  validation?: ValidationRule<T[keyof T]>[]
}
export type FormSchema<T> = {
  fields: FormField<T>[]
  validation?: ValidationRule<T>[]
}

// Table Utility Types
export type TableColumn<T> = {
  key: keyof T
  title: string
  dataIndex?: keyof T
  render?: (value: any, record: T, index: number) => React.ReactNode
  sorter?: (a: T, b: T) => number
  filter?: boolean
  width?: number | string
}
export type TableProps<T> = {
  data: T[]
  columns: TableColumn<T>[]
  loading?: boolean
  pagination?: PaginationMeta
  rowKey?: keyof T | ((record: T) => string)
}

// Modal Utility Types
export type ModalProps<T = any> = {
  isOpen: boolean
  onClose: () => void
  onConfirm?: (data: T) => void
  data?: T
  title?: string
  description?: string
}
export type ModalState<T = any> = {
  isOpen: boolean
  data?: T
  onClose?: () => void
  onConfirm?: (data: T) => void
}

// Drawer Utility Types
export type DrawerProps<T = any> = {
  isOpen: boolean
  onClose: () => void
  onConfirm?: (data: T) => void
  data?: T
  title?: string
  description?: string
  placement?: 'left' | 'right' | 'top' | 'bottom'
}
export type DrawerState<T = any> = {
  isOpen: boolean
  data?: T
  onClose?: () => void
  onConfirm?: (data: T) => void
  placement?: 'left' | 'right' | 'top' | 'bottom'
}

// Notification Utility Types
export type NotificationType = 'success' | 'error' | 'warning' | 'info'
export type NotificationProps = {
  type: NotificationType
  title: string
  message: string
  duration?: number
  closable?: boolean
  persistent?: boolean
}
export type NotificationState = {
  id: string
  type: NotificationType
  title: string
  message: string
  duration?: number
  closable?: boolean
  persistent?: boolean
  timestamp: string
}

// Loading Utility Types
export type LoadingState = {
  loading: boolean
  error: string | null
  lastUpdated?: string
}
// Duplicate definitions removed - already defined above
