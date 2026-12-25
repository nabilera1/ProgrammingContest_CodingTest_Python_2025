r"""계수 정렬과 기수 정렬

[생각]
값끼리 견주지 않고 정렬합니다. 계수 정렬은 값마다 몇 개인지 세어 차례로 늘어놓습니다.
기수 정렬은 일의 자리, 십의 자리 순서로 바구니에 나누어 담았다가 모읍니다. 낮은 자리의 순서가 유지되는 것이 핵심입니다.

[그림]
  radix sort
  input    by ones    by tens    by hundreds
   170       170        802         024
   045       802        024         045
   075       024        045         075
   802       045        170         170
   024       075        075         802

[시간]
계수 정렬 | O(N + 값의 범위)
기수 정렬 | O(자릿수 × N)

[언제]
점수, 나이처럼 값의 범위가 좁은 자료가 아주 많을 때 계수 정렬을 씁니다. 메모리가 아주 작을 때도 값의 개수만 저장하면 됩니다.

[주의]
값의 범위가 10억이면 계수 정렬은 메모리가 모자랍니다. 음수가 있으면 가장 작은 값만큼 밀어서 0부터 시작하게 만드세요.
"""


def counting_sort(a):
    if not a:
        return []
    low = min(a)
    count = [0] * (max(a) - low + 1)
    for x in a:
        count[x - low] += 1                     # 음수도 0번 칸부터 시작하게 민다
    return [v + low for v, c in enumerate(count) for _ in range(c)]


def radix_sort(a):
    """0 이상의 정수만"""
    a, unit = list(a), 1
    while a and max(a) >= unit:
        buckets = [[] for _ in range(10)]
        for x in a:
            buckets[x // unit % 10].append(x)   # 이 자리의 숫자를 보고 담는다
        a = [x for b in buckets for x in b]     # 0번 바구니부터 모은다
        unit *= 10
    return a


def check():
    from random import Random
    r = Random(24)
    for _ in range(300):
        a = [r.randint(-20, 20) for _ in range(r.randint(0, 20))]
        assert counting_sort(a) == sorted(a)
        b = [r.randrange(10 ** r.randint(1, 5)) for _ in range(r.randint(0, 20))]
        assert radix_sort(b) == sorted(b)


if __name__ == "__main__":
    print("계수 정렬:", counting_sort([4, -1, 2, 4, 0, 2, 2]))
    print("기수 정렬:", radix_sort([170, 45, 75, 802, 24]))
    check()
