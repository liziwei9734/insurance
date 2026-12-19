import React from 'react';
import ReactDOM from 'react-dom/client';
import { ConfigProvider } from 'antd';
import 'antd/dist/reset.css';
import App from './App';
import './styles.css';

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <ConfigProvider
      theme={{
        token: {
          colorPrimary: '#0d8a7b',
          colorInfo: '#0d8a7b',
          colorLink: '#0b7d71',
          colorSuccess: '#128a6e',
          colorWarning: '#c2790f',
          colorError: '#c9482e',
          colorText: '#0f2224',
          colorTextSecondary: '#52696c',
          colorTextTertiary: '#718587',
          colorBorder: '#d9e2e0',
          colorBorderSecondary: '#e8eeec',
          borderRadius: 10,
          borderRadiusLG: 14,
          borderRadiusSM: 8,
          controlHeight: 36,
          controlHeightLG: 44,
          fontFamily:
            '"Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif',
          fontSize: 14,
          lineHeight: 1.7,
          boxShadow: '0 2px 6px rgba(14, 45, 42, 0.05), 0 10px 26px -14px rgba(14, 45, 42, 0.14)',
          boxShadowSecondary:
            '0 18px 44px -20px rgba(14, 45, 42, 0.28), 0 2px 8px rgba(14, 45, 42, 0.04)',
        },
        components: {
          Button: {
            fontWeight: 500,
            primaryShadow: '0 8px 16px -10px rgba(8, 98, 88, 0.7)',
            defaultShadow: 'none',
          },
          Segmented: {
            trackBg: '#f2f6f5',
            itemColor: '#52696c',
            itemHoverColor: '#0b7d71',
            itemHoverBg: 'rgba(13, 138, 123, 0.06)',
            itemSelectedBg: '#ffffff',
            itemSelectedColor: '#0b7d71',
            trackPadding: 4,
          },
          Modal: {
            titleFontSize: 18,
            contentBg: '#ffffff',
            headerBg: '#ffffff',
          },
          Steps: {
            iconSize: 28,
            titleLineHeight: 20,
            colorPrimary: '#0d8a7b',
          },
          Alert: {
            defaultPadding: '10px 14px',
            withDescriptionPadding: '14px 16px',
          },
          Input: {
            activeShadow: '0 0 0 3px rgba(13, 138, 123, 0.1)',
          },
          Drawer: {
            footerPaddingBlock: 14,
            footerPaddingInline: 24,
          },
        },
      }}
    >
      <App />
    </ConfigProvider>
  </React.StrictMode>,
);
