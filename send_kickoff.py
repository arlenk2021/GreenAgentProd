# send_kickoff.py
import json, asyncio
from ab_src.my_util import my_a2a

GREEN = "http://localhost:9001"
WHITE = "http://localhost:9002"

async def main():
    env_config = {"env":"ecom-debug","task_ids":[0],"user_strategy":"na","user_model":"na","task_split":"na"}
    task_config = {"user_id":100825,"task_id":"demo-1"}
    text = (
        f"<white_agent_url>{WHITE}</white_agent_url>"
        f"<env_config>{json.dumps(env_config)}</env_config>"
        f"<task_config>{json.dumps(task_config)}</task_config>"
    )
    res = await my_a2a.send_message(GREEN, text)
    try:
        print(res.root.model_dump_json(indent=2))
    except Exception:
        print(res)

asyncio.run(main())
