from tools.calendar_api import CalendarAPI
from tools.notifier import NotifierAPI
from tools.directory import DirectoryAPI
from state_manager import StateManager
import time

class AutonomousAgent:

    def __init__(self):
        self.calendar = CalendarAPI()
        self.notifier = NotifierAPI()
        self.directory = DirectoryAPI()
        self.state = StateManager()
        self.max_retries = 3

    def run(self, task: str) -> dict:
        print(f"\n[AGENT] Starting task: {task}")

        # Hardcoded plan for this use case
        steps = [
            {"id": 1, "name": "Check Availability",   "tool": "calendar_check"},
            {"id": 2, "name": "Create Meeting",        "tool": "calendar_create"},
            {"id": 3, "name": "Get Team Contacts",     "tool": "get_contacts"},
            {"id": 4, "name": "Send Notifications",    "tool": "notify_team"},
        ]

        for step in steps:
            print(f"\n[STEP {step['id']}] {step['name']}...")
            result = self.execute_step(step)
            self.state.update(step["id"], result)

        return self.state.generate_report()

    def execute_step(self, step: dict) -> dict:
        for attempt in range(self.max_retries):
            try:
                result = self.call_tool(step["tool"])
                print(f"  ✔ Success: {result}")
                return result

            except Exception as e:
                wait = 2 ** attempt
                print(f"  ✘ Failed (attempt {attempt+1}). Retrying in {wait}s... Error: {e}")
                time.sleep(wait)

        return {"error": f"Step {step['id']} failed after {self.max_retries} attempts"}

    def call_tool(self, tool_name: str) -> dict:
        context = self.state.get_context()

        if tool_name == "calendar_check":
            return self.calendar.check_availability("2026-03-25", "14:00")

        elif tool_name == "calendar_create":
            return self.calendar.create_event(
                title="Team Sync Meeting",
                datetime="2026-03-25T14:00:00Z",
                duration_min=60
            )

        elif tool_name == "get_contacts":
            return self.directory.get_team_contacts()

        elif tool_name == "notify_team":
            contacts = context.get("contacts", [])
            event_id = context.get("event_id", "unknown")
            return self.notifier.send_all(contacts, event_id)

        else:
            raise ValueError(f"Unknown tool: {tool_name}")