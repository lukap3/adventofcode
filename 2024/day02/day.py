# Advent of Code 2024 - Day 2

from advent_of_py import AdventDay


class Day(AdventDay):
    test_files = {"2024/day02/example.txt": [2, 4]}
    data_file = "2024/day02/data.txt"

    def parse_file(self, data):
        data = data.split("\n")[:-1]
        m = []
        for line in data:
            nums = [int(n) for n in line.split(" ")]
            m.append(nums)
        return m

    @classmethod
    def direction(cls, nums):
        asc, desc = 0, 0
        for i in range(len(nums) - 1):
            desc += 1 if nums[i] > nums[i + 1] else 0
            asc += 1 if nums[i] < nums[i + 1] else 0
        return 1 if asc > desc else -1

    @classmethod
    def is_safe(cls, nums):
        direction = cls.direction(nums)
        bad_reports = set()
        for i in range(len(nums) - 1):
            diff = nums[i + 1] - nums[i] if direction == 1 else nums[i] - nums[i + 1]
            if diff < 1 or diff > 3:
                bad_reports.add(i)
                bad_reports.add(i + 1)
        return bad_reports

    def part_1_logic(self, data):
        count = 0
        for nums in data:
            if len(self.is_safe(nums)) == 0:
                count += 1
        return count

    def part_2_logic(self, data):
        count = 0
        for nums in data:
            bad_reports = self.is_safe(nums)
            if len(bad_reports) == 0:
                count += 1
            else:
                for br_idx in bad_reports:
                    new_nums = nums[:br_idx] + nums[br_idx + 1 :]
                    if len(self.is_safe(new_nums)) == 0:
                        count += 1
                        break
        return count


Day()
