import os, tomllib, uvicorn, json, sys
from a2a.server.apps import A2AStarletteApplication
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events import EventQueue
from a2a.server.tasks import InMemoryTaskStore
from a2a.utils import new_agent_text_message
from a2a.types import AgentCard

AGENT_NAME = "white_repl"

def load_card() -> dict:
    toml_path = f"{AGENT_NAME}.toml"
    if os.path.exists(toml_path):
        with open(toml_path, "rb") as f:
            return tomllib.load(f)
    return {
        "name": AGENT_NAME,
        "kind": "agent",
        "version": "0.1.0",
        "description": "Interactive REPL white agent for manual testing.",
        "protocols": {"a2a": {"message_kinds": ["message"], "reset": False}},
        "url": "",
        "capabilities": {               # keep it simple; we can expand later
            "sendMessage": True,
            "reset": False
        },
        "defaultInputModes": ["message"],
        "defaultOutputModes": ["message"],
        "skills": [],                   # empty list is fine
    }


class WhiteREPL(AgentExecutor):
    async def execute(self, context: RequestContext, event_queue: EventQueue) -> None:
        # Show what the green agent sent us
        user_text = context.get_user_input()
        print("\n" + "="*80)
        print("[WHITE-REPL] Received from GREEN:\n")
        print(user_text)
        print("="*80)
        print("Enter the JSON action you want to send back (without tags).")
        print("Template for a tool call:")
        print('  {"name":"<tool_name>","kwargs":{"arg1":"val"}}')
        print("Template to respond directly (finish):")
        print('  {"name":"respond","kwargs":{"content":"<final answer text>"}}')
        print("(Press ENTER to use a trivial default: respond with an empty message)\n")

        # Read one line from stdin; default to a trivial RESPOND
        try:
            line = input("white-repl> ").strip()
        except EOFError:
            line = ""
        if not line:
            line = json.dumps({"name": "respond", "kwargs": {"content": ""}})

        # Wrap in <json>…</json> as expected by your green agent
        payload = f"<json>{line}</json>"
        await event_queue.enqueue_event(new_agent_text_message(payload))

    async def cancel(self, context: RequestContext, event_queue: EventQueue) -> None:
        pass

def start(host="0.0.0.0", port=9002):
    card = load_card()
    card["url"] = f"http://{host}:{port}"
    app = A2AStarletteApplication(
        agent_card=AgentCard(**card),
        http_handler=DefaultRequestHandler(agent_executor=WhiteREPL(),
                                           task_store=InMemoryTaskStore()),
    )
    uvicorn.run(app.build(), host=host, port=port)

if __name__ == "__main__":
    host = sys.argv[1] if len(sys.argv) > 1 else "0.0.0.0"
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 9002
    start(host, port)
