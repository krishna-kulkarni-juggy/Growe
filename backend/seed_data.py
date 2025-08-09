import pymongo
from datetime import datetime, timedelta
import bcrypt
import uuid
import os
from dotenv import load_dotenv

load_dotenv()

# Database connection
MONGO_URL = os.getenv("MONGO_URL")
client = pymongo.MongoClient(MONGO_URL)
db = client.growe_platform

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def seed_users():
    users = [
        {
            "id": str(uuid.uuid4()),
            "email": "admin@growe.com",
            "password": hash_password("admin123"),
            "role": "admin",
            "company_name": "Growe",
            "created_at": datetime.now()
        },
        {
            "id": str(uuid.uuid4()),
            "email": "partner@logistics.com",
            "password": hash_password("partner123"),
            "role": "3pl_partner",
            "company_name": "Summit Logistics",
            "created_at": datetime.now()
        },
        {
            "id": str(uuid.uuid4()),
            "email": "shipper@techstart.com",
            "password": hash_password("shipper123"),
            "role": "shipper",
            "company_name": "TechStart Electronics",
            "created_at": datetime.now()
        }
    ]
    
    db.users.delete_many({})
    db.users.insert_many(users)
    print("✅ Users seeded")

def seed_3pls():
    three_pls = [
        {
            "id": str(uuid.uuid4()),
            "company_name": "Summit Logistics",
            "primary_contact": "John Smith",
            "email": "partner@logistics.com",
            "phone": "(555) 123-4567",
            "services": ["Warehousing", "Fulfillment", "Transportation"],
            "regions_covered": ["California", "Nevada", "Arizona"],
            "status": "Engaged",
            "notes": "Key partner with 5 facilities across the West Coast",
            "created_at": datetime.now(),
            "rep_owner": "Sarah Johnson",
            "number_of_locations": 5
        },
        {
            "id": str(uuid.uuid4()),
            "company_name": "Atlantic Supply Chain",
            "primary_contact": "Mike Davis",
            "email": "mdavis@atlanticsupply.com",
            "phone": "(555) 234-5678",
            "services": ["Warehousing", "Cross-docking", "LTL"],
            "regions_covered": ["New York", "New Jersey", "Pennsylvania"],
            "status": "Matched",
            "notes": "Specialized in e-commerce fulfillment",
            "created_at": datetime.now(),
            "rep_owner": "Tom Wilson",
            "number_of_locations": 3
        },
        {
            "id": str(uuid.uuid4()),
            "company_name": "Midwest Distribution Co",
            "primary_contact": "Lisa Brown",
            "email": "lbrown@midwestdist.com",
            "phone": "(555) 345-6789",
            "services": ["Warehousing", "Pick & Pack", "Returns Processing"],
            "regions_covered": ["Illinois", "Wisconsin", "Indiana"],
            "status": "New",
            "notes": "Growing 3PL looking to expand capacity",
            "created_at": datetime.now(),
            "rep_owner": "Jennifer Lee",
            "number_of_locations": 2
        },
        {
            "id": str(uuid.uuid4()),
            "company_name": "Texas Freight Solutions",
            "primary_contact": "Carlos Rodriguez",
            "email": "crodriguez@texasfreight.com",
            "phone": "(555) 456-7890",
            "services": ["Transportation", "Warehousing", "LTL", "FTL"],
            "regions_covered": ["Texas", "Oklahoma", "Louisiana"],
            "status": "Engaged",
            "notes": "Strong transportation network throughout the South",
            "created_at": datetime.now(),
            "rep_owner": "Mark Thompson",
            "number_of_locations": 4
        },
        {
            "id": str(uuid.uuid4()),
            "company_name": "Pacific Northwest Logistics",
            "primary_contact": "Emily Chen",
            "email": "echen@pnwlogistics.com",
            "phone": "(555) 567-8901",
            "services": ["Warehousing", "Cold Storage", "Food Grade"],
            "regions_covered": ["Washington", "Oregon", "Idaho"],
            "status": "Matched",
            "notes": "Specializes in food and beverage logistics",
            "created_at": datetime.now(),
            "rep_owner": "David Kim",
            "number_of_locations": 3
        }
    ]
    
    db.three_pls.delete_many({})
    db.three_pls.insert_many(three_pls)
    print("✅ 3PLs seeded")
    return three_pls

