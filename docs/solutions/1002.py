import sys
from collections import deque
input = sys.stdin.readline

rows, cols = map(int, input().split())
grid = [list(input().strip()) for _ in range(rows)]
queue = deque()
empty = 0
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == "S":
            queue.append((r, c, 0))         # 모든 로봇이 0분에 함께 출발
        elif grid[r][c] == ".":
            empty += 1

time = 0
while queue:
    r, c, time = queue.popleft()            # 마지막에 꺼낸 칸의 시간이 답이 된다
    for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == ".":
            grid[nr][nc] = "S"
            empty -= 1
            queue.append((nr, nc, time + 1))
print(time if empty == 0 else -1)
