#!/usr/bin/env python3
"""
Quick test to verify role-based access control issue
"""

import requests
import json

BASE_URL = "https://f6181235-abf2-4ae5-8b3f-25e39abca357.preview.emergentagent.com"
API_BASE = f"{BASE_URL}/api"

# Test credentials
PARTNER_CREDENTIALS = {
    "email": "partner@logistics.com", 
    "password": "partner123"
}

def test_rbac():
    # Authenticate partner
    response = requests.post(f"{API_BASE}/auth/login", json=PARTNER_CREDENTIALS)
    if response.status_code != 200:
        print("❌ Partner authentication failed")
        return
        
    token = response.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Test POST to 3pls (should be admin-only)
    test_data = {
        "company_name": "Test Company",
        "primary_contact": "Test Contact",
        "email": "test@test.com",
        "phone": "555-0123",
        "services": ["Warehousing"],
        "regions_covered": ["Test Region"],
        "rep_owner": "Test Rep",
        "number_of_locations": 1
    }
    
    print("Testing POST /api/3pls with partner token...")
    response = requests.post(f"{API_BASE}/3pls", json=test_data, headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text}")
    
    if response.status_code == 403:
        print("✅ RBAC working correctly - partner denied access")
    else:
        print("❌ RBAC issue - partner should not have POST access")

if __name__ == "__main__":
    test_rbac()