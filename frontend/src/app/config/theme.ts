// Theme Configuration
// Centralized theme configuration for the application

import { ThemeConfig } from 'antd'

export const theme: ThemeConfig = {
  token: {
    // Primary Colors
    colorPrimary: '#1890ff',
    colorSuccess: '#52c41a',
    colorWarning: '#faad14',
    colorError: '#ff4d4f',
    colorInfo: '#1890ff',
    
    // Neutral Colors
    colorTextBase: '#000000',
    colorBgBase: '#ffffff',
    colorBorder: '#d9d9d9',
    
    // Layout
    borderRadius: 6,
    wireframe: false,
    
    // Typography
    fontSize: 14,
    fontSizeHeading1: 38,
    fontSizeHeading2: 30,
    fontSizeHeading3: 24,
    fontSizeHeading4: 20,
    fontSizeHeading5: 16,
    
    // Spacing
    padding: 16,
    margin: 16,
    
    // Animation
    motionDurationSlow: '0.3s',
    motionDurationMid: '0.2s',
    motionDurationFast: '0.1s',
  },
  
  components: {
    // Button
    Button: {
      borderRadius: 6,
      controlHeight: 40,
      fontWeight: 500,
    },
    
    // Input
    Input: {
      borderRadius: 6,
      controlHeight: 40,
    },
    
    // Card
    Card: {
      borderRadius: 8,
      boxShadow: '0 2px 8px rgba(0, 0, 0, 0.1)',
    },
    
    // Layout
    Layout: {
      headerBg: '#ffffff',
      footerBg: '#f5f5f5',
      bodyBg: '#ffffff',
    },
    
    // Menu
    Menu: {
      itemBorderRadius: 6,
      itemSelectedBg: '#e6f7ff',
      itemSelectedColor: '#1890ff',
    },
    
    // Table
    Table: {
      headerBg: '#fafafa',
      headerColor: '#262626',
      rowHoverBg: '#f5f5f5',
    },
  },
}

// Dark Theme
export const darkTheme: ThemeConfig = {
  ...theme,
  token: {
    ...theme.token,
    colorBgBase: '#141414',
    colorTextBase: '#ffffff',
    colorBorder: '#424242',
  },
  components: {
    ...theme.components,
    Layout: {
      headerBg: '#1f1f1f',
      footerBg: '#1f1f1f',
      bodyBg: '#141414',
    },
  },
}

// Theme Types
export type ThemeMode = 'light' | 'dark'
export type CustomTheme = ThemeConfig
