"""Dijkstra's shortest-path algorithm using an adjacency-list graph."""
import heapq


def dijkstra(graph, start):
    """Return dictionaries: shortest distances and previous-node information."""
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor, edge_weight in graph[current_node]:
            new_distance = current_distance + edge_weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (new_distance, neighbor))

    return distances, previous


def shortest_path(previous, start, destination):
    """Reconstruct a path from start to destination."""
    path = []
    current = destination

    while current is not None:
        path.append(current)
        if current == start:
            break
        current = previous[current]

    path.reverse()
    if not path or path[0] != start:
        return []
    return path


def build_distance_matrix(graph):
    """Run Dijkstra from every node and build all-pairs shortest distances."""
    matrix = {}
    for source in graph:
        distances, _ = dijkstra(graph, source)
        matrix[source] = distances
    return matrix
