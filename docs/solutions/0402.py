import sys
input = sys.stdin.readline

n, s = map(int, input().split())
a = list(map(int, input().split()))
best, total, start = n + 1, 0, 0
for end in range(n):
    total += a[end]
    while total >= s:                       # 조건을 만족하는 동안 앞을 줄여 본다
        best = min(best, end - start + 1)
        total -= a[start]
        start += 1
print(best if best <= n else 0)
