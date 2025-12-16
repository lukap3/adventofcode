# Advent of Code 2025 - Day 2

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2025/day02/example.txt": [1227775554, 4174379265]}
    data_file = "2025/day02/data.txt"

    def parse_file(self, data):
        data = data.split("\n")[0].split(",")
        ids = []
        for d in data:
            id1, id2 = d.split("-")
            ids.append((id1, id2))
        return ids

    @classmethod
    def find_lowest_div_length(cls, rng_start, rng_end, div=2):
        for n in range(rng_start, rng_end + 1):
            if len(str(n)) % div == 0:
                return n
        return None

    @classmethod
    def get_invalids(cls, rng_start, rng_end, part, div=2):
        invalids = []
        curs = int(len(str(part)) / div)
        candidate = str(part)[0:curs]
        while int(candidate * div) <= int(rng_end):
            if int(candidate * div) >= int(rng_start):
                invalids.append(candidate * div)
            candidate = str(int(candidate) + 1)
        return invalids

    def part_1_logic(self, data):
        invalids = []
        for rng_start, rng_end in data:
            low = self.find_lowest_div_length(int(rng_start), int(rng_end))
            if low is not None:
                invalids += self.get_invalids(rng_start, rng_end, low)
        return sum([int(i) for i in invalids])

    def part_2_logic(self, data):
        invalids = []
        for rng_start, rng_end in data:
            for div in range(2, len(rng_end) + 1):
                low = self.find_lowest_div_length(int(rng_start), int(rng_end), div=div)
                if low is not None:
                    invalids += self.get_invalids(rng_start, rng_end, low, div)
        return sum(set([int(i) for i in invalids]))


Day()
