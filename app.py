#!/usr/bin/env python3
"""
Farmer - FastHTML application with Vercel Speed Insights integration
"""

from fasthtml.common import *

# Create the app
app, rt = fast_app()

# HTML head with Vercel Speed Insights script
head_content = Head(
    Title("Farmer - FastHTML with Vercel Speed Insights"),
    Meta(charset="UTF-8"),
    Meta(name="viewport", content="width=device-width, initial-scale=1.0"),
    Style("""
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            line-height: 1.6;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 8px;
            padding: 40px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
        }
        h1 {
            color: #333;
            margin-top: 0;
        }
        .info {
            background: #f0f4ff;
            border-left: 4px solid #667eea;
            padding: 15px;
            margin: 20px 0;
            border-radius: 4px;
        }
        code {
            background: #f5f5f5;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
        }
    """),
    # Vercel Speed Insights script - Client-side only
    Script(
        """
        // Initialize Vercel Speed Insights
        (function() {
            // Only run on client side
            if (typeof window !== 'undefined') {
                // Import and initialize Speed Insights
                import('@vercel/speed-insights').then(module => {
                    module.injectSpeedInsights();
                }).catch(err => {
                    console.debug('Speed Insights not available:', err);
                });
            }
        })();
        """,
        type="module"
    )
)

# Main page content
@rt("/")
def index():
    return Html(
        head_content,
        Body(
            Div(
                H1("🌾 Farmer"),
                P("Welcome to the Farmer application, powered by FastHTML with Vercel Speed Insights."),
                Div(
                    Strong("✓ Vercel Speed Insights Enabled"),
                    P("This application includes Vercel Speed Insights to monitor Core Web Vitals and performance metrics."),
                    cls="info"
                ),
                H2("Features"),
                Ul(
                    Li("FastHTML framework for fast web development"),
                    Li("Vercel Speed Insights integration for performance monitoring"),
                    Li("Client-side performance tracking")
                ),
                H2("Getting Started"),
                Ol(
                    Li("Install dependencies: ", Code("pip install -r requirements.txt")),
                    Li("Start the development server: ", Code("python app.py")),
                    Li("Open your browser and view the performance metrics in Vercel")
                ),
                cls="container"
            )
        )
    )

if __name__ == "__main__":
    app.run(debug=True)
