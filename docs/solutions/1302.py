import sys
input = sys.stdin.readline

n, m = map(int, input().split())
INF = float("inf")
dist = [[INF] * n for _ in range(n)]
for i in range(n):
    dist[i][i] = 0
for _ in range(m):
    a, b, w = map(int, input().split())
    a, b = a - 1, b - 1
    dist[a][b] = dist[b][a] = min(dist[a][b], w)    # 길이 여러 개면 가장 짧은 것만

for k in range(n):                                  # 거쳐 가는 마을이 가장 바깥!
    for i in range(n):
        for j in range(n):
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

far = [max(row) for row in dist]
print(far.index(min(far)) + 1, min(far))
