# Vercel Web Analytics Integration for FastHTML

This document describes how Vercel Web Analytics has been integrated into this FastHTML application.

## Overview

Vercel Web Analytics is a privacy-focused analytics solution that provides insights into your web application's performance and user interactions. This FastHTML project uses the **script tag integration method** for Web Analytics.

## Integration Method

### For FastHTML (Plain HTML Sites)

Since FastHTML generates HTML server-side, we use Vercel's standard script tag approach:

```html
<script src="/_vercel/insights/script.js" async></script>
```

**Key Points:**
- The script is injected by Vercel automatically when you deploy to Vercel
- No npm package installation is required for this method
- The script tag must be present in your HTML pages
- It runs client-side and does not include route support

### For JavaScript/React Projects

If you were using a JavaScript framework like Next.js or React, you would:

1. Install the package:
   ```bash
   npm install @vercel/analytics
   ```

2. Import and call `inject()` in your app entry point:
   ```javascript
   import { inject } from '@vercel/analytics';
   inject();
   ```

## What Gets Tracked

When Web Analytics is enabled, Vercel tracks:

- **Page Views**: When users navigate to your pages
- **Core Web Vitals**: 
  - LCP (Largest Contentful Paint)
  - FID (First Input Delay) / INP (Interaction to Next Paint)
  - CLS (Cumulative Layout Shift)
- **User Interactions**: Clicks, form submissions, and other interactions
- **Custom Events**: (Available on Pro and Enterprise plans)

## Setup Steps

1. **Deploy to Vercel**:
   - Push your code to GitHub/GitLab/Bitbucket
   - Connect your repository to Vercel
   - Vercel will auto-deploy on push

2. **Enable Web Analytics**:
   - Go to your project settings in Vercel dashboard
   - Navigate to the "Analytics" tab
   - Click "Enable Web Analytics"
   - Vercel will add the necessary routes and update your project

3. **View Analytics**:
   - After a few visitors, analytics data will appear in your dashboard
   - Access it via your project's Analytics tab in Vercel

## Implementation Details

### FastHTML Configuration

The `app.py` file contains the FastHTML application setup. The Web Analytics script tag is automatically served through Vercel's infrastructure when deployed:

```python
# The script is handled by Vercel automatically
# Your FastHTML app serves HTML with proper structure
# Vercel injects the /_vercel/insights/script.js route
```

### Requirements

- `requirements.txt`: Lists Python dependencies for your FastHTML app
- `vercel.json`: Configuration for Vercel deployment
- `package.json`: Standard Node.js package file (metadata and scripts)

## Important Notes

⚠️ **Script Tag Method (FastHTML):**
- No route support (routes are handled by Vercel infrastructure)
- Automatically served by Vercel when deployed
- Client-side only
- No additional npm package needed

⚠️ **inject() Method (JavaScript/React):**
- Requires `@vercel/analytics` npm package
- Must be called in your app's entry point
- Client-side only
- Includes full framework integration

## Monitoring and Customization

Once enabled, you can:

- **View Core Metrics**: Page views, LCP, FID/INP, CLS
- **Filter Data**: By page, browser, country, device, and more
- **Set Alerts**: For threshold violations on Pro/Enterprise plans
- **Custom Events**: Track specific user actions on Pro/Enterprise plans

## Troubleshooting

If Web Analytics data isn't appearing:

1. Ensure your app is deployed on Vercel
2. Check that "Enable Web Analytics" is toggled ON in project settings
3. Wait a few minutes for data to start flowing
4. Verify the browser's network tab shows `/_vercel/insights/script.js` loading
5. Check that your analytics project is correctly configured in Vercel dashboard

## References

- [Vercel Web Analytics Documentation](https://vercel.com/docs/analytics)
- [Vercel Analytics Quickstart](https://vercel.com/docs/analytics/quickstart)
- [FastHTML Documentation](https://docs.fastht.ml/)
- [Core Web Vitals Guide](https://web.dev/vitals/)

## Summary

This FastHTML application is ready for Vercel Web Analytics integration. The analytics tracking will be automatically enabled when you:

1. Deploy this repository to Vercel
2. Enable Web Analytics in the Vercel project settings
3. Wait for visitors to generate analytics data

No additional code changes are needed beyond what's already in place!
