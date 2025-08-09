#!/usr/bin/env python3
"""
Industry News and Action Items API Test Suite
Tests the newly implemented endpoints for Industry News and Lease Action Items
"""

import requests
import json
from datetime import datetime, timedelta
import uuid

# Configuration - Use production URL from frontend/.env
BASE_URL = "https://f6181235-abf2-4ae5-8b3f-25e39abca357.preview.emergentagent.com"
API_BASE = f"{BASE_URL}/api"

# Test credentials
ADMIN_CREDENTIALS = {
    "email": "admin@growe.com",
    "password": "admin123"
}

PARTNER_CREDENTIALS = {
    "email": "partner@logistics.com", 
    "password": "partner123"
}

class IndustryNewsActionItemsTester:
    def __init__(self):
        self.admin_token = None
        self.partner_token = None
        self.test_results = []
        self.created_news_id = None
        self.created_lease_id = None
        self.created_action_item_id = None
        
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
        
    def authenticate(self):
        """Authenticate both admin and partner users"""
        # Admin login
        try:
            response = requests.post(f"{API_BASE}/auth/login", json=ADMIN_CREDENTIALS)
            if response.status_code == 200:
                data = response.json()
                self.admin_token = data["token"]
                self.log_test("Admin Authentication", True, "Admin authenticated successfully")
            else:
                self.log_test("Admin Authentication", False, f"HTTP {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Admin Authentication", False, f"Exception: {str(e)}")
            return False
            
        # Partner login
        try:
            response = requests.post(f"{API_BASE}/auth/login", json=PARTNER_CREDENTIALS)
            if response.status_code == 200:
                data = response.json()
                self.partner_token = data["token"]
                self.log_test("Partner Authentication", True, "Partner authenticated successfully")
            else:
                self.log_test("Partner Authentication", False, f"HTTP {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Partner Authentication", False, f"Exception: {str(e)}")
            return False
            
        return True
        
    def get_auth_headers(self, token):
        """Get authorization headers"""
        return {"Authorization": f"Bearer {token}"}
        
    def create_test_lease(self):
        """Create a test lease for action items testing"""
        if not self.admin_token:
            return None
            
        headers = self.get_auth_headers(self.admin_token)
        start_date = datetime.now()
        end_date = start_date + timedelta(days=365)
        
        test_lease = {
            "warehouse_id": str(uuid.uuid4()),
            "threepl_id": str(uuid.uuid4()),
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
            "square_footage": 75000,
            "landlord": "Test Property Management",
            "monthly_rent": 35000.00,
            "status": "Active",
            "notes": "Test lease for action items testing"
        }
        
        try:
            response = requests.post(f"{API_BASE}/leases", json=test_lease, headers=headers)
            if response.status_code == 200:
                data = response.json()
                self.created_lease_id = data.get('id')
                self.log_test("Create Test Lease", True, f"Created lease with ID: {self.created_lease_id}")
                return self.created_lease_id
            else:
                self.log_test("Create Test Lease", False, f"HTTP {response.status_code}: {response.text}")
                return None
        except Exception as e:
            self.log_test("Create Test Lease", False, f"Exception: {str(e)}")
            return None
    
    # ========== INDUSTRY NEWS API TESTS ==========
    
    def test_get_all_industry_news(self):
        """Test GET /api/industry-news - retrieve all industry news"""
        try:
            response = requests.get(f"{API_BASE}/industry-news")
            if response.status_code == 200:
                news_articles = response.json()
                self.log_test("GET All Industry News", True, f"Retrieved {len(news_articles)} news articles")
                
                # Validate data structure if articles exist
                if news_articles:
                    sample_article = news_articles[0]
                    required_fields = ['id', 'title', 'summary', 'source', 'category', 'published_date', 'read_time', 'trending']
                    missing_fields = [field for field in required_fields if field not in sample_article]
                    
                    if not missing_fields:
                        self.log_test("Industry News Data Structure", True, "All required fields present")
                    else:
                        self.log_test("Industry News Data Structure", False, f"Missing fields: {missing_fields}")
                        
                return True
            else:
                self.log_test("GET All Industry News", False, f"HTTP {response.status_code}")
                return False
        except Exception as e:
            self.log_test("GET All Industry News", False, f"Exception: {str(e)}")
            return False
    
    def test_get_industry_news_by_category(self):
        """Test GET /api/industry-news?category=Technology - filter by category"""
        try:
            response = requests.get(f"{API_BASE}/industry-news?category=Technology")
            if response.status_code == 200:
                news_articles = response.json()
                self.log_test("GET Industry News by Category", True, f"Retrieved {len(news_articles)} Technology articles")
                
                # Verify all articles are in Technology category
                if news_articles:
                    tech_articles = [article for article in news_articles if article.get('category') == 'Technology']
                    if len(tech_articles) == len(news_articles):
                        self.log_test("Category Filter Validation", True, "All articles match Technology category")
                    else:
                        self.log_test("Category Filter Validation", False, f"Filter mismatch: {len(tech_articles)}/{len(news_articles)} articles match")
                        
                return True
            else:
                self.log_test("GET Industry News by Category", False, f"HTTP {response.status_code}")
                return False
        except Exception as e:
            self.log_test("GET Industry News by Category", False, f"Exception: {str(e)}")
            return False
    
    def test_get_trending_industry_news(self):
        """Test GET /api/industry-news?trending=true - filter by trending status"""
        try:
            response = requests.get(f"{API_BASE}/industry-news?trending=true")
            if response.status_code == 200:
                news_articles = response.json()
                self.log_test("GET Trending Industry News", True, f"Retrieved {len(news_articles)} trending articles")
                
                # Verify all articles are trending
                if news_articles:
                    trending_articles = [article for article in news_articles if article.get('trending') == True]
                    if len(trending_articles) == len(news_articles):
                        self.log_test("Trending Filter Validation", True, "All articles are marked as trending")
                    else:
                        self.log_test("Trending Filter Validation", False, f"Filter mismatch: {len(trending_articles)}/{len(news_articles)} articles are trending")
                        
                return True
            else:
                self.log_test("GET Trending Industry News", False, f"HTTP {response.status_code}")
                return False
        except Exception as e:
            self.log_test("GET Trending Industry News", False, f"Exception: {str(e)}")
            return False
    
    def test_create_industry_news_admin(self):
        """Test POST /api/industry-news - create news article as admin"""
        if not self.admin_token:
            self.log_test("Create Industry News (Admin)", False, "No admin token available")
            return False
            
        headers = self.get_auth_headers(self.admin_token)
        
        test_news = {
            "title": "Revolutionary AI Technology Transforms Logistics Operations",
            "summary": "New artificial intelligence platform reduces shipping costs by 30% while improving delivery times across major supply chains.",
            "full_content": "Detailed article content about AI in logistics...",
            "source": "Logistics Technology Weekly",
            "category": "Technology",
            "published_date": datetime.now().isoformat(),
            "read_time": "4 min",
            "trending": True,
            "author": "Sarah Johnson",
            "tags": ["AI", "Automation", "Supply Chain", "Innovation"]
        }
        
        try:
            response = requests.post(f"{API_BASE}/industry-news", json=test_news, headers=headers)
            if response.status_code == 200:
                data = response.json()
                self.created_news_id = data.get('id')
                self.log_test("Create Industry News (Admin)", True, f"Created news article with ID: {self.created_news_id}")
                return True
            else:
                self.log_test("Create Industry News (Admin)", False, f"HTTP {response.status_code}: {response.text}")
                return False
        except Exception as e:
            self.log_test("Create Industry News (Admin)", False, f"Exception: {str(e)}")
            return False
    
    def test_create_industry_news_partner(self):
        """Test POST /api/industry-news - create news article as partner (should fail)"""
        if not self.partner_token:
            self.log_test("Create Industry News (Partner)", False, "No partner token available")
            return False
            
        headers = self.get_auth_headers(self.partner_token)
        
        test_news = {
            "title": "Test Article by Partner",
            "summary": "This should not be allowed",
            "source": "Partner Source",
            "category": "Test",
            "published_date": datetime.now().isoformat(),
            "read_time": "1 min",
            "trending": False
        }
        
        try:
            response = requests.post(f"{API_BASE}/industry-news", json=test_news, headers=headers)
            if response.status_code == 403:
                self.log_test("Create Industry News (Partner)", True, "Correctly denied partner access")
                return True
            else:
                self.log_test("Create Industry News (Partner)", False, f"Should deny access, got {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Create Industry News (Partner)", False, f"Exception: {str(e)}")
            return False
    
    def test_get_industry_news_by_id(self):
        """Test GET /api/industry-news/{news_id} - get specific news article"""
        if not self.created_news_id:
            self.log_test("GET Industry News by ID", False, "No news article ID available")
            return False
            
        try:
            response = requests.get(f"{API_BASE}/industry-news/{self.created_news_id}")
            if response.status_code == 200:
                article = response.json()
                if article.get('id') == self.created_news_id:
                    self.log_test("GET Industry News by ID", True, f"Retrieved article: {article.get('title', 'N/A')}")
                    return True
                else:
                    self.log_test("GET Industry News by ID", False, "Article ID mismatch")
                    return False
            else:
                self.log_test("GET Industry News by ID", False, f"HTTP {response.status_code}")
                return False
        except Exception as e:
            self.log_test("GET Industry News by ID", False, f"Exception: {str(e)}")
            return False
    
    def test_get_nonexistent_industry_news(self):
        """Test GET /api/industry-news/{invalid_id} - should return 404"""
        fake_id = str(uuid.uuid4())
        try:
            response = requests.get(f"{API_BASE}/industry-news/{fake_id}")
            if response.status_code == 404:
                self.log_test("GET Nonexistent Industry News", True, "Correctly returned 404 for invalid ID")
                return True
            else:
                self.log_test("GET Nonexistent Industry News", False, f"Should return 404, got {response.status_code}")
                return False
        except Exception as e:
            self.log_test("GET Nonexistent Industry News", False, f"Exception: {str(e)}")
            return False
    
    # ========== ACTION ITEMS API TESTS ==========
    
    def test_get_lease_action_items_empty(self):
        """Test GET /api/leases/{lease_id}/action-items - get action items for lease (initially empty)"""
        if not self.created_lease_id:
            self.log_test("GET Lease Action Items (Empty)", False, "No lease ID available")
            return False
            
        try:
            response = requests.get(f"{API_BASE}/leases/{self.created_lease_id}/action-items")
            if response.status_code == 200:
                action_items = response.json()
                self.log_test("GET Lease Action Items (Empty)", True, f"Retrieved {len(action_items)} action items for lease")
                return True
            else:
                self.log_test("GET Lease Action Items (Empty)", False, f"HTTP {response.status_code}")
                return False
        except Exception as e:
            self.log_test("GET Lease Action Items (Empty)", False, f"Exception: {str(e)}")
            return False
    
    def test_create_action_item(self):
        """Test POST /api/leases/{lease_id}/action-items - create new action item"""
        if not self.created_lease_id or not self.admin_token:
            self.log_test("Create Action Item", False, "Missing lease ID or admin token")
            return False
            
        headers = self.get_auth_headers(self.admin_token)
        
        test_action_item = {
            "title": "Review Lease Renewal Terms",
            "description": "Analyze current lease terms and prepare renewal proposal with updated market rates",
            "priority": "High",
            "status": "Pending",
            "due_date": (datetime.now() + timedelta(days=30)).isoformat(),
            "assigned_to": "Property Manager"
        }
        
        try:
            response = requests.post(f"{API_BASE}/leases/{self.created_lease_id}/action-items", 
                                   json=test_action_item, headers=headers)
            if response.status_code == 200:
                data = response.json()
                self.created_action_item_id = data.get('id')
                self.log_test("Create Action Item", True, f"Created action item with ID: {self.created_action_item_id}")
                
                # Validate data structure
                required_fields = ['id', 'lease_id', 'title', 'description', 'priority', 'status', 'due_date', 'assigned_to']
                missing_fields = [field for field in required_fields if field not in data]
                
                if not missing_fields:
                    self.log_test("Action Item Data Structure", True, "All required fields present")
                else:
                    self.log_test("Action Item Data Structure", False, f"Missing fields: {missing_fields}")
                    
                return True
            else:
                self.log_test("Create Action Item", False, f"HTTP {response.status_code}: {response.text}")
                return False
        except Exception as e:
            self.log_test("Create Action Item", False, f"Exception: {str(e)}")
            return False
    
    def test_get_lease_action_items_with_data(self):
        """Test GET /api/leases/{lease_id}/action-items - get action items after creation"""
        if not self.created_lease_id:
            self.log_test("GET Lease Action Items (With Data)", False, "No lease ID available")
            return False
            
        try:
            response = requests.get(f"{API_BASE}/leases/{self.created_lease_id}/action-items")
            if response.status_code == 200:
                action_items = response.json()
                if len(action_items) > 0:
                    self.log_test("GET Lease Action Items (With Data)", True, f"Retrieved {len(action_items)} action items")
                    
                    # Verify the action item we created is in the list
                    if self.created_action_item_id:
                        found_item = any(item.get('id') == self.created_action_item_id for item in action_items)
                        if found_item:
                            self.log_test("Action Item Retrieval Validation", True, "Created action item found in lease items")
                        else:
                            self.log_test("Action Item Retrieval Validation", False, "Created action item not found in lease items")
                            
                    return True
                else:
                    self.log_test("GET Lease Action Items (With Data)", False, "No action items found after creation")
                    return False
            else:
                self.log_test("GET Lease Action Items (With Data)", False, f"HTTP {response.status_code}")
                return False
        except Exception as e:
            self.log_test("GET Lease Action Items (With Data)", False, f"Exception: {str(e)}")
            return False
    
    def test_update_action_item(self):
        """Test PUT /api/action-items/{item_id} - update action item status"""
        if not self.created_action_item_id or not self.admin_token:
            self.log_test("Update Action Item", False, "Missing action item ID or admin token")
            return False
            
        headers = self.get_auth_headers(self.admin_token)
        
        updated_action_item = {
            "title": "Review Lease Renewal Terms",
            "description": "Analyze current lease terms and prepare renewal proposal with updated market rates - IN PROGRESS",
            "priority": "High",
            "status": "In Progress",
            "due_date": (datetime.now() + timedelta(days=25)).isoformat(),
            "assigned_to": "Senior Property Manager"
        }
        
        try:
            response = requests.put(f"{API_BASE}/action-items/{self.created_action_item_id}", 
                                  json=updated_action_item, headers=headers)
            if response.status_code == 200:
                data = response.json()
                if data.get('status') == 'In Progress':
                    self.log_test("Update Action Item", True, f"Successfully updated action item status to: {data.get('status')}")
                    return True
                else:
                    self.log_test("Update Action Item", False, f"Status not updated correctly: {data.get('status')}")
                    return False
            else:
                self.log_test("Update Action Item", False, f"HTTP {response.status_code}: {response.text}")
                return False
        except Exception as e:
            self.log_test("Update Action Item", False, f"Exception: {str(e)}")
            return False
    
    def test_complete_action_item(self):
        """Test PUT /api/action-items/{item_id} - mark action item as completed"""
        if not self.created_action_item_id or not self.admin_token:
            self.log_test("Complete Action Item", False, "Missing action item ID or admin token")
            return False
            
        headers = self.get_auth_headers(self.admin_token)
        
        completed_action_item = {
            "status": "Completed"
        }
        
        try:
            response = requests.put(f"{API_BASE}/action-items/{self.created_action_item_id}", 
                                  json=completed_action_item, headers=headers)
            if response.status_code == 200:
                data = response.json()
                if data.get('status') == 'Completed' and 'completed_at' in data:
                    self.log_test("Complete Action Item", True, f"Action item marked as completed with timestamp: {data.get('completed_at')}")
                    return True
                else:
                    self.log_test("Complete Action Item", False, f"Completion not handled correctly: status={data.get('status')}, completed_at={data.get('completed_at')}")
                    return False
            else:
                self.log_test("Complete Action Item", False, f"HTTP {response.status_code}: {response.text}")
                return False
        except Exception as e:
            self.log_test("Complete Action Item", False, f"Exception: {str(e)}")
            return False
    
    def test_get_all_action_items(self):
        """Test GET /api/action-items - get all action items"""
        try:
            response = requests.get(f"{API_BASE}/action-items")
            if response.status_code == 200:
                action_items = response.json()
                self.log_test("GET All Action Items", True, f"Retrieved {len(action_items)} total action items")
                return True
            else:
                self.log_test("GET All Action Items", False, f"HTTP {response.status_code}")
                return False
        except Exception as e:
            self.log_test("GET All Action Items", False, f"Exception: {str(e)}")
            return False
    
    def test_filter_action_items_by_status(self):
        """Test GET /api/action-items?status=Completed - filter by status"""
        try:
            response = requests.get(f"{API_BASE}/action-items?status=Completed")
            if response.status_code == 200:
                action_items = response.json()
                self.log_test("Filter Action Items by Status", True, f"Retrieved {len(action_items)} completed action items")
                
                # Verify all items have Completed status
                if action_items:
                    completed_items = [item for item in action_items if item.get('status') == 'Completed']
                    if len(completed_items) == len(action_items):
                        self.log_test("Status Filter Validation", True, "All items have Completed status")
                    else:
                        self.log_test("Status Filter Validation", False, f"Filter mismatch: {len(completed_items)}/{len(action_items)} items are completed")
                        
                return True
            else:
                self.log_test("Filter Action Items by Status", False, f"HTTP {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Filter Action Items by Status", False, f"Exception: {str(e)}")
            return False
    
    def test_filter_action_items_by_priority(self):
        """Test GET /api/action-items?priority=High - filter by priority"""
        try:
            response = requests.get(f"{API_BASE}/action-items?priority=High")
            if response.status_code == 200:
                action_items = response.json()
                self.log_test("Filter Action Items by Priority", True, f"Retrieved {len(action_items)} high priority action items")
                
                # Verify all items have High priority
                if action_items:
                    high_priority_items = [item for item in action_items if item.get('priority') == 'High']
                    if len(high_priority_items) == len(action_items):
                        self.log_test("Priority Filter Validation", True, "All items have High priority")
                    else:
                        self.log_test("Priority Filter Validation", False, f"Filter mismatch: {len(high_priority_items)}/{len(action_items)} items are high priority")
                        
                return True
            else:
                self.log_test("Filter Action Items by Priority", False, f"HTTP {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Filter Action Items by Priority", False, f"Exception: {str(e)}")
            return False
    
    def test_update_nonexistent_action_item(self):
        """Test PUT /api/action-items/{invalid_id} - should return 404"""
        if not self.admin_token:
            self.log_test("Update Nonexistent Action Item", False, "No admin token available")
            return False
            
        headers = self.get_auth_headers(self.admin_token)
        fake_id = str(uuid.uuid4())
        
        try:
            response = requests.put(f"{API_BASE}/action-items/{fake_id}", 
                                  json={"status": "Completed"}, headers=headers)
            if response.status_code == 404:
                self.log_test("Update Nonexistent Action Item", True, "Correctly returned 404 for invalid action item ID")
                return True
            else:
                self.log_test("Update Nonexistent Action Item", False, f"Should return 404, got {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Update Nonexistent Action Item", False, f"Exception: {str(e)}")
            return False
    
    def test_create_action_item_without_auth(self):
        """Test POST /api/leases/{lease_id}/action-items without authentication"""
        if not self.created_lease_id:
            self.log_test("Create Action Item (No Auth)", False, "No lease ID available")
            return False
            
        test_action_item = {
            "title": "Unauthorized Action Item",
            "description": "This should not be allowed",
            "priority": "Low",
            "status": "Pending"
        }
        
        try:
            response = requests.post(f"{API_BASE}/leases/{self.created_lease_id}/action-items", 
                                   json=test_action_item)
            if response.status_code == 401 or response.status_code == 403:
                self.log_test("Create Action Item (No Auth)", True, "Correctly denied unauthenticated access")
                return True
            else:
                self.log_test("Create Action Item (No Auth)", False, f"Should deny access, got {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Create Action Item (No Auth)", False, f"Exception: {str(e)}")
            return False
    
    def run_all_tests(self):
        """Run all Industry News and Action Items tests"""
        print("🚀 Starting Industry News and Action Items API Tests")
        print("=" * 70)
        
        # Authentication
        if not self.authenticate():
            print("❌ Authentication failed - cannot proceed with tests")
            return False
        
        # Create test lease for action items testing
        self.create_test_lease()
        
        print("\n📰 INDUSTRY NEWS API TESTS")
        print("-" * 40)
        
        # Industry News Tests
        self.test_get_all_industry_news()
        self.test_get_industry_news_by_category()
        self.test_get_trending_industry_news()
        self.test_create_industry_news_admin()
        self.test_create_industry_news_partner()
        self.test_get_industry_news_by_id()
        self.test_get_nonexistent_industry_news()
        
        print("\n📋 ACTION ITEMS API TESTS")
        print("-" * 40)
        
        # Action Items Tests
        self.test_get_lease_action_items_empty()
        self.test_create_action_item()
        self.test_get_lease_action_items_with_data()
        self.test_update_action_item()
        self.test_complete_action_item()
        self.test_get_all_action_items()
        self.test_filter_action_items_by_status()
        self.test_filter_action_items_by_priority()
        self.test_update_nonexistent_action_item()
        self.test_create_action_item_without_auth()
        
        # Summary
        print("\n" + "=" * 70)
        print("📊 TEST SUMMARY")
        print("=" * 70)
        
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
            print("\n✅ ALL TESTS PASSED!")
            
        return passed == total

if __name__ == "__main__":
    tester = IndustryNewsActionItemsTester()
    success = tester.run_all_tests()
    exit(0 if success else 1)