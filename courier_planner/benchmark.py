"""Reproducible runtime benchmark for major algorithmic components."""
from __future__ import annotations
import random
import time
import csv
from pathlib import Path
from .algorithms import merge_sort_parcels, knapsack_01, dijkstra, nearest_neighbor_tsp


def timed(callable_obj, repeats=3):
    samples = []
    for _ in range(repeats):
        start = time.perf_counter()
        callable_obj()
        samples.append(time.perf_counter() - start)
    return min(samples)


def synthetic_parcels(n, seed=42):
    rng = random.Random(seed + n)
    return [{"id": f"P{i}", "priority": rng.randint(1, 5),
             "deadline_minutes": rng.randint(30, 600),
             "weight": rng.randint(1, 10), "value": rng.randint(10, 100),
             "destination": "D"} for i in range(n)]


def run_benchmarks(output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for n in (10, 25, 50, 100, 200):
        parcels = synthetic_parcels(n)
        sort_time = timed(lambda: merge_sort_parcels(parcels))
        # Keep W modest and fixed to make the DP experiment practical.
        knapsack_time = timed(lambda: knapsack_01(parcels, 100))
        rows.append({"input_size": n, "merge_sort_seconds": sort_time,
                     "knapsack_nW_seconds": knapsack_time})

    for v in (10, 25, 50, 100):
        graph = {f"N{i}": {} for i in range(v)}
        # Connected chain plus deterministic shortcuts; all weights nonnegative.
        for i in range(v - 1):
            a, b = f"N{i}", f"N{i+1}"
            graph[a][b] = graph[b][a] = 1 + (i % 7)
        for i in range(v):
            for j in range(i + 2, min(v, i + 6)):
                weight = 2 + ((i * 3 + j) % 11)
                graph[f"N{i}"][f"N{j}"] = weight
                graph[f"N{j}"][f"N{i}"] = weight
        dijkstra_time = timed(lambda: dijkstra(graph, "N0"))
        rows.append({"input_size": v, "merge_sort_seconds": "",
                     "knapsack_nW_seconds": "", "dijkstra_seconds": dijkstra_time})

    csv_path = output_dir / "benchmark_results.csv"
    fields = ["input_size", "merge_sort_seconds", "knapsack_nW_seconds", "dijkstra_seconds"]
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})

    try:
        import matplotlib.pyplot as plt
        sort_rows = [r for r in rows if r.get("merge_sort_seconds") != ""]
        dp_rows = sort_rows
        graph_rows = [r for r in rows if r.get("dijkstra_seconds") not in (None, "")]
        plt.figure()
        plt.plot([r["input_size"] for r in sort_rows],
                 [r["merge_sort_seconds"] for r in sort_rows], marker="o", label="Merge Sort")
        plt.xlabel("Number of parcels"); plt.ylabel("Runtime (seconds)")
        plt.title("Merge Sort Runtime"); plt.grid(True); plt.legend()
        plt.tight_layout(); plt.savefig(output_dir / "merge_sort_runtime.png", dpi=160); plt.close()

        plt.figure()
        plt.plot([r["input_size"] for r in dp_rows],
                 [r["knapsack_nW_seconds"] for r in dp_rows], marker="o", label="0/1 Knapsack (W=100)")
        plt.xlabel("Number of parcels"); plt.ylabel("Runtime (seconds)")
        plt.title("Knapsack DP Runtime"); plt.grid(True); plt.legend()
        plt.tight_layout(); plt.savefig(output_dir / "knapsack_runtime.png", dpi=160); plt.close()

        plt.figure()
        plt.plot([r["input_size"] for r in graph_rows],
                 [r["dijkstra_seconds"] for r in graph_rows], marker="o", label="Dijkstra")
        plt.xlabel("Number of graph vertices"); plt.ylabel("Runtime (seconds)")
        plt.title("Dijkstra Runtime"); plt.grid(True); plt.legend()
        plt.tight_layout(); plt.savefig(output_dir / "dijkstra_runtime.png", dpi=160); plt.close()
    except ImportError:
        (output_dir / "CHARTS_NOT_GENERATED.txt").write_text(
            "Install matplotlib with: python -m pip install matplotlib\n"
            "Then rerun: python -m courier_planner.main --benchmark\n", encoding="utf-8")
    return csv_path
