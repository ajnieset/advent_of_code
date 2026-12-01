import math

def get_input(filename: str) -> list[int]:
    with open(filename, '+r') as f:
        return [int(x.strip()) for x in f.readlines()]

def solve(problem_input: list[int]):
    counts = {num: problem_input.count(num) for num in set(problem_input)}

    # pyrefly: ignore[no-matching-overload]
    sorted_dict = sorted(counts, key=counts.get, reverse=True)

    print(f"Part 1: {math.prod(sorted_dict[:3])}")
    print(f"Part 2: {math.prod(sorted_dict[-3:])}")

if __name__ == "__main__":
    file_input = get_input("input/input.txt")
    solve(file_input)