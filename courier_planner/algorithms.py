"""Core algorithms used by Mini-Courier Planner.

All algorithms are implemented from scratch for learning and demonstration.
"""
from __future__ import annotations
import heapq
from typing import Dict, List, Tuple, Any


def merge_sort_parcels(parcels: List[dict]) -> List[dict]:
    """Return parcels sorted by priority (high first), then deadline (early first).

    Stable merge sort. Time: O(n log n); auxiliary space: O(n).
    """
    def key(p):
        return (-int(p["priority"]), int(p["deadline_minutes"]))

    def sort(items):
        if len(items) <= 1:
            return items[:]
        mid = len(items) // 2
        left, right = sort(items[:mid]), sort(items[mid:])
        merged, i, j = [], 0, 0
        while i < len(left) and j < len(right):
            if key(left[i]) <= key(right[j]):
                merged.append(left[i]); i += 1
            else:
                merged.append(right[j]); j += 1
        merged.extend(left[i:]); merged.extend(right[j:])
        return merged
    return sort(parcels)


def knapsack_01(parcels: List[dict], capacity: int) -> Tuple[List[dict], int, list]:
    """Choose maximum-value parcel subset under capacity using 0/1 DP.

    Returns (selected parcels in input order, total value, DP table).
    Time: O(nW); space: O(nW), where W is capacity.
    """
    if capacity < 0:
        raise ValueError("Capacity cannot be negative.")
    if any(int(p["weight"]) <= 0 for p in parcels):
        raise ValueError("Every parcel weight must be a positive integer.")
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i, parcel in enumerate(parcels, start=1):
        weight, value = int(parcel["weight"]), int(parcel["value"])
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if weight <= w:
                dp[i][w] = max(dp[i][w], value + dp[i - 1][w - weight])

    selected = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(parcels[i - 1])
            w -= int(parcels[i - 1]["weight"])
    selected.reverse()
    return selected, dp[n][capacity], dp


def dijkstra(graph: Dict[str, Dict[str, float]], source: str) -> Tuple[dict, dict]:
    """Single-source shortest paths for a graph with non-negative edge weights.

    Returns (distance, predecessor). Time: O((V+E) log V) with adjacency lists
    and a binary heap; space: O(V).
    """
    if source not in graph:
        raise KeyError(f"Unknown source node: {source}")
    for node, edges in graph.items():
        for neighbor, weight in edges.items():
            if neighbor not in graph:
                raise ValueError(f"Graph references missing node {neighbor!r}.")
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative edge weights.")
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[source] = 0
    heap = [(0, source)]
    while heap:
        current_distance, node = heapq.heappop(heap)
        if current_distance != distances[node]:
            continue
        for neighbor, weight in graph[node].items():
            candidate = current_distance + float(weight)
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                previous[neighbor] = node
                heapq.heappush(heap, (candidate, neighbor))
    return distances, previous


def reconstruct_path(previous: dict, target: str) -> List[str]:
    """Reconstruct a path from a Dijkstra predecessor map."""
    if target not in previous:
        raise KeyError(f"Unknown target node: {target}")
    path, current = [], target
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    return path


def all_pairs_shortest_paths(graph: dict) -> Tuple[dict, dict]:
    """Run Dijkstra from every node; returns distance and predecessor maps."""
    distances, predecessors = {}, {}
    for source in graph:
        distances[source], predecessors[source] = dijkstra(graph, source)
    return distances, predecessors


def nearest_neighbor_tsp(distance_matrix: dict, start: str) -> Tuple[List[str], float]:
    """Nearest-neighbor TSP heuristic, returning to start when possible.

    The tour includes start at both ends. Time: O(k^2) for k stops.
    This is an approximation/heuristic, not a guaranteed optimal TSP solver.
    """
    if start not in distance_matrix:
        raise KeyError(f"Unknown start node: {start}")
    unvisited = set(distance_matrix) - {start}
    route, total, current = [start], 0.0, start
    while unvisited:
        reachable = [(distance_matrix[current].get(node, float("inf")), node)
                     for node in unvisited]
        distance, next_node = min(reachable)
        if distance == float("inf"):
            raise ValueError(f"Some delivery points are unreachable from {current}.")
        total += distance
        route.append(next_node)
        unvisited.remove(next_node)
        current = next_node
    if len(route) > 1:
        return_distance = distance_matrix[current].get(start, float("inf"))
        if return_distance == float("inf"):
            raise ValueError("Cannot return to depot: route is disconnected.")
        total += return_distance
        route.append(start)
    return route, total
