
import json
from pathlib import Path


def load_sample_data():

    # JSON dataset file location
    file_path = Path(__file__).parent / "datasets" / "sample_data.json"

    # Read JSON file
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    # Extract parcel information
    parcels = data["parcels"]

    # Extract graph information
    graph = {}

    for location, connections in data["graph"].items():
        graph[location] = [
            (neighbor, distance)
            for neighbor, distance in connections
        ]

    depot = data["depot"]
    capacity = data["vehicle_capacity"]

    return parcels, graph, depot, capacity


def validate_data(parcels, graph, depot, capacity):

    if depot not in graph:
        raise ValueError("Depot is missing from graph.")

    if capacity <= 0:
        raise ValueError("Invalid vehicle capacity.")

    for parcel in parcels:

        if parcel["destination"] not in graph:
            raise ValueError("Invalid parcel destination.")

        if parcel["weight"] <= 0 or parcel["value"] < 0:
            raise ValueError("Invalid parcel weight or value.")

    print("Dataset loaded and validated successfully!")
