r"""답을 이분 탐색하기

[생각]
답을 바로 구하기는 어렵지만 "X로 될까?"는 쉽게 답할 수 있는 문제가 있습니다. X가 커질수록 쉬워진다면, 안 되는 값과 되는 값 사이의 경계가 하나뿐입니다.
그 경계를 이분 탐색으로 찾습니다. 아래 예는 책을 K묶음으로 나눌 때 가장 무거운 묶음을 가볍게 만드는 문제입니다.

[그림]
  X         ...  16   17   18   19   20  ...
  possible?      no   no   YES  YES  YES
                         ^
                        no | yes boundary  -> answer 18

[시간]
전체 | O(확인 한 번 × log(답의 범위))

[언제]
"가장 큰 값을 가장 작게", "가장 가까운 거리를 가장 멀게"라는 말이 나오면 먼저 떠올려 보세요.

[주의]
항상 "low는 안 되는 값, high는 되는 값"이라는 약속을 지키면 끝에서 헷갈리지 않습니다. 두 값이 이웃하면 멈춥니다.
"""


def first_true(low, high, ok):
    """ok가 처음 참이 되는 정수. ok(low)는 거짓, ok(high)는 참이라고 약속한다"""
    while high - low > 1:
        mid = (low + high) // 2
        if ok(mid):
            high = mid
        else:
            low = mid
    return high


def lightest_split(weights, k):
    """순서대로 k묶음 이하로 나눌 때, 가장 무거운 묶음의 무게를 가장 작게"""
    def ok(limit):
        groups, now = 1, 0
        for w in weights:
            if now + w > limit:                 # 더 담을 수 없으면 새 묶음
                groups += 1
                now = 0
            now += w
        return groups <= k
    # 가장 무거운 책보다 가벼운 한도는 불가능, 전부 한 묶음이면 항상 가능
    return first_true(max(weights) - 1, sum(weights), ok)


def check():
    from itertools import combinations
    from random import Random
    r = Random(54)
    for _ in range(300):
        a = [r.randint(1, 9) for _ in range(r.randint(1, 8))]
        n, k = len(a), r.randint(1, 8)
        best = min(max(sum(a[i:j]) for i, j in zip((0,) + cut, cut + (n,)))
                   for m in range(min(k, n)) for cut in combinations(range(1, n), m))
        assert lightest_split(a, k) == best


if __name__ == "__main__":
    print("책을 두 묶음으로:", lightest_split([7, 2, 5, 10, 8], 2))
    print("책을 세 묶음으로:", lightest_split([7, 2, 5, 10, 8], 3))
    print("제곱해서 1000 이상이 되는 가장 작은 수:", first_true(0, 1000, lambda x: x * x >= 1000))
    check()
