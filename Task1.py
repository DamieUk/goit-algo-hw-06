import networkx as nx
import matplotlib.pyplot as plt


def build_transport_graph() -> nx.Graph:
    """Simple city transport network (stations as nodes, connections as edges)."""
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


def analyze_graph(graph: nx.Graph) -> None:
    print("Graph characteristics:")
    print(f"- Nodes: {graph.number_of_nodes()}")
    print(f"- Edges: {graph.number_of_edges()}")
    print("- Degree of nodes:")
    for node, degree in graph.degree():
        print(f"  {node}: {degree}")


def visualize_graph(graph: nx.Graph, output_path: str) -> None:
    pos = nx.spring_layout(graph, seed=42)
    plt.figure(figsize=(10, 6))
    nx.draw(
        graph,
        pos,
        with_labels=True,
        node_size=1200,
        node_color="#C9E4DE",
        edge_color="#4A4E69",
        font_size=9,
    )
    plt.title("City Transport Network")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def main() -> None:
    graph = build_transport_graph()
    analyze_graph(graph)
    visualize_graph(graph, "graph.png")
    print("Visualization saved to graph.png")


if __name__ == "__main__":
    main()
