# Vercel Speed Insights Integration Guide

## Overview
This FastHTML application is configured with Vercel Speed Insights for monitoring Core Web Vitals and performance metrics.

## Implementation Details

### 1. Client-Side Script Integration
The Vercel Speed Insights is integrated via a client-side script tag in the HTML head. This script:
- Runs only in the browser (client-side)
- Dynamically imports `@vercel/speed-insights`
- Calls `injectSpeedInsights()` to initialize monitoring

### 2. JavaScript/Frontend Implementation
For applications that need to use Speed Insights from JavaScript:

```javascript
import { injectSpeedInsights } from '@vercel/speed-insights';

// Call this on client-side only
if (typeof window !== 'undefined') {
  injectSpeedInsights();
}
```

### 3. Setup Instructions

#### For FastHTML (Python)
The integration is already configured in `app.py`. The Speed Insights script is included in the HTML head and will:
- Automatically track Core Web Vitals (LCP, FID, CLS)
- Send metrics to Vercel's analytics dashboard
- Work with both development and production builds

#### For Plain HTML Sites
If using plain HTML, add this to your `<head>`:
```html
<script type="module">
  import { injectSpeedInsights } from '@vercel/speed-insights';
  injectSpeedInsights();
</script>
```

### 4. Installation Requirements

#### Python (FastHTML)
```bash
pip install -r requirements.txt
```

#### JavaScript/Node.js
```bash
npm install @vercel/speed-insights
```

### 5. Important Notes
- Speed Insights must run on the **client side only**
- The script automatically detects and ignores invalid metrics
- No additional configuration is needed once injected
- Metrics are sent asynchronously and don't block page rendering
- For production builds, ensure the package is available in your deployment environment

## Verifying the Integration

1. Run the application
2. Open DevTools (F12) and check the Network tab
3. Look for requests to `https://vitals.vercel-analytics.com/`
4. Check your Vercel dashboard for tracked metrics

## Documentation References
- [Vercel Speed Insights Documentation](https://vercel.com/docs/speed-insights)
- [FastHTML Documentation](https://docs.fastht.ml/)
