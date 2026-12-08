# Advent of Code 2026 - Day 8

from math import isqrt

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2026/day08/example.txt": ["dceacbed", "edebcaac"]}
    data_file = "2026/day08/data.txt"

    def parse_file(self, data):
        data = data.split("\n")[:-1]
        seed = data[0].split(" ")[1]
        start = int(data[1].split(" ")[2])
        length = int(data[2].split(" ")[2])
        return seed, start, length

    def part_1_logic(self, data):
        seed, start, length = data
        idx = 0
        l = 1
        while len(seed) < start + length:
            seed += seed[idx : idx + l][::-1]
            idx += 1
            l += 1
        return seed[start - 1 : start + length - 1]

    @staticmethod
    def indexes_for_step(step, seed_len):
        first = seed_len + (step - 1) * step // 2
        return first, first + step

    @classmethod
    def step_for_index(cls, index, seed_len):
        step = isqrt(2 * (index - seed_len))
        while cls.indexes_for_step(step, seed_len)[0] > index:
            step -= 1
        while cls.indexes_for_step(step, seed_len)[1] <= index:
            step += 1
        return step

    @classmethod
    def index_to_seed(cls, index, seed):
        if index < len(seed):
            return seed[index]
        step = cls.step_for_index(index, len(seed))
        j = index - cls.indexes_for_step(step, len(seed))[0]
        source = (step - 1) + (step - 1 - j)
        return cls.index_to_seed(source, seed)

    def part_2_logic(self, data):
        seed, start, length = data
        start = 100000000000000 + start

        indexes = [i for i in range(start - 1, start + length - 1)]
        password = ""
        for index in indexes:
            password += self.index_to_seed(index, seed)
        return password


Day()
