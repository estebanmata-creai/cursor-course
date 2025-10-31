// ProductGrid Component
// Typed, reusable grid that handles loading and error states

import React from 'react'
import { Row, Col, Alert, Empty, Skeleton } from 'antd'
import { Product } from '../types/product.types'
import { ProductCard } from './ProductCard'

interface ProductGridProps {
  products?: Product[]
  loading?: boolean
  error?: string | null
  columns?: number
  onAddToCart?: (productId: number) => void
  onAddToWishlist?: (productId: number) => void
  onViewDetails?: (productId: number) => void
}

export const ProductGrid: React.FC<ProductGridProps> = ({
  products = [],
  loading = false,
  error = null,
  columns = 4,
  onAddToCart,
  onAddToWishlist,
  onViewDetails,
}) => {
  if (error) {
    return (
      <Alert
        message="Error loading products"
        description={error}
        type="error"
        showIcon
        style={{ marginBottom: 24 }}
      />
    )
  }

  if (loading) {
    return (
      <Row gutter={[16, 16]}>
        {Array.from({ length: columns * 2 }).map((_, i) => (
          <Col key={i} xs={24} sm={12} md={12} lg={24 / columns}>
            <Skeleton active avatar paragraph={{ rows: 4 }} />
          </Col>
        ))}
      </Row>
    )
  }

  if (!products.length) {
    return <Empty description="No products found" />
  }

  const span = Math.floor(24 / columns)

  return (
    <Row gutter={[16, 16]}>
      {products.map((product) => (
        <Col key={product.id} xs={24} sm={12} md={12} lg={span}>
          <ProductCard
            product={product}
            onAddToCart={onAddToCart || (() => {})}
            onAddToWishlist={onAddToWishlist || (() => {})}
            onViewDetails={onViewDetails || (() => {})}
          />
        </Col>
      ))}
    </Row>
  )
}

export default ProductGrid


