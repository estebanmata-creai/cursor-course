// useProducts Hook
// React Query hooks for products list and detail

import { useMemo } from 'react'
import { useQuery, UseQueryOptions } from '@tanstack/react-query'
import { productsApi } from '../services/productsApi'
import { Product, ProductListResponse, ProductSearchParams } from '../types/product.types'

const PRODUCTS_QUERY_KEY = 'products'
const PRODUCT_QUERY_KEY = 'product'

export interface UseProductsOptions extends ProductSearchParams {
  enabled?: boolean
}

export function useProducts(options: UseProductsOptions = {}) {
  const {
    query,
    filters,
    sortBy,
    sortOrder,
    page = 1,
    limit = 12,
    facets,
    enabled = true,
  } = options

  const queryKey = useMemo(() => [
    PRODUCTS_QUERY_KEY,
    { query, filters, sortBy, sortOrder, page, limit, facets }
  ], [query, filters, sortBy, sortOrder, page, limit, facets])

  const queryResult = useQuery<ProductListResponse>({
    queryKey,
    queryFn: () => productsApi.fetchProducts({ query, filters, sortBy, sortOrder, page, limit, facets }),
    enabled,
    keepPreviousData: true,
    staleTime: 30_000,
  } as UseQueryOptions<ProductListResponse>)

  return queryResult
}

export function useProduct(id?: number, options?: { enabled?: boolean }) {
  const enabled = Boolean(id) && (options?.enabled ?? true)

  const queryResult = useQuery<Product>({
    queryKey: [PRODUCT_QUERY_KEY, id],
    queryFn: () => productsApi.fetchProductById(id as number),
    enabled,
    staleTime: 60_000,
  } as UseQueryOptions<Product>)

  return queryResult
}


