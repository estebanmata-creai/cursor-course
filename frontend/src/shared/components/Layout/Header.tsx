import React from 'react';
import { Layout } from 'antd';

const { Header: AntHeader } = Layout;

const AppHeader: React.FC = () => {
  return (
    <AntHeader style={{ 
      display: 'flex', 
      alignItems: 'center', 
      background: '#fff',
      padding: '0 24px',
      boxShadow: '0 2px 8px rgba(0,0,0,0.1)'
    }}>
      <div style={{ fontSize: '18px', fontWeight: 'bold' }}>
        E-commerce App
      </div>
    </AntHeader>
  );
};

export default AppHeader;