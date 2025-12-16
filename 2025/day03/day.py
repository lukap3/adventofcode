# Advent of Code 2025 - Day 3

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2025/day03/example.txt": [357, 3121910778619]}
    data_file = "2025/day03/data.txt"

    def parse_file(self, data):
        lines = data.split("\n")[:-1]
        banks = []
        for line in lines:
            banks.append([int(n) for n in line])
        return banks

    @classmethod
    def find_maxes(cls, bank, length=2):
        last_idx = -1
        maxes = []
        for i in range(0, length):
            offset = length - 1 - i
            available_bank = (
                bank[last_idx + 1 :] if offset == 0 else bank[last_idx + 1 : -offset]
            )
            sorted_bank = sorted(available_bank, reverse=True)
            picked = sorted_bank[0]
            last_idx = available_bank.index(picked) + last_idx + 1
            maxes.append(picked)
        return maxes

    def part_1_logic(self, data):
        jolt = 0
        for bank in data:
            maxes = self.find_maxes(bank, length=2)
            max_bank = "".join([str(n) for n in maxes])
            jolt += int(max_bank)
        return jolt

    def part_2_logic(self, data):
        jolt = 0
        for bank in data:
            maxes = self.find_maxes(bank, length=12)
            max_bank = "".join([str(n) for n in maxes])
            jolt += int(max_bank)
        return jolt


Day()
