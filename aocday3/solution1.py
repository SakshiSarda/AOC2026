def count_squares(grid):
    rows = len(grid)
    count = 0
    for r in range(rows):
        cols = [c for c, ch in enumerate(grid[r]) if ch == '#']
        for i, c1 in enumerate(cols):
            for c2 in cols[i + 1:]:
                d = c2 - c1
                if r + d >= rows:
                    break 
                if grid[r + d][c1] == '#' and grid[r + d][c2] == '#':
                    count += 1
    return count

with open("input.txt") as f:
    grid = [line.rstrip("\n") for line in f if line.strip()]
print(count_squares(grid))