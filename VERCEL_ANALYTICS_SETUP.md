# Vercel Web Analytics Setup Guide for This Project

## What Has Been Done

This FastHTML project has been configured to support Vercel Web Analytics with the following setup:

### 1. ✅ Project Structure
- `app.py` - Main FastHTML application
- `requirements.txt` - Python dependencies
- `package.json` - Node.js metadata and scripts
- `vercel.json` - Vercel deployment configuration
- `ANALYTICS_INTEGRATION.md` - Integration documentation

### 2. ✅ Integration Method Selected: Script Tag

For plain HTML/FastHTML applications, Vercel Web Analytics uses the **script tag method**:

```html
<script src="/_vercel/insights/script.js" async></script>
```

This is the recommended approach for FastHTML because:
- No npm packages needed
- Automatically provided by Vercel infrastructure
- Works with server-side rendered HTML
- Minimal configuration required

## Deployment Steps

### Step 1: Push to GitHub
```bash
git add .
git commit -m "Add Vercel Web Analytics integration"
git push origin main
```

### Step 2: Connect to Vercel
1. Go to [vercel.com](https://vercel.com)
2. Sign in with your GitHub account
3. Click "Add New..." → "Project"
4. Select the `yaxpatel500-prog/farmer` repository
5. Click "Import"
6. Accept default settings and click "Deploy"

### Step 3: Enable Web Analytics
1. Once deployed, go to your project in Vercel dashboard
2. Click on the "Analytics" tab
3. Click "Enable Web Analytics"
4. Vercel will process and enable analytics for your project

### Step 4: View Analytics Data
After a few visitors:
1. Return to the Analytics tab in Vercel dashboard
2. You'll see metrics for:
   - Page Views
   - Core Web Vitals (LCP, FID, CLS)
   - Top Pages
   - User interactions

## Key Files Overview

### app.py
The main FastHTML application that:
- Creates routes and renders HTML
- Uses FastHTML's built-in components
- Is compatible with Vercel's Python runtime

### requirements.txt
Dependencies needed for the app:
- `python-fasthtml` - The FastHTML framework
- `uvicorn` - ASGI server for running the app locally

### vercel.json
Tells Vercel how to run your Python app:
```json
{
  "projectSettings": {
    "pythonVersion": "3.9"
  },
  "buildCommand": "pip install -r requirements.txt"
}
```

### ANALYTICS_INTEGRATION.md
Detailed documentation on:
- How analytics is tracked
- What metrics are collected
- Troubleshooting guide

## Local Development

To test the app locally:

```bash
# Create a virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the development server
python3 app.py
```

Then visit `http://localhost:5000` in your browser.

## How Web Analytics Works

### Client-Side Tracking
When a user visits your FastHTML app on Vercel:

1. Browser loads your HTML page
2. Browser executes the `/_vercel/insights/script.js` script
3. Script automatically tracks:
   - Page view
   - Core Web Vitals (LCP, FID, CLS)
   - User interactions (clicks, form submissions, etc.)
4. Data is sent to Vercel's analytics backend
5. You can view the data in your Vercel dashboard

### No Special Configuration Needed
- The script is automatically injected by Vercel
- No API keys or additional setup required
- Works automatically once deployed to Vercel

## Important Notes

⚠️ **The script tag method:**
- Does NOT support custom route handlers
- Routes are provided by Vercel infrastructure
- Cannot be modified or customized
- Works out-of-the-box after enabling in Vercel

✅ **For JavaScript/Framework-specific needs:**
If you decide to add JavaScript frameworks (React, Vue, etc.), you could:
1. Install `@vercel/analytics` npm package
2. Import `inject()` from the package
3. Call it in your app's entry point

But for pure FastHTML, the script tag method is the recommended approach.

## Monitoring Performance

Once enabled, you can monitor:
- **Web Vitals**: How your site performs for users
- **Top Pages**: Which pages users visit most
- **Devices/Browsers**: What platforms users prefer
- **Regions**: Where your users are located
- **Custom Events**: (Pro/Enterprise) Track specific actions

## Support & Resources

- **Vercel Analytics Docs**: https://vercel.com/docs/analytics
- **FastHTML Docs**: https://docs.fastht.ml/
- **Core Web Vitals**: https://web.dev/vitals/
- **Vercel Support**: https://vercel.com/support

## Summary

Your FastHTML application is now ready for Vercel Web Analytics:

✅ Project structure configured
✅ Integration method selected (script tag)
✅ Documentation provided
✅ Ready to deploy to Vercel

Simply deploy to Vercel and enable Web Analytics in the dashboard!
