# Advent of Code 2024 - Day 8

from collections import defaultdict

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2024/day08/example.txt": [14, 34]}
    data_file = "2024/day08/data.txt"

    def parse_file(self, data):
        return [list(line) for line in data.split("\n")[:-1]]

    @classmethod
    def get_antennas(cls, data):
        antennas = defaultdict(list)
        for x in range(len(data)):
            for y in range(len(data[x])):
                if data[x][y] != ".":
                    antennas[data[x][y]].append((x, y))
        return antennas

    @classmethod
    def in_bounds(cls, data, loc):
        x, y = loc
        return 0 <= y < len(data) and 0 <= x < len(data[0])

    @classmethod
    def get_antinodes(cls, a, b, data):
        diff_x = a[0] - b[0]
        diff_y = a[1] - b[1]
        antinodes = []
        antinode_a = (a[0] + diff_x, a[1] + diff_y)
        antinodes.append(antinode_a) if cls.in_bounds(data, antinode_a) else None
        antinode_b = (b[0] - diff_x, b[1] - diff_y)
        antinodes.append(antinode_b) if cls.in_bounds(data, antinode_b) else None
        return antinodes

    @classmethod
    def get_antinodes_all(cls, a, b, data):
        diff_x = a[0] - b[0]
        diff_y = a[1] - b[1]
        antinodes = [a, b]

        in_bounds = True
        while in_bounds:
            new_a = (a[0] + diff_x, a[1] + diff_y)
            in_bounds = cls.in_bounds(data, new_a)
            antinodes.append(new_a) if in_bounds else None
            a = new_a

        in_bounds = True
        while in_bounds:
            new_b = (b[0] - diff_x, b[1] - diff_y)
            in_bounds = cls.in_bounds(data, new_b)
            antinodes.append(new_b) if in_bounds else None
            b = new_b

        return antinodes

    def part_1_logic(self, data):
        antennas = self.get_antennas(data)
        all_antinodes = set()
        for _, locations in antennas.items():
            for i in range(0, len(locations) - 1):
                for j in range(i + 1, len(locations)):
                    antinodes = self.get_antinodes(locations[i], locations[j], data)
                    for antinode in antinodes:
                        all_antinodes.add(antinode)
        return len(all_antinodes)

    def part_2_logic(self, data):
        antennas = self.get_antennas(data)
        all_antinodes = set()
        for _, locations in antennas.items():
            for i in range(0, len(locations) - 1):
                for j in range(i + 1, len(locations)):
                    antinodes = self.get_antinodes_all(locations[i], locations[j], data)
                    for antinode in antinodes:
                        all_antinodes.add(antinode)
        return len(all_antinodes)


Day()
