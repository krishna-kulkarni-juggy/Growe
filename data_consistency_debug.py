#!/usr/bin/env python3
"""
Debug data consistency issue
"""

import requests

BASE_URL = "https://f6181235-abf2-4ae5-8b3f-25e39abca357.preview.emergentagent.com"
API_BASE = f"{BASE_URL}/api"

PARTNER_CREDENTIALS = {
    "email": "partner@logistics.com", 
    "password": "partner123"
}

def debug_data_consistency():
    # Authenticate
    response = requests.post(f"{API_BASE}/auth/login", json=PARTNER_CREDENTIALS)
    if response.status_code != 200:
        print("❌ Authentication failed")
        return
        
    token = response.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Get warehouses and leases
    warehouses_response = requests.get(f"{API_BASE}/warehouses", headers=headers)
    leases_response = requests.get(f"{API_BASE}/leases", headers=headers)
    
    if warehouses_response.status_code == 200 and leases_response.status_code == 200:
        warehouses = warehouses_response.json()
        leases = leases_response.json()
        
        print(f"Found {len(warehouses)} warehouses and {len(leases)} leases")
        
        # Show sample warehouse IDs
        print("\nSample warehouse IDs:")
        for i, warehouse in enumerate(warehouses[:3]):
            print(f"  {i+1}. {warehouse.get('id')} - {warehouse.get('name')}")
            
        # Show sample lease warehouse_ids
        print("\nSample lease warehouse_ids:")
        for i, lease in enumerate(leases[:3]):
            print(f"  {i+1}. {lease.get('warehouse_id')} - Rent: ${lease.get('monthly_rent')}")
            
        # Check for matches
        warehouse_ids = {w['id'] for w in warehouses}
        lease_warehouse_refs = {l.get('warehouse_id') for l in leases if l.get('warehouse_id')}
        
        print(f"\nUnique warehouse IDs: {len(warehouse_ids)}")
        print(f"Unique lease warehouse references: {len(lease_warehouse_refs)}")
        
        matches = warehouse_ids.intersection(lease_warehouse_refs)
        print(f"Matching references: {len(matches)}")
        
        if len(matches) == 0:
            print("\nNo matches found. This suggests:")
            print("1. Leases reference warehouses that don't exist in the warehouse collection")
            print("2. Or there's a data type/format mismatch between IDs")
            print("3. Or the data was created with different ID generation methods")
            
            # Show actual ID formats
            if warehouses and leases:
                print(f"\nSample warehouse ID format: '{warehouses[0]['id']}' (type: {type(warehouses[0]['id'])})")
                print(f"Sample lease warehouse_id format: '{leases[0]['warehouse_id']}' (type: {type(leases[0]['warehouse_id'])})")
        else:
            print(f"\n✅ Found {len(matches)} valid references")
    else:
        print(f"❌ Failed to get data: warehouses={warehouses_response.status_code}, leases={leases_response.status_code}")

if __name__ == "__main__":
    debug_data_consistency()