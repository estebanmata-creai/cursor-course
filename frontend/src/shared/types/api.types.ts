// API Types
// Comprehensive type definitions for API communication

// Base API Response
export interface ApiResponse<T = any> {
  data: T
  message?: string
  success: boolean
  timestamp: string
  requestId: string
  version: string
  metadata?: Record<string, any>
}

// Paginated API Response
export interface PaginatedResponse<T> {
  data: T[]
  pagination: PaginationMeta
  message?: string
  success: boolean
  timestamp: string
  requestId: string
  version: string
  metadata?: Record<string, any>
}

// Pagination Metadata
export interface PaginationMeta {
  page: number
  limit: number
  total: number
  totalPages: number
  hasNext: boolean
  hasPrev: boolean
  nextPage?: number
  prevPage?: number
}

// API Error
export interface ApiError {
  message: string
  code: string
  status: number
  details?: Record<string, any>
  timestamp: string
  requestId: string
  path: string
  method: string
  stack?: string
  validation?: ValidationError[]
}

// Validation Error
export interface ValidationError {
  field: string
  message: string
  code: string
  value?: any
  constraint?: string
}

// HTTP Methods
export type HttpMethod = 'GET' | 'POST' | 'PUT' | 'PATCH' | 'DELETE' | 'HEAD' | 'OPTIONS'

// Request Configuration
export interface RequestConfig {
  timeout?: number
  retries?: number
  retryDelay?: number
  headers?: Record<string, string>
  params?: Record<string, any>
  data?: any
  responseType?: 'json' | 'text' | 'blob' | 'arraybuffer'
  withCredentials?: boolean
  onUploadProgress?: (progress: number) => void
  onDownloadProgress?: (progress: number) => void
}

// API Client Configuration
export interface ApiClientConfig {
  baseURL: string
  timeout: number
  retries: number
  retryDelay: number
  headers: Record<string, string>
  withCredentials: boolean
  responseType: 'json' | 'text' | 'blob' | 'arraybuffer'
  validateStatus: (status: number) => boolean
  maxRedirects: number
  maxContentLength: number
  maxBodyLength: number
}

// Request Interceptor
export interface RequestInterceptor {
  onFulfilled?: (config: RequestConfig) => RequestConfig | Promise<RequestConfig>
  onRejected?: (error: any) => any
}

// Response Interceptor
export interface ResponseInterceptor {
  onFulfilled?: (response: any) => any
  onRejected?: (error: any) => any
}

// API Endpoint
export interface ApiEndpoint {
  method: HttpMethod
  path: string
  description?: string
  parameters?: EndpointParameter[]
  requestBody?: EndpointRequestBody
  responses?: EndpointResponse[]
  tags?: string[]
  deprecated?: boolean
}

// Endpoint Parameter
export interface EndpointParameter {
  name: string
  in: 'query' | 'path' | 'header' | 'cookie'
  required: boolean
  type: string
  description?: string
  example?: any
  schema?: any
}

// Endpoint Request Body
export interface EndpointRequestBody {
  required: boolean
  content: Record<string, any>
  description?: string
}

// Endpoint Response
export interface EndpointResponse {
  status: number
  description: string
  content?: Record<string, any>
  headers?: Record<string, any>
}

// API Rate Limiting
export interface RateLimit {
  limit: number
  remaining: number
  reset: number
  retryAfter?: number
}

// API Caching
export interface CacheConfig {
  enabled: boolean
  ttl: number
  key?: string
  tags?: string[]
  headers?: Record<string, string>
}

// API Monitoring
export interface ApiMetrics {
  requestCount: number
  responseTime: number
  errorRate: number
  throughput: number
  latency: {
    min: number
    max: number
    avg: number
    p95: number
    p99: number
  }
}

// API Health Check
export interface HealthCheck {
  status: 'healthy' | 'unhealthy' | 'degraded'
  timestamp: string
  uptime: number
  version: string
  dependencies: DependencyHealth[]
  metrics: ApiMetrics
}

// Dependency Health
export interface DependencyHealth {
  name: string
  status: 'healthy' | 'unhealthy' | 'degraded'
  responseTime?: number
  error?: string
  lastChecked: string
}

// API Documentation
export interface ApiDocumentation {
  title: string
  version: string
  description: string
  baseUrl: string
  endpoints: ApiEndpoint[]
  schemas: Record<string, any>
  security: SecurityScheme[]
  tags: string[]
}

// Security Scheme
export interface SecurityScheme {
  type: 'apiKey' | 'http' | 'oauth2' | 'openIdConnect'
  name?: string
  in?: 'query' | 'header' | 'cookie'
  scheme?: string
  bearerFormat?: string
  flows?: OAuthFlows
  openIdConnectUrl?: string
}

