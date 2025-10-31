// Home Page Hook
// Custom hook for managing Home page state and business logic

import { useState, useEffect, useCallback, useRef } from 'react'
import { HomePageState, HomePageActions, UseHomePageReturn, HomePageConfig, DEFAULT_HOME_CONFIG } from '../types/home.types'
import { useNotification } from '../../../shared/hooks/useNotification'
import { productsApi } from '../../Products/services/productsApi'

// Mock data for other components (timeline, hero, stats)

const MOCK_TIMELINE = [
  {
    id: '1',
    title: 'Day 1: Clean Architecture (Backend)',
    description: 'Implemented clean architecture patterns for the backend',
    status: 'completed' as const,
    date: '2024-01-01',
    color: '#52c41a',
    icon: 'check-circle'
  },
  {
    id: '2',
    title: 'Day 2: Products Feature (Frontend)',
    description: 'Built comprehensive products feature with TypeScript',
    status: 'current' as const,
    date: '2024-01-02',
    color: '#1890ff',
    icon: 'clock-circle'
  },
  {
    id: '3',
    title: 'Day 3: Orders & Cart',
    description: 'Implement shopping cart and order management',
    status: 'upcoming' as const,
    date: '2024-01-03',
    color: '#d9d9d9',
    icon: 'shopping-cart'
  },
  {
    id: '4',
    title: 'Day 4: Authentication',
    description: 'Add user authentication and authorization',
    status: 'upcoming' as const,
    date: '2024-01-04',
    color: '#d9d9d9',
    icon: 'user'
  }
]

const MOCK_HERO_CONTENT = {
  title: 'Welcome to E-commerce Evolution',
  subtitle: 'This is the base project that will evolve into a full-featured e-commerce platform',
  description: '🚀 Day 2: We\'ll connect these products with the real API',
  ctaText: 'Explore Products',
  backgroundColor: 'linear-gradient(135deg, #1890ff 0%, #096dd9 100%)',
  textColor: 'white'
}

const MOCK_STATS = {
  totalProducts: 6,
  totalCategories: 3,
  totalOrders: 0,
  totalCustomers: 0
}

