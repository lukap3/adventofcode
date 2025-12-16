# Advent of Code 2025 - Day 8

import math

from advent_of_py import AdventDay


class Box:

    def __init__(self, idd, x, y, z):
        self.idd = idd
        self.x = x
        self.y = y
        self.z = z
        self.distances = {}
        self.connected = set()

    def to_str(self):
        return f"{self.x}, {self.y}, {self.z}"

    def connect(self, box):
        self.connected.add(box)
        box.connected.add(self)

    def get_circuit(self, visited=None):
        if visited is None:
            visited = set()
        circuit = []
        if self.idd not in visited:
            visited.add(self.idd)
            circuit.append(self)
            for box in self.connected:
                if box.idd not in visited:
                    circuit.extend(box.get_circuit(visited))
        return circuit

    def get_distances(self, boxes):
        distances = {}
        for _, box in boxes.items():
            if box != self:
                distance = self.get_distance(box)
                distances[box.idd] = distance
        return distances

    def get_distance(self, box):
        dx = self.x - box.x
        dy = self.y - box.y
        dz = self.z - box.z
        return math.sqrt(dx**2 + dy**2 + dz**2)


class Day(AdventDay):
    test_files = {"2025/day08/example.txt": [40, 25272]}
    data_file = "2025/day08/data.txt"

    def parse_file(self, data):
        data = data.split("\n")[:-1]
        boxes = []
        for line in data:
            line = line.split(",")
            line = [int(n) for n in line]
            boxes.append(line)
        return boxes

    def part_1_logic(self, data):
        boxes = {}
        all_distances = []
        for i, (x, y, z) in enumerate(data):
            boxes[i] = Box(i, x, y, z)
        for box_id, box in boxes.items():
            box_distances = box.get_distances(boxes)
            for d_id, distance in box_distances.items():
                if box.idd < d_id:
                    all_distances.append((distance, box.idd, d_id))

        num_connections = 10 if len(data) <= 20 else 1000

        all_distances.sort()
        for _, a, b in all_distances[:num_connections]:
            box_a = boxes[a]
            box_b = boxes[b]
            box_a.connect(box_b)

        circuits = []
        all_visited = []
        for _, box in boxes.items():
            if box not in all_visited:
                circuit = box.get_circuit()
                all_visited += circuit
                circuits.append(circuit)

        circuit_sizes = []
        for circuit in circuits:
            circuit_sizes.append(len(circuit))
        res = 1
        for circuit_size in sorted(circuit_sizes, reverse=True)[:3]:
            res *= circuit_size

        return res

    def part_2_logic(self, data):
        boxes = {}
        all_distances = []
        for i, (x, y, z) in enumerate(data):
            boxes[i] = Box(i, x, y, z)
        for box_id, box in boxes.items():
            box_distances = box.get_distances(boxes)
            for d_id, distance in box_distances.items():
                if box.idd < d_id:
                    all_distances.append((distance, box.idd, d_id))

        all_distances.sort()
        for _, a, b in all_distances:
            box_a = boxes[a]
            box_b = boxes[b]
            box_a.connect(box_b)
            if len(boxes[0].get_circuit()) == len(boxes):
                return box_a.x * box_b.x


Day()
