# 제목: 먼저 온 사람이 임자
# 귀띔: 벽을 부수고 빨리 온 길이, 부수지 않고 늦게 온 길의 자리를 먼저 차지하면 어떻게 될까요?
# 이 코드에는 틀리는 입력이 있습니다. 반례 찾기 화면에서 찾아보세요.
from collections import deque

rows, cols = map(int, input().split())
grid = [input() for _ in range(rows)]
seen = [[False] * cols for _ in range(rows)]
seen[0][0] = True
queue = deque([(0, 0, 0, 1)])
answer = -1
while queue:
    r, c, broke, length = queue.popleft()
    if (r, c) == (rows - 1, cols - 1):
        answer = length
        break
    for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if 0 <= nr < rows and 0 <= nc < cols and not seen[nr][nc]:
            b = broke + (grid[nr][nc] == "#")
            if b <= 1:
                seen[nr][nc] = True
                queue.append((nr, nc, b, length + 1))
print(answer)
