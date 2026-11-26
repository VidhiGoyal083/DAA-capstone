"""Nearest Neighbor approximation for the delivery-route TSP."""
from dijkstra import build_distance_matrix


def nearest_neighbor_tsp(graph, start, destinations):
    """
    Visit each distinct destination using the nearest unvisited destination.
    The distance between locations is the Dijkstra shortest-path distance.
    Returns (route, total_distance).
    """
    locations = list(dict.fromkeys(
        destination for destination in destinations if destination != start
    ))
    if not locations:
        return [start, start], 0

    distance_matrix = build_distance_matrix(graph)
    route = [start]
    unvisited = set(locations)
    current = start
    total_distance = 0

    while unvisited:
        next_location = min(
            unvisited,
            key=lambda location: distance_matrix[current][location]
        )
        distance = distance_matrix[current][next_location]
        if distance == float("inf"):
            raise ValueError(f"No route exists from {current} to {next_location}.")
        total_distance += distance
        route.append(next_location)
        unvisited.remove(next_location)
        current = next_location

    # Return to the depot to complete the trip.
    return_distance = distance_matrix[current][start]
    if return_distance == float("inf"):
        raise ValueError(f"No route exists from {current} back to {start}.")
    total_distance += return_distance
    route.append(start)

    return route, total_distance
