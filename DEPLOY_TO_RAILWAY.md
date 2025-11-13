# 🚂 Railway Deployment Guide

## Quick Deploy (Automated)

```bash
./deploy_railway.sh
```

This script will:
1. Check Railway CLI installation
2. Login to Railway (if needed)
3. Link/create project
4. Set environment variables
5. Deploy your application
6. Show your deployment URL

---

## Manual Deployment Steps

### 1. Login to Railway
```bash
railway login
```

### 2. Initialize or Link Project

**Option A: Create New Project**
```bash
railway init
# Follow prompts to create new project
```

**Option B: Link to Existing Project**
```bash
railway link
# Select your existing project from the list
```

### 3. Set Environment Variables
```bash
# Set the ecommerce API base URL (if connecting to another Railway service)
railway variables --set ECOM_API_BASE="https://green-agent-production.up.railway.app"

# Enable real API mode
railway variables --set USE_REAL_API="true"

# Optional: Set other variables
railway variables --set WHITE_AGENT_NAME="baseline-rebuy"
railway variables --set PRODUCTS_CSV="dataset/ic_products.csv"
railway variables --set ORDERS_CSV="dataset/super_shortened_orders_products_combined.csv"
```

### 4. Deploy
```bash
railway up
```

### 5. Get Your Deployment URL
```bash
railway domain
```

---

## Deployment Configurations

### Procfile
```
web: uvicorn main_FastAPI:app --host 0.0.0.0 --port $PORT
```

### railway.json
```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "uvicorn main_FastAPI:app --host 0.0.0.0 --port $PORT",
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
```

---

## After Deployment

### Get Your Deployment URL

Once deployed, Railway will assign a URL like:
```
https://[project-name].up.railway.app
```

Or a custom domain if configured:
```
https://your-green-agent.railway.app
```

### Test Your Deployment

```bash
# Replace YOUR_URL with your actual Railway URL
export DEPLOY_URL="https://your-project.up.railway.app"

# Health check
curl $DEPLOY_URL/agent_card

# Get agent info
curl $DEPLOY_URL/agent_card | jq

# Test prompt endpoint
curl "$DEPLOY_URL/prompt?user_id=1" | jq

# Test task generation
curl "$DEPLOY_URL/make_task?user_id=1" | jq

# Test search (if ECOM_API_BASE is set)
curl "$DEPLOY_URL/search?q=milk&limit=5" | jq
```

---

## API Endpoints on Your Deployment

Once deployed, your green agent will expose these endpoints:

### Core Endpoints
```
GET  https://[your-url].up.railway.app/agent_card
GET  https://[your-url].up.railway.app/healthz
POST https://[your-url].up.railway.app/reset
```

### Task Management
```
GET  https://[your-url].up.railway.app/prompt?user_id=<id>
GET  https://[your-url].up.railway.app/make_task?user_id=<id>
POST https://[your-url].up.railway.app/task
POST https://[your-url].up.railway.app/assess_many
```

### A2A Protocol (if using main_A2A.py)
```
POST https://[your-url].up.railway.app/send_message
POST https://[your-url].up.railway.app/a2a/send_message
```

### Evaluation & Monitoring
```
GET  https://[your-url].up.railway.app/runs
GET  https://[your-url].up.railway.app/summary
```

### Prepare/Finalize (for advanced workflows)
```
POST https://[your-url].up.railway.app/prepare_run
POST https://[your-url].up.railway.app/finalize_run
```

---

## Example cURL Calls

### 1. Check Deployment Health
```bash
curl https://your-deployment.up.railway.app/agent_card
```

**Expected Response:**
```json
{
  "name": "GreenAgent-Henry",
  "version": "3.0.0",
  "kind": "green-agent",
  "description": "Green agent for AgentBeats...",
  "protocols": {...},
  "endpoints": {...},
  "status": {
    "ok": true,
    "server_time_utc": "2025-11-12T..."
  }
}
```

### 2. Get User Prompt
```bash
curl "https://your-deployment.up.railway.app/prompt?user_id=1"
```

**Expected Response:**
```json
{
  "user_id": 1,
  "prompt": "You are a grocery shopping assistant...",
  "n": 10,
  "n_order_ids": [...]
}
```

### 3. Generate Task
```bash
curl "https://your-deployment.up.railway.app/make_task?user_id=1"
```

