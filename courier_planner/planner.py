"""Integrated courier planning workflow."""
from __future__ import annotations
from .algorithms import (
    merge_sort_parcels, knapsack_01, all_pairs_shortest_paths,
    nearest_neighbor_tsp, reconstruct_path
)


def validate_dataset(data: dict) -> None:
    required = {"depot", "capacity", "parcels", "graph"}
    missing = required - set(data)
    if missing:
        raise ValueError(f"Dataset is missing keys: {sorted(missing)}")
    graph = data["graph"]
    if data["depot"] not in graph:
        raise ValueError("Depot must be a node in the graph.")
    parcel_ids = set()
    for parcel in data["parcels"]:
        for field in ("id", "destination", "priority", "deadline_minutes",
                      "weight", "value"):
            if field not in parcel:
                raise ValueError(f"Parcel is missing field {field!r}.")
        if parcel["id"] in parcel_ids:
            raise ValueError(f"Duplicate parcel id: {parcel['id']}")
        parcel_ids.add(parcel["id"])
        if parcel["destination"] not in graph:
            raise ValueError(f"Unknown destination {parcel['destination']!r}.")
        if int(parcel["priority"]) < 1 or int(parcel["priority"]) > 5:
            raise ValueError("Parcel priority must be between 1 and 5.")
        if int(parcel["deadline_minutes"]) < 0 or int(parcel["value"]) < 0:
            raise ValueError("Deadline and value must be non-negative.")
    # Algorithm validates edge references and non-negative distances.


def plan_delivery(data: dict) -> dict:
    """Sort, pack, compute shortest paths, then approximate a delivery tour."""
    validate_dataset(data)
    sorted_parcels = merge_sort_parcels(data["parcels"])
    selected, packing_value, dp_table = knapsack_01(sorted_parcels, int(data["capacity"]))

    shortest, predecessors = all_pairs_shortest_paths(data["graph"])
    stops = {data["depot"]}
    stops.update(parcel["destination"] for parcel in selected)
    matrix = {node: {other: shortest[node][other] for other in stops} for node in stops}
    route, route_distance = nearest_neighbor_tsp(matrix, data["depot"])

    detailed_legs = []
    for source, target in zip(route, route[1:]):
        path = reconstruct_path(predecessors[source], target)
        detailed_legs.append({
            "from": source, "to": target, "distance": shortest[source][target],
            "path": path
        })

    return {
        "sorted_parcels": sorted_parcels,
        "selected_parcels": selected,
        "total_weight": sum(int(p["weight"]) for p in selected),
        "capacity": int(data["capacity"]),
        "packing_value": packing_value,
        "dp_table": dp_table,
        "route": route,
        "route_distance": route_distance,
        "legs": detailed_legs,
        "shortest_paths": shortest,
    }
