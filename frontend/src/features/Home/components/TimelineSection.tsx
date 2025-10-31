// Timeline Section Component
// Reusable timeline section component for displaying project milestones

import React from 'react'
import { Row, Col, Tag, Typography, Timeline as AntTimeline } from 'antd'
import { CheckCircleOutlined, ClockCircleOutlined, RightCircleOutlined } from '@ant-design/icons'
import { TimelineSectionProps } from '../types/home.types'

const { Title, Text } = Typography

export const TimelineSection: React.FC<TimelineSectionProps> = ({
  items,
  title = 'Project Evolution Timeline',
  className = ''
}) => {
  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'completed':
        return <CheckCircleOutlined style={{ color: '#52c41a' }} />
      case 'current':
        return <ClockCircleOutlined style={{ color: '#1890ff' }} />
      case 'upcoming':
        return <RightCircleOutlined style={{ color: '#d9d9d9' }} />
      default:
        return <RightCircleOutlined style={{ color: '#d9d9d9' }} />
    }
  }

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'completed':
        return 'success'
      case 'current':
        return 'processing'
      case 'upcoming':
        return 'default'
      default:
        return 'default'
    }
  }

  return (
    <div 
      style={{ 
        marginTop: '60px', 
        padding: '40px',
        background: 'white',
        borderRadius: '8px',
        textAlign: 'center'
      }}
      className={className}
    >
      <Title level={3} style={{ marginBottom: '32px' }}>
        {title}
      </Title>
      
      {/* Desktop Timeline */}
      <div style={{ display: 'block' }}>
        <Row gutter={[24, 16]} style={{ marginTop: '32px' }}>
          {items.map((item) => (
            <Col 
              key={item.id} 
              span={24 / items.length}
              style={{ 
                display: 'flex', 
                flexDirection: 'column', 
                alignItems: 'center',
                textAlign: 'center'
              }}
            >
              <div style={{ marginBottom: '16px' }}>
                {getStatusIcon(item.status)}
              </div>
              
              <Tag 
                color={getStatusColor(item.status)}
                style={{ 
                  padding: '8px 16px', 
                  fontSize: '14px',
                  marginBottom: '8px',
                  borderRadius: '20px',
                  border: 'none',
                  fontWeight: 500
                }}
              >
                {item.title}
              </Tag>
              
              {item.description && (
                <Text 
                  style={{ 
                    fontSize: '12px', 
                    color: '#666',
                    display: 'block',
                    marginTop: '4px',
                    lineHeight: 1.4
                  }}
                >
                  {item.description}
                </Text>
              )}
              
              <Text 
                style={{ 
                  fontSize: '11px', 
                  color: '#999',
                  display: 'block',
                  marginTop: '4px'
                }}
              >
                {item.date}
              </Text>
            </Col>
          ))}
        </Row>
      </div>

      {/* Mobile Timeline */}
      <div style={{ display: 'none' }}>
        <AntTimeline
          style={{ marginTop: '32px', textAlign: 'left' }}
          items={items.map((item) => ({
            dot: getStatusIcon(item.status),
            children: (
              <div>
                <div style={{ marginBottom: '8px' }}>
                  <Tag 
                    color={getStatusColor(item.status)}
                    style={{ 
                      padding: '4px 12px', 
                      fontSize: '12px',
                      marginBottom: '4px',
                      borderRadius: '16px',
                      border: 'none',
                      fontWeight: 500
                    }}
                  >
                    {item.title}
                  </Tag>
                </div>
                
                {item.description && (
                  <Text 
                    style={{ 
                      fontSize: '12px', 
                      color: '#666',
                      display: 'block',
                      marginBottom: '4px',
                      lineHeight: 1.4
                    }}
                  >
                    {item.description}
                  </Text>
                )}
                
                <Text 
                  style={{ 
                    fontSize: '10px', 
                    color: '#999'
                  }}
                >
                  {item.date}
                </Text>
              </div>
            )
          }))}
        />
      </div>

      {/* Responsive CSS */}
      <style>{`
        @media (max-width: 768px) {
          .desktop-timeline {
            display: none !important;
          }
          .mobile-timeline {
            display: block !important;
          }
        }
        
        @media (min-width: 769px) {
          .desktop-timeline {
            display: block !important;
          }
          .mobile-timeline {
            display: none !important;
          }
        }
      `}</style>
    </div>
  )
}
