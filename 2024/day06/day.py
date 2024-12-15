# Advent of Code 2024 - Day 6

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2024/day06/example.txt": [41, 6]}
    data_file = "2024/day06/data.txt"

    def parse_file(self, data):
        grid = data.split("\n")[:-1]
        for i, line in enumerate(grid):
            grid[i] = list(line)

        guard_position = None
        for y, line in enumerate(grid):
            for x, pos in enumerate(line):
                if pos not in ("#", "."):
                    guard_position = (x, y)

        return grid, guard_position

    @classmethod
    def move(cls, grid, guard_position, direction_idx):
        directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]
        direction = directions[direction_idx]
        next_x, next_y = (
            guard_position[0] + direction[0],
            guard_position[1] + direction[1],
        )
        if 0 <= next_x < len(grid[0]) and 0 <= next_y < len(grid):
            if grid[next_y][next_x] == "#":
                direction_idx = (direction_idx + 1) % 4
            else:
                guard_position = (next_x, next_y)
        else:
            return guard_position, direction_idx, False
        return guard_position, direction_idx, True

    @classmethod
    def run_guard(cls, grid, guard_position):
        direction_idx = 0
        path = set()
        valid = True
        while valid:
            if (guard_position, direction_idx) in path:
                return path, True
            path.add((guard_position, direction_idx))
            guard_position, direction_idx, valid = cls.move(
                grid, guard_position, direction_idx
            )
        return path, False

    def part_1_logic(self, data):
        grid, guard_position = data
        path, loop = self.run_guard(grid, guard_position)
        if loop:
            raise Exception("Endless loop detected")
        visited = set()
        for p in path:
            visited.add(p[0])
        return len(visited)

    def part_2_logic(self, data):
        grid, guard_position = data
        init_guard_position = guard_position
        path, loop = self.run_guard(grid, guard_position)
        if loop:
            raise Exception("Endless loop detected on first run")
        visited = set()
        for p in path:
            visited.add(p[0])

        count = 0
        for v in visited:
            guard_position = init_guard_position
            x, y = v
            grid[y][x] = "#"
            _, loop = self.run_guard(grid, guard_position)
            if loop:
                count += 1
            grid[y][x] = "."
        return count


Day()