// OAuth Flows
export interface OAuthFlows {
  implicit?: OAuthFlow
  password?: OAuthFlow
  clientCredentials?: OAuthFlow
  authorizationCode?: OAuthFlow
}

// OAuth Flow
export interface OAuthFlow {
  authorizationUrl: string
  tokenUrl: string
  refreshUrl?: string
  scopes: Record<string, string>
}

// API Versioning
export interface ApiVersion {
  version: string
  status: 'current' | 'deprecated' | 'sunset'
  releaseDate: string
  sunsetDate?: string
  changelog: ChangelogEntry[]
}

// Changelog Entry
export interface ChangelogEntry {
  version: string
  date: string
  changes: ChangeEntry[]
}

// Change Entry
export interface ChangeEntry {
  type: 'added' | 'changed' | 'deprecated' | 'removed' | 'fixed' | 'security'
  description: string
  breaking?: boolean
}

// API Testing
export interface ApiTest {
  name: string
  description: string
  endpoint: string
  method: HttpMethod
  headers?: Record<string, string>
  body?: any
  expectedStatus: number
  expectedResponse?: any
  timeout?: number
}

// API Mock
export interface ApiMock {
  endpoint: string
  method: HttpMethod
  response: any
  status: number
  delay?: number
  condition?: (request: any) => boolean
}

// API Webhook
export interface Webhook {
  id: string
  url: string
  events: string[]
  secret?: string
  isActive: boolean
  retryPolicy: RetryPolicy
  createdAt: string
  updatedAt: string
}

// Retry Policy
export interface RetryPolicy {
  maxAttempts: number
  backoffStrategy: 'linear' | 'exponential'
  initialDelay: number
  maxDelay: number
  jitter: boolean
}

// API Gateway
export interface ApiGateway {
  id: string
  name: string
  baseUrl: string
  routes: GatewayRoute[]
  middleware: Middleware[]
  rateLimiting: RateLimitConfig
  authentication: AuthConfig
  monitoring: MonitoringConfig
}

// Gateway Route
export interface GatewayRoute {
  path: string
  method: HttpMethod
  target: string
  middleware?: string[]
  rateLimit?: RateLimitConfig
  auth?: AuthConfig
}

// Middleware
export interface Middleware {
  name: string
  type: 'authentication' | 'authorization' | 'rate_limiting' | 'logging' | 'caching' | 'transformation'
  config: Record<string, any>
  order: number
}

// Rate Limit Config
export interface RateLimitConfig {
  enabled: boolean
  limit: number
  window: number
  keyGenerator?: string
  skipSuccessfulRequests?: boolean
  skipFailedRequests?: boolean
}

// Auth Config
export interface AuthConfig {
  type: 'none' | 'bearer' | 'basic' | 'api_key' | 'oauth2'
  required: boolean
  scopes?: string[]
  roles?: string[]
}

// Monitoring Config
export interface MonitoringConfig {
  enabled: boolean
  metrics: boolean
  logging: boolean
  tracing: boolean
  alerting: boolean
}

// API Client Factory
export interface ApiClientFactory {
  createClient: (config: ApiClientConfig) => ApiClient
  createMockClient: (mocks: ApiMock[]) => ApiClient
  createTestClient: (tests: ApiTest[]) => ApiClient
}

// API Client
export interface ApiClient {
  get: <T>(url: string, config?: RequestConfig) => Promise<ApiResponse<T>>
  post: <T>(url: string, data?: any, config?: RequestConfig) => Promise<ApiResponse<T>>
  put: <T>(url: string, data?: any, config?: RequestConfig) => Promise<ApiResponse<T>>
  patch: <T>(url: string, data?: any, config?: RequestConfig) => Promise<ApiResponse<T>>
  delete: <T>(url: string, config?: RequestConfig) => Promise<ApiResponse<T>>
  head: (url: string, config?: RequestConfig) => Promise<ApiResponse<void>>
  options: (url: string, config?: RequestConfig) => Promise<ApiResponse<void>>
  request: <T>(config: RequestConfig) => Promise<ApiResponse<T>>
  addRequestInterceptor: (interceptor: RequestInterceptor) => void
  addResponseInterceptor: (interceptor: ResponseInterceptor) => void
  removeRequestInterceptor: (id: number) => void
  removeResponseInterceptor: (id: number) => void
  setAuthToken: (token: string) => void
  clearAuthToken: () => void
  setBaseURL: (url: string) => void
  setTimeout: (timeout: number) => void
  setRetries: (retries: number) => void
  setRetryDelay: (delay: number) => void
  enableCaching: (config: CacheConfig) => void
  disableCaching: () => void
  getMetrics: () => ApiMetrics
  getHealth: () => Promise<HealthCheck>
  test: (test: ApiTest) => Promise<boolean>
  mock: (mock: ApiMock) => void
  unmock: (endpoint: string, method: HttpMethod) => void
}