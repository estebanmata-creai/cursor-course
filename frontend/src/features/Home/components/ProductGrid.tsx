// Product Grid Component
// Reusable product grid component for displaying products

import React from 'react'
import { Row, Col, Card, Button, Tag, Typography, Skeleton, Alert, Empty } from 'antd'
import { ShoppingCartOutlined, HeartOutlined, EyeOutlined } from '@ant-design/icons'
import { ProductGridProps } from '../types/home.types'
import { formatCurrency } from '../../../shared/utils/formatters'

const { Meta } = Card
const { Title, Paragraph, Text } = Typography

export const ProductGrid: React.FC<ProductGridProps> = ({
  products,
  loading = false,
  error = null,
  onAddToCart,
  onAddToWishlist,
  onProductClick,
  columns = 4,
  showActions = true
}) => {
  // Handle loading state
  if (loading) {
    return (
      <Row gutter={[24, 24]}>
        {Array.from({ length: columns }).map((_, index) => (
          <Col key={index} xs={24} sm={12} md={8} lg={24 / columns}>
            <Card>
              <Skeleton.Image style={{ width: '100%', height: 200 }} />
              <Skeleton active paragraph={{ rows: 2 }} />
            </Card>
          </Col>
        ))}
      </Row>
    )
  }

  // Handle error state
  if (error) {
    return (
      <Alert
        message="Error Loading Products"
        description={error}
        type="error"
        showIcon
        style={{ marginBottom: 24 }}
      />
    )
  }

  // Handle empty state
  if (!products || products.length === 0) {
    return (
      <Empty
        description="No products available"
        style={{ margin: '40px 0' }}
      />
    )
  }

  // Calculate responsive column spans
  const getColSpan = (baseColumns: number) => {
    const span = 24 / baseColumns
    return {
      xs: 24,
      sm: 12,
      md: 8,
      lg: Math.floor(span),
      xl: Math.floor(span)
    }
  }

  const colSpan = getColSpan(columns)

  return (
    <Row gutter={[24, 24]}>
      {products.map((product) => {
        // Handle missing fields from API
        const primaryImage = null // API doesn't return images yet
        const hasDiscount = false // API doesn't return discount yet
        const displayPrice = parseFloat(product.price)
        const originalPrice = displayPrice

        return (
          <Col key={product.id} {...colSpan}>
            <Card
              hoverable
              style={{ 
                height: '100%',
                display: 'flex',
                flexDirection: 'column'
              }}
              cover={
                <div 
                  style={{ 
                    height: '200px', 
                    overflow: 'hidden',
                    position: 'relative',
                    cursor: 'pointer'
                  }}
                  onClick={() => onProductClick?.(product.id)}
                >
                  {primaryImage ? (
                    <img
                      alt={product.name}
                      src=""
                      style={{ 
                        width: '100%', 
                        height: '100%', 
                        objectFit: 'cover',
                        transition: 'transform 0.3s ease'
                      }}
                      onMouseEnter={(e) => {
                        e.currentTarget.style.transform = 'scale(1.05)'
                      }}
                      onMouseLeave={(e) => {
                        e.currentTarget.style.transform = 'scale(1)'
                      }}
                    />
                  ) : (
                    <div 
                      style={{ 
                        width: '100%', 
                        height: '100%', 
                        backgroundColor: '#f5f5f5',
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                        color: '#999'
                      }}
                    >
                      No Image
                    </div>
                  )}
                  
                  {/* Discount badge */}
                  {hasDiscount && (
                    <div
                      style={{
                        position: 'absolute',
                        top: '8px',
                        right: '8px',
                        backgroundColor: '#ff4d4f',
                        color: 'white',
                        padding: '4px 8px',
                        borderRadius: '4px',
                        fontSize: '12px',
                        fontWeight: 'bold'
                      }}
                    >
                      -0%
                    </div>
                  )}

                  {/* Stock indicator */}
                  {product.stock <= 5 && product.stock > 0 && (
                    <div
                      style={{
                        position: 'absolute',
                        bottom: '8px',
                        left: '8px',
                        backgroundColor: 'rgba(255, 193, 7, 0.9)',
                        color: '#000',
                        padding: '2px 6px',
                        borderRadius: '4px',
                        fontSize: '11px',
                        fontWeight: 'bold'
                      }}
                    >
                      Only {product.stock} left
                    </div>
                  )}

                  {product.stock === 0 && (
                    <div
                      style={{
                        position: 'absolute',
                        top: '50%',
                        left: '50%',
                        transform: 'translate(-50%, -50%)',
                        backgroundColor: 'rgba(0, 0, 0, 0.7)',
                        color: 'white',
                        padding: '8px 16px',
                        borderRadius: '4px',
                        fontSize: '14px',
                        fontWeight: 'bold'
                      }}
                    >
                      Out of Stock
                    </div>
                  )}
                </div>
              }
              actions={showActions ? [
                <Button 
                  key="cart"
                  type="primary"
                  icon={<ShoppingCartOutlined />}
                  onClick={() => onAddToCart?.(product.id)}
                  size="small"
                  disabled={product.stock === 0}
                  style={{ flex: 1 }}
                >
                  Add to Cart
                </Button>,
                <Button
                  key="wishlist"
                  icon={<HeartOutlined />}
                  onClick={() => onAddToWishlist?.(product.id)}
                  size="small"
                  style={{ flex: 1 }}
                >
                  Wishlist
                </Button>,
                <Button
                  key="view"
                  icon={<EyeOutlined />}
                  onClick={() => onProductClick?.(product.id)}
                  size="small"
                  style={{ flex: 1 }}
                >
                  View
                </Button>
              ] : undefined}
              bodyStyle={{ flex: 1, display: 'flex', flexDirection: 'column' }}
            >
              <Meta
                title={
                  <div>
                    <div style={{ marginBottom: '8px', cursor: 'pointer' }}>
                      <Title 
                        level={5} 
                        style={{ 
                          margin: 0,
                          fontSize: '16px',
                          fontWeight: 600,
                          lineHeight: 1.4
                        }}
                        onClick={() => onProductClick?.(product.id)}
                      >
                        {product.name}
                      </Title>
                    </div>
                    <Tag 
                      color="blue" 
                      style={{ 
                        fontSize: '12px',
                        marginBottom: '8px'
                      }}
                    >
                      {product.category}
                    </Tag>
                  </div>
                }
                description={
                  <div style={{ flex: 1, display: 'flex', flexDirection: 'column' }}>
                    <Paragraph 
                      ellipsis={{ rows: 2 }} 
                      style={{ 
                        margin: '8px 0', 
                        color: '#666',
                        fontSize: '14px',
                        lineHeight: 1.4
                      }}
                    >
                      {product.description || 'No description available'}
                    </Paragraph>
                    
                    {/* Price section */}
                    <div style={{ marginTop: 'auto' }}>
                      <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                        <Title 
                          level={4} 
                          style={{ 
                            margin: 0, 
                            color: '#1890ff',
                            fontSize: '18px',
                            fontWeight: 700
                          }}
                        >
                          {formatCurrency(displayPrice)}
                        </Title>
                        
                        {hasDiscount && originalPrice > displayPrice && (
                          <Text 
                            delete 
                            style={{ 
                              color: '#999',
                              fontSize: '14px'
                            }}
                          >
                            {formatCurrency(originalPrice)}
                          </Text>
                        )}
                      </div>
                      
                      {/* Rating - API doesn't return rating yet */}
                      {/* {product.rating && product.rating.count > 0 && (
                        <div style={{ marginTop: '4px', display: 'flex', alignItems: 'center', gap: '4px' }}>
                          <Text style={{ fontSize: '12px', color: '#666' }}>
                            ⭐ {product.rating.average.toFixed(1)} ({product.rating.count})
                          </Text>
                        </div>
                      )} */}
                    </div>
                  </div>
                }
              />
            </Card>
          </Col>
        )
      })}
    </Row>
  )
}
