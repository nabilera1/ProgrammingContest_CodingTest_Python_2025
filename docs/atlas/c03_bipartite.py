r"""두 편으로 나누기 (이분 그래프)

[생각]
이웃끼리 서로 다른 색을 칠해 봅니다. 한 점의 색을 정하면 이웃의 색이 정해지고, 이웃의 이웃도 정해집니다.
이미 칠한 이웃이 나와 같은 색이면 두 편으로 나눌 수 없습니다. 이런 일은 길이가 홀수인 고리가 있을 때만 생깁니다.

[그림]
  even cycle: OK          odd cycle: impossible
   A --- B                  A --- B
   |     |                   \   /
   B --- A                     ?

[시간]
한 번 탐색 | O(점 + 선)

[언제]
싸운 친구끼리 다른 팀으로 나누기, 짝짓기 문제의 준비 단계에 씁니다.

[주의]
그래프가 여러 덩어리일 수 있습니다. 1번 점에서만 시작하면 다른 덩어리를 놓칩니다.
"""

from collections import deque


def two_teams(n, edges):
    """0번부터 n-1번까지의 팀(0 또는 1). 나눌 수 없으면 None"""
    graph = [[] for _ in range(n)]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    team = [None] * n
    for s in range(n):                          # 덩어리마다 한 번씩 시작한다
        if team[s] is not None:
            continue
        team[s] = 0
        q = deque([s])
        while q:
            a = q.popleft()
            for b in graph[a]:
                if team[b] is None:
                    team[b] = 1 - team[a]       # 이웃은 반대편
                    q.append(b)
                elif team[b] == team[a]:
                    return None                 # 이웃인데 같은 편이면 불가능
    return team


def check():
    from itertools import product
    from random import Random
    r = Random(33)
    for _ in range(400):
        n = r.randint(1, 6)
        edges = [(a, b) for a in range(n) for b in range(a) if r.random() < 0.35]
        possible = any(all(t[a] != t[b] for a, b in edges) for t in product((0, 1), repeat=n))
        got = two_teams(n, edges)
        assert (got is not None) == possible
        assert got is None or all(got[a] != got[b] for a, b in edges)


if __name__ == "__main__":
    print("네 명이 둥글게:", two_teams(4, [(0, 1), (1, 2), (2, 3), (3, 0)]))
    print("세 명이 둥글게:", two_teams(3, [(0, 1), (1, 2), (2, 0)]))
    check()
