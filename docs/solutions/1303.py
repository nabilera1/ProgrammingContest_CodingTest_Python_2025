import sys
from heapq import heappop, heappush
input = sys.stdin.readline

n, m, k = map(int, input().split())
graph = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b, w = map(int, input().split())
    graph[a].append((b, w))

INF = float("inf")
dist = [[INF] * (k + 1) for _ in range(n + 1)]     # dist[도시][쓴 환승권 수]
dist[1][0] = 0
heap = [(0, 1, 0)]
answer = -1
while heap:
    d, now, used = heappop(heap)
    if now == n:
        answer = d
        break
    if d > dist[now][used]:
        continue
    for nxt, w in graph[now]:
        if d + w < dist[nxt][used]:                 # 요금을 내고 탄다
            dist[nxt][used] = d + w
            heappush(heap, (d + w, nxt, used))
        if used < k and d < dist[nxt][used + 1]:    # 환승권을 쓴다
            dist[nxt][used + 1] = d
            heappush(heap, (d, nxt, used + 1))
print(answer)
