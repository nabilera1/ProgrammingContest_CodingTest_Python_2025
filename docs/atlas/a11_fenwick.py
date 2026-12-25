r"""펜윅 트리 (BIT)

[생각]
i번 칸은 "i에서 끝나는, 길이가 i의 가장 낮은 1비트인 구간"의 합을 맡습니다. 예를 들어 12 = 1100(2)이면 마지막 1비트가 4이므로 9~12번의 합입니다.
앞에서부터의 합은 마지막 1비트를 지우며 내려가면 되고, 값을 더할 때는 마지막 1비트를 더하며 올라갑니다.

[그림]
  cell   covers            i & -i
   1     1                   1
   2     1..2                2
   3     3                   1
   4     1....4              4
   6     5..6                2
   8     1..........8        8
  sum(7) = cell 7 + cell 6 + cell 4      (111 -> 110 -> 100)

[시간]
더하기, 앞에서부터의 합 | O(log N)
메모리 | N칸. 세그먼트 트리의 절반

[언제]
값이 바뀌는 구간 합, 그리고 "나보다 앞에 있으면서 나보다 큰 수"의 개수를 셀 때 씁니다. 코드가 열 줄 남짓이라 대회에서 외워 쓰기 좋습니다.

[주의]
번호를 1부터 써야 합니다. 0번은 마지막 1비트가 0이라 반복이 끝나지 않습니다.
"""


class Fenwick:
    def __init__(self, n):
        self.t = [0] * (n + 1)

    def add(self, i, x):
        """i번(1부터)에 x를 더한다"""
        while i < len(self.t):
            self.t[i] += x
            i += i & -i                         # i & -i: 가장 낮은 1비트

    def sum(self, i):
        """1번부터 i번까지의 합"""
        s = 0
        while i:
            s += self.t[i]
            i -= i & -i
        return s


def inversions(a):
    """순서가 뒤집힌 쌍의 수: 앞에 있으면서 더 큰 수를 센다"""
    rank = {x: i for i, x in enumerate(sorted(set(a)), 1)}      # 값을 1, 2, 3… 으로 줄인다
    seen, count = Fenwick(len(rank)), 0
    for k, x in enumerate(a):
        count += k - seen.sum(rank[x])          # 지금까지 나온 k개 가운데 x보다 큰 것
        seen.add(rank[x], 1)
    return count


def check():
    from random import Random
    r = Random(11)
    n = 30
    f, a = Fenwick(n), [0] * (n + 1)
    for _ in range(2000):
        i, x = r.randint(1, n), r.randint(-5, 5)
        f.add(i, x)
        a[i] += x
        q = r.randint(0, n)
        assert f.sum(q) == sum(a[:q + 1])
    for _ in range(200):
        b = [r.randrange(9) for _ in range(r.randint(0, 12))]
        assert inversions(b) == sum(b[i] > b[j] for j in range(len(b)) for i in range(j))


if __name__ == "__main__":
    f = Fenwick(8)
    for i, x in enumerate([5, 3, 8, 1, 9, 2, 7, 4], 1):
        f.add(i, x)
    print("칸에 적힌 값:", f.t[1:])
    print("3~5번의 합:", f.sum(5) - f.sum(2))
    print("[3, 1, 2]에서 뒤집힌 쌍:", inversions([3, 1, 2]))
    check()
