// Product Types
// Comprehensive type definitions for the Products feature

// API Product Interface - matches the actual API response
export interface Product {
  id: number
  name: string
  description?: string
  price: string // API returns as string (Decimal)
  currency: string
  stock: number
  min_stock?: number
  max_stock?: number
  category: string // API returns as string, not object
  category_slug: string
  sku: string
  is_active: boolean
  is_featured: boolean
  created_at: string
  updated_at: string
}

// Full Product Interface - for future use with expanded API
export interface ProductFull {
  id: number
  name: string
  description: string
  shortDescription?: string
  price: number
  originalPrice?: number
  discount?: number
  discountPercentage?: number
  category: ProductCategory
  subcategory?: ProductSubcategory
  brand?: ProductBrand
  sku: string
  barcode?: string
  stock: number
  minStock?: number
  maxStock?: number
  weight?: number
  dimensions?: ProductDimensions
  images: ProductImage[]
  specifications: ProductSpecification[]
  attributes: ProductAttribute[]
  variants?: ProductVariant[]
  rating: ProductRating
  reviews: ProductReview[]
  tags: string[]
  isActive: boolean
  isFeatured: boolean
  isDigital: boolean
  isDownloadable: boolean
  downloadLimit?: number
  downloadExpiry?: number
  warranty?: ProductWarranty
  shipping?: ProductShipping
  seo: ProductSEO
  createdAt: string
  updatedAt: string
  publishedAt?: string
}

// Product Category
export interface ProductCategory {
  id: number
  name: string
  slug: string
  description?: string
  image?: string
  icon?: string
  parentId?: number
  level: number
  path: string
  isActive: boolean
  sortOrder: number
  seo: CategorySEO
  createdAt: string
  updatedAt: string
}

// Product Subcategory
export interface ProductSubcategory {
  id: number
  name: string
  slug: string
  description?: string
  categoryId: number
  isActive: boolean
  sortOrder: number
  createdAt: string
  updatedAt: string
}

// Product Brand
export interface ProductBrand {
  id: number
  name: string
  slug: string
  description?: string
  logo?: string
  website?: string
  isActive: boolean
  sortOrder: number
  createdAt: string
  updatedAt: string
}

// Product Image
export interface ProductImage {
  id: number
  productId: number
  url: string
  alt: string
  title?: string
  caption?: string
  isPrimary: boolean
  order: number
  size: number
  width: number
  height: number
  format: string
  createdAt: string
}

// Product Dimensions
export interface ProductDimensions {
  length: number
  width: number
  height: number
  unit: 'cm' | 'in' | 'mm'
}

// Product Specification
export interface ProductSpecification {
  id: number
  name: string
  value: string
  unit?: string
  type: 'text' | 'number' | 'boolean' | 'date'
  group?: string
  isRequired: boolean
  sortOrder: number
}

// Product Attribute
export interface ProductAttribute {
  id: number
  name: string
  value: string
  type: 'color' | 'size' | 'material' | 'style' | 'custom'
  isVariant: boolean
  sortOrder: number
}

// Product Variant
export interface ProductVariant {
  id: number
  productId: number
  sku: string
  name: string
  price: number
  originalPrice?: number
  stock: number
  attributes: Record<string, string>
  images: ProductImage[]
  isActive: boolean
  createdAt: string
  updatedAt: string
}

// Product Rating
export interface ProductRating {
  average: number
  count: number
  distribution: {
    5: number
    4: number
    3: number
    2: number
    1: number
  }
}

// Product Review
export interface ProductReview {
  id: number
  productId: number
  userId: number
  userName: string
  userAvatar?: string
  rating: number
  title: string
  comment: string
  isVerified: boolean
  isHelpful: number
  isNotHelpful: number
  images?: string[]
  createdAt: string
  updatedAt: string
}

// Product Warranty
export interface ProductWarranty {
  type: 'manufacturer' | 'seller' | 'extended'
  duration: number
  unit: 'days' | 'months' | 'years'
  description?: string
  terms?: string
}

