// Summary: Utility for reporting web vitals performance metrics. This file is imported in index.js and dynamically imports the web-vitals package to measure CLS, FID, FCP, LCP, and TTFB. Added to fix the build error related to missing web-vitals module.

const reportWebVitals = onPerfEntry => {
  if (onPerfEntry && onPerfEntry instanceof Function) {
    import('web-vitals').then(({ getCLS, getFID, getFCP, getLCP, getTTFB }) => {
      getCLS(onPerfEntry);
      getFID(onPerfEntry);
      getFCP(onPerfEntry);
      getLCP(onPerfEntry);
      getTTFB(onPerfEntry);
    });
  }
};

export default reportWebVitals;