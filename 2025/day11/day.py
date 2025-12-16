# Advent of Code 2025 - Day 11

from functools import lru_cache

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {
        "2025/day11/example.txt": [5, None],
        "2025/day11/example2.txt": [None, 2],
    }
    data_file = "2025/day11/data.txt"

    def parse_file(self, data):
        lines = data.split("\n")[:-1]
        devices = {}
        for line in lines:
            device_id, outputs = line.split(": ")
            outputs = outputs.split(" ")
            devices[device_id] = outputs
        return devices

    @classmethod
    def find_paths(cls, devices, end, path=None, paths=None):
        outputs = devices[path[-1]]
        for output in outputs:
            if output == end:
                paths.append(path + [output])
            elif output not in path:
                paths = cls.find_paths(devices, end, path + [output], paths)
        return paths

    def part_1_logic(self, data):
        start = "you"
        end = "out"

        if start not in data:
            return None

        paths = self.find_paths(data, end, [start], [])

        return len(paths)

    def part_2_logic(self, data):
        start = "svr"
        end = "out"
        required = frozenset(["dac", "fft"])

        if start not in data:
            return None

        @lru_cache(maxsize=None)
        def count_paths(node, visited_required):
            if node == end:
                return 1 if visited_required == required else 0

            if node not in data:
                return 0

            total = 0
            for next_node in data[node]:
                new_visited = visited_required
                if next_node in required:
                    new_visited = visited_required | frozenset([next_node])
                total += count_paths(next_node, new_visited)
            return total

        initial_visited = frozenset()
        return count_paths(start, initial_visited)


Day()
