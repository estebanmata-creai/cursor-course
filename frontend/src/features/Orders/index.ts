// Orders Feature - Public API
// This file exports the public interface of the Orders feature

// Components
export { default as OrderList } from './components/OrderList'
export { default as OrderItemComponent } from './components/OrderItem'
export { default as OrderStatus } from './components/OrderStatus'
export { default as OrderTracking } from './components/OrderTracking'

// Hooks
export { useOrders } from './hooks/useOrders'
export { useOrderActions } from './hooks/useOrderActions'

// Services
export { ordersApi } from './services/ordersApi'

// Store
export { ordersSlice } from './store/ordersSlice'
export { selectOrders, selectOrderById, selectOrdersLoading } from './store/selectors'

// Types
export type { Order, OrderItem, OrderStatus as OrderStatusType } from './types/order.types'

// Utils
export { formatOrderDate, formatOrderStatus } from './utils/formatters'
