// Products Feature Public API

export * from './types/product.types'
export * from './services/productsApi'
export * from './hooks/useProducts'
export * from './components/ProductCard'
export * from './components/ProductGrid'

// Products Feature - Public API
// This file exports the public interface of the Products feature

// Components
export { default as ProductCard } from './components/ProductCard'
export { default as ProductList } from './components/ProductList'
export { default as ProductFilters } from './components/ProductFilters'
export { default as ProductSearch } from './components/ProductSearch'
export { default as ProductSkeleton } from './components/ProductSkeleton'

// Hooks
export { useProducts } from './hooks/useProducts'
export { useProductSearch } from './hooks/useProductSearch'
export { useProductFilters } from './hooks/useProductFilters'

// Services
export { productsApi } from './services/productsApi'
export { productCache } from './services/productCache'

// Store
export { productsSlice } from './store/productsSlice'
export { selectProducts, selectProductById, selectProductsLoading } from './store/selectors'

// Types
export type { Product, ProductCategory, ProductFilters as ProductFiltersType } from './types/product.types'

// Utils
export { formatPrice, formatProductName } from './utils/formatters'
export { validateProduct } from './utils/validators'
