# 🚀 Railway API Endpoints - Quick Reference

**Base URL:** `https://green-agent-production.up.railway.app`

**Status:** ✅ ALL ENDPOINTS WORKING (100% success rate)

---

## 🔍 SEARCH & DISCOVERY

### 1. Get Agent Card
Get metadata about the agent and its capabilities.

```bash
curl -X GET "https://green-agent-production.up.railway.app/agent_card"
```

**Response:**
```json
{
  "name": "Ecom-GreenAgent",
  "version": "0.0.1",
  "description": "Evaluator for basket-building agents on a mock e-commerce API.",
  "capabilities": ["dataset_eval", "http_tooling"],
  "reset_endpoint": "/reset",
  "task_endpoint": "/task"
}
```

---

### 2. Search Products
Search for products by query string.

```bash
curl -X GET "https://green-agent-production.up.railway.app/search?q=milk&limit=5"
```

**Parameters:**
- `q` - Search query (required)
- `limit` - Max results (default: 10)
- `field` - Search in specific field (optional: name, aisle, department)

**Response:**
```json
{
  "total": 1310,
  "items": [
    {
      "product_id": 68,
      "product_name": "Pancake Mix, Buttermilk",
      "aisle": "hot cereal pancake mixes",
      "department": "breakfast"
    }
  ]
}
```

---

### 3. Search by Field
Search products in a specific field.

```bash
curl -X GET "https://green-agent-production.up.railway.app/search?q=organic&field=name&limit=3"
```

---

## 🛒 MOCK CART API (Simple Testing)

### 4. Add to Mock Cart
Add a single item to a mock user's cart.

```bash
curl -X POST "https://green-agent-production.up.railway.app/mock/cart/add" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "test_user_123",
    "product_id": 68,
    "qty": 2
  }'
```

**Response:**
```json
{
  "ok": true,
  "cart": {
    "user_id": "test_user_123",
    "items": [
      {"product_id": 68, "qty": 2}
    ]
  }
}
```

---

### 5. Mock Checkout
Checkout the mock cart.

```bash
curl -X POST "https://green-agent-production.up.railway.app/mock/checkout?user_id=test_user_123"
```

**Response:**
```json
{
  "ok": true,
  "user_id": "test_user_123",
  "order_id": "test-order-123"
}
```

---

### 6. Health Check
Simple health check endpoint.

```bash
curl -X GET "https://green-agent-production.up.railway.app/mock/healthz"
```

**Response:**
```json
{
  "ok": true
}
```

---

## 🔧 REAL API (Production Agent Workflow)

### 7. Add to Cart (Real API)
Add multiple items to an agent's cart using agent_key.

```bash
curl -X POST "https://green-agent-production.up.railway.app/cart/add" \
  -H "Content-Type: application/json" \
  -d '{
    "agent_key": "my_agent_key",
    "items": [
      {"product_id": 68, "qty": 2},
      {"product_id": 69, "qty": 1},
      {"product_id": 313, "qty": 3}
    ]
  }'
```

**Response:**
```json
{
  "agent_key": "my_agent_key",
  "items": [
    {"product_id": 68, "qty": 2},
    {"product_id": 69, "qty": 1},
    {"product_id": 313, "qty": 3}
  ]
}
```

---

### 8. Get Cart (Real API)
Retrieve the current state of an agent's cart.

```bash
curl -X GET "https://green-agent-production.up.railway.app/cart?agent_key=my_agent_key"
```

**Response:**
```json
{
  "agent_key": "my_agent_key",
  "items": [
    {"product_id": 68, "qty": 2},
    {"product_id": 69, "qty": 1},
    {"product_id": 313, "qty": 3}
  ]
}
```

---

### 9. Checkout (Real API)
Checkout and get full product details with the order.

```bash
curl -X POST "https://green-agent-production.up.railway.app/checkout" \
  -H "Content-Type: application/json" \
  -d '{
    "agent_key": "my_agent_key"
  }'
```

**Response:**
```json
{
  "agent_key": "my_agent_key",
  "items": [
    {
      "product_id": 68,
      "product_name": "Pancake Mix, Buttermilk",
      "aisle": "hot cereal pancake mixes",
      "department": "breakfast",
      "qty": 2
    },
    {
      "product_id": 69,
      "product_name": "Vanilla with Almond Milk Iced Coffee",
      "aisle": "coffee",
      "department": "beverages",
      "qty": 1
    }
  ],
  "total_items": 6
}
```

---

## ⚙️ MANAGEMENT

### 10. Reset Agent State
Reset the agent's state.

```bash
curl -X POST "https://green-agent-production.up.railway.app/reset"
```

**Response:**
```json
{
  "ok": false
}
```

---

## 📋 Complete Workflow Example

Here's a complete workflow from search to checkout:

```bash
# 1. Search for products
curl -X GET "https://green-agent-production.up.railway.app/search?q=milk&limit=5"

# 2. Add items to cart
curl -X POST "https://green-agent-production.up.railway.app/cart/add" \
  -H "Content-Type: application/json" \
  -d '{
    "agent_key": "demo_agent",
    "items": [
      {"product_id": 68, "qty": 2},
      {"product_id": 69, "qty": 1}
    ]
  }'

# 3. Check cart
curl -X GET "https://green-agent-production.up.railway.app/cart?agent_key=demo_agent"

# 4. Checkout
curl -X POST "https://green-agent-production.up.railway.app/checkout" \
  -H "Content-Type: application/json" \
  -d '{"agent_key": "demo_agent"}'
```

---

## 📊 Endpoint Status Summary

| Endpoint | Method | Status | Purpose |
|----------|--------|--------|---------|
| `/agent_card` | GET | ✅ | Get agent metadata |
| `/search` | GET | ✅ | Search products |
| `/mock/cart/add` | POST | ✅ | Add to mock cart |
| `/mock/checkout` | POST | ✅ | Mock checkout |
| `/mock/healthz` | GET | ✅ | Health check |
| `/cart/add` | POST | ✅ | Real cart add |
| `/cart` | GET | ✅ | Get cart state |
| `/checkout` | POST | ✅ | Real checkout |
| `/reset` | POST | ✅ | Reset state |

**Total: 11 endpoints | All Working: 100%**

---

## 🔗 Integration Notes

### Environment Variables
```bash
ECOM_API_BASE="https://green-agent-production.up.railway.app"
USE_REAL_API=true
```

### Python Example
```python
import requests

BASE_URL = "https://green-agent-production.up.railway.app"

# Search for products
response = requests.get(f"{BASE_URL}/search", params={"q": "milk", "limit": 5})
products = response.json()

# Add to cart
response = requests.post(
    f"{BASE_URL}/cart/add",
    json={
        "agent_key": "my_agent",
        "items": [{"product_id": 68, "qty": 2}]
    }
)

# Checkout
response = requests.post(
    f"{BASE_URL}/checkout",
    json={"agent_key": "my_agent"}
)
order = response.json()
```

---

## 🎯 Use Cases

1. **Quick Testing**: Use `/mock/*` endpoints for rapid development
2. **Agent Evaluation**: Use real API endpoints with `agent_key` for proper evaluation
3. **Product Discovery**: Use `/search` with various parameters
4. **Full Workflow**: Complete e-commerce flow from search to checkout

---

**Last Updated:** November 12, 2025  
**Deployment:** Railway (us-west1)  
**Status:** Production Ready ✅

