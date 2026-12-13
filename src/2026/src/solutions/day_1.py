from functools import reduce
from typing import Sequence

from lib import get_input


def count_instances(items: list[int]) -> dict[int, int]:
    instances: dict[int, int] = {}

    for x in items:
        if x in instances:
            instances[x] += 1
        else:
            instances[x] = 1

    return instances


def sort_by_counts(
    instances: dict[int, int], desc: bool = True
) -> Sequence[tuple[int, int]]:
    return sorted(
        [(k, v) for k, v in instances.items()], key=lambda x: x[1], reverse=desc
    )


def part_1() -> int:
    lines = [int(x) for x in get_input(1)]
    counts = sort_by_counts(count_instances(lines))
    top_items = [k for k, _ in counts[0:3]]

    sum = reduce(lambda x, y: x * y, top_items)

    return sum


def part_2() -> int:
    lines = [int(x) for x in get_input(1)]
    counts = sort_by_counts(count_instances(lines), False)
    top_items = [k for k, _ in counts[0:3]]

    sum = reduce(lambda x, y: x * y, top_items)

    return sum


def main() -> None:
    print(f"Part 1: {part_1()}")
    print(f"Part 2: {part_2()}")


if __name__ == "__main__":
    main()
