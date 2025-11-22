# API Specification - Commuter Assistance Agent

## Base Information

- **Agent Name**: `commuter-assistance-agent`
- **Display Name**: Commuter Assistance Agent
- **Version**: 2.0.0
- **Base URL**: `http://your-deployment-url`

## Endpoints

### 1. Main Agent Endpoint

**Endpoint**: `POST /commuter-assistance-agent`

**Description**: Main endpoint for processing commuter-related queries.

**Request Headers**:
```
Content-Type: application/json
```

**Request Body**:
```json
{
  "messages": [
    {
      "role": "user",
      "content": "Your query here"
    }
  ]
}
```

**Request Schema**:
```typescript
interface AgentRequest {
  messages: Message[]
}

interface Message {
  role: "user" | "assistant" | "system"
  content: string
}
```

**Success Response** (200 OK):
```json
{
  "agent_name": "commuter-assistance-agent",
  "status": "success",
  "data": {
    "message": {
      // Response data varies by query type
    }
  },
  "error_message": null
}
```

**Error Response** (200 OK):
```json
{
  "agent_name": "commuter-assistance-agent",
  "status": "error",
  "data": null,
  "error_message": "Description of error"
}
```

**Response Schema**:
```typescript
interface AgentResponse {
  agent_name: string
  status: "success" | "error"
  data: {
    message: any
  } | null
  error_message: string | null
}
```

---

### 2. Health Check Endpoint

**Endpoint**: `GET /commuter-assistance-agent/health`

**Description**: Health check endpoint to verify agent availability.

**Request**: No body required

**Response** (200 OK):
```json
{
  "status": "ok",
  "agent_name": "commuter-assistance-agent",
  "ready": true
}
```

**Response Schema**:
```typescript
interface HealthResponse {
  status: string
  agent_name: string
  ready: boolean
}
```

---

### 3. Root Endpoint

**Endpoint**: `GET /`

**Description**: Returns agent information and metadata.

**Response** (200 OK):
```json
{
  "agent": "Commuter Assistance Agent",
  "name": "commuter-assistance-agent",
  "version": "2.0.0",
  "status": "operational",
  "endpoints": {
    "agent": "/commuter-assistance-agent",
    "health": "/commuter-assistance-agent/health"
  },
  "intents": [
    "route_planning",
    "traffic_updates",
    "travel_mode_suggestion",
    "commute_optimization",
    "navigation_assistance"
  ],
  "description": "Provides route recommendations, traffic updates, and travel mode suggestions"
}
```

---

## Response Data Formats

### Route Recommendation Response

**Query Examples**: 
- "What's the best route to downtown?"
- "How do I get to the airport?"
- "Show me directions to the mall"

**Response Data**:
```json
{
  "type": "route_recommendation",
  "query": "What's the best route to downtown?",
  "location": "Downtown",
  "routes": [
    {
      "id": 1,
      "name": "Fastest Route",
      "description": "Via Highway/Main Road",
      "duration": "25 mins",
      "distance": "12 km",
      "traffic": "Moderate",
      "recommended": true
    },
    {
      "id": 2,
      "name": "Shortest Route",
      "description": "Via Local Streets",
      "duration": "30 mins",
      "distance": "10 km",
      "traffic": "Light",
      "recommended": false
    },
    {
      "id": 3,
      "name": "Scenic Route",
      "description": "Via Coastal/Park Road",
      "duration": "35 mins",
      "distance": "15 km",
      "traffic": "Light",
      "recommended": false
    }
  ],
  "recommendation": "Route 1 (Fastest Route) is recommended based on current traffic conditions."
}
```

---

### Traffic Update Response

**Query Examples**:
- "How's the traffic on Main Street?"
- "Is there congestion downtown?"
- "What are the current road conditions?"

**Response Data**:
```json
{
  "type": "traffic_update",
  "query": "How's the traffic?",
  "location": "General Area",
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
```

---

### Travel Mode Suggestion Response

**Query Examples**:
- "Should I drive or take the bus?"
- "What's the best way to get to work?"
- "Compare travel modes for my commute"

**Response Data**:
```json
{
  "type": "travel_mode_suggestion",
  "query": "Should I drive or take the bus?",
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
```

