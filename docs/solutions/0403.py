import sys
from itertools import accumulate
input = sys.stdin.readline

rows, cols, q, k = map(int, input().split())
d = [[0] * (cols + 1) for _ in range(rows + 1)]
for _ in range(q):
    r1, c1, r2, c2 = map(int, input().split())
    d[r1 - 1][c1 - 1] += 1
    d[r1 - 1][c2] -= 1
    d[r2][c1 - 1] -= 1
    d[r2][c2] += 1

answer = 0
above = [0] * (cols + 1)
for r in range(rows):
    above = [x + y for x, y in zip(above, d[r])]        # 세로로 누적
    answer += sum(v >= k for v in list(accumulate(above))[:cols])   # 가로로 누적
print(answer)
