# Advent of Code 2024 - Day 3

import re

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {
        "2024/day03/example.txt": [161, 161],
        "2024/day03/example2.txt": [161, 48],
    }
    data_file = "2024/day03/data.txt"

    def parse_file(self, data):
        return data.split("\n")[:-1]

    def part_1_logic(self, data):
        count = 0
        for line in data:
            ops = re.findall(r"mul\(\d+,\d+\)", line)
            for mul in ops:
                nums = re.search(r"mul\((\d+),(\d+)\)", mul).groups()
                count += int(nums[0]) * int(nums[1])
        return count

    def part_2_logic(self, data):
        count = 0
        do = True
        for line in data:
            ops = re.findall(r"mul\(\d+,\d+\)|do\(\)|don't\(\)", line)
            for op in ops:
                if op == "do()":
                    do = True
                elif op == "don't()":
                    do = False
                elif do:
                    nums = re.search(r"mul\((\d+),(\d+)\)", op).groups()
                    count += int(nums[0]) * int(nums[1])
        return count


Day()
