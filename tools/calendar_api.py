class CalendarAPI:

    def check_availability(self, date: str, time: str) -> dict:
        # Mock response — simulates a real API call
        print(f"    → Checking calendar for {date} at {time}")
        return {"slot_free": True, "date": date, "time": time}

    def create_event(self, title: str, datetime: str, duration_min: int) -> dict:
        print(f"    → Creating event: {title} at {datetime}")
        return {
            "event_id": "evt_9f2a3b",
            "title": title,
            "datetime": datetime,
            "status": "confirmed"
        }