#!/usr/bin/env python3
"""
Client Portal Backend Test Suite for Growe Logistics Platform
Tests specific endpoints that the ClientPortal.js component uses
"""

import requests
import json
from datetime import datetime, timedelta
import uuid

# Configuration - Use production URL from frontend/.env
BASE_URL = "https://f6181235-abf2-4ae5-8b3f-25e39abca357.preview.emergentagent.com"
API_BASE = f"{BASE_URL}/api"

# Test credentials for 3PL Partner (Client Portal user)
PARTNER_CREDENTIALS = {
    "email": "partner@logistics.com", 
    "password": "partner123"
}

# Admin credentials for comparison
ADMIN_CREDENTIALS = {
    "email": "admin@growe.com",
    "password": "admin123"
}

class ClientPortalBackendTester:
    def __init__(self):
        self.partner_token = None
        self.admin_token = None
        self.test_results = []
        
    def log_test(self, test_name, success, message="", response_data=None):
        """Log test results"""
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} {test_name}: {message}")
        self.test_results.append({
            "test": test_name,
            "success": success,
            "message": message,
            "response_data": response_data
        })
        
    def authenticate_partner(self):
        """Authenticate 3PL partner user"""
        try:
            response = requests.post(f"{API_BASE}/auth/login", json=PARTNER_CREDENTIALS)
            if response.status_code == 200:
                data = response.json()
                if "token" in data and "user" in data:
                    self.partner_token = data["token"]
                    user_role = data['user']['role']
                    self.log_test("3PL Partner Authentication", True, f"Partner authenticated successfully, role: {user_role}")
                    return True
                else:
                    self.log_test("3PL Partner Authentication", False, "Missing token or user in response")
                    return False
            else:
                self.log_test("3PL Partner Authentication", False, f"HTTP {response.status_code}: {response.text}")
                return False
        except Exception as e:
            self.log_test("3PL Partner Authentication", False, f"Exception: {str(e)}")
            return False
            
    def authenticate_admin(self):
        """Authenticate admin user for comparison"""
        try:
            response = requests.post(f"{API_BASE}/auth/login", json=ADMIN_CREDENTIALS)
            if response.status_code == 200:
                data = response.json()
                if "token" in data:
                    self.admin_token = data["token"]
                    return True
            return False
        except Exception as e:
            return False
            
    def get_auth_headers(self, token):
        """Get authorization headers"""
        return {"Authorization": f"Bearer {token}"}
        
    def test_warehouses_endpoint_for_client_portal(self):
        """Test GET /api/warehouses endpoint for Client Portal warehouse locations section"""
        print("\n🏭 Testing Warehouses Endpoint for Client Portal")
        print("-" * 50)
        
        if not self.partner_token:
            self.log_test("Warehouses Access (Partner)", False, "No partner token available")
            return
            
        headers = self.get_auth_headers(self.partner_token)
        
        try:
            response = requests.get(f"{API_BASE}/warehouses", headers=headers)
            if response.status_code == 200:
                warehouses = response.json()
                self.log_test("GET Warehouses (Partner)", True, f"Retrieved {len(warehouses)} warehouses")
                
                # Validate data structure for Client Portal
                if warehouses:
                    sample_warehouse = warehouses[0]
                    required_fields = ['id', 'name', 'address', 'city', 'state', 'zip_code', 'lat', 'lng', 'growe_represented']
                    
                    missing_fields = [field for field in required_fields if field not in sample_warehouse]
                    if not missing_fields:
                        self.log_test("Warehouse Data Structure", True, "All required fields present for Client Portal")
                        
                        # Test specific data types expected by Client Portal
                        lat_valid = isinstance(sample_warehouse.get('lat'), (int, float))
                        lng_valid = isinstance(sample_warehouse.get('lng'), (int, float))
                        growe_rep_valid = isinstance(sample_warehouse.get('growe_represented'), bool)
                        
                        if lat_valid and lng_valid and growe_rep_valid:
                            self.log_test("Warehouse Data Types", True, "Coordinates and boolean fields have correct types")
                        else:
                            self.log_test("Warehouse Data Types", False, f"Invalid data types: lat={type(sample_warehouse.get('lat'))}, lng={type(sample_warehouse.get('lng'))}, growe_represented={type(sample_warehouse.get('growe_represented'))}")
                            
                        # Check for realistic data
                        if sample_warehouse.get('name') and sample_warehouse.get('address'):
                            self.log_test("Warehouse Data Quality", True, f"Sample: {sample_warehouse['name']} at {sample_warehouse['address']}")
                        else:
                            self.log_test("Warehouse Data Quality", False, "Missing name or address data")
                            
                    else:
                        self.log_test("Warehouse Data Structure", False, f"Missing required fields: {missing_fields}")
                else:
                    self.log_test("Warehouse Data Structure", False, "No warehouse data available")
                    
            elif response.status_code == 401:
                self.log_test("GET Warehouses (Partner)", False, "Authentication required - endpoint properly protected")
            elif response.status_code == 403:
                self.log_test("GET Warehouses (Partner)", False, "Access denied - check if 3PL partners should have access")
            else:
                self.log_test("GET Warehouses (Partner)", False, f"HTTP {response.status_code}: {response.text}")
        except Exception as e:
            self.log_test("GET Warehouses (Partner)", False, f"Exception: {str(e)}")
            
    def test_leases_endpoint_for_client_portal(self):
        """Test GET /api/leases endpoint for Client Portal lease information section"""
        print("\n📋 Testing Leases Endpoint for Client Portal")
        print("-" * 50)
        
        if not self.partner_token:
            self.log_test("Leases Access (Partner)", False, "No partner token available")
            return
            
        headers = self.get_auth_headers(self.partner_token)
        
        try:
            response = requests.get(f"{API_BASE}/leases", headers=headers)
            if response.status_code == 200:
                leases = response.json()
                self.log_test("GET Leases (Partner)", True, f"Retrieved {len(leases)} leases")
                
                # Validate data structure for Client Portal
                if leases:
                    sample_lease = leases[0]
                    required_fields = ['id', 'warehouse_id', 'threepl_id', 'start_date', 'end_date', 'square_footage', 'landlord', 'monthly_rent', 'status']
                    
                    missing_fields = [field for field in required_fields if field not in sample_lease]
                    if not missing_fields:
                        self.log_test("Lease Data Structure", True, "All required fields present for Client Portal")
                        
                        # Test date format (should be ISO format)
                        start_date = sample_lease.get('start_date')
                        end_date = sample_lease.get('end_date')
                        
                        try:
                            if isinstance(start_date, str):
                                datetime.fromisoformat(start_date.replace('Z', '+00:00'))
                            if isinstance(end_date, str):
                                datetime.fromisoformat(end_date.replace('Z', '+00:00'))
                            self.log_test("Lease Date Format", True, "Dates are in proper ISO format")
                        except ValueError:
                            self.log_test("Lease Date Format", False, f"Invalid date format: start={start_date}, end={end_date}")
                            
                        # Test numeric fields
                        rent_valid = isinstance(sample_lease.get('monthly_rent'), (int, float))
                        sqft_valid = isinstance(sample_lease.get('square_footage'), int)
                        
                        if rent_valid and sqft_valid:
                            self.log_test("Lease Numeric Data", True, f"Rent: ${sample_lease['monthly_rent']}, SqFt: {sample_lease['square_footage']}")
                        else:
                            self.log_test("Lease Numeric Data", False, f"Invalid numeric types: rent={type(sample_lease.get('monthly_rent'))}, sqft={type(sample_lease.get('square_footage'))}")
                            
                    else:
                        self.log_test("Lease Data Structure", False, f"Missing required fields: {missing_fields}")
                else:
                    self.log_test("Lease Data Structure", False, "No lease data available")
                    
            elif response.status_code == 401:
                self.log_test("GET Leases (Partner)", False, "Authentication required - endpoint properly protected")
            elif response.status_code == 403:
                self.log_test("GET Leases (Partner)", False, "Access denied - check if 3PL partners should have access")
            else:
                self.log_test("GET Leases (Partner)", False, f"HTTP {response.status_code}: {response.text}")
        except Exception as e:
            self.log_test("GET Leases (Partner)", False, f"Exception: {str(e)}")
            
    def test_leads_endpoint_for_client_portal(self):
        """Test GET /api/shipper-leads endpoint for Client Portal leads section"""
        print("\n📈 Testing Shipper Leads Endpoint for Client Portal")
        print("-" * 50)
        
        if not self.partner_token:
            self.log_test("Leads Access (Partner)", False, "No partner token available")
            return
            
        headers = self.get_auth_headers(self.partner_token)
        
        try:
            response = requests.get(f"{API_BASE}/shipper-leads", headers=headers)
            if response.status_code == 200:
                leads = response.json()
                self.log_test("GET Shipper Leads (Partner)", True, f"Retrieved {len(leads)} shipper leads")
                
                # Validate data structure for Client Portal
                if leads:
                    sample_lead = leads[0]
                    required_fields = ['id', 'company_name', 'contact_name', 'email', 'phone', 'product_type', 'regions_needed', 'monthly_shipments', 'urgency', 'status']
                    
                    missing_fields = [field for field in required_fields if field not in sample_lead]
                    if not missing_fields:
                        self.log_test("Lead Data Structure", True, "All required fields present for Client Portal")
                        
                        # Test list fields
                        regions_valid = isinstance(sample_lead.get('regions_needed'), list)
                        matched_3pls_valid = isinstance(sample_lead.get('matched_3pls', []), list)
                        
                        if regions_valid and matched_3pls_valid:
                            self.log_test("Lead List Fields", True, f"Regions: {sample_lead['regions_needed']}")
                        else:
                            self.log_test("Lead List Fields", False, f"Invalid list types: regions={type(sample_lead.get('regions_needed'))}")
                            
                        # Test numeric and string fields
                        shipments_valid = isinstance(sample_lead.get('monthly_shipments'), int)
                        urgency_valid = sample_lead.get('urgency') in ['Low', 'Medium', 'High']
                        status_valid = sample_lead.get('status') in ['New', 'Matched', 'Converted', 'Lost']
                        
                        if shipments_valid and urgency_valid and status_valid:
                            self.log_test("Lead Field Validation", True, f"Shipments: {sample_lead['monthly_shipments']}, Urgency: {sample_lead['urgency']}, Status: {sample_lead['status']}")
                        else:
                            self.log_test("Lead Field Validation", False, f"Invalid field values: shipments={sample_lead.get('monthly_shipments')}, urgency={sample_lead.get('urgency')}, status={sample_lead.get('status')}")
                            
                    else:
                        self.log_test("Lead Data Structure", False, f"Missing required fields: {missing_fields}")
                else:
                    self.log_test("Lead Data Structure", False, "No lead data available")
                    
            elif response.status_code == 401:
                self.log_test("GET Shipper Leads (Partner)", False, "Authentication required - endpoint properly protected")
            elif response.status_code == 403:
                self.log_test("GET Shipper Leads (Partner)", False, "Access denied - check if 3PL partners should have access")
            else:
                self.log_test("GET Shipper Leads (Partner)", False, f"HTTP {response.status_code}: {response.text}")
        except Exception as e:
            self.log_test("GET Shipper Leads (Partner)", False, f"Exception: {str(e)}")
            
    def test_role_based_access_control(self):
        """Test that 3PL partners have appropriate access to Client Portal endpoints"""
        print("\n🔐 Testing Role-Based Access Control for Client Portal")
        print("-" * 50)
        
        if not self.partner_token:
            self.log_test("RBAC Test", False, "No partner token available")
            return
            
        partner_headers = self.get_auth_headers(self.partner_token)
        
        # Test endpoints that 3PL partners should have access to
        accessible_endpoints = [
            ("/warehouses", "Warehouses"),
            ("/leases", "Leases"), 
            ("/shipper-leads", "Shipper Leads")
        ]
        
        for endpoint, name in accessible_endpoints:
            try:
                response = requests.get(f"{API_BASE}{endpoint}", headers=partner_headers)
                if response.status_code == 200:
                    self.log_test(f"Partner Access {name}", True, f"3PL partner can access {endpoint}")
                elif response.status_code == 403:
                    self.log_test(f"Partner Access {name}", False, f"3PL partner denied access to {endpoint} - may need permission adjustment")
                else:
                    self.log_test(f"Partner Access {name}", False, f"Unexpected response {response.status_code} for {endpoint}")
            except Exception as e:
                self.log_test(f"Partner Access {name}", False, f"Exception accessing {endpoint}: {str(e)}")
                
        # Test endpoints that should be admin-only
        admin_only_tests = [
            ("/3pls", "POST", "3PL Creation", {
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
            }),
            ("/warehouses", "POST", "Warehouse Creation", {
                "threepl_id": "test-id",
                "name": "Test Warehouse",
                "address": "123 Test St",
                "city": "Test City",
                "state": "CA",
                "zip_code": "90210",
                "lat": 34.0522,
                "lng": -118.2437,
                "growe_represented": True
            }),
            ("/leases", "POST", "Lease Creation", {
                "warehouse_id": "test-warehouse-id",
                "threepl_id": "test-3pl-id",
                "start_date": "2024-01-01T00:00:00",
                "end_date": "2025-01-01T00:00:00",
                "square_footage": 50000,
                "landlord": "Test Landlord",
                "monthly_rent": 25000.00,
                "status": "Active",
                "notes": "Test lease"
            })
        ]
        
        for endpoint, method, name, test_data in admin_only_tests:
            try:
                if method == "POST":
                    response = requests.post(f"{API_BASE}{endpoint}", json=test_data, headers=partner_headers)
                else:
                    response = requests.request(method, f"{API_BASE}{endpoint}", headers=partner_headers)
                    
                if response.status_code == 403:
                    self.log_test(f"Admin-Only {name}", True, f"3PL partner correctly denied {method} access to {endpoint}")
                elif response.status_code == 422:
                    # Validation error means they have access but data is invalid
                    self.log_test(f"Admin-Only {name}", False, f"3PL partner has {method} access to {endpoint} - should be admin-only (got validation error)")
                elif response.status_code == 200 or response.status_code == 201:
                    # Success means they have access
                    self.log_test(f"Admin-Only {name}", False, f"3PL partner has {method} access to {endpoint} - should be admin-only")
                else:
                    self.log_test(f"Admin-Only {name}", True, f"3PL partner correctly restricted from {endpoint} (HTTP {response.status_code})")
            except Exception as e:
                self.log_test(f"Admin-Only {name}", False, f"Exception testing {endpoint}: {str(e)}")
                
    def test_cors_and_connectivity(self):
        """Test CORS and basic connectivity for Client Portal"""
        print("\n🌐 Testing CORS and Connectivity for Client Portal")
        print("-" * 50)
        
        # Test basic connectivity with Origin header to trigger CORS
        try:
            headers = {"Origin": "https://example.com"}
            response = requests.get(f"{API_BASE}/health", headers=headers)
            if response.status_code == 200:
                self.log_test("API Connectivity", True, "Backend API is accessible")
                
                # Check CORS headers (case-insensitive)
                cors_origin = None
                cors_credentials = None
                
                for header_name, header_value in response.headers.items():
                    if header_name.lower() == 'access-control-allow-origin':
                        cors_origin = header_value
                    elif header_name.lower() == 'access-control-allow-credentials':
                        cors_credentials = header_value
                
                if cors_origin:
                    self.log_test("CORS Configuration", True, f"CORS headers present: Origin={cors_origin}, Credentials={cors_credentials}")
                else:
                    # CORS might be handled by the proxy/ingress, test with actual frontend origin
                    frontend_origin = "https://f6181235-abf2-4ae5-8b3f-25e39abca357.preview.emergentagent.com"
                    frontend_headers = {"Origin": frontend_origin}
                    frontend_response = requests.get(f"{API_BASE}/health", headers=frontend_headers)
                    
                    cors_found = False
                    for header_name, header_value in frontend_response.headers.items():
                        if header_name.lower() == 'access-control-allow-origin':
                            cors_found = True
                            self.log_test("CORS Configuration", True, f"CORS working with frontend origin: {header_value}")
                            break
                    
                    if not cors_found:
                        self.log_test("CORS Configuration", False, "CORS headers not found - may be handled by proxy/ingress")
                    
            else:
                self.log_test("API Connectivity", False, f"Health check failed: HTTP {response.status_code}")
        except Exception as e:
            self.log_test("API Connectivity", False, f"Connection failed: {str(e)}")
            
    def test_data_consistency_for_client_portal(self):
        """Test data consistency across endpoints used by Client Portal"""
        print("\n🔄 Testing Data Consistency for Client Portal")
        print("-" * 50)
        
        if not self.partner_token:
            self.log_test("Data Consistency", False, "No partner token available")
            return
            
        headers = self.get_auth_headers(self.partner_token)
        
        try:
            # Get data from all three main endpoints
            warehouses_response = requests.get(f"{API_BASE}/warehouses", headers=headers)
            leases_response = requests.get(f"{API_BASE}/leases", headers=headers)
            leads_response = requests.get(f"{API_BASE}/shipper-leads", headers=headers)
            
            if all(r.status_code == 200 for r in [warehouses_response, leases_response, leads_response]):
                warehouses = warehouses_response.json()
                leases = leases_response.json()
                leads = leads_response.json()
                
                # Check if lease warehouse_ids reference existing warehouses
                warehouse_ids = {w['id'] for w in warehouses}
                lease_warehouse_refs = {l.get('warehouse_id') for l in leases if l.get('warehouse_id')}
                
                valid_refs = lease_warehouse_refs.intersection(warehouse_ids)
                invalid_refs = lease_warehouse_refs - warehouse_ids
                
                if len(valid_refs) > 0:
                    self.log_test("Warehouse-Lease Consistency", True, f"{len(valid_refs)} valid warehouse references in leases")
                    if len(invalid_refs) > 0:
                        self.log_test("Warehouse-Lease References", False, f"{len(invalid_refs)} invalid warehouse references found")
                else:
                    self.log_test("Warehouse-Lease Consistency", False, "No valid warehouse references found in leases")
                    
                # Check data freshness (created_at timestamps)
                recent_data_count = 0
                thirty_days_ago = datetime.now() - timedelta(days=30)
                
                for item in warehouses + leases + leads:
                    created_at = item.get('created_at')
                    if created_at:
                        try:
                            created_date = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
                            if created_date > thirty_days_ago:
                                recent_data_count += 1
                        except:
                            pass
                            
                total_items = len(warehouses) + len(leases) + len(leads)
                if total_items > 0:
                    freshness_ratio = recent_data_count / total_items
                    if freshness_ratio > 0.1:  # At least 10% recent data
                        self.log_test("Data Freshness", True, f"{recent_data_count}/{total_items} items created in last 30 days")
                    else:
                        self.log_test("Data Freshness", False, f"Only {recent_data_count}/{total_items} recent items - data may be stale")
                        
            else:
                self.log_test("Data Consistency", False, f"Failed to retrieve all data: warehouses={warehouses_response.status_code}, leases={leases_response.status_code}, leads={leads_response.status_code}")
                
        except Exception as e:
            self.log_test("Data Consistency", False, f"Exception: {str(e)}")
            
    def run_client_portal_tests(self):
        """Run all Client Portal specific backend tests"""
        print("🏢 Starting Client Portal Backend Tests")
        print("=" * 60)
        
        # Authenticate first
        if not self.authenticate_partner():
            print("❌ Partner authentication failed - cannot test Client Portal endpoints")
            return False
            
        # Also authenticate admin for comparison tests
        self.authenticate_admin()
        
        # Run all Client Portal specific tests
        self.test_cors_and_connectivity()
        self.test_warehouses_endpoint_for_client_portal()
        self.test_leases_endpoint_for_client_portal()
        self.test_leads_endpoint_for_client_portal()
        self.test_role_based_access_control()
        self.test_data_consistency_for_client_portal()
        
        # Summary
        print("\n" + "=" * 60)
        print("📊 CLIENT PORTAL BACKEND TEST SUMMARY")
        print("=" * 60)
        
        passed = sum(1 for result in self.test_results if result["success"])
        total = len(self.test_results)
        
        print(f"Total Tests: {total}")
        print(f"Passed: {passed}")
        print(f"Failed: {total - passed}")
        print(f"Success Rate: {(passed/total)*100:.1f}%")
        
        # List failed tests
        failed_tests = [result for result in self.test_results if not result["success"]]
        if failed_tests:
            print("\n❌ FAILED TESTS:")
            for test in failed_tests:
                print(f"  - {test['test']}: {test['message']}")
        else:
            print("\n✅ ALL CLIENT PORTAL BACKEND TESTS PASSED!")
            
        return passed == total

if __name__ == "__main__":
    tester = ClientPortalBackendTester()
    success = tester.run_client_portal_tests()
    exit(0 if success else 1)