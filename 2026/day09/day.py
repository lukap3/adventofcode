# Advent of Code 2026 - Day 9
import sys

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2026/day09/example.txt": [1853455, 2663193]}
    data_file = "2026/day09/data.txt"

    print_times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

    connections = {
        "|": ((-1, 0), (1, 0)),
        "-": ((0, -1), (0, 1)),
        "F": ((1, 0), (0, 1)),
        "7": ((1, 0), (0, -1)),
        "L": ((-1, 0), (0, 1)),
        "J": ((-1, 0), (0, -1)),
    }

    options = {"|", "-", "F", "7", "L", "J"}
    rules = {
        (-1, 0): {
            "|": {"|", "L", "J"},
            "-": {"-", "F", "7"},
            "F": {"|", "L", "J"},
            "7": {"|", "L", "J"},
            "L": {"-", "F", "7"},
            "J": {"-", "F", "7"},
            "#": {"-", "F", "7"},
        },
        (1, 0): {
            "|": {"|", "F", "7"},
            "-": {"-", "L", "J"},
            "F": {"-", "L", "J"},
            "7": {"-", "L", "J"},
            "L": {"|", "F", "7"},
            "J": {"|", "F", "7"},
            "#": {"-", "L", "J"},
        },
        (0, -1): {
            "|": {"|", "F", "L"},
            "-": {"-", "7", "J"},
            "F": {"-", "7", "J"},
            "7": {"|", "F", "L"},
            "L": {"-", "7", "J"},
            "J": {"|", "F", "L"},
            "#": {"|", "F", "L"},
        },
        (0, 1): {
            "|": {"|", "7", "J"},
            "-": {"-", "F", "L"},
            "F": {"|", "7", "J"},
            "7": {"-", "F", "L"},
            "L": {"|", "7", "J"},
            "J": {"-", "F", "L"},
            "#": {"|", "7", "J"},
        },
    }

    def parse_file(self, data):
        data = data.split("\n")[:-1]
        return [list(line) for line in data]

    @staticmethod
    def print_grid(grid):
        for line in grid:
            print("".join(line))

    @classmethod
    def deduce(cls, grid, x, y):
        possibles = set(cls.options)
        for (dy, dx), rule in cls.rules.items():
            ny, nx = y + dy, x + dx
            if 0 <= ny < len(grid) and 0 <= nx < len(grid[ny]):
                neighbor = grid[ny][nx]
            else:
                neighbor = "#"
            if neighbor in rule:
                possibles &= rule[neighbor]
        return possibles

    @classmethod
    def deduce_all(cls, grid):
        found = True
        while found:
            found = False
            for y, line in enumerate(grid):
                for x, tile in enumerate(line):
                    if tile == ".":
                        possibles = cls.deduce(grid, x, y)
                        if not possibles:
                            return None
                        if len(possibles) == 1:
                            grid[y][x] = possibles.pop()
                            found = True
        return grid

    @classmethod
    def find_loop(cls, grid, x, y):
        visited = [(x, y)]
        seen = {(x, y)}
        while True:
            neighbours = cls.neighbours(grid, *visited[-1])
            if neighbours is None:
                return None
            unvisited = [n for n in neighbours if n not in seen]
            if not unvisited:
                return visited
            visited.append(unvisited[0])
            seen.add(unvisited[0])

    @classmethod
    def neighbours(cls, grid, x, y):
        tile = grid[y][x]
        if tile not in cls.connections:
            return None
        result = []
        for dy, dx in cls.connections[tile]:
            nx, ny = x + dx, y + dy
            if not (0 <= ny < len(grid) and 0 <= nx < len(grid[ny])):
                return None
            neighbour = grid[ny][nx]
            if (
                neighbour not in cls.connections
                or (-dy, -dx) not in cls.connections[neighbour]
            ):
                return None
            result.append((nx, ny))
        return result

    @classmethod
    def calc_cost(cls, grid):
        cost = 0
        for y, line in enumerate(grid):
            for x, tile in enumerate(line):
                tile = grid[y][x]
                if tile in cls.print_times:
                    cost += cls.print_times[tile] * (1 + y + 1000 * x)
        return cost

    @classmethod
    def solve(cls, grid, dots, total, depth=0):
        # Every dot is filled but no full loop closed along the way, so this branch is wrong.
        if depth == len(dots):
            return None

        x, y = dots[depth]

        possibles = cls.deduce(grid, x, y)
        for possible in possibles:
            grid[y][x] = possible

            loop = cls.find_loop(grid, x, y)
            if loop is None:
                result = cls.solve(grid, dots, total, depth + 1)
                if result is not None:
                    return result
            elif len(loop) == total:
                return grid
            grid[y][x] = "."
        return None

    def part_1_logic(self, grid):
        grid = self.deduce_all(grid)
        return self.calc_cost(grid)

    def part_2_logic(self, grid):
        grid = self.deduce_all(grid)
        dots = [
            (x, y)
            for y, line in enumerate(grid)
            for x, tile in enumerate(line)
            if tile == "."
        ]

        sys.setrecursionlimit(len(dots) + 1000)
        total = sum(tile != "#" for line in grid for tile in line)
        solved = self.solve(grid, dots, total)
        return self.calc_cost(solved)


Day()
