rows, cols = map(int, input().split())
grid = [input() for _ in range(rows)]
STEP = [(0, 1), (1, 0), (0, -1), (-1, 0)]     # 오른쪽, 아래, 왼쪽, 위 (시계 방향)

r = c = d = 0
seen = {(0, 0)}
for order in input():
    if order == "R":
        d = (d + 1) % 4
    elif order == "L":
        d = (d - 1) % 4
    else:
        nr, nc = r + STEP[d][0], c + STEP[d][1]
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == ".":
            r, c = nr, nc
            seen.add((r, c))
print(len(seen), r, c)
