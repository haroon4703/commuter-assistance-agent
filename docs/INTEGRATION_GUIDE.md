# Integration Guide - Commuter Assistance Agent

## Overview

This guide provides detailed instructions for integrating the Commuter Assistance Agent into a multi-agent system with a supervisor-based architecture.

## Architecture Overview

```
┌─────────────┐
│   Frontend  │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│   Supervisor    │
│     Agent       │
└────────┬────────┘
         │
         ├──────────────┬──────────────┬──────────────┐
         ▼              ▼              ▼              ▼
    ┌────────┐    ┌────────┐    ┌────────┐    ┌────────┐
    │Traffic │    │Safety  │    │Commuter│    │Other   │
    │ Agent  │    │ Agent  │    │ Agent  │    │Agents  │
    └────────┘    └────────┘    └────────┘    └────────┘
```

## Integration Steps

### Step 1: Deploy the Agent

#### Option A: Local Deployment
```bash
cd CommuterAgent_Optimized
pip install -r requirements.txt
python main.py
```

#### Option B: Docker Deployment
```bash
docker build -t commuter-assistance-agent .
docker run -p 8000:8000 commuter-assistance-agent
```

#### Option C: Cloud Deployment (Vercel/Hugging Face)
- Upload the agent files to your platform
- Configure environment variables
- Deploy and note the public URL

### Step 2: Register with Supervisor

Add the following entry to your agent registry (typically a JSON file or database):

```json
{
  "name": "commuter-assistance-agent",
  "display_name": "Commuter Assistance Agent",
  "description": "Provides route recommendations, traffic updates, and travel mode suggestions for commuters",
  "url": "http://your-deployment-url/commuter-assistance-agent",
  "health_url": "http://your-deployment-url/commuter-assistance-agent/health",
  "intents": [
    "route_planning",
    "traffic_updates",
    "travel_mode_suggestion",
    "commute_optimization",
    "navigation_assistance"
  ],
  "status": "active",
  "timeout": 5,
  "priority": "medium"
}
```

### Step 3: Configure Supervisor Routing

The supervisor should route queries to this agent when:

1. **Intent Matching**: User query matches any of the declared intents
2. **Keyword Detection**: Query contains keywords like:
   - Route: "route", "directions", "navigate", "go to", "get to"
   - Traffic: "traffic", "congestion", "jam", "road condition"
   - Mode: "mode", "transport", "should I", "drive or", "bus or"
   - Commute: "commute", "daily", "work", "office"

### Step 4: Implement Health Checks

The supervisor should periodically check agent health:

```python
import requests

def check_agent_health(health_url):
    try:
        response = requests.get(health_url, timeout=2)
        if response.status_code == 200:
            data = response.json()
            return data.get("ready", False)
        return False
    except:
        return False

# Usage
is_healthy = check_agent_health("http://your-url/commuter-assistance-agent/health")
```

### Step 5: Send Requests to Agent

When routing a query to the Commuter Agent:

```python
import requests

def call_commuter_agent(user_query, message_history=[]):
    url = "http://your-deployment-url/commuter-assistance-agent"
    
    # Build message history
    messages = message_history + [
        {"role": "user", "content": user_query}
    ]
    
    payload = {"messages": messages}
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.Timeout:
        return {
            "agent_name": "commuter-assistance-agent",
            "status": "error",
            "data": None,
            "error_message": "Agent timeout"
        }
    except Exception as e:
        return {
            "agent_name": "commuter-assistance-agent",
            "status": "error",
            "data": None,
            "error_message": str(e)
        }

# Usage
result = call_commuter_agent("What's the best route to downtown?")
```

### Step 6: Handle Agent Responses

Process the agent response in your supervisor:

```python
def process_agent_response(response):
    if response["status"] == "success":
        # Extract the data
        data = response["data"]["message"]
        
        # Format for frontend
        if data["type"] == "route_recommendation":
            return format_route_response(data)
        elif data["type"] == "traffic_update":
            return format_traffic_response(data)
        elif data["type"] == "travel_mode_suggestion":
            return format_mode_response(data)
        else:
            return format_general_response(data)
    else:
        # Handle error
        return {
            "error": True,
            "message": response["error_message"]
        }
```

## Response Formats

### Route Recommendation Response

```json
{
  "agent_name": "commuter-assistance-agent",
  "status": "success",
  "data": {
    "message": {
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
        }
      ],
      "recommendation": "Route 1 (Fastest Route) is recommended..."
    }
  },
  "error_message": null
}
```

### Traffic Update Response

```json
{
  "agent_name": "commuter-assistance-agent",
  "status": "success",
  "data": {
    "message": {
      "type": "traffic_update",
      "query": "How's the traffic?",
      "location": "General Area",
      "current_status": "Moderate",
      "details": "Traffic is moderate...",
      "incidents": [...],
      "peak_hours": {...},
      "recommendation": "Consider leaving 10 minutes earlier..."
    }
  },
  "error_message": null
}
```

