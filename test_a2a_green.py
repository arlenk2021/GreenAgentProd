import asyncio
import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "ab_src"))
from ab_src.my_util.my_a2a import send_message

async def test_green_agent():
    green_url = "http://localhost:9001"
    
    # Test: Baseline mode
    task_config = {
        "user_id": 1,
        "use_baseline": True,
        "environment_base": "http://localhost:8001"
    }
    
    print("📤 Sending task to green agent...")
    print(f"Config: {json.dumps(task_config, indent=2)}")
    
    response = await send_message(
        green_url,
        json.dumps(task_config)
    )
    
    print("\n📥 Response from green agent:")
    
    # Extract result text
    if hasattr(response, 'root'):
        from a2a.types import SendMessageSuccessResponse, JSONRPCErrorResponse
        
        if isinstance(response.root, JSONRPCErrorResponse):
            print(f"❌ Error: {response.root.error.message}")
            return
        
        if isinstance(response.root, SendMessageSuccessResponse):
            result = response.root.result
            from a2a.utils import get_text_parts
            text_parts = get_text_parts(result.parts)
            
            if text_parts:
                print("\n✅ Assessment Result:")
                print(text_parts[0])

if __name__ == "__main__":
    asyncio.run(test_green_agent())