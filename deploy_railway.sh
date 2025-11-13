#!/bin/bash
# Railway Deployment Script
# Run this to deploy your green agent to Railway

set -e

echo "╔══════════════════════════════════════════════════════════════════════════════╗"
echo "║                    🚂 RAILWAY DEPLOYMENT SCRIPT                              ║"
echo "╚══════════════════════════════════════════════════════════════════════════════╝"
echo ""

# Check if Railway CLI is installed
if ! command -v railway &> /dev/null; then
    echo "❌ Railway CLI not found!"
    echo ""
    echo "Install it with:"
    echo "  npm install -g @railway/cli"
    echo "  or"
    echo "  brew install railway"
    echo ""
    exit 1
fi

echo "✅ Railway CLI found"
echo ""

# Check if logged in
echo "🔐 Checking Railway authentication..."
if ! railway whoami &> /dev/null; then
    echo "⚠️  Not logged in to Railway"
    echo ""
    echo "Logging in to Railway..."
    railway login
else
    echo "✅ Already logged in to Railway"
    RAILWAY_USER=$(railway whoami)
    echo "   User: $RAILWAY_USER"
fi
echo ""

# Check if project is linked
echo "🔗 Checking project link..."
if ! railway status &> /dev/null; then
    echo "⚠️  Not linked to a Railway project"
    echo ""
    echo "Options:"
    echo "  1. Link to existing project: railway link"
    echo "  2. Create new project: railway init"
    echo ""
    read -p "Do you want to create a new project? (y/n): " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "Creating new Railway project..."
        railway init
    else
        echo "Linking to existing project..."
        railway link
    fi
else
    echo "✅ Project is linked"
    PROJECT_INFO=$(railway status 2>/dev/null | grep "Project:" || echo "N/A")
    echo "   $PROJECT_INFO"
fi
echo ""

# Show current environment variables (optional)
echo "📋 Current environment variables on Railway:"
railway variables 2>/dev/null || echo "   (Unable to fetch variables)"
echo ""

# Set required environment variables
echo "⚙️  Setting environment variables..."
echo ""
echo "Note: The following variables will be set on Railway:"
echo "  - ECOM_API_BASE (Railway environment API)"
echo "  - USE_REAL_API=true"
echo "  - PORT (auto-set by Railway)"
echo ""

read -p "Set ECOM_API_BASE to existing Railway API? (y/n): " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    read -p "Enter ECOM_API_BASE URL (or press Enter for default): " API_BASE
    if [ -z "$API_BASE" ]; then
        API_BASE="https://green-agent-production.up.railway.app"
    fi
    echo "Setting ECOM_API_BASE=$API_BASE"
    railway variables --set ECOM_API_BASE="$API_BASE"
fi

echo "Setting USE_REAL_API=true"
railway variables --set USE_REAL_API="true"

echo ""
echo "══════════════════════════════════════════════════════════════════════════════"
echo "🚀 DEPLOYING TO RAILWAY"
echo "══════════════════════════════════════════════════════════════════════════════"
echo ""

# Deploy
railway up

echo ""
echo "══════════════════════════════════════════════════════════════════════════════"
echo "✅ DEPLOYMENT COMPLETE!"
echo "══════════════════════════════════════════════════════════════════════════════"
echo ""

# Get deployment URL
echo "🌐 Getting deployment URL..."
DEPLOY_URL=$(railway domain 2>/dev/null || echo "")

if [ -n "$DEPLOY_URL" ]; then
    echo ""
    echo "Your application is deployed at:"
    echo "  https://$DEPLOY_URL"
    echo ""
    echo "Available endpoints:"
    echo "  https://$DEPLOY_URL/agent_card"
    echo "  https://$DEPLOY_URL/healthz"
    echo "  https://$DEPLOY_URL/search?q=milk&limit=5"
    echo ""
else
    echo ""
    echo "⚠️  Unable to get domain automatically"
    echo "Run: railway domain"
    echo "Or check: https://railway.app/dashboard"
fi

echo "══════════════════════════════════════════════════════════════════════════════"
echo ""
echo "📊 To view logs: railway logs"
echo "📈 To open dashboard: railway open"
echo "🔄 To redeploy: railway up"
echo ""

