
from data import load_sample_data
from sorting import merge_sort_parcels
from knapsack import knapsack
from dijkstra import dijkstra, shortest_path
from tsp import nearest_neighbor_tsp


def run_tests():

    print("\nMINI COURIER PLANNER - TESTING")
    print("=" * 55)

    parcels, graph, depot, capacity = load_sample_data()

    passed = 0
    failed = 0

    # TEST 1: Dataset Loading
    try:
        assert len(parcels) == 6
        assert depot == "Depot"
        print("TEST 1: Dataset Loading - PASSED")
        passed += 1
    except AssertionError:
        print("TEST 1: Dataset Loading - FAILED")
        failed += 1

    # TEST 2: Merge Sort
    try:
        sorted_parcels = merge_sort_parcels(parcels)

        priorities = [p["priority"] for p in sorted_parcels]

        assert priorities == sorted(priorities, reverse=True)

        print("TEST 2: Merge Sort - PASSED")
        passed += 1
    except AssertionError:
        print("TEST 2: Merge Sort - FAILED")
        failed += 1

    # TEST 3: Knapsack
    try:
        selected, weight, value, dp = knapsack(
            parcels, capacity
        )

        assert weight <= capacity
        assert value == sum(p["value"] for p in selected)

        print("TEST 3: Knapsack DP - PASSED")
        passed += 1
    except AssertionError:
        print("TEST 3: Knapsack DP - FAILED")
        failed += 1

    # TEST 4: Dijkstra
    try:
        distances, previous = dijkstra(graph, depot)

        assert distances["A"] == 4
        assert distances["B"] == 6

        print("TEST 4: Dijkstra - PASSED")
        passed += 1
    except AssertionError:
        print("TEST 4: Dijkstra - FAILED")
        failed += 1

    # TEST 5: Shortest Path
    try:
        path = shortest_path(previous, depot, "A")

        assert path == ["Depot", "A"]

        print("TEST 5: Shortest Path - PASSED")
        passed += 1
    except AssertionError:
        print("TEST 5: Shortest Path - FAILED")
        failed += 1

    # TEST 6: TSP Route
    try:
        route, distance = nearest_neighbor_tsp(
            graph, depot, ["A", "B", "C"]
        )

        assert route[0] == depot
        assert route[-1] == depot
        assert set(route[1:-1]) == {"A", "B", "C"}
        assert distance > 0

        print("TEST 6: TSP Route - PASSED")
        passed += 1
    except AssertionError:
        print("TEST 6: TSP Route - FAILED")
        failed += 1

    print("\n" + "=" * 55)
    print("TESTING SUMMARY")
    print("=" * 55)

    print("Total Tests:", passed + failed)
    print("Passed:", passed)
    print("Failed:", failed)

    if failed == 0:
        print("\nALL TESTS PASSED SUCCESSFULLY!")
    else:
        print("\nSOME TESTS FAILED. CHECK THE CODE.")


if __name__ == "__main__":
    run_tests()
