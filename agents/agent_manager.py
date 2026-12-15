
from agents.rescue_agent import RescueAgent


def create_agents():

    agents = [

        RescueAgent(1, "Team Alpha", "Flood Rescue"),

        RescueAgent(2, "Team Bravo", "Medical"),

        RescueAgent(3, "Team Charlie", "General Rescue")

    ]

    return agents
