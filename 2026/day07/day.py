# Advent of Code 2026 - Day 7

import re

import sympy as sp
from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2026/day07/example.txt": [(10185, 13797), None]}
    data_file = "2026/day07/data.txt"

    def parse_file(self, data):
        syms = {}
        all_syms = []

        def extract(var):
            if var not in syms:
                syms[var] = sp.symbols(f"{var}_x {var}_y")
                all_syms.extend(syms[var])
            return syms[var]

        eqs = []
        for line in data.splitlines():
            if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
                name, px, py = m.groups()
                x, y = extract(name)
                eqs += [sp.Eq(x, int(px)), sp.Eq(y, int(py))]
            elif m := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
                name, dx, dy, other = m.groups()
                (x, y), (ox, oy) = extract(name), extract(other)
                eqs += [sp.Eq(x, ox + int(dx)), sp.Eq(y, oy + int(dy))]
            elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
                name, a, b = m.groups()
                (x, y), (ax, ay), (bx, by) = extract(name), extract(a), extract(b)
                eqs += [sp.Eq(2 * x, ax + bx), sp.Eq(2 * y, ay + by)]
            else:
                raise ValueError(f"Unknown instruction: {line}")

        return eqs, syms, all_syms

    def part_1_logic(self, data):
        eqs, syms, all_syms = data
        (solution,) = sp.linsolve(eqs, all_syms)
        values = dict(zip(all_syms, solution))

        sx, sy = syms["SHOVEL"]
        return int(values[sx]), int(values[sy])

    def part_2_logic(self, data):
        eqs, syms, all_syms = data
        (solution,) = sp.linsolve(eqs, all_syms)
        values = dict(zip(all_syms, solution))

        if "X" not in syms:
            return None
        sx, sy = syms["X"]
        return int(values[sx]), int(values[sy])


Day()