def seed_warehouses(three_pls):
    warehouses = [
        # Summit Logistics warehouses
        {
            "id": str(uuid.uuid4()),
            "threepl_id": three_pls[0]["id"],
            "name": "Summit LA Distribution Center",
            "address": "1234 Industrial Blvd",
            "city": "Los Angeles",
            "state": "CA",
            "zip_code": "90021",
            "lat": 34.0522,
            "lng": -118.2437,
            "growe_represented": True,
            "created_at": datetime.now()
        },
        {
            "id": str(uuid.uuid4()),
            "threepl_id": three_pls[0]["id"],
            "name": "Summit Oakland Facility",
            "address": "5678 Port Way",
            "city": "Oakland",
            "state": "CA",
            "zip_code": "94607",
            "lat": 37.8044,
            "lng": -122.2712,
            "growe_represented": True,
            "created_at": datetime.now()
        },
        # Atlantic Supply Chain warehouses
        {
            "id": str(uuid.uuid4()),
            "threepl_id": three_pls[1]["id"],
            "name": "Atlantic Newark Hub",
            "address": "9101 Commerce Dr",
            "city": "Newark",
            "state": "NJ",
            "zip_code": "07102",
            "lat": 40.7357,
            "lng": -74.1724,
            "growe_represented": False,
            "created_at": datetime.now()
        },
        # Midwest Distribution warehouses
        {
            "id": str(uuid.uuid4()),
            "threepl_id": three_pls[2]["id"],
            "name": "Midwest Chicago Center",
            "address": "2345 Logistics Ave",
            "city": "Chicago",
            "state": "IL",
            "zip_code": "60632",
            "lat": 41.8781,
            "lng": -87.6298,
            "growe_represented": True,
            "created_at": datetime.now()
        },
        # Texas Freight Solutions warehouses
        {
            "id": str(uuid.uuid4()),
            "threepl_id": three_pls[3]["id"],
            "name": "Texas Dallas Terminal",
            "address": "3456 Freight Rd",
            "city": "Dallas",
            "state": "TX",
            "zip_code": "75207",
            "lat": 32.7767,
            "lng": -96.7970,
            "growe_represented": True,
            "created_at": datetime.now()
        },
        {
            "id": str(uuid.uuid4()),
            "threepl_id": three_pls[3]["id"],
            "name": "Texas Houston Port Facility",
            "address": "7890 Ship Channel Dr",
            "city": "Houston",
            "state": "TX",
            "zip_code": "77029",
            "lat": 29.7604,
            "lng": -95.3698,
            "growe_represented": False,
            "created_at": datetime.now()
        },
        # Pacific Northwest Logistics warehouses
        {
            "id": str(uuid.uuid4()),
            "threepl_id": three_pls[4]["id"],
            "name": "PNW Seattle Cold Storage",
            "address": "4567 Harbor View Dr",
            "city": "Seattle",
            "state": "WA",
            "zip_code": "98134",
            "lat": 47.6062,
            "lng": -122.3321,
            "growe_represented": True,
            "created_at": datetime.now()
        }
    ]
    
    db.warehouses.delete_many({})
    db.warehouses.insert_many(warehouses)
    print("✅ Warehouses seeded")
    return warehouses

def seed_leases(warehouses):
    leases = []
    
    for warehouse in warehouses:
        lease = {
            "id": str(uuid.uuid4()),
            "warehouse_id": warehouse["id"],
            "threepl_id": warehouse["threepl_id"],
            "start_date": datetime.now() - timedelta(days=365 * 2),  # 2 years ago
            "end_date": datetime.now() + timedelta(days=180 + (len(leases) * 30)),  # Spread expiration dates
            "renewal_date": datetime.now() + timedelta(days=150 + (len(leases) * 30)),
            "square_footage": 50000 + (len(leases) * 10000),
            "landlord": f"Property Group {len(leases) + 1}",
            "monthly_rent": 25000 + (len(leases) * 5000),
            "status": "Active",
            "notes": f"Standard warehouse lease for {warehouse['name']}",
            "created_at": datetime.now()
        }
        leases.append(lease)
    
    db.leases.delete_many({})
    db.leases.insert_many(leases)
    print("✅ Leases seeded")
    return leases

