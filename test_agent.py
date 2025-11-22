"""
Test script for the Commuter Assistance Agent.
Run this to verify the agent is working correctly.
"""
import requests
import json
from typing import Dict, Any


def test_health_check(base_url: str) -> bool:
    """Test the health check endpoint."""
    print("\n=== Testing Health Check ===")
    try:
        response = requests.get(f"{base_url}/commuter-assistance-agent/health", timeout=5)
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        
        if data.get("status") == "ok" and data.get("ready") == True:
            print("✅ Health check passed")
            return True
        else:
            print("❌ Health check failed")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False


def test_agent_query(base_url: str, query: str, test_name: str) -> bool:
    """Test the agent with a specific query."""
    print(f"\n=== Testing: {test_name} ===")
    print(f"Query: {query}")
    
    try:
        payload = {
            "messages": [
                {"role": "user", "content": query}
            ]
        }
        
        response = requests.post(
            f"{base_url}/commuter-assistance-agent",
            json=payload,
            timeout=10
        )
        
        print(f"Status Code: {response.status_code}")
        data = response.json()
        
        print(f"Agent Name: {data.get('agent_name')}")
        print(f"Status: {data.get('status')}")
        
        if data.get("status") == "success":
            print(f"Response Type: {data['data']['message'].get('type')}")
            print("✅ Query successful")
            return True
        else:
            print(f"Error: {data.get('error_message')}")
            print("❌ Query failed")
            return False
            
    except Exception as e:
        print(f"❌ Query error: {e}")
        return False


def test_error_handling(base_url: str) -> bool:
    """Test error handling with invalid input."""
    print("\n=== Testing Error Handling ===")
    
    try:
        # Test with empty messages
        payload = {"messages": []}
        response = requests.post(
            f"{base_url}/commuter-assistance-agent",
            json=payload,
            timeout=10
        )
        
        data = response.json()
        print(f"Status: {data.get('status')}")
        print(f"Error Message: {data.get('error_message')}")
        
        if data.get("status") == "error" and data.get("error_message"):
            print("✅ Error handling works correctly")
            return True
        else:
            print("❌ Error handling failed")
            return False
            
    except Exception as e:
        print(f"❌ Error handling test failed: {e}")
        return False


def main():
    """Run all tests."""
    print("=" * 60)
    print("Commuter Assistance Agent - Test Suite")
    print("=" * 60)
    
    # Get base URL
    base_url = input("\nEnter agent URL (default: http://localhost:8000): ").strip()
    if not base_url:
        base_url = "http://localhost:8000"
    
    print(f"\nTesting agent at: {base_url}")
    
    # Run tests
    results = []
    
    # Test 1: Health Check
    results.append(("Health Check", test_health_check(base_url)))
    
    # Test 2: Route Planning
    results.append(("Route Planning", test_agent_query(
        base_url,
        "What's the best route to downtown?",
        "Route Planning"
    )))
    
    # Test 3: Traffic Updates
    results.append(("Traffic Updates", test_agent_query(
        base_url,
        "How's the traffic on Main Street?",
        "Traffic Updates"
    )))
    
    # Test 4: Travel Mode Suggestions
    results.append(("Travel Mode", test_agent_query(
        base_url,
        "Should I drive or take the bus?",
        "Travel Mode Suggestions"
    )))
    
    # Test 5: Commute Optimization
    results.append(("Commute Optimization", test_agent_query(
        base_url,
        "How can I optimize my daily commute?",
        "Commute Optimization"
    )))
    
    # Test 6: General Help
    results.append(("General Help", test_agent_query(
        base_url,
        "What can you help me with?",
        "General Help"
    )))
    
    # Test 7: Error Handling
    results.append(("Error Handling", test_error_handling(base_url)))
    
    # Print summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:.<40} {status}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Agent is working correctly.")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please review the output above.")


if __name__ == "__main__":
    main()
