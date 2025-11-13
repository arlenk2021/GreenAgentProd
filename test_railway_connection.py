#!/usr/bin/env python3
"""
Test script to verify all API calls work and are properly linked to Railway
"""
import os
import requests
import json
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
ROOT = Path(__file__).resolve().parent
load_dotenv(dotenv_path=ROOT / ".env")

ECOM_API_BASE = os.environ.get("ECOM_API_BASE")
USE_REAL_API = os.environ.get("USE_REAL_API", "false").lower() == "true"

print("=" * 80)
print("🔍 RAILWAY CONNECTION TEST")
print("=" * 80)
print(f"\n📍 Configuration:")
print(f"   ECOM_API_BASE: {ECOM_API_BASE}")
print(f"   USE_REAL_API: {USE_REAL_API}")
print()

if not ECOM_API_BASE:
    print("❌ ERROR: ECOM_API_BASE not set in .env file")
    exit(1)

# Test counter
tests_passed = 0
tests_failed = 0

def test_endpoint(name, method, url, **kwargs):
    """Helper function to test an endpoint"""
    global tests_passed, tests_failed
    
    print(f"\n{'=' * 80}")
    print(f"🧪 TEST: {name}")
    print(f"   Method: {method}")
    print(f"   URL: {url}")
    
    try:
        if method == "GET":
            response = requests.get(url, timeout=10, **kwargs)
        elif method == "POST":
            response = requests.post(url, timeout=10, **kwargs)
        else:
            print(f"   ❌ Unsupported method: {method}")
            tests_failed += 1
            return None
        
        print(f"   Status: {response.status_code}")
        
        if response.ok:
            print(f"   ✅ SUCCESS")
            try:
                data = response.json()
                print(f"   Response preview:")
                print(f"   {json.dumps(data, indent=6)[:500]}...")
                tests_passed += 1
                return data
            except:
                print(f"   Response text: {response.text[:200]}...")
                tests_passed += 1
                return response.text
        else:
            print(f"   ❌ FAILED: {response.status_code}")
            print(f"   Error: {response.text[:200]}")
            tests_failed += 1
            return None
            
    except requests.exceptions.Timeout:
        print(f"   ❌ TIMEOUT: Request took too long")
        tests_failed += 1
        return None
    except requests.exceptions.ConnectionError as e:
        print(f"   ❌ CONNECTION ERROR: {str(e)[:200]}")
        tests_failed += 1
        return None
    except Exception as e:
        print(f"   ❌ ERROR: {str(e)[:200]}")
        tests_failed += 1
        return None


print("\n" + "=" * 80)
print("📡 TESTING RAILWAY API ENDPOINTS")
print("=" * 80)

# Test 1: Health check (mock)
test_endpoint(
    "Health Check (Mock)",
    "GET",
    f"{ECOM_API_BASE}/mock/healthz"
)

# Test 2: Agent card
test_endpoint(
    "Agent Card",
    "GET",
    f"{ECOM_API_BASE}/agent_card"
)

# Test 3: Search endpoint
test_endpoint(
    "Search Products (milk)",
    "GET",
    f"{ECOM_API_BASE}/search",
    params={"q": "milk", "limit": 5}
)

# Test 4: Search endpoint (different query)
test_endpoint(
    "Search Products (banana)",
    "GET",
    f"{ECOM_API_BASE}/search",
    params={"q": "banana", "field": "name", "limit": 3}
)

# Test 5: Cart endpoints (mock mode)
print("\n" + "=" * 80)
print("🛒 TESTING MOCK CART ENDPOINTS")
print("=" * 80)

test_user_id = "test_user_123"
test_product_id = 68  # Pancake Mix from search results

# Add to cart (mock)
test_endpoint(
    "Add to Cart (Mock)",
    "POST",
    f"{ECOM_API_BASE}/mock/cart/add",
    json={"user_id": test_user_id, "product_id": test_product_id, "qty": 2}
)

# Add another item
test_endpoint(
    "Add to Cart - Second Item (Mock)",
    "POST",
    f"{ECOM_API_BASE}/mock/cart/add",
    json={"user_id": test_user_id, "product_id": 69, "qty": 1}
)

# Checkout (mock)
test_endpoint(
    "Checkout (Mock)",
    "POST",
    f"{ECOM_API_BASE}/mock/checkout",
    params={"user_id": test_user_id}
)

# Test 6: Real API endpoints (if enabled)
if USE_REAL_API:
    print("\n" + "=" * 80)
    print("🔧 TESTING REAL API ENDPOINTS")
    print("=" * 80)
    
    test_agent_key = "test_agent_key_456"
    
    # Add to cart (real)
    test_endpoint(
        "Add to Cart (Real API)",
        "POST",
        f"{ECOM_API_BASE}/cart/add",
        json={
            "agent_key": test_agent_key,
            "items": [
                {"product_id": 68, "qty": 2},
                {"product_id": 69, "qty": 1}
            ]
        }
    )
    
    # Get cart (real)
    test_endpoint(
        "Get Cart (Real API)",
        "GET",
        f"{ECOM_API_BASE}/cart",
        params={"agent_key": test_agent_key}
    )
    
    # Checkout (real)
    test_endpoint(
        "Checkout (Real API)",
        "POST",
        f"{ECOM_API_BASE}/checkout",
        json={"agent_key": test_agent_key}
    )
else:
    print("\n" + "=" * 80)
    print("ℹ️  Real API endpoints not tested (USE_REAL_API=false)")
    print("=" * 80)

# Test 7: Reset endpoint
test_endpoint(
    "Reset Endpoint",
    "POST",
    f"{ECOM_API_BASE}/reset"
)

# Final summary
print("\n" + "=" * 80)
print("📊 TEST SUMMARY")
print("=" * 80)
print(f"\n   ✅ Tests Passed: {tests_passed}")
print(f"   ❌ Tests Failed: {tests_failed}")
print(f"   📈 Success Rate: {tests_passed / (tests_passed + tests_failed) * 100:.1f}%")
print()

if tests_failed == 0:
    print("   🎉 ALL TESTS PASSED! Railway connection is working properly.")
    print("   ✨ Your application is properly configured to use Railway.")
else:
    print("   ⚠️  Some tests failed. Check the errors above.")
    print("   💡 Make sure your Railway deployment is running and accessible.")

print("\n" + "=" * 80)
print()