def seed_deals(three_pls):
    deals = [
        {
            "id": str(uuid.uuid4()),
            "threepl_id": three_pls[0]["id"],
            "deal_name": "West Coast Expansion - Summit",
            "stage": "In Negotiation",
            "value": 250000,
            "expected_close_date": datetime.now() + timedelta(days=45),
            "notes": "Expansion into new 100k sq ft facility",
            "created_at": datetime.now(),
            "rep_owner": "Sarah Johnson"
        },
        {
            "id": str(uuid.uuid4()),
            "threepl_id": three_pls[1]["id"],
            "deal_name": "E-commerce Partnership - Atlantic",
            "stage": "Proposal",
            "value": 180000,
            "expected_close_date": datetime.now() + timedelta(days=30),
            "notes": "New e-commerce client onboarding",
            "created_at": datetime.now(),
            "rep_owner": "Tom Wilson"
        },
        {
            "id": str(uuid.uuid4()),
            "threepl_id": three_pls[2]["id"],
            "deal_name": "Midwest Capacity Increase",
            "stage": "Discovery",
            "value": 120000,
            "expected_close_date": datetime.now() + timedelta(days=60),
            "notes": "Additional warehouse space needed",
            "created_at": datetime.now(),
            "rep_owner": "Jennifer Lee"
        },
        {
            "id": str(uuid.uuid4()),
            "threepl_id": three_pls[3]["id"],
            "deal_name": "Texas Transportation Hub",
            "stage": "Won",
            "value": 300000,
            "expected_close_date": datetime.now() - timedelta(days=15),
            "notes": "Major transportation contract secured",
            "created_at": datetime.now(),
            "rep_owner": "Mark Thompson"
        }
    ]
    
    db.deals.delete_many({})
    db.deals.insert_many(deals)
    print("✅ Deals seeded")

def seed_shipper_leads():
    leads = [
        {
            "id": str(uuid.uuid4()),
            "company_name": "TechStart Electronics",
            "contact_name": "Alex Johnson",
            "email": "alex@techstart.com",
            "phone": "(555) 111-2222",
            "product_type": "Consumer Electronics",
            "regions_needed": ["California", "Texas"],
            "monthly_shipments": 500,
            "urgency": "High",
            "matched_3pls": [],
            "status": "New",
            "created_at": datetime.now()
        },
        {
            "id": str(uuid.uuid4()),
            "company_name": "GreenLife Supplements",
            "contact_name": "Maria Garcia",
            "email": "maria@greenlife.com",
            "phone": "(555) 333-4444",
            "product_type": "Health & Wellness",
            "regions_needed": ["New York", "New Jersey"],
            "monthly_shipments": 300,
            "urgency": "Medium",
            "matched_3pls": [],
            "status": "New",
            "created_at": datetime.now()
        },
        {
            "id": str(uuid.uuid4()),
            "company_name": "Urban Fashion Co",
            "contact_name": "David Lee",
            "email": "david@urbanfashion.com",
            "phone": "(555) 555-6666",
            "product_type": "Apparel",
            "regions_needed": ["Illinois", "Wisconsin"],
            "monthly_shipments": 800,
            "urgency": "Low",
            "matched_3pls": [],
            "status": "Matched",
            "created_at": datetime.now()
        },
        {
            "id": str(uuid.uuid4()),
            "company_name": "FreshFood Direct",
            "contact_name": "Rachel Kim",
            "email": "rachel@freshfood.com",
            "phone": "(555) 777-8888",
            "product_type": "Food & Beverage",
            "regions_needed": ["Washington", "Oregon"],
            "monthly_shipments": 1200,
            "urgency": "High",
            "matched_3pls": [],
            "status": "New",
            "created_at": datetime.now()
        }
    ]
    
    db.shipper_leads.delete_many({})
    db.shipper_leads.insert_many(leads)
    print("✅ Shipper leads seeded")

