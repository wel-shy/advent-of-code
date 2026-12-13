from lib import get_input
from functools import reduce

WAYPOINTS: str = "roygbv"
ALL_WAYPOINTS: list[str] = list(WAYPOINTS)


def get_waypoint(cursor: int) -> int:
    return cursor % len(list(WAYPOINTS))


def program_to_map(program: list[str]) -> dict[str, int]:
    instruction_map: dict[str, int] = {}

    for p in program:
        if p in instruction_map:
            instruction_map[p] += 1
        else:
            instruction_map[p] = 1

    return instruction_map


def get_distance(a: str, b: str) -> int:
    idx_a = ALL_WAYPOINTS.index(a)
    cursor = idx_a + 1

    while ALL_WAYPOINTS[get_waypoint(cursor)] != b:
        cursor += 1

    return cursor - idx_a


def get_distances_from_waypoint(waypoint: str) -> list[tuple[str, int]]:
    return sorted(
        [(w, get_distance(waypoint, w)) for w in ALL_WAYPOINTS],
        key=lambda x: x[1],
        reverse=True,
    )


def get_has_remaining_instructions(instructions: dict[str, int]):
    return reduce(lambda x, y: x + y, instructions.values()) > 0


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


def part_2(program: str) -> int:
    waypoint_idx = 0
    instruction_map = program_to_map(list(program))
    distances = get_distances_from_waypoint(ALL_WAYPOINTS[get_waypoint(waypoint_idx)])
    next_program: list[str] = []

    while get_has_remaining_instructions(instruction_map):
        distances = get_distances_from_waypoint(
            ALL_WAYPOINTS[get_waypoint(waypoint_idx)]
        )
        distance = 0

        for k, v in distances:
            if k in instruction_map and instruction_map[k] > 0:
                instruction_map[k] -= 1
                distance = v
                next_program.append(k)

                break

        waypoint_idx = get_waypoint(waypoint_idx + distance)

    return part_1("".join(next_program))


def main() -> None:
    program = get_input(2)[0]
    print(f"Part 1: {part_1(program)}")
    print(f"Part 2: {part_2(program)}")


if __name__ == "__main__":
    main()
