from lib import get_input
from functools import reduce


def row_to_coords(y: int, row: str) -> dict[tuple[int, int], str]:
    return {(index, y): v for index, v in enumerate(row) if v == "#"}


def is_square(
    coord: tuple[int, int], delta: int, lookup: dict[tuple[int, int], str]
) -> bool:
    if delta < 1:
        return False

    x, y = coord
    points: list[tuple[int, int]] = [
        coord,
        (x + delta, y),
        (x, y + delta),
        (x + delta, y + delta),
    ]

    corners = [1 if coord in lookup else 0 for coord in points]

    return reduce(lambda x, y: x + y, corners) == 4


def part_1(input: list[str]) -> int:
    tree_map: dict[tuple[int, int], str] = {}
    for index, row in enumerate(input):
        tree_map = {**tree_map, **row_to_coords(index, row)}

    count = 0
    max_x = len(input[0]) - 1

    for tree in tree_map:
        x, _ = tree
        for delta in range(1, max_x - x):
            if is_square(tree, delta, tree_map):
                count += 1
    return count


def part_2(input: list[str]) -> int:
    return 0


def main() -> None:
    program = get_input(3)
    print(f"Part 1: {part_1(program)}")
    print(f"Part 2: {part_2(program)}")


if __name__ == "__main__":
    main()
