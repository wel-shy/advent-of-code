from lib import get_input
from functools import reduce
from lib import print_grid


def row_to_coords(y: int, row: str) -> dict[tuple[int, int], str]:
    return {(index, y): v for index, v in enumerate(row) if v == "#"}


def is_tree(points: list[tuple[int, int]], lookup: dict[tuple[int, int], str]) -> bool:
    corners = [1 if coord in lookup else 0 for coord in points]

    return reduce(lambda x, y: x + y, corners) == 4


def calculate_rotations(
    nominal_points: list[tuple[int, int]], size: int
) -> list[list[tuple[int, int]]]:
    # From nominal points
    anchor, tr, bl, br = nominal_points
    rotations: list[list[tuple[int, int]]] = []

    for offset in range(1, size):
        next_anchor = (anchor[0] + offset, anchor[1])
        next_tr = (tr[0], tr[1] + offset)
        next_bl = (bl[0], bl[1] - offset)
        next_br = (br[0] - offset, br[1])

        rotations.append([next_anchor, next_tr, next_bl, next_br])

    return rotations


def get_nominal_points(coord: tuple[int, int], delta: int) -> list[tuple[int, int]]:
    x, y = coord

    return [
        coord,
        (x + delta, y),
        (x, y + delta),
        (x + delta, y + delta),
    ]


def is_square(
    nominal_points: list[tuple[int, int]], lookup: dict[tuple[int, int], str]
) -> bool:
    return is_tree(nominal_points, lookup)


def get_tree_map(input: list[str]) -> dict[tuple[int, int], str]:
    tree_map: dict[tuple[int, int], str] = {}
    for index, row in enumerate(input):
        tree_map = {**tree_map, **row_to_coords(index, row)}

    return tree_map


def part_1(input: list[str]) -> int:
    tree_map = get_tree_map(input)

    count = 0
    max_x = len(input[0]) - 1

    for tree in tree_map:
        x, _ = tree
        for delta in range(1, max_x - x):
            nominal_points = get_nominal_points(tree, delta)
            if is_square(nominal_points, tree_map):
                count += 1
    return count


def part_2(input: list[str]) -> int:
    tree_map = get_tree_map(input)

    count = 0
    max_x = len(input[0]) - 1

    # print_grid([(4, 0), (6, 0), (4, 2), (6, 2)])

    for tree in tree_map:
        # x, _ = tree
        for delta in range(1, max_x):
            nominal_points = get_nominal_points(tree, delta)
            rotations = calculate_rotations(nominal_points, delta)

            # print(delta, tree, nominal_points, rotations)

            squares = [nominal_points, *rotations]
            for square in squares:
                print(delta, square)
                print_grid(square)
                if is_square(square, tree_map):
                    count += 1
    return count


def main() -> None:
    program = get_input(3)
    print(f"Part 1: {part_1(program)}")
    print(f"Part 2: {part_2(program)}")


if __name__ == "__main__":
    main()
