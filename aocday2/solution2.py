def solve(program):
    colors = "roygbv"
    pos = {c: i for i, c in enumerate(colors)}

    count = [0] * 6
    for ch in program.strip():
        count[pos[ch]] += 1

    cur = 0
    total = 0
    remaining = sum(count)

    for _ in range(remaining):
        for d in range(6, 0, -1):
            nxt = (cur + d) % 6
            if count[nxt] > 0:
                count[nxt] -= 1
                total += d
                cur = nxt
                break

    return total

print(solve(open("input.txt").read()))