// App Router Component
// Main router configuration with lazy loading and error boundaries

import React, { Suspense } from 'react'
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import { Spin } from 'antd'
import { allRoutes } from './routes'
import { ProtectedRoute } from '@features/Auth'
import { ErrorBoundary } from '@shared/components'

// Loading fallback component
const LoadingFallback = () => (
  <div style={{ 
    display: 'flex', 
    justifyContent: 'center', 
    alignItems: 'center', 
    height: '100vh' 
  }}>
    <Spin size="large" />
  </div>
)

// Error fallback component
const ErrorFallback = ({ error, resetError }: { error: Error; resetError: () => void }) => (
  <div style={{ 
    display: 'flex', 
    flexDirection: 'column', 
    justifyContent: 'center', 
    alignItems: 'center', 
    height: '100vh',
    padding: '20px'
  }}>
    <h2>Something went wrong</h2>
    <p>{error.message}</p>
    <button onClick={resetError}>Try again</button>
  </div>
)

// Route renderer with error boundary
const RouteRenderer = ({ route }: { route: any }) => {
  if (route.children) {
    return (
      <Routes>
        {route.children.map((child: any, index: number) => (
          <Route key={index} path={child.path} element={child.element} />
        ))}
      </Routes>
    )
  }
  return route.element
}

// Main App Router
export const AppRouter: React.FC = () => {
  return (
    <BrowserRouter>
      <ErrorBoundary fallback={ErrorFallback}>
        <Suspense fallback={<LoadingFallback />}>
          <Routes>
            {allRoutes.map((route, index) => (
              <Route
                key={index}
                path={route.path}
                element={
                  route.path?.includes('/admin') ? (
                    <ProtectedRoute requiredRole="admin">
                      <RouteRenderer route={route} />
                    </ProtectedRoute>
                  ) : route.path?.includes('/cart') || 
                      route.path?.includes('/checkout') || 
                      route.path?.includes('/orders') || 
                      route.path?.includes('/profile') ? (
                    <ProtectedRoute>
                      <RouteRenderer route={route} />
                    </ProtectedRoute>
                  ) : (
                    <RouteRenderer route={route} />
                  )
                }
              />
            ))}
            <Route path="*" element={<Navigate to="/404" replace />} />
          </Routes>
        </Suspense>
      </ErrorBoundary>
    </BrowserRouter>
  )
}

export default AppRouter
