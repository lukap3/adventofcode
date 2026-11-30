# Advent of Code 2025 - Day 12

import re
from functools import lru_cache

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2025/day12/example.txt": [2, None]}
    data_file = "2025/day12/data.txt"

    def parse_file(self, data):
        lines = data.split("\n")[:-1]
        shapes = {}
        regions = []
        shape_id = None
        for line in lines:
            new_shape_id = re.fullmatch(r"(\d+:)", line)
            region = re.fullmatch(r"(\d+x\d+): (.+)", line)
            if new_shape_id:
                shape_id = new_shape_id.groups()[0][:-1]
                shapes[shape_id] = []
            elif region:
                line = line.split(": ")
                size = tuple([int(n) for n in line[0].split("x")])
                presets = [int(n) for n in line[1].split(" ")]
                regions.append((size, presets))
            elif line != "":
                shapes[shape_id].append(line)
        return shapes, regions

    @classmethod
    def rotations(cls, shape):
        cells = set()
        for y, row in enumerate(shape):
            for x, char in enumerate(row):
                if char == "#":
                    cells.add((y, x))

        rotations = set()
        for _ in range(4):
            cells = {(x, -y) for y, x in cells}
            flipped = {(y, -x) for y, x in cells}
            for rotation in [cells, flipped]:
                # Move the top-left cell to (0, 0) so it can be placed on the first empty cell
                first_y, first_x = min(rotation)
                moved = [(y - first_y, x - first_x) for y, x in rotation]
                rotations.add(tuple(sorted(moved)))
        return list(rotations)

    @classmethod
    def placements(cls, width, height, shapes):
        placements = []
        for pos in range(width * height):
            y, x = divmod(pos, width)
            pos_placements = []
            for rotations in shapes:
                masks = []
                for rotation in rotations:
                    mask = 0
                    for dy, dx in rotation:
                        new_y, new_x = y + dy, x + dx
                        if not (0 <= new_y < height and 0 <= new_x < width):
                            break
                        mask |= 1 << (new_y * width + new_x)
                    else:
                        masks.append(mask)
                pos_placements.append(masks)
            placements.append(pos_placements)
        return placements

    @classmethod
    def fits(cls, width, height, shapes, counts):
        presents_area = 0
        for count, rotations in zip(counts, shapes):
            presents_area += count * len(rotations[0])
        if presents_area > width * height:
            return False

        if (width // 3) * (height // 3) >= sum(counts):
            return True

        placements = cls.placements(width, height, shapes)

        @lru_cache(maxsize=None)
        def search(grid, counts, spare):
            if sum(counts) == 0:
                return True

            pos = 0
            while grid & (1 << pos):
                pos += 1

            for i, count in enumerate(counts):
                if count == 0:
                    continue
                new_counts = counts[:i] + (count - 1,) + counts[i + 1 :]
                for mask in placements[pos][i]:
                    if not grid & mask and search(grid | mask, new_counts, spare):
                        return True

            if spare > 0:
                return search(grid | (1 << pos), counts, spare - 1)
            return False

        return search(0, tuple(counts), width * height - presents_area)

    def part_1_logic(self, data):
        shapes, regions = data
        shapes = [self.rotations(shape) for shape in shapes.values()]

        fitting = 0
        for (width, height), counts in regions:
            if self.fits(width, height, shapes, counts):
                fitting += 1
        return fitting

    def part_2_logic(self, data):
        return None


Day()
