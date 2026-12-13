from typing import List

from utils.file import read_lines_from_file

INPUT_PATH = "./day2.input.txt"

class Level:
    line: List[int]

    def __init__(self, line):
        self.line = [int(num) for num in line.split(" ")]

    def is_safe(self):
        is_rising = self.line[1] > self.line[0]
        threshold = 3

        for i in range(len(self.line)):
            if i == 0:
                continue

            current = self.line[i]
            previous = self.line[i - 1]

            if current == previous or abs(current - previous) > threshold:
                return False

            if is_rising and previous > current:
                return False
            if not is_rising and current > previous:
                return False

        return True


def part_1():
    lines = read_lines_from_file(INPUT_PATH)

    reports = [Level(line) for line in lines]
    safe_reports = [report for report in reports if report.is_safe()]

    print(len(safe_reports))

    return

def part_2():
    return

if __name__ == "__main__":
    part_1()
    part_2()