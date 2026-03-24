class StateManager:

    def __init__(self):
        self.results = {}
        self.statuses = {}

    def update(self, step_id: int, result: dict):
        self.results[step_id] = result
        self.statuses[step_id] = "failed" if "error" in result else "success"

    def get_context(self) -> dict:
        event_data = self.results.get(2, {})
        contact_data = self.results.get(3, {})
        return {
            "event_id": event_data.get("event_id"),
            "contacts": contact_data.get("contacts", [])
        }

    def generate_report(self) -> dict:
        total = len(self.statuses)
        succeeded = sum(1 for s in self.statuses.values() if s == "success")
        print("\n" + "=" * 50)
        print("📋 FINAL REPORT")
        print("=" * 50)
        return {
            "status": "completed" if succeeded == total else "partial",
            "steps_total": total,
            "steps_succeeded": succeeded,
            "steps_failed": total - succeeded,
            "outputs": self.results
        }
 