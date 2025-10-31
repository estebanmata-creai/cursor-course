// Home Page Component
// Refactored Home page with proper TypeScript practices and clean architecture

import React, { useMemo } from 'react'
import { Typography, Spin, Alert, Button, Space } from 'antd'
import { ReloadOutlined } from '@ant-design/icons'
import { useHomePage } from '../hooks/useHomePage'
import { HeroSection } from '../components/HeroSection'
import { ProductGrid } from '../components/ProductGrid'
import { TimelineSection } from '../components/TimelineSection'
import { HomePageProps, DEFAULT_HOME_CONFIG } from '../types/home.types'

const { Title } = Typography

export const HomePage: React.FC<HomePageProps> = ({
  className = '',
  showHero = true,
  showTimeline = true,
  showStats = false,
  maxProducts = 6
}) => {
  // Merge props with default config - memoize to prevent infinite loops
  const config = useMemo(() => ({
    ...DEFAULT_HOME_CONFIG,
    features: {
      ...DEFAULT_HOME_CONFIG.features,
      hero: showHero,
      timeline: showTimeline,
      stats: showStats
    },
    limits: {
      ...DEFAULT_HOME_CONFIG.limits,
      maxProducts
    }
  }), [showHero, showTimeline, showStats, maxProducts])

  const { state, handlers } = useHomePage(config)

  // Handle refresh action
  const handleRefresh = () => {
    handlers.handleRefresh()
  }

  // Handle CTA action
  const handleExploreProducts = () => {
    // Scroll to products section
    const productsSection = document.getElementById('featured-products')
    if (productsSection) {
      productsSection.scrollIntoView({ behavior: 'smooth' })
    }
  }

  // Enhanced hero content with CTA
  const heroContent = {
    ...state.heroContent,
    ctaText: 'Explore Products',
    ctaAction: handleExploreProducts
  }

  return (
    <div className={className}>
      {/* Hero Section */}
      {config.features.hero && (
        <HeroSection 
          content={heroContent}
          className="home-hero-section"
        />
      )}

      {/* Featured Products Section */}
      {config.features.featuredProducts && (
        <div id="featured-products">
          <div style={{ 
            display: 'flex', 
            justifyContent: 'space-between', 
            alignItems: 'center',
            marginBottom: '24px'
          }}>
            <Title level={2} style={{ margin: 0 }}>
              Featured Products
            </Title>
            
            <Space>
              <Button 
                icon={<ReloadOutlined />} 
                onClick={handleRefresh}
                loading={state.loading}
                size="small"
              >
                Refresh
              </Button>
            </Space>
          </div>

          {/* Error State */}
          {state.error && (
            <Alert
              message="Error Loading Products"
              description={state.error}
              type="error"
              showIcon
              action={
                <Button size="small" onClick={handleRefresh}>
                  Retry
                </Button>
              }
              style={{ marginBottom: 24 }}
            />
          )}

          {/* Loading State */}
          {state.loading && !state.error && (
            <div style={{ textAlign: 'center', padding: '40px 0' }}>
              <Spin size="large" />
              <div style={{ marginTop: 16, color: '#666' }}>
                Loading featured products...
              </div>
            </div>
          )}

          {/* Products Grid */}
          {!state.loading && !state.error && (
            <ProductGrid
              products={state.featuredProducts}
              loading={state.loading}
              error={state.error}
              onAddToCart={handlers.handleAddToCart}
              onAddToWishlist={handlers.handleAddToWishlist}
              onProductClick={handlers.handleProductClick}
              columns={config.ui.productColumns}
              showActions={config.ui.showProductActions}
            />
          )}
        </div>
      )}

      {/* Timeline Section */}
      {config.features.timeline && (
        <TimelineSection 
          items={state.timeline}
          title="Project Evolution Timeline"
          className="home-timeline-section"
        />
      )}

      {/* Stats Section - Placeholder for future implementation */}
      {config.features.stats && (
        <div style={{ 
          marginTop: '60px', 
          padding: '40px',
          background: 'white',
          borderRadius: '8px',
          textAlign: 'center'
        }}>
          <Title level={3}>Project Statistics</Title>
          <div style={{ marginTop: '24px' }}>
            <p>Stats feature coming soon...</p>
          </div>
        </div>
      )}
    </div>
  )
}

export default HomePage
