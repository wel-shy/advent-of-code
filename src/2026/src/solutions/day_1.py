from functools import reduce

def get_input() -> list[str]:
    with open("./inputs/1.txt") as file:
        return file.readlines()

def count_instances(items: list[int]) -> dict[int, int]:
    instances = {}

    for x in items:
        if x in instances:
            instances[x] += 1
        else:
            instances[x] = 1

    return instances

def sort_by_counts(instances: dict[int, int], desc: bool = True) -> list[str]:
    return sorted([(k,v) for k,v in instances.items()], key=lambda x: x[1], reverse=desc)

def part_1() -> int:
    lines = [int(x) for x in get_input()]
    counts = sort_by_counts(count_instances(lines))
    top_items = [k for k,v in counts[0:3]]

    sum = reduce(lambda x, y: x * y, top_items)

    return sum

def part_2() -> int:
    lines = [int(x) for x in get_input()]
    counts = sort_by_counts(count_instances(lines), False)
    top_items = [k for k,v in counts[0:3]]

    sum = reduce(lambda x, y: x * y, top_items)

    return sum
    
if __name__ == "__main__":
    solution_1 = part_1()
    print(solution_1)

    print('Part 2:\n')
    print(part_2())