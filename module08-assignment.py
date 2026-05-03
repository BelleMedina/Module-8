# Module 8 Assignment: Data Lookup with Dictionaries & Basic Aggregation
# GlobalTech Solutions Customer Management System
# Welcome message
print("=" * 60)
print("GLOBALTECH SOLUTIONS - CUSTOMER MANAGEMENT SYSTEM")
print("=" * 60)
# TODO 1: Create a dictionary of service categories and hourly rates
services = {
    "Web Development": 150,
    "Data Analysis": 175,
    "Cybersecurity": 220,
    "Cloud Consulting": 200,
    "IT Support": 90
}
# TODO 2: Create customer dictionaries
customer1 = {
    "company_name": "ABC Corp",
    "contact_person": "John Smith",
    "email": "john@abccorp.com",
    "phone": "555-1111"
}
customer2 = {
    "company_name": "Bright Solutions",
    "contact_person": "Emily Davis",
    "email": "emily@brightsolutions.com",
    "phone": "555-2222"
}
customer3 = {
    "company_name": "NextGen Tech",
    "contact_person": "Michael Lee",
    "email": "michael@nextgen.com",
    "phone": "555-3333"
}
customer4 = {
    "company_name": "Future Systems",
    "contact_person": "Sarah Johnson",
    "email": "sarah@furturesystems.com",
    "phone": "555-4444"
}
# TODO 3: Create a master customers dictionary
customers = {
    "C001": customer1,
    "C002": customer2,
    "C003": customer3,
    "C004": customer4
}
# TODO 4: Display all customers
print("\nAll Customers:")
print("-" * 60)
for cid, info in customers.items():
    print(f"Customer ID: {cid}")
    for key, value in info.items():
        print(f"  {key}: {value}")
    print()
# TODO 5: Look up specific customers
c002_info = customers["C002"]
c003_contact = customers["C003"]["contact_person"]
c999_info = customers.get("C999", "Customer not found")
print("\nCustomer Lookups:")
print("-" * 60)
print("C002 info:", c002_info)
print("C003 contact:", c003_contact)
print("C999 lookup:", c999_info)
# TODO 6: Update customer information
customers["C001"]["phone"] = "555-9999"
customers["C002"]["industry"] = "Finance"
print("\nUpdating Customer Information:")
print("-" * 60)
print("Updated C001:", customers["C001"])
print("Updated C002:", customers["C002"])
# TODO 7: Create project dictionaries
project1 = {"name": "Website Redesign", "service": "Web Development", "hours": 120, "budget": 18000}
project2 = {"name": "Sales Data Insights", "service": "Data Analysis", "hours": 80, "budget": 14000}
project3 = {"name": "Security Audit", "service": "Cybersecurity", "hours": 60, "budget": 13200}
project4 = {"name": "Cloud Migration", "service": "Cloud Consulting", "hours": 100, "budget": 20000}
projects = {
    "C001": [project1],
    "C002": [project2],
    "C003": [project3],
    "C004": [project4]
}
print("\nProject Information:")
print("-" * 60)
for cid, plist in projects.items():
    print(cid, plist)
# TODO 8: Calculate project costs
print("\nProject Cost Calculations:")
print("-" * 60)
for cid, plist in projects.items():
    for p in plist:
        rate = services[p["service"]]
        cost = rate * p["hours"]
        print(f"{p['name']} cost: ${cost}")
# TODO 9: Customer statistics
print("\nCustomer Statistics:")
print("-" * 60)
print("Customer IDs:", customers.keys())
print("Customer Companies:", [c["company_name"] for c in customers.values()])
print("Total customers:", len(customers))
# TODO 10: Service usage analysis
service_counts = {}
for plist in projects.values():
    for p in plist:
        service = p["service"]
        service_counts[service] = service_counts.get(service, 0) + 1
print("\nService Usage Analysis:")
print("-" * 60)
print(service_counts)
# TODO 11: Financial aggregations
all_hours = []
all_budgets = []
for plist in projects.values():
    for p in plist:
        all_hours.append(p["hours"])
        all_budgets.append(p["budget"])
total_hours = sum(all_hours)
total_budget = sum(all_budgets)
avg_budget = total_budget / len(all_budgets)
max_budget = max(all_budgets)
min_budget = min(all_budgets)
print("\nFinancial Summary:")
print("-" * 60)
print("Total hours:", total_hours)
print("Total budget:", total_budget)
print("Average budget:", avg_budget)
print("Max budget:", max_budget)
print("Min budget:", min_budget)
# TODO 12: Customer summary report
print("\nCustomer Summary Report:")
print("-" * 60)
for cid, cust in customers.items():
    plist = projects.get(cid, [])
    total_hours = sum(p["hours"] for p in plist)
    total_budget = sum(p["budget"] for p in plist)
    print(f"{cust['company_name']}")
    print("Projects:", len(plist))
    print("Total Hours:", total_hours)
    print("Total Budget:", total_budget)
    print()
# TODO 13: Rate adjustments using dictionary comprehension
adjusted_rates = {service: rate * 1.1 for service, rate in services.items()}
print("\nAdjusted Service Rates (10% increase):")
print("-" * 60)
print(adjusted_rates)
# TODO 14: Filter customers using dictionary comprehension
active_customers = {cid: customers[cid] for cid in projects if projects[cid]}
print("\nActive Customers (with projects):")
print("-" * 60)
print(active_customers)
# TODO 15: Project summaries using dictionary comprehension
customer_budgets = {
    cid: sum(p["budget"] for p in plist)
    for cid, plist in projects.items()
}
print("\nCustomer Budget Totals:")
print("-" * 60)
print(customer_budgets)
# TODO 16: Service pricing tiers
service_tiers = {
    service: "Premium" if rate >= 200 else "Standard" if rate >= 100 else "Basic"
    for service, rate in services.items()
}
print("\nService Pricing Tiers:")
print("-" * 60)
print(service_tiers)
# TODO 17: Customer validation function
def validate_customer(customer_dict):
    required = ["company_name", "contact_person", "email", "phone"]
    for field in required:
        if field not in customer_dict:
            return False
        return True
print("\nCustomer Validation:")
print("-" * 60)
for cid, cust in customers.items():
    print(cid, validate_customer(cust))
# TODO 18: Project status tracking
statuses = ["active", "completed", "pending"]
status_counts = {"active":0, "completed":0, "pending":0}
i = 0
for plist in projects.values():
    for p in plist:
        p["status"] = statuses[i % 3]
        status_counts[p["status"]] += 1
        i += 1
print("\nProject Status Summary:")
print("-" * 60)
print(status_counts)
# TODO 19: Budget analysis function
def analyze_customer_budgets(projects_dict):
    result = {}
    for cid, plist in projects_dict.items():
        budgets = [p["budget"] for p in plist]
        if budgets:
            total = sum(budgets)
            avg = total / len(budgets)
            count = len(budgets)
        else:
            total = avg = count = 0
        result[cid] = {
            "total": total,
            "average": avg,
            "count": count
            }
        return result
print("\nDetailed Budget Analysis:")
print("-" * 60)
analysis = analyze_customer_budgets(projects)
print(analysis)
# TODO 20: Service recommendation system
def recommend_services(customer_id, customers, projects, services):
    used_services = set()
    for p in projects.get(customer_id, []):
        used_services.add(p["service"])
    recommendations = []
    for service in services:
        if service not in used_services:
            recommendations.append(service)
    return recommendations
print("\nService Recommendations:")
print("-" * 60)
for cid in customers:
    recs = recommend_services(cid, customers, projects, services)
    print(cid, "recommended services:", recs)
