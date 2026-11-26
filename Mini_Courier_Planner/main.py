"""Main program: Mini-Courier Planner."""
from data import load_sample_data, validate_data
from sorting import merge_sort_parcels
from knapsack import knapsack
from dijkstra import dijkstra, shortest_path
from tsp import nearest_neighbor_tsp
from performance import measure_runtime


def print_parcels(title, parcels):
    print(f"\n{title}")
    print("-" * 75)
    if not parcels:
        print("No parcels.")
        return
    for parcel in parcels:
        print(
            f"{parcel['id']} | {parcel['name']:<12} | "
            f"Destination: {parcel['destination']} | "
            f"Weight: {parcel['weight']} kg | "
            f"Priority: {parcel['priority']} | "
            f"Deadline: {parcel['deadline']} | Value: {parcel['value']}"
        )


def main():
    parcels, graph, depot, vehicle_capacity = load_sample_data()
    validate_data(parcels, graph, depot, vehicle_capacity)

    print("=" * 55)
    print("             MINI-COURIER PLANNER")
    print("=" * 55)
    print(f"Starting depot: {depot}")
    print(f"Vehicle capacity: {vehicle_capacity} kg")

    print_parcels("1. ORIGINAL PARCEL LIST", parcels)

    # Phase 2A: Sorting
    sorted_parcels = merge_sort_parcels(parcels)
    print_parcels("2. PARCELS SORTED BY PRIORITY AND DEADLINE", sorted_parcels)

    # Phase 2B: 0/1 Knapsack
    selected, total_weight, total_value, dp_table = knapsack(
        sorted_parcels, vehicle_capacity
    )
    print_parcels("3. SELECTED PARCELS (0/1 KNAPSACK)", selected)
    print(f"\nTotal selected weight: {total_weight} kg")
    print(f"Total selected value: {total_value}")
    print(f"Vehicle capacity used: {total_weight}/{vehicle_capacity} kg")

    # Phase 3A: Dijkstra shortest paths from depot
    distances, previous = dijkstra(graph, depot)
    print("\n4. SHORTEST PATHS FROM DEPOT (DIJKSTRA)")
    print("-" * 55)
    selected_destinations = sorted(set(p["destination"] for p in selected))
    for destination in selected_destinations:
        path = shortest_path(previous, depot, destination)
        print(
            f"{depot} -> {destination}: "
            f"{' -> '.join(path)} | Distance: {distances[destination]} km"
        )

    # Phase 3B: Nearest Neighbor TSP route
    route, route_distance = nearest_neighbor_tsp(
        graph, depot, [p["destination"] for p in selected]
    )
    print("\n5. FINAL DELIVERY ROUTE (NEAREST NEIGHBOR TSP)")
    print("-" * 55)
    print(" -> ".join(route))
    print(f"Total route distance: {route_distance} km")

    # Phase 4: Runtime comparison
    measure_runtime()

    print("\nPROJECT EXECUTION COMPLETED SUCCESSFULLY.")


if __name__ == "__main__":
    main()
