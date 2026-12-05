import unittest
from courier_planner.algorithms import (
    merge_sort_parcels, knapsack_01, dijkstra, reconstruct_path,
    nearest_neighbor_tsp
)
from courier_planner.io_utils import load_dataset
from courier_planner.planner import plan_delivery
from pathlib import Path


class TestAlgorithms(unittest.TestCase):
    def test_merge_sort_order(self):
        items = [
            {"id":"x","priority":2,"deadline_minutes":20},
            {"id":"y","priority":5,"deadline_minutes":40},
            {"id":"z","priority":5,"deadline_minutes":10},
        ]
        self.assertEqual([x["id"] for x in merge_sort_parcels(items)], ["z","y","x"])

    def test_knapsack_optimum(self):
        items = [
            {"id":"a","weight":2,"value":3},
            {"id":"b","weight":3,"value":4},
            {"id":"c","weight":4,"value":5},
        ]
        chosen, value, table = knapsack_01(items, 5)
        self.assertEqual(value, 7)
        self.assertEqual({x["id"] for x in chosen}, {"a","b"})

    def test_dijkstra_and_path(self):
        graph = {"S":{"A":2,"B":7},"A":{"S":2,"B":1},"B":{"S":7,"A":1}}
        dist, prev = dijkstra(graph, "S")
        self.assertEqual(dist["B"], 3)
        self.assertEqual(reconstruct_path(prev, "B"), ["S","A","B"])

    def test_dijkstra_rejects_negative(self):
        with self.assertRaises(ValueError):
            dijkstra({"A":{"B":-1},"B":{"A":-1}}, "A")

    def test_nearest_neighbor_tour(self):
        matrix = {"H":{"A":2,"B":5},"A":{"H":2,"B":3},"B":{"H":5,"A":3}}
        route, distance = nearest_neighbor_tsp(matrix, "H")
        self.assertEqual(route, ["H","A","B","H"])
        self.assertEqual(distance, 10)

    def test_integrated_sample(self):
        root = Path(__file__).resolve().parents[1]
        data = load_dataset(root / "data" / "sample_dataset.json")
        result = plan_delivery(data)
        self.assertLessEqual(result["total_weight"], result["capacity"])
        self.assertEqual(result["route"][0], data["depot"])
        self.assertEqual(result["route"][-1], data["depot"])
        self.assertGreaterEqual(result["route_distance"], 0)


if __name__ == "__main__":
    unittest.main()