// Product Shipping
export interface ProductShipping {
  weight: number
  dimensions: ProductDimensions
  freeShipping: boolean
  shippingClass?: string
  handlingTime: number
  restrictions?: string[]
}

// Product SEO
export interface ProductSEO {
  title?: string
  description?: string
  keywords?: string[]
  canonicalUrl?: string
  ogImage?: string
}

// Category SEO
export interface CategorySEO {
  title?: string
  description?: string
  keywords?: string[]
  canonicalUrl?: string
}

// Product Filters
export interface ProductFilters {
  category?: string
  subcategory?: string
  brand?: string
  minPrice?: number
  maxPrice?: number
  rating?: number
  inStock?: boolean
  isFeatured?: boolean
  isDigital?: boolean
  tags?: string[]
  attributes?: Record<string, string[]>
  dateRange?: {
    from: string
    to: string
  }
}

// Product Search Parameters
export interface ProductSearchParams {
  query?: string
  filters?: ProductFilters
  sortBy?: ProductSortBy
  sortOrder?: 'asc' | 'desc'
  page?: number
  limit?: number
  facets?: string[]
}

// Product Sort Options
export type ProductSortBy = 
  | 'name'
  | 'price'
  | 'rating'
  | 'createdAt'
  | 'updatedAt'
  | 'popularity'
  | 'sales'
  | 'stock'

// Product List Response
export interface ProductListResponse {
  products: Product[]
  total: number
  page: number
  limit: number
  totalPages: number
  hasNext: boolean
  hasPrev: boolean
  facets: ProductFacets
  filters: ProductFilters
}

// Product Facets
export interface ProductFacets {
  categories: FacetItem[]
  brands: FacetItem[]
  priceRanges: PriceRange[]
  ratings: FacetItem[]
  attributes: Record<string, FacetItem[]>
}

// Facet Item
export interface FacetItem {
  value: string
  label: string
  count: number
  selected?: boolean
}

// Price Range
export interface PriceRange {
  min: number
  max: number
  count: number
  label: string
}

// Form Types
export interface CreateProductRequest {
  name: string
  description: string
  shortDescription?: string
  price: number
  originalPrice?: number
  categoryId: number
  subcategoryId?: number
  brandId?: number
  sku: string
  barcode?: string
  stock: number
  minStock?: number
  maxStock?: number
  weight?: number
  dimensions?: ProductDimensions
  images: Omit<ProductImage, 'id' | 'productId' | 'createdAt'>[]
  specifications: Omit<ProductSpecification, 'id'>[]
  attributes: Omit<ProductAttribute, 'id'>[]
  tags: string[]
  isActive: boolean
  isFeatured: boolean
  isDigital: boolean
  isDownloadable: boolean
  downloadLimit?: number
  downloadExpiry?: number
  warranty?: ProductWarranty
  shipping?: ProductShipping
  seo: ProductSEO
}

export interface UpdateProductRequest extends Partial<CreateProductRequest> {
  id: number
}

// Product State
export interface ProductsState {
  items: Product[]
  currentProduct: Product | null
  categories: ProductCategory[]
  brands: ProductBrand[]
  loading: boolean
  error: string | null
  filters: ProductFilters
  searchQuery: string
  sortBy: ProductSortBy
  sortOrder: 'asc' | 'desc'
  pagination: {
    page: number
    limit: number
    total: number
    totalPages: number
  }
  facets: ProductFacets
}

// Product Actions
export interface ProductActions {
  fetchProducts: (params?: ProductSearchParams) => Promise<void>
  fetchProductById: (id: number) => Promise<void>
  createProduct: (product: CreateProductRequest) => Promise<void>
  updateProduct: (id: number, product: UpdateProductRequest) => Promise<void>
  deleteProduct: (id: number) => Promise<void>
  setFilters: (filters: ProductFilters) => void
  setSearchQuery: (query: string) => void
  setSortBy: (sortBy: ProductSortBy) => void
  setSortOrder: (order: 'asc' | 'desc') => void
  setPage: (page: number) => void
  setLimit: (limit: number) => void
  clearFilters: () => void
  resetState: () => void
}