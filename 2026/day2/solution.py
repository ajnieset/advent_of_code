PATTERN = "roygbv"

def solve(instructions: str):
    current_pos = 'r'
    steps = 0

    for move in instructions:
        if move == current_pos:
            steps += 6
            continue

        next_pos = PATTERN.find(move)
        curr_pos_index = PATTERN.find(current_pos)

        if next_pos < curr_pos_index:
            movement = len(PATTERN[curr_pos_index:]) + next_pos
        else:
            movement = next_pos - curr_pos_index

        current_pos = move
        steps += movement

    print(f"{steps = }")

def solve_part2(instructions: str):
    current_pos = 'r'
    s = [current_pos]
    next_pos = current_pos

    count_instr = [(s, instructions.count(s)) for s in PATTERN if instructions.count(s) > 0]
    unique_vals = [x for x, y in count_instr]


    for _ in range(len(unique_vals)):
        v = current_pos
        for j in unique_vals:
            if v == j or j in s:
                continue
            diff = (PATTERN.find(j) - PATTERN.find(v))
            if diff > 0:
                next_pos = j
            elif diff < 0:
                temp_diff = (PATTERN.find(j) + PATTERN.find(v))
                if temp_diff > 0:
                    next_pos = j

        if current_pos == next_pos:
            continue
        s.append(next_pos)
        current_pos = next_pos

    reordered_counts = [(c, instructions.count(c)) for c in s if instructions.count(c) > 0]
    reordered_input = "".join([x * y for x, y in reordered_counts])

    solve(reordered_input)

if __name__ == "__main__":
    test_input = "rybryb"
    with open ("./input/part1.txt", 'r+') as f:
        part1_input = f.read()
    solve(part1_input)
    solve_part2(part1_input)



