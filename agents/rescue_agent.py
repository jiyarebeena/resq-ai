
class RescueAgent:

    def __init__(self, agent_id, name, agent_type, location="Base"):

        self.agent_id = agent_id
        self.name = name
        self.agent_type = agent_type
        self.location = location

        self.resources = 100
        self.status = "Available"
        self.available = True
        self.assigned_incident = None
        self.at_scene = False

    def assign_incident(self, incident):

        if self.available:

            self.assigned_incident = incident
            self.status = "Busy"
            self.available = False

            return True

        return False

    def move_to(self, destination, route):

        self.location = destination
        self.at_scene = True

        print(self.name, "moved through", route)

    def complete_rescue(self):

        if self.at_scene:

            self.resources -= 10

            self.assigned_incident = None
            self.status = "Available"
            self.available = True
            self.at_scene = False

            return True

        return False

    def __str__(self):

        return f"{self.agent_id} - {self.name} ({self.agent_type}) - {self.location}"