### Travel Mode Suggestion Response

```json
{
  "agent_name": "commuter-assistance-agent",
  "status": "success",
  "data": {
    "message": {
      "type": "travel_mode_suggestion",
      "query": "Should I drive or take the bus?",
      "modes": [
        {
          "mode": "Car",
          "cost": "$5-8",
          "time": "25 mins",
          "comfort": "High",
          "pros": [...],
          "cons": [...]
        }
      ],
      "recommendation": "Public Transit is recommended...",
      "factors_considered": [...]
    }
  },
  "error_message": null
}
```

## Error Handling

The agent returns errors in the standard format:

```json
{
  "agent_name": "commuter-assistance-agent",
  "status": "error",
  "data": null,
  "error_message": "Description of what went wrong"
}
```

**Common Error Scenarios:**

1. **Empty Query**: "Empty query received. Please provide a valid question."
2. **Timeout**: "Request timeout after 5 seconds"
3. **Invalid Format**: "No user message found in request"
4. **Internal Error**: "Internal error: [details]"

**Supervisor Should:**
- Never crash when receiving an error response
- Display user-friendly error messages
- Log errors for debugging
- Optionally retry with exponential backoff

## Testing Integration

### Test 1: Health Check
```bash
curl http://your-url/commuter-assistance-agent/health
```

Expected: `{"status": "ok", "agent_name": "commuter-assistance-agent", "ready": true}`

### Test 2: Route Query
```bash
curl -X POST http://your-url/commuter-assistance-agent \
  -H "Content-Type: application/json" \
  -d '{"messages": [{"role": "user", "content": "Best route to downtown?"}]}'
```

Expected: Success response with route recommendations

### Test 3: Traffic Query
```bash
curl -X POST http://your-url/commuter-assistance-agent \
  -H "Content-Type: application/json" \
  -d '{"messages": [{"role": "user", "content": "How is traffic?"}]}'
```

Expected: Success response with traffic information

### Test 4: Error Handling
```bash
curl -X POST http://your-url/commuter-assistance-agent \
  -H "Content-Type: application/json" \
  -d '{"messages": []}'
```

Expected: Error response with clear message

## Performance Considerations

### Timeouts
- Agent has built-in 5-second timeout
- Supervisor should use 10-second timeout when calling agent
- Implement retry logic for transient failures

### Caching
Consider caching responses for:
- Traffic updates (cache for 2-5 minutes)
- Route recommendations (cache based on origin/destination)
- Travel mode comparisons (cache for 1 hour)

### Load Balancing
For high traffic:
- Deploy multiple instances of the agent
- Use a load balancer to distribute requests
- Implement health-check-based routing

## Monitoring

### Metrics to Track
1. **Response Time**: Average time to process requests
2. **Success Rate**: Percentage of successful responses
3. **Error Rate**: Percentage of error responses
4. **Health Check Status**: Agent availability
5. **Request Volume**: Number of requests per minute

### Logging
The agent logs:
- All incoming requests (first 100 chars)
- Processing errors
- Startup/shutdown events

Supervisor should log:
- Agent selection decisions
- Response times
- Error occurrences

## Security Considerations

1. **Input Validation**: Agent validates all inputs
2. **Timeout Protection**: Prevents hanging requests
3. **Error Sanitization**: No sensitive data in error messages
4. **Rate Limiting**: Consider implementing at supervisor level
5. **Authentication**: Add API keys if needed (not in current version)

## Troubleshooting

### Agent Not Responding
1. Check health endpoint
2. Verify deployment URL is correct
3. Check network connectivity
4. Review agent logs

### Incorrect Responses
1. Verify request format matches specification
2. Check message array is not empty
3. Ensure user message is present
4. Review query content

### Timeout Issues
1. Increase timeout in supervisor
2. Check agent server resources
3. Verify network latency
4. Consider deploying closer to supervisor

## Upgrade Path

When updating the agent:

1. **Deploy new version** to a separate URL
2. **Test thoroughly** with sample queries
3. **Update registry** with new URL
4. **Monitor** for issues
5. **Rollback** if needed (keep old version running)

## Support

For integration issues:
- Review this guide
- Check agent logs
- Test with curl commands
- Verify format guide compliance

---

**Integration Checklist:**

- [ ] Agent deployed and accessible
- [ ] Health check endpoint working
- [ ] Agent registered in supervisor registry
- [ ] Intent routing configured
- [ ] Error handling implemented
- [ ] Timeout protection in place
- [ ] Testing completed
- [ ] Monitoring configured
- [ ] Documentation reviewed

---

**Version**: 2.0.0  
**Last Updated**: November 2025
