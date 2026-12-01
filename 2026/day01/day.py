# Advent of Code 2026 - Day 1

from collections import defaultdict
from math import prod

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2026/day01/example.txt": [186276, 193050]}
    data_file = "2026/day01/data.txt"

    def parse_file(self, data):
        nums = data.split("\n")[:-1]
        counts = defaultdict(int)
        for n in nums:
            counts[int(n)] += 1
        return list(dict(sorted(counts.items(), key=lambda item: item[1])).keys())

    def part_1_logic(self, data):
        return prod([n for n in data[-3:]])

    def part_2_logic(self, data):
        return prod([n for n in data[:3]])


Day()
