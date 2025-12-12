"""
Serverless function entry point for Vercel.
This file is used when deploying to Vercel Serverless Functions.

For a simple FastHTML app, you typically don't need this file if you're using
the standard Python runtime on Vercel. However, it's included as an example
of how to structure a serverless deployment.
"""

# Import the FastHTML app from app.py
from app import app

# For Vercel serverless functions, the app should be exported as 'app'
# This allows Vercel to route requests to your FastHTML application
__all__ = ['app']
