import sys
input = sys.stdin.readline

n, m = map(int, input().split())
lines = []
for _ in range(m):
    a, b, cost = map(int, input().split())
    lines.append((cost, a, b))
lines.sort()

parent = list(range(n + 1))

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

total, joined = 0, 0
for cost, a, b in lines:
    a, b = find(a), find(b)
    if a != b:                          # 아직 이어지지 않은 두 묶음일 때만
        parent[a] = b
        total += cost
        joined += 1
print(total if joined == n - 1 else -1)
