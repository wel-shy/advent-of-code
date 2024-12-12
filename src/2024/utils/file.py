from typing import List


def read_lines_from_file(path: str) -> List[str]:
    with open(path) as f:
        return f.readlines()