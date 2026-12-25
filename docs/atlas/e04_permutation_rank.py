r"""순열의 순서와 자리바꿈

[생각]
사전순으로 늘어놓은 순열에서 맨 앞자리가 정해지면 그 뒤는 (N-1)!가지입니다. 그래서 순서를 팩토리얼로 나누면 앞자리부터 하나씩 정해집니다.
반대로 순열이 주어지면 "앞에 올 수 있었던 더 작은 수의 개수 × 뒤의 가짓수"를 더해 순서를 압니다.

[그림]
  4 numbers, order 9 (starting from 0)
  9 = 1*3! + 1*2! + 1*1!
      |      |      |
      2      3      4   1        -> [2, 3, 4, 1]
     (index 1 of 1234, index 1 of 134, index 1 of 14)

[시간]
순서 → 순열, 순열 → 순서 | O(N²)

[언제]
모든 순열을 만들지 않고 K번째 하나만 알고 싶을 때 씁니다. 12!만 해도 4억이 넘어서 차례로 세어서는 닿을 수 없습니다.

[주의]
문제의 순서가 1부터인지 0부터인지 확인하세요. 아래 함수는 0부터 셉니다. 선물을 서로 바꾸어 아무도 자기 것을 받지 않는 경우의 수(교란 순열)는 D(n) = (n-1) × (D(n-1) + D(n-2))입니다.
"""

from math import factorial


def kth_permutation(items, k):
    """정렬된 items의 순열 가운데 k번째(0부터)"""
    left, out = sorted(items), []
    while left:
        block = factorial(len(left) - 1)        # 맨 앞을 정했을 때 뒤의 가짓수
        i, k = divmod(k, block)
        out.append(left.pop(i))
    return out


def order_of(perm):
    """사전순에서 몇 번째인지(0부터)"""
    left, k = sorted(perm), 0
    for x in perm:
        i = left.index(x)                       # x보다 작은 수가 i개 남아 있었다
        k += i * factorial(len(left) - 1)
        left.pop(i)
    return k


def derangements(n):
    """아무도 자기 것을 받지 않는 경우의 수"""
    a, b = 1, 0                                 # D(0), D(1)
    for i in range(2, n + 1):
        a, b = b, (i - 1) * (a + b)
    return b if n else a


def check():
    from itertools import permutations
    for n in range(1, 7):
        for k, p in enumerate(permutations(range(1, n + 1))):
            assert kth_permutation(range(1, n + 1), k) == list(p) and order_of(p) == k
    for n in range(8):
        assert derangements(n) == sum(all(i != x for i, x in enumerate(p)) for p in permutations(range(n)))


if __name__ == "__main__":
    print("1~4의 9번째 순열:", kth_permutation([1, 2, 3, 4], 9))
    print("[2, 3, 4, 1]의 순서:", order_of([2, 3, 4, 1]))
    print("다섯 명이 선물을 바꾸는 경우:", derangements(5))
    check()