def seed_industry_news():
    """Seed industry news articles"""
    news_articles = [
        {
            "id": str(uuid.uuid4()),
            "title": "3PL Market Expected to Reach $1.7 Trillion by 2027",
            "summary": "Strong e-commerce growth drives unprecedented expansion in third-party logistics sector, creating new opportunities for warehouse operators.",
            "full_content": """The third-party logistics (3PL) market is experiencing unprecedented growth, with industry analysts projecting the global market to reach $1.7 trillion by 2027, representing a compound annual growth rate (CAGR) of 8.5% from 2022 to 2027.

KEY DRIVERS OF GROWTH:

E-commerce Explosion: Online retail sales continue to surge, with consumers increasingly expecting faster delivery times and seamless fulfillment experiences. This trend has accelerated since the pandemic and shows no signs of slowing.

Supply Chain Complexity: Modern supply chains have become increasingly complex, with companies seeking specialized expertise to navigate international trade, regulatory compliance, and last-mile delivery challenges.

Technology Integration: Advanced technologies like AI, IoT, and robotic process automation are transforming warehouse operations, making 3PL services more efficient and cost-effective.

REGIONAL MARKET ANALYSIS:

North America: Expected to maintain its position as the largest regional market, driven by robust e-commerce growth and the need for sophisticated cold chain logistics.

Asia-Pacific: Projected to show the fastest growth rate, particularly in China and India, where rapid urbanization and middle-class expansion fuel consumer demand.

Europe: Steady growth expected, with emphasis on sustainable logistics practices and green supply chain solutions.

OPPORTUNITIES FOR 3PL PROVIDERS:

1. Specialized Services: Growing demand for temperature-controlled storage, pharmaceutical logistics, and hazardous materials handling.

2. Technology Adoption: Companies investing in automation and data analytics are seeing significant competitive advantages.

3. Sustainability Focus: Eco-friendly logistics solutions are becoming a key differentiator in client selection.

4. Last-Mile Innovation: Urban fulfillment centers and alternative delivery methods present new revenue streams.

CHALLENGES TO CONSIDER:

- Rising real estate costs in key logistics markets
- Persistent labor shortages and increasing wage pressures  
- Need for substantial technology investments
- Regulatory compliance in international markets

EXPERT PERSPECTIVE:
"The 3PL industry is at an inflection point," says Maria Rodriguez, Senior Analyst at Supply Chain Insights. "Companies that can successfully integrate advanced technology while maintaining operational flexibility will capture the largest share of this growth."

INVESTMENT IMPLICATIONS:
This growth trajectory presents significant opportunities for warehouse operators, technology providers, and investors focused on logistics infrastructure. The key will be positioning for the shift toward more automated, sustainable, and customer-centric operations.""",
            "source": "Logistics Management",
            "category": "Market Trends",
            "published_date": datetime.now() - timedelta(days=1),
            "read_time": "3 min",
            "trending": True,
            "author": "Jennifer Smith",
            "tags": ["Market Analysis", "E-commerce", "Growth Forecast"],
            "created_at": datetime.now()
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Automation Revolution Transforms Warehouse Operations",
            "summary": "Leading 3PLs invest heavily in robotics and AI technologies to meet growing demand while managing labor shortages.",
            "full_content": """The warehouse automation revolution is accelerating at an unprecedented pace, with leading 3PL providers investing billions in robotics, artificial intelligence, and automated systems to transform their operations.

CURRENT STATE OF AUTOMATION:

Market Size: The warehouse automation market is valued at $15.3 billion in 2023 and is expected to reach $30.8 billion by 2028, growing at a CAGR of 15.1%.

Adoption Rates: Currently, only 15% of warehouses globally have implemented significant automation, leaving enormous room for growth and competitive differentiation.

LEADING TECHNOLOGIES:

1. Autonomous Mobile Robots (AMRs)
   - Reduce picking times by up to 50%
   - Improve accuracy to 99.9%
   - Enable 24/7 operations without human intervention

2. Automated Storage and Retrieval Systems (AS/RS)
   - Maximize vertical space utilization
   - Reduce labor costs by 60-70%
   - Eliminate picking errors

3. AI-Powered Warehouse Management Systems
   - Predictive analytics for demand forecasting
   - Dynamic routing optimization
   - Real-time inventory optimization

4. Voice-Directed Operations
   - Hands-free picking and packing
   - 15-20% productivity improvement
   - Reduced training time for new workers

The automation revolution is not just about replacing human workers—it's about creating more efficient, accurate, and responsive warehouse operations that can meet the demands of modern commerce.""",
            "source": "Supply Chain Dive",
            "category": "Technology",
            "published_date": datetime.now() - timedelta(days=2),
            "read_time": "5 min",
            "trending": True,
            "author": "Michael Chen",
            "tags": ["Automation", "Robotics", "AI", "Labor"],
            "created_at": datetime.now()
        },
        {
            "id": str(uuid.uuid4()),
            "title": "West Coast Port Congestion Creates Inland Opportunities",
            "summary": "Shippers diversify distribution strategies, boosting demand for inland warehouse facilities across the Midwest and South.",
            "full_content": "Extended port congestion at major West Coast facilities is driving shippers to seek alternative distribution strategies, creating significant opportunities for inland 3PL providers across the Midwest and Southern United States.",
            "source": "FreightWaves",
            "category": "Infrastructure",
            "published_date": datetime.now() - timedelta(days=3),
            "read_time": "4 min",
            "trending": False,
            "author": "David Wilson",
            "tags": ["Ports", "Infrastructure", "Regional Growth"],
            "created_at": datetime.now()
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Same-Day Delivery Drives Urban Warehouse Demand",
            "summary": "Retailers seek last-mile facilities closer to consumers, creating premium pricing for urban warehouse space.",
            "full_content": "The explosive growth in same-day and next-day delivery expectations is fundamentally reshaping warehouse location strategies, with retailers and 3PLs racing to secure urban fulfillment centers.",
            "source": "Modern Materials Handling",
            "category": "Market Trends",
            "published_date": datetime.now() - timedelta(days=4),
            "read_time": "3 min",
            "trending": False,
            "author": "Sarah Johnson",
            "tags": ["Last Mile", "Urban Logistics", "E-commerce"],
            "created_at": datetime.now()
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Sustainability Initiatives Reshape 3PL Industry",
            "summary": "Environmental regulations and corporate ESG goals drive adoption of green warehousing practices and electric vehicle fleets.",
            "full_content": "Environmental sustainability is becoming a core differentiator in the 3PL industry, with providers investing heavily in green technologies, renewable energy, and carbon-neutral operations to meet client ESG requirements.",
            "source": "Inbound Logistics",
            "category": "Sustainability",
            "published_date": datetime.now() - timedelta(days=5),
            "read_time": "6 min",
            "trending": False,
            "author": "Maria Garcia",
            "tags": ["ESG", "Green Logistics", "Sustainability"],
            "created_at": datetime.now()
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Cold Storage Shortage Creates Investment Opportunities",
            "summary": "Growing demand for temperature-controlled facilities outpaces supply, leading to record-high lease rates in key markets.",
            "full_content": "The cold storage sector is experiencing unprecedented demand driven by growth in fresh food e-commerce, pharmaceutical distribution, and meal kit services, creating significant investment opportunities.",
            "source": "Cold Chain Federation",
            "category": "Specialized Storage",
            "published_date": datetime.now() - timedelta(days=6),
            "read_time": "4 min",
            "trending": True,
            "author": "Robert Kim",
            "tags": ["Cold Storage", "Investment", "Specialized Logistics"],
            "created_at": datetime.now()
        }
    ]
    
    db.industry_news.delete_many({})
    db.industry_news.insert_many(news_articles)
    print("✅ Industry news seeded")

