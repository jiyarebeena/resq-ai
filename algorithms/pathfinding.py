
import networkx as nx


def find_rescue_route(graph, start, destination):

    # Create a view containing only available roads
    available_graph = nx.subgraph_view(
        graph,
        filter_edge=lambda u, v: not graph[u][v]["blocked"]
    )

    try:

        # Find shortest available route
        route = nx.shortest_path(
            available_graph,
            source=start,
            target=destination,
            weight="weight"
        )

        # Calculate total travel cost
        cost = nx.shortest_path_length(
            available_graph,
            source=start,
            target=destination,
            weight="weight"
        )

        return route, cost

    except (nx.NetworkXNoPath, nx.NodeNotFound):

        return None, None
