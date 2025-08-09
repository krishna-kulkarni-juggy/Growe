#!/usr/bin/env python3
"""
Test CORS headers specifically
"""

import requests

BASE_URL = "https://f6181235-abf2-4ae5-8b3f-25e39abca357.preview.emergentagent.com"
API_BASE = f"{BASE_URL}/api"

def test_cors():
    print("Testing CORS headers...")
    
    # Test with Origin header
    headers = {"Origin": "https://example.com"}
    response = requests.get(f"{API_BASE}/health", headers=headers)
    
    print(f"Status: {response.status_code}")
    print("Response Headers:")
    for key, value in response.headers.items():
        if 'access-control' in key.lower() or 'cors' in key.lower():
            print(f"  {key}: {value}")
    
    # Check if CORS headers are present
    cors_headers = [h for h in response.headers.keys() if 'access-control' in h.lower()]
    if cors_headers:
        print("✅ CORS headers found")
    else:
        print("❌ No CORS headers found")
        print("All headers:")
        for key, value in response.headers.items():
            print(f"  {key}: {value}")

if __name__ == "__main__":
    test_cors()