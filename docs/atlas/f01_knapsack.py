r"""배낭 문제와 동전

[생각]
dp[w]에 "무게 w까지 담을 때의 가장 큰 가치"를 적습니다. 물건을 하나씩 더하면서, 담지 않는 경우와 담는 경우 가운데 나은 쪽을 고릅니다.
한 물건을 한 번만 쓰려면 무게가 큰 쪽부터, 여러 번 써도 되면 작은 쪽부터 갱신합니다. 이 방향 하나가 두 문제를 가릅니다.

[그림]
  item (weight 3, value 6)
  w      0  1  2  3  4  5  6  7
  before 0  0  4  4  4  4  4  4
  after  0  0  4  6  6 10 10 10
                  ^     ^
                  0+6   4+6  (dp[w-3] + 6)

[시간]
전체 | O(물건 수 × 무게)

[언제]
예산 안에서 고르기, 동전으로 금액 만들기, 두 모둠의 무게 맞추기에 씁니다.

[주의]
무게가 10억처럼 크면 표를 만들 수 없습니다. 물건이 40개 이하라면 반으로 나누어 모두 해 보는 방법을, 가치가 작다면 "가치별 최소 무게"를 떠올리세요.
"""


def knapsack(items, limit):
    """각 물건을 한 번만. items = [(무게, 가치), ...]"""
    dp = [0] * (limit + 1)
    for weight, value in items:
        for w in range(limit, weight - 1, -1):  # 큰 쪽부터: dp[w-weight]에 아직 이 물건이 없다
            dp[w] = max(dp[w], dp[w - weight] + value)
    return dp[limit]


def fewest_coins(coins, amount):
    """동전을 여러 번 써서 만드는 가장 적은 개수. 만들 수 없으면 None"""
    INF = float("inf")
    dp = [0] + [INF] * amount
    for coin in coins:
        for a in range(coin, amount + 1):       # 작은 쪽부터: 같은 동전을 또 쓸 수 있다
            dp[a] = min(dp[a], dp[a - coin] + 1)
    return None if dp[amount] == INF else dp[amount]


def count_ways(coins, amount):
    """만드는 방법의 수. 순서만 다른 것은 같은 방법으로 센다"""
    dp = [1] + [0] * amount
    for coin in coins:                          # 동전이 바깥 반복문이어야 순서가 다른 것을 한 번만 센다
        for a in range(coin, amount + 1):
            dp[a] += dp[a - coin]
    return dp[amount]


def check():
    from itertools import product
    from random import Random
    r = Random(61)
    for _ in range(200):
        items = [(r.randint(1, 6), r.randint(1, 9)) for _ in range(r.randint(1, 7))]
        limit = r.randint(0, 15)
        best = 0
        for pick in product((0, 1), repeat=len(items)):
            if sum(p * w for p, (w, v) in zip(pick, items)) <= limit:
                best = max(best, sum(p * v for p, (w, v) in zip(pick, items)))
        assert knapsack(items, limit) == best
        coins, amount = r.sample(range(1, 8), r.randint(1, 3)), r.randint(1, 14)
        ways = [n for n in product(range(amount + 1), repeat=len(coins)) if sum(a * b for a, b in zip(n, coins)) == amount]
        assert count_ways(coins, amount) == len(ways)
        assert fewest_coins(coins, amount) == min(map(sum, ways), default=None)


if __name__ == "__main__":
    print("배낭 7까지:", knapsack([(2, 4), (3, 6), (4, 7), (5, 8)], 7))
    print("1, 3, 4원으로 6원:", fewest_coins([1, 3, 4], 6), "개,", count_ways([1, 3, 4], 6), "가지")
    check()
