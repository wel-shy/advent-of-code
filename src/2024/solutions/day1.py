from functools import reduce
from typing import Dict

from utils.file import read_lines_from_file

INPUT_PATH = "./day1.input.txt"


def part_1():
    list_1, list_2 = _parse_to_lists()

    list_1 = sorted(list_1)
    list_2 = sorted(list_2)

    result = 0
    for i in range(len(list_1)):
        result = result + abs(list_1[i] - list_2[i])

    print(result)

def part_2():
    list_1, list_2 = _parse_to_lists()
    lookup = reduce(reduce_to_occurrences, list_2, {})

    score = 0
    for item in list_1:
        if not lookup.get(item):
            continue
        score = score + (item * lookup.get(item))

    print(score)


def reduce_to_occurrences(acc: Dict, current: int):
    if acc.get(current):
        acc[current] = acc[current] + 1
        return acc

    acc[current] = 1
    return acc


def _parse_to_lists():
    list_1 = []
    list_2 = []

    lines = read_lines_from_file(INPUT_PATH)

    for line in lines:
        numbers = line.split("   ")

        list_1.append(int(numbers[0]))
        list_2.append(int(numbers[1]))

    return list_1, list_2


if __name__ == "__main__":
    part_1()
    part_2()