---

### Commute Optimization Response

**Query Examples**:
- "How can I improve my daily commute?"
- "Tips for avoiding traffic"
- "Optimize my work commute"

**Response Data**:
```json
{
  "type": "commute_optimization",
  "query": "How can I improve my daily commute?",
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
```

---

### General Help Response

**Query Examples**:
- "What can you do?"
- "Help"
- Any unrecognized query

**Response Data**:
```json
{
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
```

---

## Error Responses

### Common Error Scenarios

#### 1. Empty Messages Array
**Request**:
```json
{
  "messages": []
}
```

**Response**:
```json
{
  "agent_name": "commuter-assistance-agent",
  "status": "error",
  "data": null,
  "error_message": "No messages provided in request"
}
```

#### 2. No User Message
**Request**:
```json
{
  "messages": [
    {"role": "assistant", "content": "Hello"}
  ]
}
```

**Response**:
```json
{
  "agent_name": "commuter-assistance-agent",
  "status": "error",
  "data": null,
  "error_message": "No user message found in request"
}
```

#### 3. Request Timeout
**Response**:
```json
{
  "agent_name": "commuter-assistance-agent",
  "status": "error",
  "data": null,
  "error_message": "Request timeout after 5 seconds"
}
```

#### 4. Internal Error
**Response**:
```json
{
  "agent_name": "commuter-assistance-agent",
  "status": "error",
  "data": null,
  "error_message": "Internal error: [error details]"
}
```

---

## Rate Limits

Currently, no rate limits are enforced at the agent level. Consider implementing rate limiting at the supervisor or load balancer level.

**Recommended Limits**:
- 100 requests per minute per IP
- 1000 requests per hour per user

---

## Timeouts

- **Agent Processing Timeout**: 5 seconds (configurable via `REQUEST_TIMEOUT`)
- **Recommended Client Timeout**: 10 seconds

---

## Status Codes

The agent always returns **200 OK** with status information in the response body:

- `status: "success"` - Request processed successfully
- `status: "error"` - Request failed (with error_message)

This design prevents the supervisor from crashing on errors.

---

## Example Usage

### Python Example

```python
import requests

def query_commuter_agent(query):
    url = "http://your-deployment-url/commuter-assistance-agent"
    payload = {
        "messages": [
            {"role": "user", "content": query}
        ]
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if data["status"] == "success":
            return data["data"]["message"]
        else:
            print(f"Error: {data['error_message']}")
            return None
    except Exception as e:
        print(f"Request failed: {e}")
        return None

# Usage
result = query_commuter_agent("What's the best route to downtown?")
print(result)
```

### JavaScript Example

```javascript
async function queryCommuterAgent(query) {
  const url = "http://your-deployment-url/commuter-assistance-agent";
  const payload = {
    messages: [
      { role: "user", content: query }
    ]
  };
  
  try {
    const response = await fetch(url, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify(payload),
      timeout: 10000
    });
    
    const data = await response.json();
    
    if (data.status === "success") {
      return data.data.message;
    } else {
      console.error("Error:", data.error_message);
      return null;
    }
  } catch (error) {
    console.error("Request failed:", error);
    return null;
  }
}

// Usage
const result = await queryCommuterAgent("How's the traffic?");
console.log(result);
```

### cURL Example

```bash
# Route query
curl -X POST http://your-deployment-url/commuter-assistance-agent \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "user", "content": "Best route to downtown?"}
    ]
  }'

# Traffic query
curl -X POST http://your-deployment-url/commuter-assistance-agent \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "user", "content": "How is traffic?"}
    ]
  }'

# Health check
curl http://your-deployment-url/commuter-assistance-agent/health
```

---

## Versioning

Current version: **2.0.0**

Version format: `MAJOR.MINOR.PATCH`

- **MAJOR**: Breaking changes to API format
- **MINOR**: New features, backward compatible
- **PATCH**: Bug fixes, backward compatible

---

## Support

For API questions or issues:
- Review this specification
- Check the Integration Guide
- Test with provided examples
- Verify request/response formats

---

**Last Updated**: November 2025  
**Specification Version**: 2.0.0
