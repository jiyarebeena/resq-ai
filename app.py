
import streamlit as st
import pandas as pd

from agents.agent_manager import create_agents
from algorithms.pathfinding import find_rescue_route
from simulation.environment import (
    create_environment,
    block_road,
    unblock_road
)


# =====================================
# 1. PAGE TITLE
# =====================================

st.title("Multi-Agent Disaster Response Simulator")


# =====================================
# 2. INITIALIZE SIMULATION
# =====================================

if "graph" not in st.session_state:
    st.session_state.graph = create_environment()

if "agents" not in st.session_state:
    st.session_state.agents = create_agents()

if "incidents" not in st.session_state:
    st.session_state.incidents = pd.read_csv(
        "data/incidents.csv"
    )

graph = st.session_state.graph
agents = st.session_state.agents
incidents = st.session_state.incidents


# =====================================
# 3. DISASTER ENVIRONMENT
# =====================================

st.header("Disaster Environment")

col1, col2 = st.columns(2)

col1.metric("Total Locations", graph.number_of_nodes())
col2.metric("Total Roads", graph.number_of_edges())

st.subheader("Locations")

st.write(list(graph.nodes()))


# =====================================
# 4. ROAD CONNECTIONS
# =====================================

st.subheader("Road Connections")

for start, end, data in graph.edges(data=True):

    st.write(
        start,
        "to",
        end,
        "| Cost:",
        data["weight"]
    )


# =====================================
# 5. DISASTER INCIDENTS
# =====================================

st.header("Disaster Incidents")

st.dataframe(incidents, width="stretch")

col1, col2 = st.columns(2)

col1.metric("Total Incidents", len(incidents))

col2.metric(
    "People Affected",
    incidents["People Affected"].sum()
)


# =====================================
# 6. INCIDENT SEVERITY
# =====================================

st.subheader("Incident Severity")

st.bar_chart(
    incidents.set_index("Incident")["Severity"]
)


# =====================================
# 7. ROAD MANAGEMENT
# =====================================

st.header("Road Management")

roads = list(graph.edges())

selected_road = st.selectbox(
    "Select Road",
    roads
)

col1, col2 = st.columns(2)

with col1:

    if st.button("Block Road"):

        block_road(
            graph,
            selected_road[0],
            selected_road[1]
        )

        st.rerun()

with col2:

    if st.button("Unblock Road"):

        unblock_road(
            graph,
            selected_road[0],
            selected_road[1]
        )

        st.rerun()


# Display road status

st.subheader("Current Road Status")

for start, end, data in graph.edges(data=True):

    if data["blocked"]:
        st.error(f"{start} to {end} - BLOCKED")

    else:
        st.success(f"{start} to {end} - AVAILABLE")


# =====================================
# 8. RESCUE ROUTE FINDER
# =====================================

st.header("Rescue Route Finder")

destinations = incidents["Location"].tolist()

destination = st.selectbox(
    "Select Rescue Destination",
    destinations
)

if st.button("Find Shortest Route"):

    route, cost = find_rescue_route(
        graph,
        "Base",
        destination
    )

    if route is not None:

        st.success("Available rescue route found!")

        st.write("Route:", " -> ".join(route))

        st.metric("Total Travel Cost", cost)

    else:

        st.error("No available route found!")


# =====================================
# 9. RESCUE AGENT ASSIGNMENT
# =====================================

st.header("Rescue Agent Assignment")

agent_names = [
    agent.name for agent in agents
]

selected_agent_name = st.selectbox(
    "Select Rescue Agent",
    agent_names
)

selected_agent = next(
    agent for agent in agents
    if agent.name == selected_agent_name
)

selected_incident = st.selectbox(
    "Select Disaster Incident",
    incidents["Incident"].tolist()
)


# Assign incident

if st.button("Assign Incident"):

    incident_status = incidents.loc[
        incidents["Incident"] == selected_incident,
        "Status"
    ].iloc[0]

    if incident_status == "Resolved":

        st.warning("This incident is already resolved!")

    else:

        success = selected_agent.assign_incident(
            selected_incident
        )

        if success:

            st.success(
                f"{selected_incident} assigned to {selected_agent.name}"
            )

        else:

            st.error("This agent is already busy!")


# =====================================
# 10. RESCUE AGENT MOVEMENT
# =====================================

st.header("Rescue Agent Movement")

if st.button("Dispatch Agent"):

    if selected_agent.assigned_incident is None:

        st.warning("Assign an incident first!")

    elif selected_agent.at_scene:

        st.info("Agent has already reached the destination.")

    else:

        destination = incidents.loc[
            incidents["Incident"] == selected_agent.assigned_incident,
            "Location"
        ].iloc[0]

        route, cost = find_rescue_route(
            graph,
            selected_agent.location,
            destination
        )

        if route is not None:

            selected_agent.move_to(
                destination,
                route
            )

            st.success("Rescue agent reached the destination!")

            st.write("Agent:", selected_agent.name)

            st.write("Route:", " -> ".join(route))

            st.metric("Travel Cost", cost)

        else:

            st.error("No available route to the destination!")


# =====================================
# 11. COMPLETE RESCUE
# =====================================

st.header("Complete Rescue Operation")

if st.button("Complete Rescue"):

    if selected_agent.assigned_incident is None:

        st.warning("Assign an incident first!")

    elif not selected_agent.at_scene:

        st.warning(
            "Dispatch the agent to the incident location first!"
        )

    else:

        incident_name = selected_agent.assigned_incident

        success = selected_agent.complete_rescue()

        if success:

            st.session_state.incidents.loc[
                st.session_state.incidents["Incident"] == incident_name,
                "Status"
            ] = "Resolved"

            st.session_state["last_completed"] = incident_name

            st.rerun()


# Show completion message after rerun

if "last_completed" in st.session_state:

    st.success(
        f"{st.session_state.last_completed} successfully resolved!"
    )

    del st.session_state["last_completed"]


# =====================================
# 12. RESCUE AGENTS TABLE
# =====================================

st.header("Rescue Agents")

agent_data = []

for agent in agents:

    agent_data.append({

        "Agent ID": agent.agent_id,
        "Agent Name": agent.name,
        "Type": agent.agent_type,
        "Location": agent.location,
        "Resources": agent.resources,
        "Status": agent.status,
        "Assigned Incident": agent.assigned_incident

    })

st.dataframe(
    agent_data,
    width="stretch"
)
