class EventEngine:
    def __init__(self):
        self.events = []

    def put(self, event):
        self.events.append(event)

    def get(self):
        if self.events:
            return self.events.pop(0)
        return None

    def empty(self):
        return len(self.events) == 0