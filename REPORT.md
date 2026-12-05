# Mini-Courier Planner — Capstone Project Report

**Course:** Design & Analysis of Algorithms (ETCCDA302)  
**Programme:** B.Tech CSE & Specializations  
**Institution:** K.R. Mangalam University, Gurugram, Haryana  
**Assignment:** Mini-Courier Planner  
**Assessment:** 100 marks across five phases

## Abstract

Mini-Courier Planner is an integrated Python prototype for a single courier vehicle. It accepts parcel
details and a weighted road graph, prioritizes parcels, chooses a maximum-value subset within a
vehicle capacity, computes shortest paths, and creates an approximate round-trip delivery sequence.
It demonstrates sorting, dynamic programming, graph shortest paths and approximation techniques.

## Phase 1 — Courier Problem Design and Planning (20 marks)

### Problem definition
Given a depot, a set of parcels, a vehicle capacity and a weighted delivery-point graph, select parcels
whose total weight does not exceed capacity and whose total value is as large as possible. Then create
a route beginning and ending at the depot that visits every distinct destination of the selected parcels.

### Data design
Each parcel contains:
- `id`: unique parcel identifier.
- `destination`: graph vertex where the parcel must be delivered.
- `priority`: integer from 1 (low) to 5 (high).
- `deadline_minutes`: delivery deadline measured from the planning start.
- `weight`: positive integer kilograms.
- `value`: non-negative benefit score used by the knapsack objective.

The road network is an adjacency-list graph. Each edge maps a neighboring vertex to a non-negative
distance in kilometres. The sample graph is undirected and explicitly stores both directions.

### Algorithm selection
- **Merge Sort:** predictable O(n log n) sorting; priority descending, deadline ascending.
- **0/1 Knapsack DP:** exact optimum for the value-maximization packing objective and integer capacity.
- **Dijkstra:** shortest path for non-negative road weights.
- **Nearest Neighbor TSP:** practical route approximation for a set of selected delivery stops.

### Workflow
Dataset validation → parcel sorting → knapsack selection → repeated Dijkstra → nearest-neighbor tour
→ shortest road-leg reconstruction → report output.

## Phase 2 — Package Prioritization and Box Filling (20 marks)

The project applies a stable Merge Sort. A parcel with higher priority appears first. If priorities match,
the parcel with the earlier deadline appears first. Equal keys retain their original relative order.

The 0/1 Knapsack recurrence is:

`DP[i][w] = DP[i-1][w]` when parcel i is too heavy, otherwise  
`DP[i][w] = max(DP[i-1][w], value[i] + DP[i-1][w-weight[i]])`.

Each parcel is either selected once or not selected. The implementation builds a complete DP table,
then backtracks to recover the selected parcel list. It returns the maximum achievable value and total
selected weight. The table is available in the returned result for demonstration.

## Phase 3 — Route Maker and Graph Processing (20 marks)

Dijkstra is executed from every graph vertex to build shortest-path distances between stops. The
Nearest Neighbor heuristic starts at the depot, repeatedly chooses the closest unvisited selected
destination, and returns to the depot. Each tour leg is then expanded into its shortest road path using
Dijkstra predecessor data.

The tour is an approximation: a locally closest next stop can lead to a longer overall tour than another
ordering. The program labels it as a heuristic and does not claim global TSP optimality.

## Phase 4 — Performance Testing and Optimization (20 marks)

Run `python -m courier_planner.main --benchmark`. The benchmark:
- tests Merge Sort and Knapsack with 10, 25, 50, 100 and 200 parcels;
- tests Dijkstra on connected graphs with 10, 25, 50 and 100 vertices;
- records best-of-three wall-clock measurements using `time.perf_counter`;
- writes `results/benchmark_results.csv` and runtime charts when Matplotlib is installed.

### Interpreting results
Observed time should generally increase with input size. Merge Sort has O(n log n) growth. Knapsack
depends on both n and capacity W, so the benchmark holds W at 100 while increasing n. Dijkstra runtime
depends on both vertices and edges; the generated graph becomes larger as V increases.

### Optimization recommendations
1. Use a one-dimensional DP array to reduce knapsack memory from O(nW) to O(W), with careful
   descending capacity iteration and a separate reconstruction strategy.
2. Use a binary heap and adjacency lists for sparse road networks.
3. Cache shortest paths if the same graph is queried repeatedly.
4. Improve route quality with 2-opt local search or stronger TSP heuristics.
5. Profile before optimizing; avoid comparing timings across different machines as if they were identical.

## Phase 5 — Final Report and Demonstration (20 marks)

### Demonstration sequence
1. Run the default sample dataset.
2. Explain the sorted parcel order and why priority/deadline keys are used.
3. Show the knapsack capacity, selected parcel IDs, total weight and value.
4. Trace one Dijkstra path and show its predecessor reconstruction.
5. Explain how Nearest Neighbor chooses the next stop and why it is approximate.
6. Run unit tests and benchmark command.
7. Change a parcel weight, value or destination in the JSON file and rerun.

### Test evidence
A captured sample terminal-output screenshot is saved at `results/sample_run_terminal_screenshot.png`. The `tests/` directory contains automated checks for sorting order, knapsack optimality, Dijkstra distance
and path reconstruction, negative-edge rejection, TSP tour construction, and the integrated sample run.
Run with `python -m unittest discover -s tests -v`.

### Limitations
This prototype models one vehicle and a single trip. It does not enforce individual parcel deadlines
against travel time, model traffic, handle time windows or solve multi-vehicle routing. The priority sort
is a separate dispatch view; the exact knapsack objective is maximum total value. These assumptions
are explicit so that results are interpretable and can be extended.

## Conclusion

The project integrates the four algorithmic families specified in the assignment into one executable
application. It provides source code, datasets, tests, benchmark tooling, output traces and documentation.
The generated measurements and the live demonstration should be run on the student's own machine before
submission so that evidence reflects the actual execution environment.
