# Advent of Code 2026 - Day 4

from advent_of_py import AdventDay
from sympy import false


class Day(AdventDay):
    test_files = {
        "2026/day04/example1.txt": [16, 29],
        "2026/day04/example2.txt": [31, 16],
    }
    data_file = "2026/day04/data.txt"

    def parse_file(self, data):
        return data.split("\n")[:-1]

    @classmethod
    def split_barcode(cls, lst, seq_size):
        chunks = []
        for i in range(0, len(lst), seq_size):
            chunks.append(lst[i : i + seq_size])
        return chunks

    @classmethod
    def sequences_eq(cls, chunks):
        for i in range(0, len(chunks) - 1):
            c1 = chunks[i]
            for c2 in chunks[i + 1 :]:
                for i, char in enumerate(c2[: len(c1)]):
                    if not (char == "?" or c1[i] == "?" or char == c1[i]):
                        return False
        return True

    @classmethod
    def find_shortest_sequence(cls, barcode):
        for seq_size in range(1, len(barcode)):
            sequences = cls.split_barcode(barcode, seq_size)
            if cls.sequences_eq(sequences):
                return sequences[0]
        return barcode

    def part_1_logic(self, barcodes):
        count = 0
        for barcode in barcodes:
            instruction = self.find_shortest_sequence(barcode)
            count += len(instruction)
        return count

    def part_2_logic(self, data):
        barcode = "".join(data)
        return len(self.find_shortest_sequence(barcode))


Day()
