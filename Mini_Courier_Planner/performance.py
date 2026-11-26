
import random
import time
import csv
from pathlib import Path

from sorting import merge_sort_parcels
from knapsack import knapsack
from dijkstra import dijkstra


def generate_parcels(size):
    """Generate random parcel data for performance testing."""

    parcels = []

    for i in range(size):
        parcels.append({
            "id": f"P{i}",
            "name": f"Parcel {i}",
            "destination": f"L{i}",
            "weight": random.randint(1, 10),
            "priority": random.randint(1, 5),
            "deadline": f"{random.randint(8, 18):02d}:00",
            "value": random.randint(10, 100)
        })

    return parcels


def generate_graph(size):
    """Generate a connected weighted graph."""

    graph = {}

    for i in range(size):
        node = f"L{i}"
        graph[node] = []

        if i > 0:
            graph[node].append((f"L{i-1}", 2))

        if i < size - 1:
            graph[node].append((f"L{i+1}", 2))

        if i + 2 < size:
            graph[node].append((f"L{i+2}", 5))

    return graph


def measure_runtime():

    random.seed(42)

    input_sizes = [20, 50, 100]
    results = []

    print("\nPERFORMANCE TESTING")
    print("=" * 65)

    print(
        f"{'Size':<12}"
        f"{'Merge Sort':<18}"
        f"{'Knapsack':<18}"
        f"{'Dijkstra':<18}"
    )

    for size in input_sizes:

        parcels = generate_parcels(size)
        graph = generate_graph(size)

        # 1. Measure Merge Sort
        start = time.perf_counter()

        merge_sort_parcels(parcels)

        sorting_time = time.perf_counter() - start

        # 2. Measure Knapsack DP
        start = time.perf_counter()

        knapsack(parcels, 50)

        knapsack_time = time.perf_counter() - start

        # 3. Measure Dijkstra
        start = time.perf_counter()

        dijkstra(graph, "L0")

        dijkstra_time = time.perf_counter() - start

        results.append({
            "Input Size": size,
            "Merge Sort (seconds)": sorting_time,
            "Knapsack (seconds)": knapsack_time,
            "Dijkstra (seconds)": dijkstra_time
        })

        print(
            f"{size:<12}"
            f"{sorting_time:<18.8f}"
            f"{knapsack_time:<18.8f}"
            f"{dijkstra_time:<18.8f}"
        )

    # Save results in CSV file
    project_folder = Path(__file__).parent

    csv_path = project_folder / "performance_results.csv"

    with open(csv_path, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

    print("\nPerformance results saved in performance_results.csv")

    # Generate runtime comparison chart
    try:
        import matplotlib.pyplot as plt

        sizes = [row["Input Size"] for row in results]

        sorting = [row["Merge Sort (seconds)"] for row in results]
        knapsack_times = [row["Knapsack (seconds)"] for row in results]
        dijkstra_times = [row["Dijkstra (seconds)"] for row in results]

        plt.figure(figsize=(9, 5))

        plt.plot(sizes, sorting, marker="o", label="Merge Sort")
        plt.plot(sizes, knapsack_times, marker="s", label="Knapsack DP")
        plt.plot(sizes, dijkstra_times, marker="^", label="Dijkstra")

        plt.xlabel("Input Size")
        plt.ylabel("Execution Time (seconds)")
        plt.title("Algorithm Runtime Comparison")

        plt.legend()
        plt.grid(True)
        plt.tight_layout()

        screenshot_folder = project_folder / "screenshots"
        screenshot_folder.mkdir(exist_ok=True)

        chart_path = screenshot_folder / "runtime_comparison.png"

        plt.savefig(chart_path, dpi=300)
        plt.close()

        print("Runtime chart saved in screenshots/runtime_comparison.png")

    except ImportError:

        print("\nMatplotlib is not installed.")
        print("Install it using: python -m pip install matplotlib")


if __name__ == "__main__":
    measure_runtime()
