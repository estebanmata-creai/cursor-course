// Hero Section Component
// Reusable hero section component for the Home page

import React from 'react'
import { Typography, Button } from 'antd'
import { HeroSectionProps } from '../types/home.types'

const { Title, Paragraph, Text } = Typography

export const HeroSection: React.FC<HeroSectionProps> = ({
  content,
  className = ''
}) => {
  const {
    title,
    subtitle,
    description,
    ctaText,
    ctaAction,
    backgroundImage,
    backgroundColor,
    textColor = 'white'
  } = content

  const heroStyle: React.CSSProperties = {
    background: backgroundImage 
      ? `url(${backgroundImage})` 
      : backgroundColor || 'linear-gradient(135deg, #1890ff 0%, #096dd9 100%)',
    backgroundSize: 'cover',
    backgroundPosition: 'center',
    backgroundRepeat: 'no-repeat',
    padding: '60px 0',
    borderRadius: '8px',
    marginBottom: '40px',
    color: textColor,
    textAlign: 'center',
    position: 'relative',
    overflow: 'hidden'
  }

  const overlayStyle: React.CSSProperties = {
    position: 'absolute',
    top: 0,
    left: 0,
    right: 0,
    bottom: 0,
    backgroundColor: 'rgba(0, 0, 0, 0.3)',
    zIndex: 1
  }

  const contentStyle: React.CSSProperties = {
    position: 'relative',
    zIndex: 2
  }

  return (
    <div style={heroStyle} className={className}>
      {backgroundImage && <div style={overlayStyle} />}
      <div style={contentStyle}>
        <Title 
          level={1} 
          style={{ 
            color: textColor, 
            margin: 0,
            fontSize: '2.5rem',
            fontWeight: 700
          }}
        >
          {title}
        </Title>
        
        <Paragraph 
          style={{ 
            fontSize: '1.25rem', 
            color: textColor, 
            margin: '16px 0',
            fontWeight: 400,
            opacity: 0.95
          }}
        >
          {subtitle}
        </Paragraph>
        
        <Text 
          style={{ 
            color: textColor, 
            opacity: 0.9,
            fontSize: '1rem',
            display: 'block',
            marginBottom: ctaText ? '24px' : '0'
          }}
        >
          {description}
        </Text>
        
        {ctaText && ctaAction && (
          <Button
            type="primary"
            size="large"
            onClick={ctaAction}
            style={{
              backgroundColor: 'rgba(255, 255, 255, 0.2)',
              borderColor: 'rgba(255, 255, 255, 0.3)',
              color: textColor,
              fontWeight: 600,
              height: '48px',
              paddingLeft: '32px',
              paddingRight: '32px',
              fontSize: '16px'
            }}
            onMouseEnter={(e) => {
              e.currentTarget.style.backgroundColor = 'rgba(255, 255, 255, 0.3)'
            }}
            onMouseLeave={(e) => {
              e.currentTarget.style.backgroundColor = 'rgba(255, 255, 255, 0.2)'
            }}
          >
            {ctaText}
          </Button>
        )}
      </div>
    </div>
  )
}
