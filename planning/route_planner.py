
import networkx as nx


def create_road_network():
    """Create a sample disaster-area road network."""

    graph = nx.Graph()

    roads = [
        ("Base", "A", 2),
        ("Base", "B", 4),
        ("A", "C", 2),
        ("B", "C", 1),
        ("C", "Incident", 3),
        ("A", "Incident", 8),
        ("B", "Incident", 7),
    ]

    for start, end, cost in roads:
        graph.add_edge(start, end, weight=cost)

    return graph


def find_rescue_route(graph, start="Base", destination="Incident"):
    """Find the lowest-cost available rescue route."""

    try:
        route = nx.shortest_path(
            graph,
            source=start,
            target=destination,
            weight="weight",
        )

        cost = nx.shortest_path_length(
            graph,
            source=start,
            target=destination,
            weight="weight",
        )

        return route, cost

    except nx.NetworkXNoPath:
        return None, None

    except nx.NodeNotFound:
        return None, None
