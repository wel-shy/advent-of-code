from enum import Enum
from typing import Set
from functools import reduce
from lib import get_input
import re

from itertools import product, chain


class Instruction(Enum):
    APPEND = (1,)
    MULTIPLY = (2,)
    DIVIDE = (3,)
    REPLACE = (4,)
    OCT = (5,)
    BACKSPACE = 6


def parse_instruction(button: str) -> tuple[Instruction, list[int]]:
    nums = [int(n) for n in re.findall(r"-?\d*\.?\d+", button)]

    if "*" in button:
        return (Instruction.MULTIPLY, nums)
    if "/" in button:
        return (Instruction.DIVIDE, nums)
    if "oct" in button:
        return (Instruction.OCT, nums)
    if "->" in button:
        return (Instruction.REPLACE, nums)
    if "bksp" in button:
        return (Instruction.BACKSPACE, nums)

    return (Instruction.APPEND, nums)


def parse_buttons(input: str) -> list[str]:
    return input.split(" ")


def compute_append(val: int, state: int) -> int:
    if state == 0:
        return val

    return int(str(state) + str(val))


def compute_multiply(val: int, state: int) -> int:
    return val * state


def compute_divide(val: int, state: int) -> int:
    return int(state / val)


def compute_backspace(state: int) -> int:
    if state == 0 or state < 10:
        return 0

    state_as_str = str(state)

    return int(state_as_str[0 : len(state_as_str) - 1])


def compute_replace(values: list[int], state: int) -> int:
    as_str = str(state)

    return int(as_str.replace(str(values[0]), str(values[1])))


def compute_oct(state: int) -> int:
    return int(oct(state)[2:])


def compute_instruction(input: tuple[Instruction, list[int]], state: int) -> int:
    instruction, vals = input

    match instruction:
        case Instruction.APPEND:
            return compute_append(vals[0], state)
        case Instruction.MULTIPLY:
            return compute_multiply(vals[0], state)
        case Instruction.DIVIDE:
            return compute_divide(vals[0], state)
        case Instruction.BACKSPACE:
            return compute_backspace(state)
        case Instruction.OCT:
            return compute_oct(state)
        case Instruction.REPLACE:
            return compute_replace(vals, state)


def solve_program(
    instructions: list[tuple[Instruction, list[int]]], cap: int | None = None
) -> int:
    state = 0
    for ins in instructions:
        next_state = compute_instruction(ins, state)
        state = next_state if not cap or (cap and next_state <= cap) else state

    return state


def part_1(input: str) -> int:
    buttons = parse_buttons(input)
    instructions = [parse_instruction(ins) for ins in buttons]

    results: Set[int] = set([])
    for comb in product(instructions, repeat=3):
        result = solve_program([*comb])
        results.add(result)

    return reduce(lambda x, y: x + y, list(results))


def part_2(input: str) -> int:
    buttons = parse_buttons(input)
    instructions = [parse_instruction(ins) for ins in buttons]

    results: Set[int] = set([])
    all_combinations = chain.from_iterable(
        product(instructions, repeat=k) for k in range(1, len(instructions) + 1)
    )
    for comb in all_combinations:
        results.add(solve_program([*comb], cap=9999))

    return reduce(lambda x, y: x + y, list(results))


def main() -> None:
    program = get_input(5)[0].strip()

    print(f"Part 1: {part_1(program)}")
    print(f"Part 2: {part_2(program)}")
    print(f"Part 2: 35332647")


if __name__ == "__main__":
    main()