def seed_action_items(leases):
    """Seed action items for leases"""
    action_items = []
    
    for i, lease in enumerate(leases[:3]):  # Add action items for first 3 leases
        if i == 0:  # Expiring lease - high priority items
            action_items.extend([
                {
                    "id": str(uuid.uuid4()),
                    "lease_id": lease["id"],
                    "title": "Renewal Negotiation Required",
                    "description": "Lease expires in 90 days. Begin renewal negotiations with landlord.",
                    "priority": "High",
                    "status": "Pending",
                    "due_date": datetime.now() + timedelta(days=30),
                    "assigned_to": "admin@growe.com",
                    "created_at": datetime.now()
                },
                {
                    "id": str(uuid.uuid4()),
                    "lease_id": lease["id"],
                    "title": "Market Rate Analysis",
                    "description": "Research current market rates for similar properties in the area to inform renewal negotiations.",
                    "priority": "High",
                    "status": "In Progress",
                    "due_date": datetime.now() + timedelta(days=15),
                    "assigned_to": "admin@growe.com",
                    "created_at": datetime.now()
                },
                {
                    "id": str(uuid.uuid4()),
                    "lease_id": lease["id"],
                    "title": "Property Inspection",
                    "description": "Schedule comprehensive property inspection before renewal to identify any needed repairs or improvements.",
                    "priority": "Medium",
                    "status": "Pending",
                    "due_date": datetime.now() + timedelta(days=45),
                    "assigned_to": "admin@growe.com",
                    "created_at": datetime.now()
                }
            ])
        elif i == 1:  # Regular maintenance items
            action_items.extend([
                {
                    "id": str(uuid.uuid4()),
                    "lease_id": lease["id"],
                    "title": "Annual Fire Safety Inspection",
                    "description": "Schedule annual fire safety system inspection as required by lease terms.",
                    "priority": "Medium",
                    "status": "Pending",
                    "due_date": datetime.now() + timedelta(days=60),
                    "assigned_to": "admin@growe.com",
                    "created_at": datetime.now()
                },
                {
                    "id": str(uuid.uuid4()),
                    "lease_id": lease["id"],
                    "title": "Insurance Certificate Update",
                    "description": "Submit updated insurance certificates to landlord before policy expiration.",
                    "priority": "Low",
                    "status": "Completed",
                    "due_date": datetime.now() - timedelta(days=10),
                    "assigned_to": "admin@growe.com",
                    "completed_at": datetime.now() - timedelta(days=5),
                    "created_at": datetime.now()
                }
            ])
        elif i == 2:  # Future planning items
            action_items.append({
                "id": str(uuid.uuid4()),
                "lease_id": lease["id"],
                "title": "Expansion Feasibility Study",
                "description": "Evaluate potential for expanding operations at this facility given growing client demand.",
                "priority": "Low",
                "status": "Pending",
                "due_date": datetime.now() + timedelta(days=120),
                "assigned_to": "admin@growe.com",
                "created_at": datetime.now()
            })
    
    db.action_items.delete_many({})
    db.action_items.insert_many(action_items)
    print("✅ Action items seeded")

def main():
    print("🌱 Starting database seeding...")
    
    seed_users()
    three_pls = seed_3pls()
    warehouses = seed_warehouses(three_pls)
    leases = seed_leases(warehouses)
    seed_deals(three_pls)
    seed_shipper_leads()
    seed_industry_news()
    seed_action_items(leases)
    
    print("\n🎉 Database seeding completed successfully!")
    print("\nDemo accounts:")
    print("Admin: admin@growe.com / admin123")
    print("3PL Partner: partner@logistics.com / partner123")
    print("Shipper: shipper@techstart.com / shipper123")
    print("\nNew features:")
    print("- Industry News API: /api/industry-news")
    print("- Action Items API: /api/leases/{lease_id}/action-items")

if __name__ == "__main__":
    main()