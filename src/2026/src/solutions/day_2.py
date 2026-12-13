from lib import get_input

WAYPOINTS: str = "roygbv"


def get_waypoint(cursor: int) -> int:
    return cursor % len(list(WAYPOINTS))


def part_1(program: str) -> int:
    waypoints = list(WAYPOINTS)
    instructions = list(program)
    cursor = 0
    instruction_cursor = 0
    total_distance = 0

    while instruction_cursor < len(instructions):
        next_cursor = cursor + 1

        while (
            waypoints[get_waypoint(next_cursor)] is not instructions[instruction_cursor]
        ):
            next_cursor += 1

        total_distance += next_cursor - cursor
        instruction_cursor += 1
        cursor = next_cursor

    return total_distance


def part_2():
    return


def main() -> None:
    program = get_input(2)[0]
    print(f"Part 1: {part_1(program)}")
    print(f"Part 2: {part_2()}")


if __name__ == "__main__":
    main()
