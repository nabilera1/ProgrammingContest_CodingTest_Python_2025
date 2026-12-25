r"""다익스트라 (가장 싼 길)

[생각]
아직 확정하지 않은 곳 가운데 가장 가까운 곳을 꺼냅니다. 비용이 음수가 아니라면, 다른 곳을 거쳐 와도 더 가까워질 수 없으므로 그 거리가 확정됩니다.
가장 가까운 곳을 빨리 꺼내려고 힙을 씁니다.

[그림]
        4                      step  taken    distance A B C D
    A ----- B                   1    A 0                0 4 1 -
    |      /|                   2    C 1                0 3 1 6
   1|   2/  |1                  3    B 3                0 3 1 4
    |  /    |                   4    D 4                0 3 1 4
    C ----- D
        5

[시간]
힙을 쓸 때 | O(E log V)

[언제]
길마다 비용이 다를 때의 최단 거리입니다. 비용이 모두 같으면 BFS가, 음수가 있으면 벨만-포드가 맞습니다.

[주의]
힙에는 낡은 기록이 남아 있습니다. 꺼낸 거리가 지금 아는 거리보다 크면 건너뛰어야 합니다. 이 한 줄을 빼면 크게 느려질 수 있습니다.
"""

import heapq

INF = float("inf")


def dijkstra(graph, start):
    """(거리, 바로 앞 점). graph[a] = [(b, 비용), ...]"""
    dist = {v: INF for v in graph}
    before = {start: None}
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        d, a = heapq.heappop(heap)
        if d > dist[a]:                         # 이미 더 짧은 길을 찾은 낡은 기록
            continue
        for b, w in graph[a]:
            if d + w < dist[b]:                 # a를 거치는 편이 더 싸다
                dist[b] = d + w
                before[b] = a
                heapq.heappush(heap, (dist[b], b))
    return dist, before


def route(before, goal):
    """goal까지 지나는 점들"""
    path = []
    while goal is not None:
        path.append(goal)
        goal = before[goal]
    return path[::-1]


def check():
    from random import Random
    r = Random(35)
    for _ in range(300):
        n = r.randint(1, 7)
        g = {i: [(r.randrange(n), r.randint(0, 9)) for _ in range(r.randint(0, 3))] for i in range(n)}
        slow = {i: INF for i in range(n)}
        slow[0] = 0
        for _ in range(n):                      # 모든 길을 n번 되풀이해 살펴보는 느린 방법
            for a in g:
                for b, w in g[a]:
                    slow[b] = min(slow[b], slow[a] + w)
        dist, before = dijkstra(g, 0)
        assert dist == slow
        for v in range(n):
            if dist[v] < INF:
                p = route(before, v)
                assert sum(min(w for x, w in g[a] if x == b) for a, b in zip(p, p[1:])) == dist[v]


if __name__ == "__main__":
    roads = [("A", "B", 4), ("A", "C", 1), ("C", "B", 2), ("B", "D", 1), ("C", "D", 5)]
    g = {v: [] for v in "ABCD"}
    for a, b, w in roads:                       # 양쪽으로 다닐 수 있는 길
        g[a].append((b, w))
        g[b].append((a, w))
    dist, before = dijkstra(g, "A")
    print("거리:", dist)
    print("D까지 가는 길:", route(before, "D"))
    check()
