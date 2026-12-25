r"""비트마스크 동적 계획법 (외판원)

[생각]
"어디를 들렀는지"를 2진수 하나로 나타냅니다. 0번, 2번, 3번을 들렀으면 1101(2) = 13입니다.
지나온 순서는 중요하지 않습니다. 들른 곳의 모음과 지금 있는 곳만 같으면 앞으로의 답이 같습니다. 그래서 N! 대신 2^N × N가지만 보면 됩니다.

[그림]
  visited {0, 2, 3}  ->  bits 3 2 1 0
                              1 1 0 1  = 13
  add city 1         :  13 | (1 << 1) = 15
  is city 2 visited? :  13 >> 2 & 1   = 1

[시간]
전체 | O(2^N × N²). 파이썬은 N이 16 안팎까지

[언제]
도시를 모두 들르기, 사람과 일 짝짓기처럼 N이 20 이하로 작을 때 의심해 보세요.

[주의]
출발점으로 돌아오는 비용을 잊기 쉽습니다. 둥글게 도는 길이므로 어디에서 시작해도 답이 같고, 0번에서만 시작하면 됩니다.
"""

INF = float("inf")


def shortest_tour(cost):
    """모든 도시를 한 번씩 들르고 돌아오는 최소 비용. 갈 수 없는 길은 INF"""
    n = len(cost)
    full = (1 << n) - 1
    dp = [[INF] * n for _ in range(full + 1)]   # dp[들른 곳][지금 있는 곳]
    dp[1][0] = 0                                # 0번 도시만 들른 상태에서 시작
    for seen in range(1, full + 1, 2):          # 0번은 항상 들렀으므로 홀수만 본다
        for here in range(n):
            now = dp[seen][here]
            if now == INF:
                continue
            for there in range(n):
                if not seen >> there & 1:       # 아직 가지 않은 곳
                    after = seen | 1 << there
                    dp[after][there] = min(dp[after][there], now + cost[here][there])
    return min(dp[full][i] + cost[i][0] for i in range(n))


def check():
    from itertools import permutations
    from random import Random
    r = Random(64)
    for _ in range(150):
        n = r.randint(1, 6)
        c = [[0 if i == j else (INF if r.random() < 0.15 else r.randint(1, 20)) for j in range(n)] for i in range(n)]
        best = min(sum(c[a][b] for a, b in zip((0,) + p, p + (0,))) for p in permutations(range(1, n)))
        assert shortest_tour(c) == best


if __name__ == "__main__":
    print("최소 비용:", shortest_tour([[0, 10, 15, 20], [5, 0, 9, 10], [6, 13, 0, 12], [8, 8, 9, 0]]))
    check()
