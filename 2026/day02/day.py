# Advent of Code 2026 - Day 2

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {
        "2026/day02/example1.txt": [11, 31],
        "2026/day02/example2.txt": [30, 31],
        "2026/day02/example3.txt": [35, 35],
    }
    data_file = "2026/day02/data.txt"
    waypoints = "roygbv"
    waypoints_map = {c: i for i, c in enumerate(waypoints)}

    def parse_file(self, data):
        return data.split("\n")[0]

    @classmethod
    def get_distance(cls, instructions):
        pos, steps = 0, 0
        for target in instructions:
            target_pos = cls.waypoints_map[target]
            steps += (
                len(cls.waypoints_map)
                if target_pos == pos
                else (target_pos - pos) % len(cls.waypoints_map)
            )
            pos = target_pos
        return steps

    def part_1_logic(self, instructions):
        return self.get_distance(instructions)

    def part_2_logic(self, instructions):
        rearranged = ""
        pos = 0
        instructions = list(instructions)
        while instructions:
            ranked = self.waypoints[pos::-1] + self.waypoints[:pos:-1]
            for r in ranked:
                if r in instructions:
                    instructions.remove(r)
                    rearranged += r
                    break
        return self.get_distance(rearranged)


Day()
