from pathlib import Path

INPUTS = Path(__file__).resolve().parents[2] / "inputs"


def get_input(day: int) -> list[str]:
    """Return the lines of inputs/<day>.txt."""
    with open(INPUTS / f"{day}.txt") as file:
        return file.readlines()
