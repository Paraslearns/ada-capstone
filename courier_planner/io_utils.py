"""Input/output helpers."""
import json
from pathlib import Path


def load_dataset(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def save_json(data, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2)


def format_result(result):
    lines = []
    lines.append("=" * 68)
    lines.append("MINI-COURIER PLANNER | DELIVERY PLAN")
    lines.append("=" * 68)
    lines.append("\n1. PARCEL PRIORITIZATION (priority descending, deadline ascending)")
    for p in result["sorted_parcels"]:
        lines.append(f"  {p['id']}: priority={p['priority']}, deadline={p['deadline_minutes']} min, "
                     f"weight={p['weight']}, value={p['value']}")
    lines.append("\n2. OPTIMAL BOX FILLING (0/1 Knapsack)")
    lines.append(f"  Capacity: {result['capacity']} kg")
    lines.append("  Selected: " + (", ".join(p["id"] for p in result["selected_parcels"]) or "None"))
    lines.append(f"  Total weight: {result['total_weight']} kg")
    lines.append(f"  Total value: {result['packing_value']}")
    lines.append("\n3. DELIVERY TOUR (Nearest Neighbor over Dijkstra distances)")
    lines.append("  Route: " + " -> ".join(result["route"]))
    lines.append(f"  Total road distance: {result['route_distance']:.2f} km")
    for leg in result["legs"]:
        lines.append(f"  {leg['from']} -> {leg['to']}: {leg['distance']:.2f} km "
                     f"(roads: {' -> '.join(leg['path'])})")
    lines.append("\n4. ALGORITHM COMPLEXITIES")
    lines.append("  Merge Sort: O(n log n) time, O(n) auxiliary space")
    lines.append("  0/1 Knapsack: O(nW) time and O(nW) space")
    lines.append("  Dijkstra (heap): O((V+E) log V) per source")
    lines.append("  All-pairs via Dijkstra: O(V(V+E) log V)")
    lines.append("  Nearest Neighbor TSP: O(k^2) time, O(k) additional space")
    lines.append("=" * 68)
    return "\n".join(lines)
