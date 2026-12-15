from queue import Queue

from lib import get_input

type Graph = dict[int, set[int]]


def parse_row(row: str) -> tuple[int, list[int]]:
    node, links = row.split("-")
    link_items = links.split(",")

    return (int(node), [int(i) for i in link_items])


def update_graph(graph: Graph, node: int, links: set[int]) -> Graph:
    if node in graph:
        graph[node] = graph[node].union(links)
    else:
        graph[node] = links

    return graph


def construct_graph(rows: list[str]) -> Graph:
    graph: Graph = {}

    for row in rows:
        node, links = parse_row(row)
        graph = update_graph(graph, node, set(links))

        for link in links:
            graph = update_graph(graph, link, set([node]))

    return graph


def find_edges(graph: Graph) -> set[int]:
    return set([k for k, v in graph.items() if len(v) == 2])


def get_shortest_path(graph: Graph, start: int, end: int) -> int:
    queue: Queue[tuple[int, int]] = Queue()
    distance = 0
    visited: set[int] = set()

    for neighbour in graph[start]:
        queue.put((neighbour, 1))

    while not queue.empty():
        current, d = queue.get()

        if current == end:
            return d

        if current in visited:
            continue

        visited.add(current)

        for n in graph[current]:
            queue.put((n, d + 1))

    return distance


def get_center(graph: Graph) -> int:
    edges = find_edges(graph)
    inner_nodes = [k for k, v in graph.items() if len(v) == 4]

    for node in inner_nodes:
        distances = set([get_shortest_path(graph, node, edge) for edge in edges])
        if len(distances) == 1:
            return node

    return -1


def part_1(input: list[str]) -> int:
    graph = construct_graph([i.strip() for i in input])

    return get_center(graph)


def main() -> None:
    program = get_input(6)

    print(f"Part 1: {part_1([line.strip() for line in program])}")
    # print(f"Part 2: {part_2(program)}")


if __name__ == "__main__":
    main()
