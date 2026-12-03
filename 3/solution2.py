def count_squares(trees):
    count = 0
    for (ar,ac) in trees:
        for (br,bc) in trees:
            if (ar,ac) == (br,bc):
                continue
            dr = br - ar
            dc = bc - ac
            tmp = dr
            dr = -dc
            dc = tmp
            if(ar + dr, ac + dc) in trees and (br + dr, bc + dc) in trees:
                count += 1

    return count//4

with open("input.txt") as f:
    grid = [line.rstrip("\n") for line in f if line.strip()]

trees = set()
for r, row in enumerate(grid):
    for c, ch in enumerate(row):
        if ch == '#':
            trees.add((r, c))

print(count_squares(trees))