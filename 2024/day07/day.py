# Advent of Code 2024 - Day 7

from itertools import product

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2024/day07/example.txt": [3749, 11387]}
    data_file = "2024/day07/data.txt"

    def parse_file(self, data):
        data = data.split("\n")[:-1]
        equations = {}
        for line in data:
            line = line.split(": ")
            test_value = int(line[0])
            numbers = [int(n) for n in line[1].split(" ")]
            equations[test_value] = numbers
        return equations

    @classmethod
    def test_equation(cls, result, numbers, ops):
        if len(ops) != len(numbers) - 1:
            raise Exception("Wrong number of operators")
        solution = numbers[0]
        for i, num in enumerate(numbers[1:]):
            if ops[i] == "+":
                solution += num
            elif ops[i] == "*":
                solution *= num
            elif ops[i] == "||":
                solution = int(str(solution) + str(num))
            else:
                raise Exception("Unknown op")
        return solution == result

    @classmethod
    def test_equations(cls, equations, available_ops):
        summ = 0
        for result, numbers in equations.items():
            ops_combos = list(product(available_ops, repeat=len(numbers) - 1))
            for ops in ops_combos:
                if cls.test_equation(result, numbers, ops):
                    summ += result
                    break
        return summ

    def part_1_logic(self, data):
        return self.test_equations(data, ["+", "*"])

    def part_2_logic(self, data):
        return self.test_equations(data, ["+", "*", "||"])


Day()
