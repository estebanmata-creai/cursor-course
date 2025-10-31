// =============================================================================
// Lighthouse CI Configuration for E-commerce Frontend
// =============================================================================
// This configuration defines performance budgets and thresholds
// for the Lighthouse CI performance testing
// =============================================================================

module.exports = {
  ci: {
    collect: {
      // Collect from local server
      startServerCommand: 'npx serve dist -p 3000',
      url: ['http://localhost:3000'],
      numberOfRuns: 3,
    },
    assert: {
      // Performance budgets
      assertions: {
        'categories:performance': ['error', { minScore: 0.9 }],
        'categories:accessibility': ['error', { minScore: 0.9 }],
        'categories:best-practices': ['error', { minScore: 0.9 }],
        'categories:seo': ['error', { minScore: 0.9 }],
        
        // Core Web Vitals
        'first-contentful-paint': ['error', { maxNumericValue: 2000 }],
        'largest-contentful-paint': ['error', { maxNumericValue: 2500 }],
        'cumulative-layout-shift': ['error', { maxNumericValue: 0.1 }],
        'total-blocking-time': ['error', { maxNumericValue: 300 }],
        'speed-index': ['error', { maxNumericValue: 3000 }],
        
        // Resource budgets
        'resource-summary:script:size': ['error', { maxNumericValue: 500000 }], // 500KB
        'resource-summary:stylesheet:size': ['error', { maxNumericValue: 100000 }], // 100KB
        'resource-summary:image:size': ['error', { maxNumericValue: 1000000 }], // 1MB
        'resource-summary:font:size': ['error', { maxNumericValue: 200000 }], // 200KB
        
        // Performance metrics
        'unused-css-rules': ['warn', { maxLength: 0 }],
        'unused-javascript': ['warn', { maxLength: 0 }],
        'render-blocking-resources': ['warn', { maxLength: 0 }],
        'uses-optimized-images': ['error', { maxLength: 0 }],
        'uses-webp-images': ['warn', { maxLength: 0 }],
        'uses-text-compression': ['error', { maxLength: 0 }],
        'uses-rel-preconnect': ['warn', { maxLength: 0 }],
        'uses-rel-preload': ['warn', { maxLength: 0 }],
        
        // Accessibility
        'color-contrast': ['error', { maxLength: 0 }],
        'image-alt': ['error', { maxLength: 0 }],
        'label': ['error', { maxLength: 0 }],
        'link-name': ['error', { maxLength: 0 }],
        'button-name': ['error', { maxLength: 0 }],
        
        // SEO
        'meta-description': ['error', { maxLength: 0 }],
        'document-title': ['error', { maxLength: 0 }],
        'crawlable-anchors': ['error', { maxLength: 0 }],
        'is-crawlable': ['error', { maxLength: 0 }],
        'robots-txt': ['error', { maxLength: 0 }],
        'canonical': ['error', { maxLength: 0 }],
        
        // Best practices
        'is-on-https': ['error', { maxLength: 0 }],
        'uses-http2': ['warn', { maxLength: 0 }],
        'no-vulnerable-libraries': ['error', { maxLength: 0 }],
        'no-document-write': ['warn', { maxLength: 0 }],
        'no-mixed-content': ['error', { maxLength: 0 }],
        'csp-xss': ['warn', { maxLength: 0 }],
      },
    },
    upload: {
      // Upload results to GitHub
      target: 'github',
      token: process.env.LHCI_GITHUB_APP_TOKEN,
    },
  },
};
