from collections.abc import Iterable


def render_grid(coords: Iterable[tuple[int, int]], labels: bool = True) -> str:
    """Render (x, y) coordinates as '#' on a '.' grid. y grows downwards.

    The grid starts at (0, 0) (or lower, if any coordinate is negative) so
    positions stay where they really are. With labels, x values are written
    vertically above each column and y values to the left of each row.
    """
    points = set(coords)
    if not points:
        return ""

    xs = range(min(0, min(x for x, _ in points)), max(x for x, _ in points) + 1)
    ys = range(min(0, min(y for _, y in points)), max(y for _, y in points) + 1)

    rows = ["".join("#" if (x, y) in points else "." for x in xs) for y in ys]
    if not labels:
        return "\n".join(rows)

    y_width = max(len(str(y)) for y in ys)
    x_width = max(len(str(x)) for x in xs)
    x_labels = [str(x).rjust(x_width) for x in xs]

    header = [
        " " * (y_width + 1) + "".join(label[i] for label in x_labels)
        for i in range(x_width)
    ]
    body = [f"{str(y).rjust(y_width)} {row}" for y, row in zip(ys, rows)]
    return "\n".join(header + body)


def print_grid(coords: Iterable[tuple[int, int]], labels: bool = True) -> None:
    print(render_grid(coords, labels))


if __name__ == "__main__":
    print_grid([(4, 0), (6, 0), (4, 2), (6, 2)])
