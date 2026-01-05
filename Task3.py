import heapq
import math
from typing import Dict, List, Tuple

import networkx as nx


def build_weighted_graph() -> nx.Graph:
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
        ("Central", "Park", 4),
        ("Central", "Museum", 3),
        ("Central", "Market", 5),
        ("Park", "University", 6),
        ("Museum", "OldTown", 4),
        ("OldTown", "Market", 2),
        ("Market", "Stadium", 3),
        ("Stadium", "Harbor", 6),
        ("Harbor", "Airport", 4),
        ("University", "TechHub", 5),
        ("TechHub", "Airport", 7),
        ("Museum", "University", 2),
        ("Park", "OldTown", 3),
    ]
    graph.add_weighted_edges_from(connections)

    return graph


def dijkstra(graph: nx.Graph, start: str) -> Tuple[Dict[str, int], Dict[str, str | None]]:
    distances: Dict[str, int] = {node: math.inf for node in graph.nodes}
    previous: Dict[str, str | None] = {node: None for node in graph.nodes}
    distances[start] = 0

    heap: List[Tuple[int, str]] = [(0, start)]
    while heap:
        current_dist, node = heapq.heappop(heap)
        if current_dist > distances[node]:
            continue
        for neighbor in graph.neighbors(node):
            weight = graph[node][neighbor]["weight"]
            new_dist = current_dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                previous[neighbor] = node
                heapq.heappush(heap, (new_dist, neighbor))

    return distances, previous


def reconstruct_path(previous: Dict[str, str | None], start: str, goal: str) -> List[str]:
    if start == goal:
        return [start]
    if previous[goal] is None:
        return []

    path = [goal]
    current = goal
    while current != start:
        current = previous[current]
        if current is None:
            return []
        path.append(current)
    path.reverse()
    return path


def print_all_pairs_shortest_paths(graph: nx.Graph) -> None:
    nodes = sorted(graph.nodes)
    for start in nodes:
        distances, previous = dijkstra(graph, start)
        print(f"\nShortest paths from {start}:")
        for goal in nodes:
            if start == goal:
                continue
            path = reconstruct_path(previous, start, goal)
            distance = distances[goal]
            path_text = " -> ".join(path) if path else "unreachable"
            print(f"- {start} -> {goal}: {path_text} (distance: {distance})")


def main() -> None:
    graph = build_weighted_graph()
    print_all_pairs_shortest_paths(graph)


if __name__ == "__main__":
    main()
