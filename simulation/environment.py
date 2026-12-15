
import networkx as nx


def create_environment():

    graph = nx.Graph()

    roads = [
        ("Base", "A", 2),
        ("Base", "B", 4),
        ("A", "C", 2),
        ("B", "C", 1),
        ("C", "Zone A", 3),
        ("A", "Zone B", 4),
        ("B", "Zone C", 3),
        ("Zone A", "Zone B", 2),
        ("Zone B", "Zone C", 2)
    ]

    for start, end, cost in roads:
        graph.add_edge(
            start,
            end,
            weight=cost,
            blocked=False
        )

    return graph



def block_road(graph, start, end):

    if graph.has_edge(start, end):
        graph[start][end]["blocked"] = True


def unblock_road(graph, start, end):

    if graph.has_edge(start, end):
        graph[start][end]["blocked"] = False
