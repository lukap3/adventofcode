# Advent of Code 2024 - Day 4

from collections import defaultdict

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2024/day04/example.txt": [18, 9]}
    data_file = "2024/day04/data.txt"

    def parse_file(self, data):
        return [list(line) for line in data.split("\n")[:-1]]

    @classmethod
    def find_xmas(cls, data, pos):
        directions = [
            (1, 0),
            (1, 1),
            (1, -1),
            (-1, 0),
            (-1, 1),
            (-1, -1),
            (0, 1),
            (0, -1),
        ]
        count = 0
        x, y = pos
        for direction in directions:
            p_word = ""
            x_d, y_d = direction
            for i in range(4):
                n_x, n_y = x + (x_d * i), y + (y_d * i)
                if len(data[0]) > n_x >= 0 and len(data) > n_y >= 0:
                    p_word += data[y + (y_d * i)][x + (x_d * i)]
            if p_word == "XMAS":
                count += 1
        return count

    @classmethod
    def find_crossmas(cls, data, pos):
        neighbours = [(-1, -1), (1, 1), (1, -1), (-1, 1)]
        chars = defaultdict(list)
        x, y = pos
        for neighbour in neighbours:
            n_x, n_y = x + neighbour[0], y + neighbour[1]
            if len(data[0]) > n_x >= 0 and len(data) > n_y >= 0:
                chars[data[n_y][n_x]].append((n_y, n_x))
        # there should be two M and two S characters
        if len(chars["M"]) == 2 and len(chars["S"]) == 2:
            # there Ms should not be on the same axis (should share x or y position)
            if (
                chars["M"][0][0] == chars["M"][1][0]
                or chars["M"][0][1] == chars["M"][1][1]
            ):
                return True
        return False

    def part_1_logic(self, data):
        count = 0
        for y, line in enumerate(data):
            for x, char in enumerate(line):
                if char == "X":
                    count += self.find_xmas(data, (x, y))
        return count

    def part_2_logic(self, data):
        count = 0
        for y, line in enumerate(data):
            for x, char in enumerate(line):
                if char == "A":
                    if self.find_crossmas(data, (x, y)):
                        count += 1
        return count


Day()