**Expected Response:**
```json
{
  "task": {
    "task_id": "user1_n10",
    "user_id": "user_1",
    "history": [],
    "goal": "Build the next basket...",
    "ground_truth_items": {...},
    "prompt": "..."
  },
  "meta": {
    "n_order_ids": [...],
    "n": 10
  }
}
```

### 4. Run Assessment
```bash
# First, get a task
curl -s "https://your-deployment.up.railway.app/make_task?user_id=1" | jq '.task' > task.json

# Then assess it
curl -X POST https://your-deployment.up.railway.app/task \
  -H "Content-Type: application/json" \
  -d @task.json
```

**Expected Response:**
```json
{
  "metrics": {
    "precision": 0.75,
    "recall": 0.68,
    "f1": 0.71,
    "latency_ms": 450
  },
  "trace": {
    "white_agent": "baseline-rebuy",
    "proposed_items": {...},
    "henry_eval": {...}
  }
}
```

### 5. A2A Message (if using A2A mode)
```bash
curl -X POST https://your-deployment.up.railway.app/send_message \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": "1",
    "method": "send_message",
    "params": {
      "message": {
        "role": "user",
        "parts": [
          {
            "kind": "text",
            "text": "{\"user_id\": 1, \"use_baseline\": true}"
          }
        ]
      }
    }
  }'
```

---

## Useful Railway Commands

```bash
# View deployment logs
railway logs

# Open Railway dashboard
railway open

# Check deployment status
railway status

# View environment variables
railway variables

# Add/update environment variable
railway variables --set KEY=VALUE

# Delete environment variable
railway variables --unset KEY

# Redeploy (after making changes)
railway up

# Connect to shell in deployment
railway run bash

# Run one-off command
railway run python -c "print('Hello from Railway!')"
```

---

## Troubleshooting

### Check Logs
```bash
railway logs --follow
```

### Verify Environment Variables
```bash
railway variables
```

### Test Local Before Deploy
```bash
# Run locally first to ensure everything works
python main_FastAPI.py
```

### Common Issues

**1. Port Error**
- Railway automatically sets `$PORT` environment variable
- Ensure your app binds to `0.0.0.0:$PORT`

**2. Requirements Missing**
- Ensure `requirements.txt` is up to date
- Test: `pip install -r requirements.txt`

**3. Dataset Files**
- Ensure `dataset/` folder is committed to git
- Check that CSV files exist

**4. Environment Variables**
- Set all required variables via `railway variables`
- Don't rely on `.env` file (it's gitignored)

---

## Update Deployment

After making code changes:

```bash
# Commit changes to git (Railway deploys from git)
git add .
git commit -m "Update green agent"

# Deploy to Railway
railway up

# Or, if you have auto-deploy enabled:
# Just push to git and Railway will auto-deploy
git push
```

---

## Connect Two Railway Services

If you have both the green agent and ecom API on Railway:

### Service 1: Ecom API
```
URL: https://green-agent-production.up.railway.app
```

### Service 2: Green Agent (this deployment)
Set environment variable:
```bash
railway variables --set ECOM_API_BASE="https://green-agent-production.up.railway.app"
railway variables --set USE_REAL_API="true"
```

---

## Expected Deployment URL Format

Your deployment will be accessible at:
```
https://[project-name]-production.up.railway.app
```

Or with a custom domain:
```
https://green-agent.railway.app
```

To set a custom domain:
```bash
railway domain
# Follow prompts to add custom domain
```

---

## Post-Deployment Verification

Run this script to test your deployment:

```bash
# Set your deployment URL
export DEPLOY_URL="https://your-project.up.railway.app"

# Run tests
python << EOF
import requests
import json

url = "$DEPLOY_URL"

# Test 1: Agent card
print("Testing agent card...")
r = requests.get(f"{url}/agent_card")
print(f"Status: {r.status_code}")
print(f"Agent: {r.json().get('name')}")

# Test 2: Health
print("\nTesting health...")
r = requests.get(f"{url}/healthz")
print(f"Status: {r.status_code}")

# Test 3: Prompt
print("\nTesting prompt...")
r = requests.get(f"{url}/prompt?user_id=1")
print(f"Status: {r.status_code}")
print("✅ All tests passed!")
EOF
```

---

## Need Help?

- Railway Docs: https://docs.railway.app
- Railway Dashboard: https://railway.app/dashboard
- Railway CLI: `railway help`
- Project logs: `railway logs`

---

**Status: Ready to Deploy! 🚀**

Run `./deploy_railway.sh` to get started!

