from lib import get_input
from functools import reduce


def check_key_len(row: list[str], key_len: int, lookup: dict[int, str]) -> bool:
    for cur in range(0, len(row)):
        indexes_to_check = [
            idx + cur
            for idx in range(0, len(row))
            if (idx % key_len == 0) and (idx < len(row))
        ]
        first_char = row[cur]

        chars = [lookup.get(i, first_char) for i in indexes_to_check]
        chars = [c for c in chars if c != "?"]

        if len(set(chars)) > 1:
            return False

    return True


def get_min_key_len(row: list[str]):
    unique_chars = set([r for r in row if r != "?"])
    if len(unique_chars) <= 1:
        return 1

    lookup = {idx: char for idx, char in enumerate(row) if char != "?"}
    for key_len in range(2, len(row) + 1):
        if check_key_len(row, key_len, lookup):
            return key_len

    return -1


def part_1(input: list[str]) -> int:
    rows = [row.strip() for row in input]
    pattern_lengths = [(get_min_key_len(list(row)), row) for row in rows]
    pattern_lengths = [length for length, _ in pattern_lengths]

    return reduce(lambda x, y: x + y, pattern_lengths)


def part_2(input: list[str]):
    return None


def main() -> None:
    program = get_input(4)

    print(f"Part 1: {part_1(program)}")
    # print(f"Part 2: {part_2(program)}")


if __name__ == "__main__":
    main()
