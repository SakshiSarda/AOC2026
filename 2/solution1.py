def solve(program):
    pos = {c: i for i, c in enumerate("roygbv")}
    cur = 0
    total = 0
    for ch in program.strip():
        nxt = pos[ch]
        d = (nxt - cur) % 6
        if d == 0:
            d = 6
        total += d
        cur = nxt
    return total

print(solve(open("input.txt").read()))