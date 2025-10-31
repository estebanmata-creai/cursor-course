// Products API Service
// Strongly-typed API client for products endpoints

import apiClient from '@shared/services/apiClient'
import {
  Product,
  ProductListResponse,
  ProductSearchParams,
} from '../types/product.types'

// Base path for products API
const BASE_PATH = '/products'

export interface FetchProductsParams extends ProductSearchParams {}

export async function fetchProducts(
  params: FetchProductsParams = {}
): Promise<ProductListResponse> {
  const query = new URLSearchParams()
  if (params.query) query.set('search', params.query)
  if (params.sortBy) query.set('sort_by', params.sortBy)
  if (params.sortOrder) query.set('sort_order', params.sortOrder)
  if (params.page !== undefined) query.set('page', String(params.page))
  if (params.limit !== undefined) query.set('page_size', String(params.limit))
  if (params.facets && params.facets.length > 0) query.set('facets', params.facets.join(','))

  // Basic filter mapping (flatten simple fields)
  if (params.filters) {
    const { category, subcategory, brand, minPrice, maxPrice, rating, inStock, isFeatured, isDigital, tags } = params.filters
    if (category) query.set('category', category)
    if (subcategory) query.set('subcategory', subcategory)
    if (brand) query.set('brand', brand)
    if (minPrice !== undefined) query.set('min_price', String(minPrice))
    if (maxPrice !== undefined) query.set('max_price', String(maxPrice))
    if (rating !== undefined) query.set('rating', String(rating))
    if (inStock !== undefined) query.set('in_stock', String(inStock))
    if (isFeatured !== undefined) query.set('is_featured', String(isFeatured))
    if (isDigital !== undefined) query.set('is_digital', String(isDigital))
    if (tags && tags.length) query.set('tags', tags.join(','))
  }

  const url = query.toString() ? `${BASE_PATH}?${query.toString()}` : BASE_PATH
  return apiClient.get<ProductListResponse>(url)
}

export async function fetchProductById(id: number): Promise<Product> {
  return apiClient.get<Product>(`${BASE_PATH}/${id}`)
}

export async function searchProducts(
  params: FetchProductsParams
): Promise<ProductListResponse> {
  return fetchProducts(params)
}

export const productsApi = {
  fetchProducts,
  fetchProductById,
  searchProducts,
}

export default productsApi


