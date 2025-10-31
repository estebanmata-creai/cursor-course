// Route Configuration
// Centralized route definitions and configuration

import { lazy } from 'react'
import { RouteObject } from 'react-router-dom'

// Lazy load pages for code splitting
const HomePage = lazy(() => import('@features/Home/pages/HomePage'))
const ProductsPage = lazy(() => import('@/pages/ProductsPage'))
const ProductDetailPage = lazy(() => import('@/pages/ProductDetailPage'))
const CartPage = lazy(() => import('@/pages/CartPage'))
const CheckoutPage = lazy(() => import('@/pages/CheckoutPage'))
const OrdersPage = lazy(() => import('@/pages/OrdersPage'))
const OrderDetailPage = lazy(() => import('@/pages/OrderDetailPage'))
const LoginPage = lazy(() => import('@/pages/LoginPage'))
const RegisterPage = lazy(() => import('@/pages/RegisterPage'))
const ProfilePage = lazy(() => import('@/pages/ProfilePage'))
const NotFoundPage = lazy(() => import('@/pages/NotFoundPage'))

// Public routes (accessible without authentication)
export const publicRoutes: RouteObject[] = [
  {
    path: '/',
    element: <HomePage />,
  },
  {
    path: '/products',
    element: <ProductsPage />,
  },
  {
    path: '/products/:id',
    element: <ProductDetailPage />,
  },
  {
    path: '/login',
    element: <LoginPage />,
  },
  {
    path: '/register',
    element: <RegisterPage />,
  },
  {
    path: '/404',
    element: <NotFoundPage />,
  },
]

// Protected routes (require authentication)
export const protectedRoutes: RouteObject[] = [
  {
    path: '/cart',
    element: <CartPage />,
  },
  {
    path: '/checkout',
    element: <CheckoutPage />,
  },
  {
    path: '/orders',
    element: <OrdersPage />,
  },
  {
    path: '/orders/:id',
    element: <OrderDetailPage />,
  },
  {
    path: '/profile',
    element: <ProfilePage />,
  },
]

// Admin routes (require admin role)
export const adminRoutes: RouteObject[] = [
  {
    path: '/admin',
    children: [
      {
        path: 'products',
        element: <div>Admin Products</div>, // TODO: Implement AdminProductsPage
      },
      {
        path: 'orders',
        element: <div>Admin Orders</div>, // TODO: Implement AdminOrdersPage
      },
      {
        path: 'users',
        element: <div>Admin Users</div>, // TODO: Implement AdminUsersPage
      },
    ],
  },
]

// All routes combined
export const allRoutes: RouteObject[] = [
  ...publicRoutes,
  ...protectedRoutes,
  ...adminRoutes,
  {
    path: '*',
    element: <NotFoundPage />,
  },
]
