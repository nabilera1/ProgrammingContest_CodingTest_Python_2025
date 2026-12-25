r"""플로이드-워셜 (모든 점 사이의 최단 거리)

[생각]
"0번부터 k번까지의 점만 거쳐도 된다"고 할 때의 답을 k를 늘려 가며 구합니다. k번을 거치는 편이 짧으면 바꿉니다.
식 하나를 세 겹 반복문에 넣은 것이 전부라 가장 짧은 코드로 쓸 수 있습니다.

[그림]
  i ----------------> j        now
   \                 ^
    \               /          i -> k -> j is shorter?
     +-----> k ----+           d[i][j] = min(d[i][j], d[i][k] + d[k][j])

[시간]
전체 | O(V³). 파이썬은 점이 300~400개 안팎까지

[언제]
점은 적은데 모든 쌍의 거리가 필요할 때, "누가 누구보다 앞인지" 같은 이어짐을 볼 때 씁니다.

[주의]
거쳐 가는 점 k가 가장 바깥 반복문이어야 합니다. 순서를 바꾸면 답이 틀립니다.
"""

INF = float("inf")


def floyd(n, edges):
    d = [[0 if i == j else INF for j in range(n)] for i in range(n)]
    for a, b, w in edges:
        d[a][b] = min(d[a][b], w)               # 같은 두 점 사이에 길이 여러 개일 수 있다
    for k in range(n):
        dk = d[k]
        for row in d:
            via = row[k]                        # i에서 k까지
            if via < INF:
                for j in range(n):
                    if via + dk[j] < row[j]:
                        row[j] = via + dk[j]
    return d


def check():
    from random import Random
    r = Random(38)
    for _ in range(200):
        n = r.randint(1, 6)
        edges = [(r.randrange(n), r.randrange(n), r.randint(1, 9)) for _ in range(r.randint(0, 12))]
        got = floyd(n, edges)
        for s in range(n):
            dist = [INF] * n
            dist[s] = 0
            for _ in range(n):
                for a, b, w in edges:
                    dist[b] = min(dist[b], dist[a] + w)
            assert got[s] == dist


if __name__ == "__main__":
    for row in floyd(4, [(0, 1, 3), (1, 2, 1), (0, 2, 7), (2, 3, 2), (3, 0, 4)]):
        print(row)
    check()
