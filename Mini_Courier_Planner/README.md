# Mini Courier Planner

## 1. Project Overview
Mini Courier Planner is a Python-based application that helps plan
courier deliveries efficiently using Design and Analysis of Algorithms.

It uses sorting, Dynamic Programming, graph algorithms and
approximation techniques to optimize parcel selection and delivery routes.

## 2. Objectives
- Sort parcels according to priority and deadline.
- Select valuable parcels within vehicle capacity.
- Find shortest paths using Dijkstra's algorithm.
- Plan delivery routes using Nearest Neighbor TSP approximation.
- Measure algorithm execution time.

## 3. Algorithms Used

### Merge Sort
Sorts parcels according to priority and deadline.

Time Complexity: O(n log n)

### 0/1 Knapsack
Selects parcels to maximize total value within vehicle capacity.

Time Complexity: O(n × W)

### Dijkstra's Algorithm
Finds shortest paths between delivery locations.

Time Complexity: O((V + E) log V)

### Nearest Neighbor TSP
Creates an approximate delivery route visiting all selected destinations.

Time Complexity: O(V²)

## 4. Technologies Used
- Python
- JSON
- Matplotlib
- CSV

## 5. Project Structure

- main.py: Main application
- data.py: Dataset loading and validation
- sorting.py: Merge Sort implementation
- knapsack.py: Knapsack Dynamic Programming
- dijkstra.py: Shortest path algorithm
- tsp.py: TSP approximation
- performance.py: Runtime analysis
- test_cases.py: Automated testing
- datasets/: Sample dataset
- screenshots/: Output screenshots

## 6. How to Run

Install Matplotlib:

python -m pip install matplotlib

Run the application:

python main.py

Run automated tests:

python test_cases.py

## 7. Performance Analysis
The project measures the execution time of Merge Sort,
Knapsack and Dijkstra algorithms for different input sizes.

The results are saved in performance_results.csv.

A runtime comparison chart is generated in the screenshots folder.

## 8. Conclusion
Mini Courier Planner demonstrates how different algorithms
can be integrated to solve a practical courier delivery problem.

It helps select parcels efficiently, calculate shortest paths
and generate an approximate delivery route.