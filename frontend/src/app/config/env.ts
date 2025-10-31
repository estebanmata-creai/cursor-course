// Environment Configuration
// Centralized environment variables and configuration

export const config = {
  // API Configuration
  api: {
    baseUrl: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000',
    timeout: 10000,
    retryAttempts: 3,
  },
  
  // App Configuration
  app: {
    name: 'E-commerce Evolution',
    version: '1.0.0',
    environment: import.meta.env.MODE || 'development',
  },
  
  // Feature Flags
  features: {
    enableAnalytics: import.meta.env.VITE_ENABLE_ANALYTICS === 'true',
    enableErrorReporting: import.meta.env.VITE_ENABLE_ERROR_REPORTING === 'true',
    enablePerformanceMonitoring: import.meta.env.VITE_ENABLE_PERFORMANCE_MONITORING === 'true',
  },
  
  // Storage Configuration
  storage: {
    authTokenKey: 'auth_token',
    cartKey: 'cart_items',
    userPreferencesKey: 'user_preferences',
  },
  
  // UI Configuration
  ui: {
    theme: {
      primaryColor: '#1890ff',
      borderRadius: 6,
    },
    pagination: {
      defaultPageSize: 12,
      maxPageSize: 100,
    },
  },
} as const

export type Config = typeof config