export const useHomePage = (config: HomePageConfig = DEFAULT_HOME_CONFIG): UseHomePageReturn => {
  const [state, setState] = useState<HomePageState>({
    loading: false,
    error: null,
    featuredProducts: [],
    heroContent: MOCK_HERO_CONTENT,
    timeline: MOCK_TIMELINE,
    stats: MOCK_STATS
  })

  const { showNotification } = useNotification()
  
  // Use refs to store latest config values to avoid stale closures
  const configRef = useRef(config)
  configRef.current = config
  
  // Track if initial load has been done to prevent infinite loops
  const hasLoadedRef = useRef(false)
  
  // Store showNotification in a ref to avoid dependency issues
  const showNotificationRef = useRef(showNotification)
  showNotificationRef.current = showNotification

  // Load featured products
  const loadFeaturedProducts = useCallback(async (): Promise<void> => {
    setState(prev => ({ ...prev, loading: true, error: null }))
    
    try {
      // Call real API to get products
      const response = await productsApi.fetchProducts({
        page: 1,
        limit: configRef.current.limits.maxProducts,
        filters: {
          isFeatured: true
        }
      })
      
      setState(prev => ({
        ...prev,
        featuredProducts: response.products,
        loading: false,
        lastUpdated: new Date().toISOString()
      }))
    } catch (error) {
      const errorMessage = error instanceof Error ? error.message : 'Failed to load products'
      setState(prev => ({
        ...prev,
        error: errorMessage,
        loading: false
      }))
      // Use ref to avoid dependency issues
      try {
        showNotificationRef.current({
          type: 'error',
          title: 'Error',
          message: errorMessage
        })
      } catch (notificationError) {
        console.error('Failed to show notification:', notificationError)
      }
    }
  }, []) // No dependencies - use refs for all values

  // Load hero content
  const loadHeroContent = useCallback(async (): Promise<void> => {
    try {
      // Simulate API call
      await new Promise(resolve => setTimeout(resolve, 500))
      
      setState(prev => ({
        ...prev,
        heroContent: MOCK_HERO_CONTENT
      }))
    } catch (error) {
      console.error('Failed to load hero content:', error)
    }
  }, []) // No dependencies needed

  // Load timeline
  const loadTimeline = useCallback(async (): Promise<void> => {
    try {
      // Simulate API call
      await new Promise(resolve => setTimeout(resolve, 500))
      
      const timeline = MOCK_TIMELINE.slice(0, configRef.current.limits.maxTimelineItems)
      
      setState(prev => ({
        ...prev,
        timeline
      }))
    } catch (error) {
      console.error('Failed to load timeline:', error)
    }
  }, []) // No dependencies - use refs

  // Load stats
  const loadStats = useCallback(async (): Promise<void> => {
    try {
      // Simulate API call
      await new Promise(resolve => setTimeout(resolve, 500))
      
      setState(prev => ({
        ...prev,
        stats: MOCK_STATS
      }))
    } catch (error) {
      console.error('Failed to load stats:', error)
    }
  }, [])

  // Refresh all data - simplified to avoid circular dependencies
  const refreshData = useCallback(async (): Promise<void> => {
    const promises = []
    
    if (configRef.current.features.featuredProducts) {
      promises.push(loadFeaturedProducts())
    }
    if (configRef.current.features.hero) {
      promises.push(loadHeroContent())
    }
    if (configRef.current.features.timeline) {
      promises.push(loadTimeline())
    }
    if (configRef.current.features.stats) {
      promises.push(loadStats())
    }
    
    await Promise.all(promises)
  }, [loadFeaturedProducts, loadHeroContent, loadTimeline, loadStats])

  // Event handlers
  const handleAddToCart = useCallback((productId: number): void => {
    const product = state.featuredProducts.find(p => p.id === productId)
    if (product) {
      showNotification({
        type: 'success',
        title: 'Added to Cart',
        message: `${product.name} has been added to your cart`
      })
      // TODO: Implement actual cart functionality
    }
  }, [state.featuredProducts, showNotification])

  const handleAddToWishlist = useCallback((productId: number): void => {
    const product = state.featuredProducts.find(p => p.id === productId)
    if (product) {
      showNotification({
        type: 'success',
        title: 'Added to Wishlist',
        message: `${product.name} has been added to your wishlist`
      })
      // TODO: Implement actual wishlist functionality
    }
  }, [state.featuredProducts, showNotification])

  const handleProductClick = useCallback((productId: number): void => {
    // TODO: Navigate to product detail page
    console.log('Navigate to product:', productId)
  }, [])

  const handleRefresh = useCallback((): void => {
    refreshData()
  }, [refreshData])

  // Store callbacks in refs for stability
  const loadFeaturedProductsRef = useRef(loadFeaturedProducts)
  const loadHeroContentRef = useRef(loadHeroContent)
  const loadTimelineRef = useRef(loadTimeline)
  const loadStatsRef = useRef(loadStats)
  
  loadFeaturedProductsRef.current = loadFeaturedProducts
  loadHeroContentRef.current = loadHeroContent
  loadTimelineRef.current = loadTimeline
  loadStatsRef.current = loadStats
  
  // Load data on mount - use refs to access latest values without causing re-renders
  useEffect(() => {
    // Skip if already loaded to prevent infinite loops
    if (hasLoadedRef.current) return
    
    let isMounted = true
    hasLoadedRef.current = true
    
    const loadData = async () => {
      if (!isMounted) return
      
      setState(prev => ({ ...prev, loading: true, error: null }))
      
      const promises = []
      
      if (configRef.current.features.featuredProducts) {
        promises.push(loadFeaturedProductsRef.current())
      }
      if (configRef.current.features.hero) {
        promises.push(loadHeroContentRef.current())
      }
      if (configRef.current.features.timeline) {
        promises.push(loadTimelineRef.current())
      }
      if (configRef.current.features.stats) {
        promises.push(loadStatsRef.current())
      }
      
      await Promise.all(promises)
    }
    
    loadData()
    
    return () => {
      isMounted = false
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []) // Only run once on mount, ignore stable callback dependencies

  const actions: HomePageActions = {
    loadFeaturedProducts,
    loadHeroContent,
    loadTimeline,
    loadStats,
    refreshData
  }

  const handlers = {
    handleAddToCart,
    handleAddToWishlist,
    handleProductClick,
    handleRefresh
  }

  return {
    state,
    actions,
    handlers
  }
}
