# Advent of Code 2025 - Day 4

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2025/day04/example.txt": [13, 43]}
    data_file = "2025/day04/data.txt"

    def parse_file(self, data):
        return [list(line) for line in data.split("\n")[:-1]]

    @classmethod
    def num_adj(cls, data, x, y):
        positions = [
            (0, 1),
            (0, -1),
            (1, 1),
            (1, -1),
            (1, 0),
            (-1, 1),
            (-1, -1),
            (-1, 0),
        ]
        num = 0
        for m_x, m_y in positions:
            new_x, new_y = x + m_x, y + m_y
            if 0 <= new_x < len(data) and 0 <= new_y < len(data[new_x]):
                if data[new_x][new_y] == "@":
                    num += 1
        return num

    def part_1_logic(self, data):
        accessible = 0
        for x in range(len(data)):
            for y in range(len(data[x])):
                if data[x][y] == "@" and self.num_adj(data, x, y) < 4:
                    accessible += 1
        return accessible

    def part_2_logic(self, data):
        removed = True
        removed_num = 0
        while removed:
            removed = False
            for x in range(len(data)):
                for y in range(len(data[x])):
                    if data[x][y] == "@" and self.num_adj(data, x, y) < 4:
                        removed = True
                        removed_num += 1
                        data[x][y] = "."

        return removed_num


Day()
