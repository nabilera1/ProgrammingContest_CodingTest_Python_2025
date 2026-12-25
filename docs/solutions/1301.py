import sys
from heapq import heappop, heappush
input = sys.stdin.readline

n, m, s, t = map(int, input().split())
graph = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b, w = map(int, input().split())
    graph[a].append((b, w))
    graph[b].append((a, w))

INF = float("inf")
dist = [INF] * (n + 1)
dist[s] = 0
heap = [(0, s)]
while heap:
    d, now = heappop(heap)
    if now == t:                        # 꺼내는 순간 가장 짧은 거리가 확정된다
        break
    if d > dist[now]:                   # 더 짧은 길을 찾기 전에 넣어 둔 오래된 기록
        continue
    for nxt, w in graph[now]:
        if d + w < dist[nxt]:
            dist[nxt] = d + w
            heappush(heap, (d + w, nxt))
print(dist[t] if dist[t] < INF else -1)
