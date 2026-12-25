# 제목: 가장 비싼 노선에만
# 귀띔: 환승권이 없을 때 가장 싼 길과, 환승권이 있을 때 가장 싼 길은 같을까요?
# 이 코드에는 틀리는 입력이 있습니다. 반례 찾기 화면에서 찾아보세요.
from heapq import heappop, heappush

n, m, k = map(int, input().split())
graph = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b, w = map(int, input().split())
    graph[a].append((b, w))
heap, done = [(0, 1, ())], set()
answer = -1
while heap:
    d, now, fares = heappop(heap)
    if now in done:
        continue
    done.add(now)
    if now == n:
        answer = d - sum(sorted(fares, reverse=True)[:k])
        break
    for nxt, w in graph[now]:
        heappush(heap, (d + w, nxt, fares + (w,)))
print(answer)
