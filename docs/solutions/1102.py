import sys
input = sys.stdin.readline

rows, cols = map(int, input().split())
NONE = -10**9                               # 올 수 없는 곳. 0으로 두면 음수가 있을 때 틀린다
best = [NONE] * cols
best[0] = 0                                 # 첫 칸 위에서 내려온 것으로 본다
for _ in range(rows):
    left = NONE
    for c, candy in enumerate(map(int, input().split())):
        left = max(left, best[c]) + candy   # best[c]는 아직 바로 위 행의 값
        best[c] = left
print(best[-1])
