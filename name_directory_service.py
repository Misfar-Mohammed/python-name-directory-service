class NameService:
    """Maps a resource name to its location (IP address or file path)."""

    def __init__(self):
        self.records = {}

    def register(self, name, location):
        if name in self.records:
            print(f"'{name}' is already registered. Use update() to change it.")
            return False
        self.records[name] = location
        print(f"Registered: {name} -> {location}")
        return True

    def resolve(self, name):
        location = self.records.get(name)
        if location is None:
            print(f"Error: '{name}' not found in Name Service.")
        else:
            print(f"Resolved: {name} -> {location}")
        return location

    def update(self, name, new_location):
        if name not in self.records:
            print(f"Cannot update: '{name}' does not exist.")
            return False
        old = self.records[name]
        self.records[name] = new_location
        print(f"Updated: {name}: {old} -> {new_location}")
        return True


class DirectoryService:
    """Stores objects (users, servers) together with their metadata."""

    def __init__(self):
        self.entries = {}

    def register(self, name, **attributes):
        if name in self.entries:
            print(f"'{name}' is already registered. Use update() to change it.")
            return False
        self.entries[name] = attributes
        print(f"Registered: {name} {attributes}")
        return True

    def search(self, name):
        entry = self.entries.get(name)
        if entry is None:
            print(f"Error: '{name}' not found in Directory Service.")
            return None
        print(f"Found: {name} {entry}")
        return dict(entry)  # a copy, so changes must go through update()

    def update(self, name, **changes):
        if name not in self.entries:
            print(f"Cannot update: '{name}' does not exist.")
            return False
        self.entries[name].update(changes)
        print(f"Updated: {name} {changes}")
        return True


if __name__ == "__main__":
    print("=== NAME SERVICE ===")
    ns = NameService()
    ns.register("example.com", "192.168.1.1")
    ns.register("labserver", "10.0.0.5")
    ns.register("backup-storage", "/mnt/backup-01")

    print("\n--- Name resolution ---")
    ns.resolve("example.com")
    ns.resolve("labserver")
    ns.resolve("backup-storage")
    ns.resolve("printer-01")

    print("\n--- Dynamic update ---")
    ns.update("labserver", "10.0.0.20")
    ns.resolve("labserver")
    ns.update("mailserver", "10.0.0.9")

    print("\n=== DIRECTORY SERVICE ===")
    ds = DirectoryService()
    ds.register("john_doe", email="john@example.com", role="admin")
    ds.register("alice_smith", email="alice@company.com", role="staff")

    print("\n--- Directory search ---")
    ds.search("john_doe")
    ds.search("alice_smith")
    ds.search("bob_lee")

    print("\n--- Dynamic update ---")
    ds.update("alice_smith", role="manager")
    ds.search("alice_smith")
    ds.update("john_doe", status="inactive")
    ds.search("john_doe")
    ds.update("bob_lee", role="staff")
