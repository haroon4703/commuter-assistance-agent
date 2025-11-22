"""
Configuration settings for the Commuter Assistance Agent.
"""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Configuration class for agent settings."""
    
    # Agent identification (lowercase with hyphens as per format guide)
    AGENT_NAME = "commuter-assistance-agent"
    AGENT_DISPLAY_NAME = "Commuter Assistance Agent"
    
    # API settings
    API_HOST = os.getenv("API_HOST", "0.0.0.0")
    API_PORT = int(os.getenv("API_PORT", 8000))
    
    # Timeout settings (as per format guide: few seconds, not too short)
    REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", 5))  # 5 seconds default
    
    # Agent intents for supervisor routing
    INTENTS = [
        "route_planning",
        "traffic_updates", 
        "travel_mode_suggestion",
        "commute_optimization",
        "navigation_assistance"
    ]
    
    # External API keys (optional, for future integration)
    GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY", "")
    
    # Deployment URL (to be updated when deployed)
    DEPLOYMENT_URL = os.getenv("DEPLOYMENT_URL", f"http://localhost:{API_PORT}")
