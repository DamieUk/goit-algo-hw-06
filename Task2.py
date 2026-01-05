import networkx as nx


def build_transport_graph() -> nx.Graph:
    graph = nx.Graph()

    stations = [
        "Central",
        "Park",
        "Museum",
        "University",
        "Airport",
        "Harbor",
        "Stadium",
        "OldTown",
        "Market",
        "TechHub",
    ]
    graph.add_nodes_from(stations)

    connections = [
        ("Central", "Park"),
        ("Central", "Museum"),
        ("Central", "Market"),
        ("Park", "University"),
        ("Museum", "OldTown"),
        ("OldTown", "Market"),
        ("Market", "Stadium"),
        ("Stadium", "Harbor"),
        ("Harbor", "Airport"),
        ("University", "TechHub"),
        ("TechHub", "Airport"),
        ("Museum", "University"),
        ("Park", "OldTown"),
    ]
    graph.add_edges_from(connections)

    return graph


def dfs_path(graph: nx.Graph, start: str, goal: str) -> list[str]:
    visited = set()
    stack: list[tuple[str, list[str]]] = [(start, [start])]

    while stack:
        node, path = stack.pop()
        if node == goal:
            return path
        if node in visited:
            continue
        visited.add(node)
        neighbors = sorted(graph.neighbors(node), reverse=True)
        for neighbor in neighbors:
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor]))

    return []


def bfs_path(graph: nx.Graph, start: str, goal: str) -> list[str]:
    visited = {start}
    queue: list[tuple[str, list[str]]] = [(start, [start])]

    while queue:
        node, path = queue.pop(0)
        if node == goal:
            return path
        neighbors = sorted(graph.neighbors(node))
        for neighbor in neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return []


def compare_searches(graph: nx.Graph, start: str, goal: str) -> None:
    dfs_result = dfs_path(graph, start, goal)
    bfs_result = bfs_path(graph, start, goal)

    print("DFS vs BFS comparison:")
    print(f"- Start: {start}")
    print(f"- Goal: {goal}")
    print(f"- DFS path: {' -> '.join(dfs_result)}")
    print(f"- BFS path: {' -> '.join(bfs_result)}")
    print(
        "- Explanation: DFS goes deeper first and depends on neighbor order, "
        "while BFS explores level by level and finds the shortest path "
        "in terms of number of edges."
    )


def main() -> None:
    graph = build_transport_graph()
    compare_searches(graph, "Central", "Airport")


if __name__ == "__main__":
    main()
