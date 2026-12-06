# Advent of Code 2026 - Day 6

from collections import Counter, defaultdict

import networkx as nx
from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2026/day06/example.txt": ["6", (12, 22)]}
    data_file = "2026/day06/data.txt"

    def parse_file(self, data):
        data = data.split("\n")[:-1]
        light_map = defaultdict(list)
        for line in data:
            light_id, connections = line.split("-")
            connections = connections.split(",")
            for connection in connections:
                light_map[light_id].append(connection)
                light_map[connection].append(light_id)
        return light_map

    @staticmethod
    def diamond(x, y, distance):
        points = set()
        for dx in range(-distance, distance + 1):
            dy = distance - abs(dx)
            points.add((x + dx, y + dy))
            points.add((x + dx, y - dy))
        return points

    @classmethod
    def find_possible_positions(cls, graph, light, known_coordinates):
        distances = nx.single_source_shortest_path_length(graph, light)
        counts = Counter()
        for known, (x, y) in known_coordinates.items():
            counts.update(cls.diamond(x, y, distances[known]))
        return [
            point for point, count in counts.items() if count == len(known_coordinates)
        ]

    def part_1_logic(self, light_map):
        return nx.center(nx.Graph(light_map))[0]

    def part_2_logic(self, light_map):
        known_coordinates = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
        target = "7"
        if len(light_map) > 9:
            known_coordinates = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
            target = "2026"

        graph = nx.Graph(light_map)
        lights = iter(light_map)
        while (
            len(
                candidates := self.find_possible_positions(
                    graph, target, known_coordinates
                )
            )
            > 1
        ):
            light = next(lights)
            if light in known_coordinates:
                continue
            possible = self.find_possible_positions(graph, light, known_coordinates)
            if len(possible) == 1:
                known_coordinates[light] = possible[0]

        if len(candidates) != 1:
            raise ValueError(
                f"Expected exactly one spot for {target}, found {len(candidates)}: {candidates}"
            )
        return candidates[0]


Day()
