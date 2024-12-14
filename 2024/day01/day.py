# Advent of Code 2024 - Day 1

import re
from collections import defaultdict

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2024/day01/example.txt": [11, 31]}
    data_file = "2024/day01/data.txt"

    def parse_file(self, data):
        left_list = []
        right_list = []
        data = data.split("\n")[:-1]
        for line in data:
            match = re.search(r"(\d+)\s+(\d+)", line)
            left_list.append(int(match.group(1)))
            right_list.append(int(match.group(2)))
        return left_list, right_list

    def part_1_logic(self, data):
        left_list, right_list = data
        left_list = sorted(left_list)
        right_list = sorted(right_list)

        diffs = []
        for i in range(len(left_list)):
            diffs.append(abs(left_list[i] - right_list[i]))

        return sum(diffs)

    def part_2_logic(self, data):
        left_list, right_list = data
        right_counts = defaultdict(int)
        for n in right_list:
            right_counts[n] += 1

        counts = 0
        for num in left_list:
            counts += num * right_counts[num]

        return counts


Day()
