
def allocate_rescue_teams(incidents, teams):
    """
    Assign available rescue teams to emergencies,
    prioritizing higher-severity incidents.
    """

    # Handle the most severe emergencies first
    sorted_incidents = sorted(
        incidents,
        key=lambda incident: incident["Severity"],
        reverse=True,
    )

    available_teams = [
        team.copy()
        for team in teams
        if team["Available"]
    ]

    assignments = []
    unassigned = []

    for incident in sorted_incidents:
        if not available_teams:
            unassigned.append(incident)
            continue

        # Select the available team with the fewest
        # units of equipment currently assigned.
        team = available_teams.pop(0)

        assignments.append({
            "Incident": incident["Incident"],
            "Severity": incident["Severity"],
            "Assigned Team": team["Team"],
            "Team Type": team["Type"],
        })

    return assignments, unassigned
