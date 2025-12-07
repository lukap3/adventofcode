# Advent of Code 2025 - Day 7

from collections import defaultdict

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2025/day07/example.txt": [21, 40]}
    data_file = "2025/day07/data.txt"

    def parse_file(self, data):
        return data.split("\n")[:-1]

    def part_1_logic(self, data):
        beam = (0, data[0].index("S"))
        beams = {beam}
        splits = 0
        for i, row in enumerate(data):
            if i == 0:
                continue
            for j, char in enumerate(row):
                if char == "^" and (i - 1, j) in beams:
                    splits += 1
                    beams.add((i, j + 1))
                    beams.add((i, j - 1))
                elif (i - 1, j) in beams:
                    beams.add((i, j))
        return splits

    def part_2_logic(self, data):
        beam = (0, data[0].index("S"))
        beams = defaultdict(int)
        beams[beam] = 1
        for i, row in enumerate(data):
            if i == 0:
                continue
            for j, char in enumerate(row):
                if char == "^" and (i - 1, j) in beams:
                    beams[(i, j + 1)] += beams[(i - 1, j)]
                    beams[(i, j - 1)] += beams[(i - 1, j)]
                elif (i - 1, j) in beams:
                    beams[(i, j)] += beams[(i - 1, j)]

        last_i = len(data) - 1
        return sum(beams[(last_i, j)] for j in range(len(data[0])))


Day()
