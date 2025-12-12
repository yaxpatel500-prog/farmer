/**
 * Vercel Speed Insights Client Integration
 * 
 * This module provides utilities for integrating Vercel Speed Insights
 * in your FastHTML or other web applications.
 * 
 * Usage:
 * import { initSpeedInsights } from './speed-insights-client.js';
 * initSpeedInsights();
 */

/**
 * Initialize Vercel Speed Insights
 * This must be called on the client side only
 */
export async function initSpeedInsights() {
  // Ensure we're running in a browser environment
  if (typeof window === 'undefined') {
    console.warn('Speed Insights can only be initialized in a browser environment');
    return;
  }

  try {
    // Dynamically import Speed Insights
    const { injectSpeedInsights } = await import('@vercel/speed-insights');
    
    // Initialize the Speed Insights
    injectSpeedInsights();
    
    console.debug('Vercel Speed Insights initialized successfully');
  } catch (error) {
    console.debug('Speed Insights initialization failed:', error);
    // This is not a critical error, so we fail silently
  }
}

/**
 * Check if Speed Insights is available
 */
export function isSpeedInsightsAvailable() {
  return typeof window !== 'undefined' && typeof fetch !== 'undefined';
}

/**
 * Alternative: Inject Speed Insights via script tag
 * This method adds the Speed Insights script dynamically to the page
 */
export function injectSpeedInsightsScript() {
  if (typeof document === 'undefined') {
    console.warn('Speed Insights script injection requires DOM access');
    return;
  }

  const script = document.createElement('script');
  script.type = 'module';
  script.textContent = `
    import { injectSpeedInsights } from '@vercel/speed-insights';
    injectSpeedInsights();
  `;
  
  document.head.appendChild(script);
}

// Auto-initialize if this module is imported directly
if (typeof window !== 'undefined' && document.currentScript) {
  initSpeedInsights();
}

export default {
  initSpeedInsights,
  isSpeedInsightsAvailable,
  injectSpeedInsightsScript
};
