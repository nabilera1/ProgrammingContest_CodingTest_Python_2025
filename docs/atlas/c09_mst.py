r"""최소 신장 트리 (크루스칼)

[생각]
모든 점을 이으면서 비용을 가장 적게 쓰려면, 싼 선부터 보면서 "아직 떨어져 있는 두 묶음"을 잇는 선만 고릅니다.
이미 이어진 두 점을 또 이으면 고리가 생길 뿐이므로 건너뜁니다. 묶음 확인은 유니온 파인드가 합니다.

[그림]
  sorted edges : 1(A-C) 2(B-C) 3(A-B) 4(B-D)

    A         1: take       A        2: take      A
    |                       |                     |
    C                       C --- B               C --- B --- D
                      3 (A-B): skip, already joined    4: take

[시간]
전체 | O(E log E). 대부분 정렬에 듭니다

[언제]
전선, 도로, 네트워크를 가장 싸게 모두 이을 때 씁니다. 두 점 사이의 가장 짧은 길과는 다른 문제입니다.

[주의]
고른 선이 N-1개가 아니면 모두를 이을 수 없는 경우입니다.
"""


def kruskal(n, edges):
    """(비용의 합, 고른 선). 모두 이을 수 없으면 None. edges = [(비용, a, b), ...]"""
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]       # 올라가면서 길을 절반으로 줄인다
            x = parent[x]
        return x

    total, chosen = 0, []
    for w, a, b in sorted(edges):               # 싼 선부터
        ra, rb = find(a), find(b)
        if ra != rb:                            # 떨어져 있을 때만 잇는다
            parent[ra] = rb
            total += w
            chosen.append((a, b))
    return (total, chosen) if len(chosen) == n - 1 else None


def check():
    from itertools import combinations
    from random import Random
    r = Random(39)

    def joined(n, picked):
        seen, stack = {0}, [0]
        while stack:
            v = stack.pop()
            for _, a, b in picked:
                for x, y in ((a, b), (b, a)):
                    if x == v and y not in seen:
                        seen.add(y), stack.append(y)
        return len(seen) == n
    for _ in range(200):
        n = r.randint(1, 5)
        edges = [(r.randint(1, 9), a, b) for a in range(n) for b in range(a) if r.random() < 0.7]
        best = min((sum(e[0] for e in p) for p in combinations(edges, n - 1) if joined(n, p)), default=None)
        got = kruskal(n, edges)
        assert (got[0] if got else None) == best


if __name__ == "__main__":
    A, B, C, D = range(4)
    total, chosen = kruskal(4, [(3, A, B), (1, A, C), (2, B, C), (4, B, D), (6, C, D)])
    print("비용:", total, " 고른 선:", ["ABCD"[a] + "-" + "ABCD"[b] for a, b in chosen])
    check()
