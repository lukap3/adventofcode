# Advent of Code 2024 - Day 5

from collections import defaultdict
from functools import cmp_to_key

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2024/day05/example.txt": [143, 123]}
    data_file = "2024/day05/data.txt"

    def parse_file(self, data):
        data = data.split("\n\n")
        rules = data[0].split("\n")
        page_number_sets = data[1].split("\n")[:-1]
        for i, rule in enumerate(rules):
            rules[i] = tuple([int(n) for n in rule.split("|")])
        for i, p_n in enumerate(page_number_sets):
            page_number_sets[i] = [int(n) for n in p_n.split(",")]
        return rules, page_number_sets

    @classmethod
    def is_order_correct(cls, page_numbers, rules):
        page_number_set = set(page_numbers)
        for rule in rules:
            before, after = rule
            if before in page_number_set and after in page_number_set:
                if page_numbers.index(before) > page_numbers.index(after):
                    return False
        return True

    def part_1_logic(self, data):
        rules, page_number_sets = data
        result = 0
        for page_numbers in page_number_sets:
            if self.is_order_correct(page_numbers, rules):
                result += page_numbers[int((len(page_numbers) - 1) / 2)]

        return result

    def part_2_logic(self, data):
        rules, page_number_sets = data
        rules_dict = defaultdict(list)
        for rule in rules:
            rules_dict[rule[0]].append(rule[1])

        def compare_pages(a, b):
            if a in rules_dict and b in rules_dict[a]:
                return -1
            elif b in rules_dict and a in rules_dict[b]:
                return 1
            else:
                return 0

        result = 0
        for page_numbers in page_number_sets:
            if not self.is_order_correct(page_numbers, rules):
                sorted_page_numbers = sorted(
                    page_numbers, key=cmp_to_key(compare_pages)
                )
                result += sorted_page_numbers[int((len(sorted_page_numbers) - 1) / 2)]
        return result


Day()
