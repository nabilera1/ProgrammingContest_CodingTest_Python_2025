"""다익스트라를 한 걸음씩 표로 보기

        4
    A ----- B          확정한 곳에서 나가는 길을 보고
    |      /|          다른 곳의 거리를 줄여 나갑니다.
   1|   2/  |1
    |  /    |          ? 는 아직 모르는 거리,
    C ----- D          * 는 확정한 거리입니다.
        5

원리와 길 되살리기까지 담은 코드는 docs/atlas/c05_dijkstra.py 에 있습니다.
"""

import heapq

INF = float("inf")


def dijkstra(graph, start):
    dist = {v: INF for v in graph}
    dist[start] = 0
    done, heap, step = set(), [(0, start)], 0
    print("걸음  확정  " + "".join(f"{v:>5}" for v in graph))
    while heap:
        d, now = heapq.heappop(heap)                # 아직 확정하지 않은 곳 가운데 가장 가까운 곳
        if now in done:                             # 힙에 남아 있던 낡은 기록
            continue
        done.add(now)
        for there, cost in graph[now].items():
            if d + cost < dist[there]:              # now를 거치는 편이 더 가깝다
                dist[there] = d + cost
                heapq.heappush(heap, (dist[there], there))
        step += 1
        row = "".join(f"{('?' if dist[v] == INF else str(dist[v])) + ('*' if v in done else ' '):>5}" for v in graph)
        print(f"{step:>3}    {now}    {row}")
    return dist


if __name__ == "__main__":
    graph = {
        "A": {"B": 4, "C": 1},
        "B": {"A": 4, "C": 2, "D": 1},
        "C": {"A": 1, "B": 2, "D": 5},
        "D": {"B": 1, "C": 5},
    }
    print("A에서의 거리:", dijkstra(graph, "A"))
