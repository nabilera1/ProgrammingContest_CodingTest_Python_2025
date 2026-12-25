r"""벨만-포드 (음수 비용이 있는 길)

[생각]
가장 짧은 길은 많아야 V-1개의 선으로 되어 있습니다. 모든 선을 한 번씩 살펴 거리를 줄이는 일을 V-1번 하면 끝납니다.
그 뒤에도 거리가 줄어든다면, 돌수록 비용이 줄어드는 고리(음수 사이클)가 있다는 뜻입니다.

[그림]
         4
    A ------> B            round 1 : B 4, C 1  (4 - 3)
    |         | -3         round 2 : nothing changes
   2|         v
    +-------> C            A->C costs 2, but A->B->C costs 1

[시간]
전체 | O(V × E)

[언제]
환전, 점수가 깎이는 길처럼 비용이 음수일 수 있을 때 씁니다. 음수가 없으면 다익스트라가 훨씬 빠릅니다.

[주의]
출발점에서 닿을 수 없는 곳의 음수 고리는 답에 영향이 없습니다. 거리가 무한대인 점에서는 출발하지 않게 하세요.
"""

INF = float("inf")


def bellman_ford(n, edges, start):
    """거리 목록. 출발점에서 닿는 음수 고리가 있으면 None"""
    dist = [INF] * n
    dist[start] = 0
    for _ in range(n):                          # n번째에도 줄어들면 고리가 있다
        changed = False
        for a, b, w in edges:
            if dist[a] + w < dist[b]:           # 무한대에서 출발하면 줄어들지 않는다
                dist[b] = dist[a] + w
                changed = True
        if not changed:
            return dist
    return None


def check():
    from random import Random
    r = Random(37)
    cycles = 0
    for _ in range(500):
        n = r.randint(1, 5)
        edges = [(r.randrange(n), r.randrange(n), r.randint(-3, 9)) for _ in range(r.randint(0, 8))]
        best = [0] + [INF] * (n - 1)            # best[v]: 선을 k개 이하로 쓴 최소 비용
        history = [best]
        for _ in range(2 * n):
            best = [min([best[v]] + [best[a] + w for a, b, w in edges if b == v]) for v in range(n)]
            history.append(best)
        has_cycle = history[n - 1] != history[2 * n]
        cycles += has_cycle
        assert bellman_ford(n, edges, 0) == (None if has_cycle else history[n - 1])
    assert cycles > 20


if __name__ == "__main__":
    print("거리:", bellman_ford(3, [(0, 1, 4), (0, 2, 2), (1, 2, -3)], 0))
    print("음수 고리:", bellman_ford(3, [(0, 1, 1), (1, 2, -2), (2, 1, 1)], 0))
    check()
