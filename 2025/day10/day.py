# Advent of Code 2025 - Day 10

import re

import numpy as np
from advent_of_py import AdventDay
from scipy.optimize import Bounds, LinearConstraint, milp


class Day(AdventDay):
    test_files = {"2025/day10/example.txt": [7, 33]}
    data_file = "2025/day10/data.txt"

    def parse_file(self, data):
        # Patterns to match each component:
        # [.##.] -> light diagram (dots and hashes in brackets)
        # (0,2,3) -> wiring schema (comma-separated ints in parens)
        # {3,5,4,7} -> jolt requirements (comma-separated ints in braces)
        light_pattern = re.compile(r"\[([.#]+)\]")
        wiring_pattern = re.compile(r"\(([0-9,]+)\)")
        jolt_pattern = re.compile(r"\{([0-9,]+)\}")

        parsed = []
        for line in data.strip().split("\n"):
            light_diagram = tuple(light_pattern.search(line).group(1))
            lights = tuple("." for _ in light_diagram)

            wiring_schemas = tuple(
                tuple(int(n) for n in match.group(1).split(","))
                for match in wiring_pattern.finditer(line)
            )

            jolt_requirements = tuple(
                int(n) for n in jolt_pattern.search(line).group(1).split(",")
            )
            joltages = tuple(0 for _ in jolt_requirements)

            parsed.append(
                (light_diagram, lights, wiring_schemas, jolt_requirements, joltages)
            )
        return parsed

    @classmethod
    def press_button(cls, button_idx, machine):
        """Press a button and toggle the lights it affects."""
        button_wiring = machine[2][button_idx]
        new_lights = list(machine[1])
        for light_idx in button_wiring:
            new_lights[light_idx] = "." if machine[1][light_idx] == "#" else "#"
        return machine[0], tuple(new_lights), machine[2], machine[3], machine[4]

    @classmethod
    def press_buttons(cls, machines):
        """Generate all possible next states by pressing each button on each machine."""
        new_machines = set()
        for machine in machines:
            _, _, buttons, _, _ = machine
            for i, button in enumerate(buttons):
                new_machine = cls.press_button(i, machine)
                new_machines.add(new_machine)
        return new_machines

    @classmethod
    def check_machines(cls, machines):
        """Check if any machine has reached its goal state (lights match target)."""
        for machine in machines:
            if machine[0] == machine[1]:
                return True
        return False

    def part_1_logic(self, data):
        num_presses = []
        for machine in data:
            machines = {machine}
            presses = 0
            while not self.check_machines(machines):
                machines = self.press_buttons(machines)
                presses += 1
            num_presses.append(presses)

        return sum(num_presses)

    @classmethod
    def solve_linear_system(cls, target, buttons):
        """
        Solve for how many times to press each button to reach the target joltages.

        This is a system of linear equations. Each button adds +1 to certain positions,
        and we need to find how many times to press each button to reach exact targets.

        Example: If button 0 affects positions (0, 2) and button 1 affects (1, 2),
        and target is (5, 3, 8), we solve:
            x₀ = 5        (only button 0 affects position 0)
            x₁ = 3        (only button 1 affects position 1)
            x₀ + x₁ = 8   (both buttons affect position 2)

        We use scipy's Integer Linear Programming solver which:
        1. Finds values that satisfy all equations (constraints)
        2. Ensures values are non-negative integers
        3. Minimizes the total (sum of all button presses)
        """
        n_pos = len(target)
        n_buttons = len(buttons)

        # Build contribution matrix A where A[i][b] = 1 if button b affects position i
        # This encodes "pressing button b adds 1 to position i"
        A = np.zeros((n_pos, n_buttons))
        for b, button in enumerate(buttons):
            for i in button:
                A[i, b] = 1

        # Objective: minimize sum of all button presses (each button has cost 1)
        c = np.ones(n_buttons)

        # Constraints: A @ x == target
        # This means: for each position, the sum of presses of buttons affecting it = target
        constraints = LinearConstraint(A, target, target)

        # Bounds: each button press count must be >= 0
        bounds = Bounds(0, np.inf)

        # Solve as Integer Linear Program (all variables must be integers)
        result = milp(
            c, constraints=constraints, bounds=bounds, integrality=np.ones(n_buttons)
        )
        return int(result.fun)

    def part_2_logic(self, data):
        num_presses = []
        for machine in data:
            target = machine[3]  # jolt_requirements
            buttons = machine[2]  # wiring schemas
            presses = self.solve_linear_system(target, buttons)
            num_presses.append(presses)

        return sum(num_presses)


Day()
