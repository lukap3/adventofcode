# Advent of Code 2025 - Day 9

from functools import lru_cache

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2025/day09/example.txt": [50, 24]}
    data_file = "2025/day09/data.txt"

    def parse_file(self, data):
        data = data.split("\n")[:-1]
        data = [d.split(",") for d in data]
        return [(int(d[0]), int(d[1])) for d in data]

    @classmethod
    def area(cls, point1, point2):
        width = abs(point1[0] - point2[0]) + 1
        height = abs(point1[1] - point2[1]) + 1
        return width * height

    def part_1_logic(self, data):
        max_area = 0
        for i, point1 in enumerate(data):
            for j, point2 in enumerate(data[:i]):
                area = self.area(point1, point2)
                if area > max_area:
                    max_area = area

        return max_area

    @classmethod
    def rect_edge_points(cls, p1, p2):
        x1, y1 = min(p1[0], p2[0]), min(p1[1], p2[1])
        x2, y2 = max(p1[0], p2[0]), max(p1[1], p2[1])
        edge_points = set()

        # Top edge: (x1,y2) to (x2,y2)
        for x in range(x1, x2 + 1):
            edge_points.add((x, y2))

        # Bottom edge: (x1,y1) to (x2,y1)
        for x in range(x1, x2 + 1):
            edge_points.add((x, y1))

        # Left edge: (x1,y1) to (x1,y2) - skip corners if requested
        for y in range(y1 + 1, y2):
            edge_points.add((x1, y))

        # Right edge: (x2,y1) to (x2,y2) - skip corners if requested
        for y in range(y1 + 1, y2):
            edge_points.add((x2, y))

        return edge_points

    def part_2_logic(self, data):
        polygon_edges = []
        for i in range(len(data)):
            p1 = data[i]
            p2 = data[(i + 1) % len(data)]
            polygon_edges.append((p1, p2))

        h_segments = []
        v_segments = []
        for (x1, y1), (x2, y2) in polygon_edges:
            if y1 == y2:  # horizontal
                h_segments.append((y1, min(x1, x2), max(x1, x2)))
            else:  # vertical
                v_segments.append((x1, min(y1, y2), max(y1, y2)))

        h_segments.sort()
        v_segments.sort()

        # Build polygon boundary set
        polygon_boundary = set()
        for (x1, y1), (x2, y2) in polygon_edges:
            if x1 == x2:  # vertical
                for y in range(min(y1, y2), max(y1, y2) + 1):
                    polygon_boundary.add((x1, y))
            else:  # horizontal
                for x in range(min(x1, x2), max(x1, x2) + 1):
                    polygon_boundary.add((x, y1))

        def point_in_polygon(px, py):
            if (px, py) in polygon_boundary:
                return True
            crossings = 0
            for x, y_min, y_max in v_segments:
                if x < px and y_min < py <= y_max:
                    crossings += 1
            return crossings % 2 == 1

        def h_line_inside(y, x1, x2):
            x_min, x_max = min(x1, x2), max(x1, x2)
            if not point_in_polygon(x_min, y) or not point_in_polygon(x_max, y):
                return False
            for x, seg_y_min, seg_y_max in v_segments:
                if x_min < x < x_max and seg_y_min < y < seg_y_max:
                    return False
            return True

        def v_line_inside(x, y1, y2):
            y_min, y_max = min(y1, y2), max(y1, y2)
            if not point_in_polygon(x, y_min) or not point_in_polygon(x, y_max):
                return False
            for y, seg_x_min, seg_x_max in h_segments:
                if y_min < y < y_max and seg_x_min < x < seg_x_max:
                    return False
            return True

        def rect_valid(rx1, ry1, rx2, ry2):
            """Check if rectangle with corners (rx1,ry1) and (rx2,ry2) is valid."""
            x_min, x_max = min(rx1, rx2), max(rx1, rx2)
            y_min, y_max = min(ry1, ry2), max(ry1, ry2)

            # Check all 4 edges of the rectangle are inside the polygon
            # Top edge
            if not h_line_inside(y_max, x_min, x_max):
                return False
            # Bottom edge
            if not h_line_inside(y_min, x_min, x_max):
                return False
            # Left edge
            if not v_line_inside(x_min, y_min, y_max):
                return False
            # Right edge
            if not v_line_inside(x_max, y_min, y_max):
                return False

            return True

        # Build sorted areas
        areas = []
        for i, point1 in enumerate(data):
            for j, point2 in enumerate(data):
                if i != j:
                    area = self.area(point1, point2)
                    areas.append((area, point1, point2))
        areas.sort(reverse=True)

        for area, point1, point2 in areas:
            if rect_valid(point1[0], point1[1], point2[0], point2[1]):
                return area

        return 0


Day()
