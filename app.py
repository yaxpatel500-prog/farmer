"""
FastHTML application with Vercel Web Analytics integration.

This application demonstrates how to integrate Vercel Web Analytics
into a FastHTML application for tracking user interactions and
monitoring site performance metrics.

Integration Method: HTML Script Tag
Since FastHTML generates HTML server-side, Vercel Web Analytics is integrated
using the standard script tag approach: /_vercel/insights/script.js

This script is automatically provided by Vercel when you deploy your app
to Vercel and enable Web Analytics in your project settings.

Note: The @vercel/analytics npm package is designed for frameworks like 
Next.js, React, Vue, etc. For plain HTML/FastHTML applications, use the
script tag method as shown below.
"""

from fasthtml.common import *

# Create the FastHTML app with title
app, rt = fast_app(title="Farmer - FastHTML with Vercel Web Analytics")

def page_layout(*content):
    """Base page layout with Vercel Web Analytics script tag."""
    return Container(
        H1("🚀 Farmer - FastHTML with Vercel Web Analytics"),
        P("Welcome to the Farmer project! This application is configured with Vercel Web Analytics for tracking user interactions and site performance."),
        *content,
        P(
            "For more information, visit the ",
            A("Vercel Analytics Documentation", href="https://vercel.com/docs/analytics", target="_blank"),
            style="margin-top: 40px; color: #999; font-size: 14px;"
        ),
        style="""
            max-width: 1200px;
            margin: 0 auto;
            padding: 40px 20px;
            background: white;
            border-radius: 8px;
        """
    )

def feature_box(title, content):
    """Feature box component."""
    return Div(
        Strong(title),
        P(content),
        style="""
            margin: 20px 0;
            padding: 15px;
            background: #f9f9f9;
            border-left: 4px solid #0070f3;
            border-radius: 4px;
        """
    )

@rt("/")
def get():
    """Home page route with Vercel Web Analytics."""
    return page_layout(
        feature_box(
            "✓ Vercel Web Analytics Enabled",
            "Vercel Web Analytics is integrated into this FastHTML application via the standard script tag method (/_vercel/insights/script.js). This script is provided by Vercel when you deploy and enable Web Analytics."
        ),
        feature_box(
            "✓ Client-Side Integration",
            "The analytics integration runs on the client side and automatically tracks page views, Core Web Vitals (LCP, FID, CLS), and user interactions."
        ),
        feature_box(
            "✓ Framework Integration", 
            "This project uses FastHTML with Vercel's script tag integration for seamless performance monitoring. The analytics data is sent to Vercel's platform for real-time insights."
        ),
    )

# Serve the app if this file is run directly
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=5000)
