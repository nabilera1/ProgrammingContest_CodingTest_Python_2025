r"""퀵 정렬과 퀵 선택

[생각]
기준값 하나를 골라 작은 것, 같은 것, 큰 것으로 나눕니다. 나눈 뒤에는 기준값의 자리가 정해집니다.
K번째 값만 필요하면 양쪽을 다 정렬할 필요 없이 K가 들어 있는 쪽만 계속 보면 됩니다.

[그림]
  find 4th smallest,  pivot 5
  [8 3 5 9 1 5 2]
   less [3 1 2]   equal [5 5]   more [8 9]
        1..3           4..5          6..7      -> 4th is 5

[시간]
퀵 정렬 | 평균 O(N log N), 최악 O(N²)
퀵 선택 | 평균 O(N)

[언제]
전체 순서는 필요 없고 K번째 값, 중앙값만 필요할 때 씁니다.

[주의]
기준값을 항상 맨 앞으로 고르면 이미 정렬된 자료에서 최악이 됩니다. 무작위로 고르세요. "같은 것"을 따로 빼 두지 않으면 같은 값이 많을 때 느려집니다.
"""

from random import choice


def split(a):
    """무작위 기준값보다 작은 것, 같은 것, 큰 것"""
    p = choice(a)
    return [x for x in a if x < p], [x for x in a if x == p], [x for x in a if x > p]


def quick_sort(a):
    if len(a) <= 1:
        return list(a)
    less, same, more = split(a)
    return quick_sort(less) + same + quick_sort(more)


def kth(a, k):
    """k번째로 작은 값 (1부터)"""
    while True:
        less, same, more = split(a)
        if k <= len(less):
            a = less                            # 답은 작은 쪽에 있다
        elif k <= len(less) + len(same):
            return same[0]
        else:
            k -= len(less) + len(same)          # 앞의 것들을 건너뛴 만큼 순서를 당긴다
            a = more


def check():
    from random import Random
    r = Random(23)
    for _ in range(300):
        a = [r.randrange(12) for _ in range(r.randint(1, 15))]
        assert quick_sort(a) == sorted(a)
        assert [kth(a, k) for k in range(1, len(a) + 1)] == sorted(a)


if __name__ == "__main__":
    a = [8, 3, 5, 9, 1, 5, 2]
    print("정렬:", quick_sort(a))
    print("4번째로 작은 값:", kth(a, 4))
    check()
