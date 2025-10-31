// ProductCard Component
// Reusable product card component for displaying product information

import React from 'react'
import { Card, Button, Tag, Typography, Space, Image } from 'antd'
import { ShoppingCartOutlined, HeartOutlined, EyeOutlined } from '@ant-design/icons'
import { Product } from '../types/product.types'
import { formatCurrency } from '@shared/utils/formatters'

const { Title, Text, Paragraph } = Typography
const { Meta } = Card

interface ProductCardProps {
  product: Product
  onAddToCart: (productId: number) => void
  onAddToWishlist: (productId: number) => void
  onViewDetails: (productId: number) => void
  loading?: boolean
  showActions?: boolean
  size?: 'small' | 'default' | 'large'
}

export const ProductCard: React.FC<ProductCardProps> = ({
  product,
  onAddToCart,
  onAddToWishlist,
  onViewDetails,
  loading = false,
  showActions = true,
  size = 'default'
}) => {
  const handleAddToCart = () => {
    onAddToCart(product.id)
  }

  const handleAddToWishlist = () => {
    onAddToWishlist(product.id)
  }

  const handleViewDetails = () => {
    onViewDetails(product.id)
  }

  const getCardSize = () => {
    switch (size) {
      case 'small':
        return { width: 200, height: 300 }
      case 'large':
        return { width: 350, height: 450 }
      default:
        return { width: 280, height: 400 }
    }
  }

  const cardSize = getCardSize()

  return (
    <Card
      hoverable
      loading={loading}
      style={{ 
        width: cardSize.width,
        height: cardSize.height,
        margin: '8px'
      }}
      cover={
        <div style={{ height: '200px', overflow: 'hidden', position: 'relative' }}>
          <Image
            alt={product.name}
            src=""
            fallback="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMIAAADDCAYAAADQvc6UAAABRWlDQ1BJQ0MgUHJvZmlsZQAAKJFjYGASSSwoyGFhYGDIzSspCnJ3UoiIjFJgf8LAwSDCIMogwMCcmFxc4BgQ4ANUwgCjUcG3awyMIPqyLsis7PPOq3QdDFcvjV3jOD1boQVTPQrgSkktTgbSf4A4LbmgqISBgTEFyFYuLykAsTuAbJEioKOA7DkgdjqEvQHEToKwj4DVhAQ5A9k3gGyB5IxEoBmML4BsnSQk8XQkNtReEOBxcfXxUQg1Mjc0dyHgXNJBSWpFCYh2zi+oLMpMzyhRqASBKKBgtPjHxsHO4sI2HQUoA3K2BgYOdQCMfHosUjsJ4B8TkhktjMWEuIyODxWY2lw3xcJgcKBgxJhUFiUDwSD8UyBSzFwPDNkMHYwjQHB/4dA8NcQwMf9sJz4FgYOPcQWJRYlwBzB+S1kxcZTYvIWFjYH/+3/LYH4+x14GBv0HOD9YAI/FlJmD2EQ6/AAADhlWElmTU0AKgAAAAgAAYdpAAQAAAABAAAAGgAAAAAAAqACAAQAAAABAAAAwqADAAQAAAABAAAAwwAAAAD9b/HnAAAHlklEQVR4Ae3dP3Ik1RnG4W+FgYxN"
            style={{ 
              width: '100%', 
              height: '100%', 
              objectFit: 'cover' 
            }}
            preview={false}
          />
          {/* Discount badge - API doesn't support this yet */}
          {product.is_featured && (
            <Tag
              color="gold"
              style={{
                position: 'absolute',
                top: 8,
                left: 8
              }}
            >
              Featured
            </Tag>
          )}
        </div>
      }
      actions={
        showActions ? [
          <Button
            key="cart"
            type="primary"
            icon={<ShoppingCartOutlined />}
            onClick={handleAddToCart}
            size="small"
            loading={loading}
          >
            Add to Cart
          </Button>,
          <Button
            key="wishlist"
            icon={<HeartOutlined />}
            onClick={handleAddToWishlist}
            size="small"
          >
            Wishlist
          </Button>,
          <Button
            key="view"
            icon={<EyeOutlined />}
            onClick={handleViewDetails}
            size="small"
          >
            View
          </Button>
        ] : undefined
      }
    >
      <Meta
        title={
          <div>
            <Title level={5} ellipsis={{ rows: 2 }}>
              {product.name}
            </Title>
            <Space>
              <Tag color="blue">{product.category}</Tag>
              {/* Brand - API doesn't support this yet */}
            </Space>
          </div>
        }
        description={
          <div>
            <Paragraph
              ellipsis={{ rows: 2 }}
              style={{ margin: '8px 0', color: '#666' }}
            >
              {product.description}
            </Paragraph>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <div>
                <Title level={4} style={{ margin: 0, color: '#1890ff' }}>
                  {formatCurrency(parseFloat(product.price))}
                </Title>
                {/* Original price - API doesn't support this yet */}
              </div>
              {/* Rating - API doesn't support this yet */}
            </div>
            <div style={{ marginTop: '8px' }}>
              <Text type="secondary" style={{ fontSize: '12px' }}>
                Stock: {product.stock} units
              </Text>
            </div>
          </div>
        }
      />
    </Card>
  )
}

export default ProductCard
