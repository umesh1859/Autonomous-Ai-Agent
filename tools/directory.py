class DirectoryAPI:

    def get_team_contacts(self) -> dict:
        print("    → Fetching team contacts from directory")
        contacts = [
            {"name": "Alice", "email": "alice@company.com"},
            {"name": "Bob",   "email": "bob@company.com"},
            {"name": "Carol", "email": "carol@company.com"},
        ]
        return {"contacts": contacts}