#!/usr/bin/env python3
import requests
import json

BASE_URL = "http://localhost:5000"

def test_api():
    print("🐕 Testing Dog Name Generator API\n")
    
    # Test home endpoint
    print("1. Testing home endpoint:")
    response = requests.get(f"{BASE_URL}/")
    print(json.dumps(response.json(), indent=2))
    print()
    
    # Test categories endpoint
    print("2. Testing categories endpoint:")
    response = requests.get(f"{BASE_URL}/categories")
    print(json.dumps(response.json(), indent=2))
    print()
    
    # Test generate endpoint with different interests
    interests = ["anime", "movies", "sports", "food"]
    
    for interest in interests:
        print(f"3. Generating {interest} dog names:")
        data = {"interest": interest, "count": 3}
        response = requests.post(f"{BASE_URL}/generate", json=data)
        result = response.json()
        print(f"   Names: {', '.join(result['generated_names'])}")
        print()

if __name__ == "__main__":
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to API. Make sure the server is running:")
        print("   python app.py")
    except Exception as e:
        print(f"❌ Error: {e}")
