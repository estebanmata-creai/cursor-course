// Home Feature Types
// Type definitions for the Home feature components and functionality

import { Product } from '../../Products/types/product.types'
import { LoadingState } from '../../../shared/types/common.types'

// Home Page State
export interface HomePageState extends LoadingState {
  featuredProducts: Product[]
  heroContent: HeroContent
  timeline: TimelineItem[]
  stats: HomeStats
}

// Hero Section Content
export interface HeroContent {
  title: string
  subtitle: string
  description: string
  ctaText?: string
  ctaAction?: () => void
  backgroundImage?: string
  backgroundColor?: string
  textColor?: string
}

// Timeline Item
export interface TimelineItem {
  id: string
  title: string
  description?: string
  status: 'completed' | 'current' | 'upcoming'
  date: string
  color?: string
  icon?: string
}

// Home Statistics
export interface HomeStats {
  totalProducts: number
  totalCategories: number
  totalOrders: number
  totalCustomers: number
}

// Home Page Props
export interface HomePageProps {
  className?: string
  showHero?: boolean
  showTimeline?: boolean
  showStats?: boolean
  maxProducts?: number
}

// Product Grid Props
export interface ProductGridProps {
  products: Product[]
  loading?: boolean
  error?: string | null
  onAddToCart?: (productId: number) => void
  onAddToWishlist?: (productId: number) => void
  onProductClick?: (productId: number) => void
  columns?: number
  showActions?: boolean
}

// Hero Section Props
export interface HeroSectionProps {
  content: HeroContent
  className?: string
}

// Timeline Section Props
export interface TimelineSectionProps {
  items: TimelineItem[]
  title?: string
  className?: string
}

// Stats Section Props
export interface StatsSectionProps {
  stats: HomeStats
  title?: string
  className?: string
}

// Home Page Actions
export interface HomePageActions {
  loadFeaturedProducts: () => Promise<void>
  loadHeroContent: () => Promise<void>
  loadTimeline: () => Promise<void>
  loadStats: () => Promise<void>
  refreshData: () => Promise<void>
}

// Home Page Hook Return Type
export interface UseHomePageReturn {
  state: HomePageState
  actions: HomePageActions
  handlers: {
    handleAddToCart: (productId: number) => void
    handleAddToWishlist: (productId: number) => void
    handleProductClick: (productId: number) => void
    handleRefresh: () => void
  }
}

// Home Page Configuration
export interface HomePageConfig {
  features: {
    hero: boolean
    timeline: boolean
    stats: boolean
    featuredProducts: boolean
  }
  limits: {
    maxProducts: number
    maxTimelineItems: number
  }
  ui: {
    productColumns: number
    showProductActions: boolean
    heroHeight: string
  }
}

// Default Configuration
export const DEFAULT_HOME_CONFIG: HomePageConfig = {
  features: {
    hero: true,
    timeline: true,
    stats: false,
    featuredProducts: true
  },
  limits: {
    maxProducts: 6,
    maxTimelineItems: 4
  },
  ui: {
    productColumns: 4,
    showProductActions: true,
    heroHeight: '400px'
  }
}
