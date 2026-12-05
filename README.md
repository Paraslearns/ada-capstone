# Mini-Courier Planner
**Design & Analysis of Algorithms (ETCCDA302) — Capstone Assignment**

A Python prototype that prioritizes parcels, chooses an optimal feasible parcel subset for one trip,
computes shortest road paths, and constructs an approximate delivery tour.

## 1. Assignment coverage

| Assignment phase | Deliverable in this repository |
|---|---|
| Phase 1 — Design and Planning | This README, `REPORT.md`, data schema and workflow |
| Phase 2 — Prioritization and Box Filling | Stable Merge Sort and 0/1 Knapsack DP |
| Phase 3 — Route Maker and Graph Processing | Weighted adjacency list, Dijkstra and Nearest Neighbor TSP |
| Phase 4 — Performance Testing | Benchmark script, CSV results and runtime charts in `results/` (including a captured terminal-output screenshot) |
| Phase 5 — Report and Demonstration | `REPORT.md`, `results/sample_run_output.txt`, tests and execution steps |

## 2. Requirements

- Python 3.10 or later recommended.
- Core program uses only the Python standard library.
- `matplotlib` is used for charts. Install dependencies with `python -m pip install -r requirements.txt`.

## 3. Windows PowerShell: run the project

Open PowerShell in the extracted project directory:

```powershell
cd "C:\path\to\mini_courier_planner"
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m courier_planner.main
```

If PowerShell blocks activation, run the program without activating the environment:

```powershell
py -m pip install -r requirements.txt
py -m courier_planner.main
```

Run automated tests:

```powershell
python -m unittest discover -s tests -v
```

Generate fresh runtime measurements and charts:

```powershell
python -m courier_planner.main --benchmark
```

Run with your own dataset:

```powershell
python -m courier_planner.main --data "data\sample_dataset.json"
```

## 4. System workflow

1. Validate the dataset and graph.
2. Sort parcels by descending priority; break ties by earliest deadline.
3. Run 0/1 Knapsack DP to maximize total parcel value under vehicle capacity.
4. Run Dijkstra from each graph node to obtain shortest road distances between candidate stops.
5. Use Nearest Neighbor TSP approximation to select the next closest unvisited stop and return to the depot.
6. Reconstruct the actual road path for each leg and print the plan.

**Important modeling decision:** The box-filling stage optimizes total parcel value subject to capacity. Priority/deadline sorting is shown as a separate operational ordering; it does not silently alter the mathematical objective of the knapsack problem. The route visits the distinct destinations of selected parcels. If several selected parcels share a destination, that location is visited once.

## 5. Input model

See `data/README.md` and `data/sample_dataset.json`. Graph distances are non-negative kilometres.
The sample graph is undirected because every road is listed in both directions. Directed roads can
also be represented by listing only the permitted direction.

## 6. Complexity summary

Let n = number of parcels, W = capacity in integer weight units, V = graph vertices,
E = graph edges, and k = number of distinct selected delivery stops (including depot).

| Component | Time | Auxiliary space |
|---|---:|---:|
| Merge Sort | O(n log n) | O(n) |
| 0/1 Knapsack DP | O(nW) | O(nW) for full table |
| Dijkstra with binary heap | O((V+E) log V) per source | O(V) |
| All-pairs via repeated Dijkstra | O(V(V+E) log V) | O(V²) for stored distances |
| Nearest Neighbor TSP | O(k²) | O(k) |

The benchmark measures observed runtime on the machine running the project. Runtime values are
machine- and environment-dependent and should not be presented as universal constants.

## 7. Limitations and future improvements

- Nearest Neighbor is a heuristic; it does not guarantee the globally shortest TSP tour.
- Knapsack uses integer capacity units and a full DP table; large capacities can consume substantial memory.
- The current model optimizes parcel value, not a combined priority/revenue/late-penalty score.
- Time windows, vehicle fleets, traffic changes, service times and live GPS are outside this prototype.
- Possible improvements: 1-D knapsack DP with reconstruction, branch-and-bound or local search for routing,
  multi-vehicle capacitated routing, time-window constraints, and profiling on larger real datasets.

## 8. Academic integrity and demonstration

Use the source code and report as a working reference. Run it yourself, inspect the generated output,
and be prepared to explain each algorithm, trace it with a new input, modify the dataset, discuss
complexities, and identify limitations as required by the assignment viva instructions.
