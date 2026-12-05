# Advent of Code 2026 - Day 5
import itertools
import re

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2026/day05/example.txt": [4268, 35332647]}
    data_file = "2026/day05/data.txt"

    def parse_file(self, data):
        return [self.parse_button(b) for b in data.split()]

    @staticmethod
    def parse_button(button):
        operations = {
            r"\[(\d+)]": lambda d, a: int(f"{d}{a}"),
            r"\[\*(\d+)]": lambda d, a: d * int(a),
            r"\[/(\d+)]": lambda d, a: d // int(a),
            r"\[(\d+)->(\d+)]": lambda d, a, b: int(str(d).replace(a, b)),
            r"\[oct]": lambda d: int(f"{d:o}"),
            r"\[bksp]": lambda d: d // 10,
        }

        for pattern, operation in operations.items():
            if m := re.fullmatch(pattern, button):
                return operation, m.groups()
        raise ValueError(f"Unknown button: {button}")

    @staticmethod
    def press(display, button):
        operation, args = button
        new_display = operation(display, *args)
        return new_display if new_display < 10000 else display

    def part_1_logic(self, buttons):
        displays = set()
        for combo in itertools.product(buttons, repeat=3):
            display = 0
            for button in combo:
                display = self.press(display, button)
            displays.add(display)
        return sum(displays)

    def part_2_logic(self, buttons):
        displays = set()
        new_displays = {0}
        checked = set()

        while new_displays:
            displays.update(new_displays)
            new_displays = set()
            for display in displays:
                if display not in checked:
                    for button in buttons:
                        new_display = self.press(display, button)
                        if new_display not in displays:
                            new_displays.add(new_display)
                    checked.add(display)

        return sum(displays)


Day()
