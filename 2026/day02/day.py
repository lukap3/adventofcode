# Advent of Code 2026 - Day 2

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {
        "2026/day02/example1.txt": [11, 31],
        "2026/day02/example2.txt": [30, 31],
        "2026/day02/example3.txt": [35, 35],
    }
    data_file = "2026/day02/data.txt"
    waypoints = "roygbv" * 2

    def parse_file(self, data):
        return data.split("\n")[0]

    @classmethod
    def get_distance(cls, instructions):
        pos, steps = 0, 0
        for target in instructions:
            pos, steps = pos + 1, steps + 1
            while cls.waypoints[pos] != target:
                pos, steps = pos + 1, steps + 1
            if pos >= len(cls.waypoints) / 2:
                pos -= int(len(cls.waypoints) / 2)
        return steps

    def part_1_logic(self, instructions):
        return self.get_distance(instructions)

    @classmethod
    def get_farthest_waypoint(cls, pos, instructions):
        far_stations = cls.waypoints[pos : pos + 6]
        far_stations = far_stations[0] + far_stations[6:0:-1]
        for far_station in far_stations:
            if far_station in instructions:
                return far_station
        raise Exception

    def part_2_logic(self, instructions):
        rearranged = ""
        pos = 0
        instructions = list(instructions)
        while instructions:
            farthest_waypoint = self.get_farthest_waypoint(pos, instructions)
            instructions.remove(farthest_waypoint)
            rearranged += farthest_waypoint
        return self.get_distance(rearranged)


Day()
