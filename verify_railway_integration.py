#!/usr/bin/env python3
"""
Verify that all code files are properly integrated with Railway API
"""
import os
import re
from pathlib import Path
from dotenv import load_dotenv

# Load environment
ROOT = Path(__file__).resolve().parent
load_dotenv(dotenv_path=ROOT / ".env")

ECOM_API_BASE = os.environ.get("ECOM_API_BASE")
USE_REAL_API = os.environ.get("USE_REAL_API", "false").lower() == "true"

print("=" * 80)
print("🔍 RAILWAY INTEGRATION VERIFICATION")
print("=" * 80)
print(f"\n📍 Environment Configuration:")
print(f"   ECOM_API_BASE: {ECOM_API_BASE}")
print(f"   USE_REAL_API: {USE_REAL_API}")
print()

# Check files that should be using ECOM_API_BASE
files_to_check = [
    "main_FastAPI.py",
    "main_A2A.py",
]

print("=" * 80)
print("📄 CHECKING CODE FILES FOR RAILWAY INTEGRATION")
print("=" * 80)

for filename in files_to_check:
    filepath = ROOT / filename
    if not filepath.exists():
        print(f"\n⚠️  {filename}: FILE NOT FOUND")
        continue
    
    print(f"\n{'=' * 80}")
    print(f"📝 File: {filename}")
    print("=" * 80)
    
    with open(filepath, 'r') as f:
        content = f.read()
    
    # Check 1: Loads ECOM_API_BASE
    if 'ECOM_API_BASE' in content:
        print("   ✅ Uses ECOM_API_BASE environment variable")
        
        # Find the line where it's loaded
        for i, line in enumerate(content.split('\n'), 1):
            if 'ECOM_API_BASE' in line and '=' in line and 'os.environ' in line:
                print(f"      Line {i}: {line.strip()}")
    else:
        print("   ❌ Does NOT use ECOM_API_BASE")
    
    # Check 2: Makes HTTP calls to ECOM_API_BASE
    api_calls = []
    for match in re.finditer(r'(requests\.(get|post|put|delete))\s*\(\s*f?"?\{?ECOM_API_BASE\}?([^"\']*)', content):
        api_calls.append({
            'method': match.group(2).upper(),
            'endpoint': match.group(3)
        })
    
    if api_calls:
        print(f"\n   ✅ Found {len(api_calls)} API calls to Railway:")
        for call in api_calls[:10]:  # Show first 10
            print(f"      {call['method']} {call['endpoint']}")
        if len(api_calls) > 10:
            print(f"      ... and {len(api_calls) - 10} more")
    else:
        print("   ⚠️  No direct API calls found (may be using helper functions)")
    
    # Check 3: Helper functions that wrap Railway calls
    helper_functions = []
    for match in re.finditer(r'def (env_\w+)\(', content):
        helper_functions.append(match.group(1))
    
    if helper_functions:
        print(f"\n   ✅ Found {len(helper_functions)} Railway helper functions:")
        for func in helper_functions:
            print(f"      • {func}()")
    
    # Check 4: Checks USE_REAL_API flag
    if 'USE_REAL_API' in content:
        print("\n   ✅ Uses USE_REAL_API flag to switch between mock/real API")
        
        # Find conditional logic
        for i, line in enumerate(content.split('\n'), 1):
            if 'USE_REAL_API' in line and ('if' in line or '=' in line):
                print(f"      Line {i}: {line.strip()}")
                break
    else:
        print("\n   ℹ️  Does not use USE_REAL_API flag")

# Summary of Railway endpoints being used
print("\n" + "=" * 80)
print("🌐 RAILWAY ENDPOINTS BEING USED IN CODE")
print("=" * 80)

all_endpoints = set()
for filename in files_to_check:
    filepath = ROOT / filename
    if filepath.exists():
        with open(filepath, 'r') as f:
            content = f.read()
        
        # Extract all endpoint patterns
        for match in re.finditer(r'f["\']?\{ECOM_API_BASE\}([^"\']*)["\']?', content):
            endpoint = match.group(1)
            if endpoint:
                all_endpoints.add(endpoint)

if all_endpoints:
    print("\nEndpoints found in code:")
    for endpoint in sorted(all_endpoints):
        # Clean up the endpoint string
        endpoint = endpoint.replace('{path}', '').replace('{', '').replace('}', '')
        endpoint = endpoint.split('"')[0].split("'")[0].split(',')[0]
        if endpoint.strip():
            print(f"   • {endpoint}")
else:
    print("\n   (None found - may be using string concatenation)")

# Verify .env configuration
print("\n" + "=" * 80)
print("⚙️  ENVIRONMENT CONFIGURATION")
print("=" * 80)

env_file = ROOT / ".env"
if env_file.exists():
    print(f"\n✅ .env file exists at: {env_file}")
    print("\nCurrent settings:")
    print(f"   ECOM_API_BASE = {ECOM_API_BASE}")
    print(f"   USE_REAL_API = {USE_REAL_API}")
    
    if ECOM_API_BASE == "https://green-agent-production.up.railway.app":
        print("\n   ✅ Correctly configured for Railway production")
    elif ECOM_API_BASE and "railway" in ECOM_API_BASE.lower():
        print(f"\n   ⚠️  Using Railway but non-standard URL: {ECOM_API_BASE}")
    elif ECOM_API_BASE and "localhost" in ECOM_API_BASE:
        print(f"\n   ⚠️  WARNING: Using localhost, not Railway!")
        print(f"      Current: {ECOM_API_BASE}")
        print(f"      Expected: https://green-agent-production.up.railway.app")
    else:
        print(f"\n   ❌ Invalid or missing ECOM_API_BASE")
else:
    print(f"\n❌ .env file NOT found at: {env_file}")

# Final verdict
print("\n" + "=" * 80)
print("🎯 FINAL VERDICT")
print("=" * 80)

issues = []
successes = []

if ECOM_API_BASE == "https://green-agent-production.up.railway.app":
    successes.append("Railway URL correctly configured")
else:
    issues.append(f"Railway URL mismatch: {ECOM_API_BASE}")

if USE_REAL_API:
    successes.append("Using real Railway API endpoints (USE_REAL_API=true)")
else:
    issues.append("Using mock endpoints (USE_REAL_API=false)")

# Check if main files exist and have Railway integration
for filename in files_to_check:
    if (ROOT / filename).exists():
        with open(ROOT / filename, 'r') as f:
            if 'ECOM_API_BASE' in f.read():
                successes.append(f"{filename} properly integrated with Railway")
            else:
                issues.append(f"{filename} missing Railway integration")

print("\n✅ What's working:")
for success in successes:
    print(f"   • {success}")

if issues:
    print("\n⚠️  Potential issues:")
    for issue in issues:
        print(f"   • {issue}")
else:
    print("\n🎉 No issues found!")

print("\n" + "=" * 80)
print()

