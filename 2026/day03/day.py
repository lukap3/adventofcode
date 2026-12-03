# Advent of Code 2026 - Day 3

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2026/day03/example.txt": [5, 6]}
    data_file = "2026/day03/data.txt"

    def parse_file(self, data):
        grid = data.split("\n")[:-1]
        trees = set()
        for y, line in enumerate(grid):
            for x, c in enumerate(line):
                if c == "#":
                    trees.add((x, y))
        return grid, trees

    @staticmethod
    def count_squares(trees, size):
        count = 0
        for x, y in trees:
            cx, cy = (x + 1, y + 1)
            while cx <= size:
                if (cx, cy) in trees and (x, cy) in trees and (cx, y) in trees:
                    count += 1
                cx, cy = (cx + 1, cy + 1)
        return count

    @staticmethod
    def count_all_squares(trees):
        count = 0
        for x, y in trees:
            candidates = {(cx, cy) for cx, cy in trees if cx > x and cy >= y}
            for cx, cy in candidates:
                dx, dy = cx - x, cy - y
                if (x - dy, y + dx) in trees and (cx - dy, cy + dx) in trees:
                    count += 1
        return count

    def part_1_logic(self, data):
        grid, trees = data
        return self.count_squares(trees, len(grid))

    def part_2_logic(self, data):
        _, trees = data
        return self.count_all_squares(trees)


Day()
