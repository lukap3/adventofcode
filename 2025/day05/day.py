# Advent of Code 2025 - Day 5

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2025/day05/example.txt": [3, 14]}
    data_file = "2025/day05/data.txt"

    def parse_file(self, data):
        lines = data.strip().split("\n")
        ranges, ingredients = [], []

        i = 0
        while i < len(lines) and lines[i].strip():
            start, end = map(int, lines[i].split("-"))
            ranges.append((start, end))
            i += 1

        ingredients = [int(line) for line in lines[i:] if line.strip()]
        return ranges, ingredients

    def part_1_logic(self, data):
        num_fresh = 0
        ranges, ingredients = data
        for ing in ingredients:
            for from_rng, to_rng in ranges:
                if from_rng <= ing <= to_rng:
                    num_fresh += 1
                    break
        return num_fresh

    def part_2_logic(self, data):
        def merge_ranges(rng_1, rng_2):
            left = min(rng_1[0], rng_2[0])
            right = max(rng_1[1], rng_2[1])
            return (
                (left, right)
                if max(rng_1[0], rng_2[0]) <= min(rng_1[1], rng_2[1])
                else None
            )

        ranges, _ = data
        merge_found = True
        while merge_found:
            merge_found = False
            for i in range(len(ranges) - 1):
                rng = ranges[i]
                for j in range(i + 1, len(ranges)):
                    other_rng = ranges[j]
                    merged = merge_ranges(rng, other_rng)
                    if merged is not None:
                        ranges.pop(j)
                        ranges[i] = merged
                        merge_found = True
                        break
                if merge_found:
                    break

        return sum([rng[1] - rng[0] + 1 for rng in ranges])


Day()
