// Loading Component
// Reusable loading component with different variants

import React from 'react'
import { Spin, Skeleton } from 'antd'
import { LoadingOutlined } from '@ant-design/icons'

interface LoadingProps {
  size?: 'small' | 'default' | 'large'
  tip?: string
  variant?: 'spinner' | 'skeleton' | 'dots'
  children?: React.ReactNode
}

export const Loading: React.FC<LoadingProps> = ({
  size = 'default',
  tip,
  variant = 'spinner',
  children
}) => {
  const getSpinnerSize = () => {
    switch (size) {
      case 'small':
        return 20
      case 'large':
        return 40
      default:
        return 24
    }
  }

  if (variant === 'skeleton') {
    return (
      <div style={{ padding: '20px' }}>
        <Skeleton active paragraph={{ rows: 4 }} />
        {children}
      </div>
    )
  }

  if (variant === 'dots') {
    return (
      <div style={{ textAlign: 'center', padding: '20px' }}>
        <div className="loading-dots">
          <span></span>
          <span></span>
          <span></span>
        </div>
        {tip && <p style={{ marginTop: '10px' }}>{tip}</p>}
        {children}
      </div>
    )
  }

  return (
    <div style={{ textAlign: 'center', padding: '20px' }}>
      <Spin
        size={size}
        indicator={<LoadingOutlined style={{ fontSize: getSpinnerSize() }} spin />}
        tip={tip}
      />
      {children}
    </div>
  )
}

// Loading wrapper for pages
export const PageLoading: React.FC<{ tip?: string }> = ({ tip = 'Loading...' }) => (
  <div style={{ 
    display: 'flex', 
    justifyContent: 'center', 
    alignItems: 'center', 
    height: '100vh' 
  }}>
    <Loading size="large" tip={tip} />
  </div>
)

// Loading wrapper for components
export const ComponentLoading: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <div style={{ position: 'relative' }}>
    {children}
    <div style={{
      position: 'absolute',
      top: 0,
      left: 0,
      right: 0,
      bottom: 0,
      backgroundColor: 'rgba(255, 255, 255, 0.8)',
      display: 'flex',
      justifyContent: 'center',
      alignItems: 'center',
      zIndex: 1000
    }}>
      <Loading />
    </div>
  </div>
)

export default Loading
