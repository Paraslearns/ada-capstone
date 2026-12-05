# Dataset format

`sample_dataset.json` is the default reproducible input.

- `depot`: graph node where the vehicle starts and finishes.
- `capacity`: maximum combined parcel weight for one trip (kg).
- `parcels`: each item has a unique `id`, `destination`, integer `priority` (1–5),
  `deadline_minutes`, positive integer `weight`, and non-negative `value`.
- `graph`: weighted adjacency-list dictionary. Edge weights are non-negative road
  distances in kilometres. For a two-way road, include both directions.

The planner validates parcel destinations and graph consistency. Dijkstra rejects
negative edges. Parcel destinations may repeat; the route visits each selected
destination once.
