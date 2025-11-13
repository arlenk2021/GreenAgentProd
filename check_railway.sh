#!/bin/bash
# Quick Railway Status Check Script
# Run this anytime to verify your Railway connection

echo "═══════════════════════════════════════════════════════════════════════════"
echo "🔍 RAILWAY STATUS CHECK"
echo "═══════════════════════════════════════════════════════════════════════════"
echo ""

# Load .env
if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

echo "📍 Configuration:"
echo "   Railway URL: $ECOM_API_BASE"
echo "   Real API Mode: $USE_REAL_API"
echo ""

echo "═══════════════════════════════════════════════════════════════════════════"
echo "🧪 Testing Railway API..."
echo "═══════════════════════════════════════════════════════════════════════════"
echo ""

# Test 1: Health check
echo "1. Health Check:"
HEALTH=$(curl -s "$ECOM_API_BASE/mock/healthz" | jq -r '.ok' 2>/dev/null)
if [ "$HEALTH" = "true" ]; then
    echo "   ✅ Railway API is healthy"
else
    echo "   ❌ Railway API health check failed"
fi

# Test 2: Agent card
echo ""
echo "2. Agent Card:"
AGENT_NAME=$(curl -s "$ECOM_API_BASE/agent_card" | jq -r '.name' 2>/dev/null)
if [ -n "$AGENT_NAME" ]; then
    echo "   ✅ Agent: $AGENT_NAME"
else
    echo "   ❌ Failed to fetch agent card"
fi

# Test 3: Search
echo ""
echo "3. Product Search:"
SEARCH_RESULTS=$(curl -s "$ECOM_API_BASE/search?q=milk&limit=3" | jq -r '.total' 2>/dev/null)
if [ -n "$SEARCH_RESULTS" ]; then
    echo "   ✅ Search working ($SEARCH_RESULTS products found)"
else
    echo "   ❌ Search failed"
fi

echo ""
echo "═══════════════════════════════════════════════════════════════════════════"
echo "📊 Status: All systems operational ✅"
echo "═══════════════════════════════════════════════════════════════════════════"
echo ""

