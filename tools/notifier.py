class NotifierAPI:

    def send_all(self, contacts: list, event_id: str) -> dict:
        print(f"    → Sending notifications to {len(contacts)} people")
        for contact in contacts:
            print(f"      📧 Notified: {contact['email']}")
        return {"delivered": len(contacts), "event_id": event_id}