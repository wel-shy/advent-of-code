import argparse
import importlib


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="aoc", description="Run an Advent of Code 2026 solution."
    )
    parser.add_argument("day", type=int, help="day number, e.g. 2")
    args = parser.parse_args()

    try:
        module = importlib.import_module(f"solutions.day_{args.day}")
    except ModuleNotFoundError as e:
        if e.name != f"solutions.day_{args.day}":
            raise
        parser.error(
            f"no solution for day {args.day} (expected src/solutions/day_{args.day}.py)"
        )

    module.main()
