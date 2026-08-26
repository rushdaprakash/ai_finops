from app.services.complexity_engine import estimate_complexity
from app.services.pricing_engine import calculate_model_cost
from app.services.router_engine import route_and_optimize_request
from app.services.demo_service import get_demo_kpis

def run_tests():
    print("=" * 60)
    print("RUNNING AI FINOPS GATEWAY SYSTEM INTEGRATION TESTS")
    print("=" * 60)
    
    # Test 1: Complexity Engine
    c1 = estimate_complexity("Write a short leave email")
    c2 = estimate_complexity("Refactor this SQL query with recursive CTEs and optimize database indices")
    assert c1 == "Simple"
    assert c2 in ["Medium", "Complex"]
    print("[PASS] Test 1: Complexity Engine heuristics verified")
    print(f"       'Write a short leave email' -> {c1}")
    print(f"       'Refactor SQL query...' -> {c2}")

    # Test 2: Pricing & Token Engine
    cost = calculate_model_cost("gpt-4o", prompt_tokens=50, completion_tokens=100)
    assert cost["total_cost_usd"] > 0
    print("[PASS] Test 2: Token & Cost Engine verified")
    print(f"       GPT-4o cost for 150 tokens: ${cost['total_cost_usd']}")

    # Test 3: Model Router Rerouting & Savings
    res = route_and_optimize_request("Write a short leave request email", requested_model="gpt-4o")
    assert res["complexity"] == "Simple"
    assert res["selected_model"] == "claude-haiku"
    assert res["estimated_savings_usd"] > 0
    print("[PASS] Test 3: Smart Model Router rerouting & savings verified")
    print(f"       Requested: {res['requested_model']} -> Selected: {res['selected_model']}")
    print(f"       Dollar Savings: ${res['estimated_savings_usd']} ({res['savings_percentage']}%)")

    # Test 4: Demo Analytics Loader
    kpis = get_demo_kpis()
    assert kpis["total_requests"] > 0
    print("[PASS] Test 4: Historical Dolly Warehouse Data Ingestion verified")
    print(f"       Total Requests: {kpis['total_requests']} | Spend: ${kpis['total_spend_usd']} | Savings: ${kpis['potential_savings_usd']}")

    print("=" * 60)
    print("ALL GATEWAY INTEGRATION TESTS PASSED SUCCESSFULLY!")
    print("=" * 60)

if __name__ == "__main__":
    run_tests()
