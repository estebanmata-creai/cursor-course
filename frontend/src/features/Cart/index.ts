// Cart Feature - Public API
// This file exports the public interface of the Cart feature

// Components
export { default as CartItemComponent } from './components/CartItem'
export { default as CartSummary } from './components/CartSummary'
export { default as CartDrawer } from './components/CartDrawer'
export { default as AddToCartButton } from './components/AddToCartButton'

// Hooks
export { useCart } from './hooks/useCart'
export { useCartActions } from './hooks/useCartActions'
export { useCartPersistence } from './hooks/useCartPersistence'

// Services
export { cartApi } from './services/cartApi'
export { cartStorage } from './services/cartStorage'

// Store
export { cartSlice } from './store/cartSlice'
export { selectCartItems, selectCartTotal, selectCartCount } from './store/selectors'

// Types
export type { CartItem, CartSummary as CartSummaryType } from './types/cart.types'

// Utils
export { calculateCartTotal, calculateItemTotal } from './utils/calculations'
export { validateCartItem } from './utils/validators'
