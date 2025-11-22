"""
Core logic for the Commuter Assistance Agent.
Handles route planning, traffic updates, and travel mode suggestions.
"""
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)


class CommuterAgentLogic:
    """Main logic class for commuter assistance operations."""
    
    def __init__(self):
        """Initialize the commuter agent logic."""
        self.traffic_conditions = ["Light", "Moderate", "Heavy", "Severe"]
        self.travel_modes = ["Car", "Public Transit", "Bike", "Walk", "Rideshare"]
    
    def process_query(self, query: str) -> Dict[str, Any]:
        """
        Process user query and route to appropriate handler.
        
        Args:
            query: User's query string
            
        Returns:
            Structured response dictionary
        """
        if not query or not query.strip():
            return {
                "type": "error",
                "message": "Empty query received. Please provide a valid question."
            }
        
        query_lower = query.lower().strip()
        
        # Route to appropriate handler based on query content
        if any(keyword in query_lower for keyword in ["route", "go to", "get to", "navigate", "directions"]):
            return self._get_route_recommendation(query)
        elif any(keyword in query_lower for keyword in ["traffic", "congestion", "jam", "road condition"]):
            return self._get_traffic_conditions(query)
        elif any(keyword in query_lower for keyword in ["mode", "how", "transport", "travel by", "should i"]):
            return self._suggest_travel_mode(query)
        elif any(keyword in query_lower for keyword in ["commute", "daily", "work", "office"]):
            return self._get_commute_optimization(query)
        else:
            return self._get_general_help()
    
    def _get_route_recommendation(self, query: str) -> Dict[str, Any]:
        """
        Generate route recommendations based on query.
        
        Args:
            query: User's route query
            
        Returns:
            Route recommendation data
        """
        # Extract location hints (simplified for demo)
        location_hint = self._extract_location(query)
        
        return {
            "type": "route_recommendation",
            "query": query,
            "location": location_hint,
            "routes": [
                {
                    "id": 1,
                    "name": "Fastest Route",
                    "description": "Via Highway/Main Road",
                    "duration": "25 mins",
                    "distance": "12 km",
                    "traffic": "Moderate",
                    "recommended": True
                },
                {
                    "id": 2,
                    "name": "Shortest Route",
                    "description": "Via Local Streets",
                    "duration": "30 mins",
                    "distance": "10 km",
                    "traffic": "Light",
                    "recommended": False
                },
                {
                    "id": 3,
                    "name": "Scenic Route",
                    "description": "Via Coastal/Park Road",
                    "duration": "35 mins",
                    "distance": "15 km",
                    "traffic": "Light",
                    "recommended": False
                }
            ],
            "recommendation": "Route 1 (Fastest Route) is recommended based on current traffic conditions."
        }
    
    def _get_traffic_conditions(self, query: str) -> Dict[str, Any]:
        """
        Get current traffic conditions.
        
        Args:
            query: User's traffic query
            
        Returns:
            Traffic condition data
        """
        location = self._extract_location(query)
        
        return {
            "type": "traffic_update",
            "query": query,
            "location": location if location else "General Area",
            "current_status": "Moderate",
            "details": "Traffic is moderate with some congestion on main routes. Expected to clear in 15-20 minutes.",
            "incidents": [
                {
                    "type": "Road Work",
                    "location": "Main Street",
                    "severity": "Minor",
                    "delay": "5 mins"
                }
            ],
            "peak_hours": {
                "morning": "7:00 AM - 9:30 AM",
                "evening": "5:00 PM - 7:30 PM"
            },
            "recommendation": "Consider leaving 10 minutes earlier to avoid peak congestion."
        }
    
    def _suggest_travel_mode(self, query: str) -> Dict[str, Any]:
        """
        Suggest optimal travel modes.
        
        Args:
            query: User's travel mode query
            
        Returns:
            Travel mode suggestions
        """
        return {
            "type": "travel_mode_suggestion",
            "query": query,
            "modes": [
                {
                    "mode": "Car",
                    "cost": "$5-8 (fuel + parking)",
                    "time": "25 mins",
                    "comfort": "High",
                    "environmental_impact": "High",
                    "pros": ["Fast", "Flexible", "Private"],
                    "cons": ["Parking costs", "Traffic delays", "Fuel costs"]
                },
                {
                    "mode": "Public Transit",
                    "cost": "$2-3",
                    "time": "40 mins",
                    "comfort": "Medium",
                    "environmental_impact": "Low",
                    "pros": ["Affordable", "Eco-friendly", "No parking hassle"],
                    "cons": ["Fixed schedule", "Crowded during peak hours"]
                },
                {
                    "mode": "Bike",
                    "cost": "$0",
                    "time": "35 mins",
                    "comfort": "Medium",
                    "environmental_impact": "None",
                    "pros": ["Free", "Healthy", "No traffic"],
                    "cons": ["Weather dependent", "Physical effort required"]
                },
                {
                    "mode": "Rideshare",
                    "cost": "$12-18",
                    "time": "25 mins",
                    "comfort": "High",
                    "environmental_impact": "Medium",
                    "pros": ["Convenient", "No parking needed"],
                    "cons": ["Expensive", "Surge pricing"]
                }
            ],
            "recommendation": "Public Transit is recommended for cost efficiency and environmental benefits. Consider Car if time is critical.",
            "factors_considered": ["Cost", "Time", "Comfort", "Environmental Impact"]
        }
    
    def _get_commute_optimization(self, query: str) -> Dict[str, Any]:
        """
        Provide commute optimization suggestions.
        
        Args:
            query: User's commute query
            
        Returns:
            Commute optimization data
        """
        return {
            "type": "commute_optimization",
            "query": query,
            "suggestions": [
                {
                    "tip": "Leave Earlier",
                    "description": "Departing 15 minutes before peak hours can save 10-15 minutes in traffic.",
                    "time_saved": "10-15 mins"
                },
                {
                    "tip": "Use Carpool",
                    "description": "Carpooling can reduce costs by 50% and use HOV lanes.",
                    "cost_saved": "50%"
                },
                {
                    "tip": "Combine Modes",
                    "description": "Drive to transit station, then take public transport to avoid downtown traffic.",
                    "benefit": "Best of both worlds"
                },
                {
                    "tip": "Check Traffic Before Leaving",
                    "description": "Real-time traffic updates can help you choose the best departure time.",
                    "benefit": "Avoid unexpected delays"
                }
            ],
            "estimated_savings": {
                "time": "15-20 mins per day",
                "cost": "$50-100 per month",
                "stress": "Significantly reduced"
            }
        }
    
    def _get_general_help(self) -> Dict[str, Any]:
        """
        Provide general help information.
        
        Returns:
            General help data
        """
        return {
            "type": "general_help",
            "message": "I'm your Commuter Assistance Agent! I can help you with:",
            "capabilities": [
                "🗺️ Route Planning - Find the best routes to your destination",
                "🚦 Traffic Updates - Get real-time traffic conditions",
                "🚗 Travel Mode Suggestions - Compare different transportation options",
                "⏰ Commute Optimization - Tips to improve your daily commute"
            ],
            "examples": [
                "What's the best route to downtown?",
                "How's the traffic on Main Street?",
                "Should I take the bus or drive?",
                "How can I optimize my daily commute?"
            ],
            "tip": "Try asking me about routes, traffic, or travel modes!"
        }
    
    def _extract_location(self, query: str) -> str:
        """
        Extract location from query (simplified).
        
        Args:
            query: User's query
            
        Returns:
            Extracted location or empty string
        """
        # Simple keyword extraction (in production, use NLP)
        common_locations = ["downtown", "airport", "mall", "office", "home", "station", "university"]
        query_lower = query.lower()
        
        for location in common_locations:
            if location in query_lower:
                return location.title()
        
        return ""
