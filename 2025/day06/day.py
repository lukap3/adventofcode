# Advent of Code 2025 - Day 6

import math
import re

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2025/day06/example.txt": [4277556, 3263827]}
    data_file = "2025/day06/data.txt"

    def parse_file(self, data):
        data = data.split("\n")[:-1]
        parsed = [re.findall(r"\d+|\+|\*", line) for line in data]

        pivoted = [list(col) for col in zip(*parsed)]

        return pivoted, data

    def part_1_logic(self, data):
        data, _ = data
        total = 0
        for column in data:
            op = column[-1]
            nums = [int(num) for num in column[:-1]]
            total += math.prod(nums) if op == "*" else sum(nums)
        return total

    def part_2_logic(self, data):
        data, raw_data = data

        max_len = len(max(raw_data, key=len))
        for i in range(len(raw_data)):
            raw_data[i] += " " * (max_len + 1 - len(raw_data[i]))
        ops = [line[-1] for line in data]
        pivoted = [list(col) for col in zip(*raw_data[:-1])]

        op_idx = 0
        total = 0
        buffer = []
        for column in pivoted:
            op = ops[op_idx]
            if len(set(column)) == 1 and " " in column:
                total += sum(buffer) if op == "+" else math.prod(buffer)
                buffer = []
                op_idx += 1
            else:
                buffer.append(int("".join(column)))

        return total


Day()
