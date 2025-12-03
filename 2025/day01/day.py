# Advent of Code 2025 - Day 1

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2025/day01/example.txt": [3, 6]}
    data_file = "2025/day01/data.txt"

    def parse_file(self, data):
        data = data.split("\n")[:-1]
        return [(d[0], int(d[1:])) for d in data]

    def part_1_logic(self, data):
        dial = 50
        zero_count = 0
        for direction, num in data:
            dial += num if direction == "R" else -num
            dial = dial % 100
            if dial == 0:
                zero_count += 1
        return zero_count

    def part_2_logic(self, data):
        dial = 50
        zero_count = 0
        for direction, num in data:
            new_dial = dial + num if direction == "R" else dial - num
            if int(abs(new_dial / 100)) > 0:
                zero_count += int(abs(new_dial / 100))
            if new_dial > 0 > dial or new_dial < 0 < dial or new_dial == 0:
                zero_count += 1
            dial = new_dial % 100
        return zero_count


Day()
