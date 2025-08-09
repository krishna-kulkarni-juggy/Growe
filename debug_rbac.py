#!/usr/bin/env python3
"""
Debug RBAC issue
"""

import requests
import json

BASE_URL = "https://f6181235-abf2-4ae5-8b3f-25e39abca357.preview.emergentagent.com"
API_BASE = f"{BASE_URL}/api"

PARTNER_CREDENTIALS = {
    "email": "partner@logistics.com", 
    "password": "partner123"
}

def debug_rbac():
    # Authenticate partner
    print("Authenticating partner...")
    response = requests.post(f"{API_BASE}/auth/login", json=PARTNER_CREDENTIALS)
    if response.status_code != 200:
        print(f"❌ Partner authentication failed: {response.status_code} - {response.text}")
        return
        
    auth_data = response.json()
    token = auth_data["token"]
    user_info = auth_data["user"]
    
    print(f"✅ Partner authenticated: {user_info}")
    print(f"Role: {user_info['role']}")
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # Test with proper data structure
    test_3pl = {
        "company_name": "Test Logistics Co",
        "primary_contact": "John Smith",
        "email": "john@testlogistics.com",
        "phone": "555-0123",
        "services": ["Warehousing"],
        "regions_covered": ["West Coast"],
        "status": "New",
        "notes": "Test 3PL company",
        "rep_owner": "Admin User",
        "number_of_locations": 1
    }
    
    print("\nTesting POST /api/3pls with valid data...")
    response = requests.post(f"{API_BASE}/3pls", json=test_3pl, headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text}")
    
    if response.status_code == 403:
        print("✅ RBAC working correctly - partner denied access")
    elif response.status_code == 422:
        print("❌ RBAC issue - got validation error, should get 403")
    elif response.status_code == 200:
        print("❌ RBAC issue - partner successfully created 3PL")
    else:
        print(f"❓ Unexpected response: {response.status_code}")

if __name__ == "__main__":
    debug_rbac()