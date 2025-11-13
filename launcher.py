"""
Super simple launcher - Green agent controls everything
"""

import asyncio
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "ab_src"))
from ab_src.my_util import my_a2a


async def run_benchmark():
    """
    Simple benchmark - just tell green agent to run tests
    """
    
    green_url = "http://localhost:9001"
    
    print("🚀 Starting benchmark...")
    print(f"   Green agent: {green_url}")
    print()
    
    # Green agent controls everything!
    task_config = {
        "mode": "benchmark",       # Green agent takes control
        "num_users": 5,            # How many users to test
        "use_baseline": True,      # Or False for white agent
        # "user_ids": [1, 2, 100825],  # Optional: specific users
        # "white_agent_url": "http://localhost:9002",  # If testing white agent
        "environment_base": "http://localhost:8001"
    }
    
    print("📤 Sending benchmark request...")
    print(f"   Config: {json.dumps(task_config, indent=2)}")
    print()
    
    # Send to green agent
    response = await my_a2a.send_message(
        green_url,
        json.dumps(task_config)
    )
    
    # Display results
    from a2a.types import SendMessageSuccessResponse
    from a2a.utils import get_text_parts
    
    if hasattr(response, 'root') and isinstance(response.root, SendMessageSuccessResponse):
        text_parts = get_text_parts(response.root.result.parts)
        if text_parts:
            print("\n" + "="*60)
            print("📊 BENCHMARK RESULTS")
            print("="*60)
            print(text_parts[0])
            print("="*60)
    else:
        print("❌ Error:", response)


if __name__ == "__main__":
    # Make sure green agent is already running!
    print("="*60)
    print("SIMPLE BENCHMARK LAUNCHER")
    print("="*60)
    print("⚠️  Make sure green agent is running on localhost:9001")
    print()
    
    try:
        asyncio.run(run_benchmark())
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        import traceback
        traceback.print_exc()