r"""세그먼트 트리

[생각]
구간을 절반씩 나누어 각 구간의 답(합, 최댓값 등)을 미리 적어 둡니다. 어떤 구간이든 몇 개의 칸을 이어 붙이면 만들 수 있습니다.
값 하나가 바뀌면 그 값을 포함하는 칸만, 아래에서 위로 고치면 됩니다.

[그림]
  sum tree, query [2, 6) = 2 + 5 + 9 + 1
  node 1            [       27       ]
  node 2-3      [   11   ]      [  16   ]
  node 4-7    [ 4 ]  [ 7 ]*  [10 ]*  [ 6 ]
  leaves      3  1   2  5    9   1   4   2      * : used cells

[시간]
만들기 | O(N)
값 바꾸기, 구간 묻기 | O(log N)

[언제]
값이 바뀌면서 구간의 합, 최댓값, 최솟값, 최대공약수를 계속 물을 때 씁니다. 바뀌지 않으면 누적합이나 희소 배열이 더 빠릅니다.

[주의]
합칠 수 있는 연산(결합 법칙)이어야 합니다. 빈 구간의 답(항등원)을 연산에 맞게 정하세요. 합은 0, 최댓값은 -inf, 최솟값은 inf입니다.
"""


class SegmentTree:
    def __init__(self, values, join, empty):
        """join: 두 답을 합치는 함수, empty: 빈 구간의 답"""
        self.n, self.join, self.empty = len(values), join, empty
        self.t = [empty] * self.n + list(values)            # 맨 아래 칸은 t[n:]
        for i in range(self.n - 1, 0, -1):
            self.t[i] = join(self.t[2 * i], self.t[2 * i + 1])

    def set(self, i, value):
        i += self.n
        self.t[i] = value
        while i > 1:                                        # 부모로 올라가며 고친다
            i //= 2
            self.t[i] = self.join(self.t[2 * i], self.t[2 * i + 1])

    def ask(self, left, right):
        """[left, right) 구간의 답. 왼쪽과 오른쪽을 따로 모아 순서를 지킨다"""
        a, b = self.empty, self.empty
        left, right = left + self.n, right + self.n
        while left < right:
            if left % 2:                                    # 오른쪽 자식이면 부모가 구간을 벗어나므로 혼자 쓴다
                a = self.join(a, self.t[left])
                left += 1
            if right % 2:
                right -= 1
                b = self.join(self.t[right], b)
            left //= 2
            right //= 2
        return self.join(a, b)


def check():
    from operator import add
    from random import Random
    r = Random(10)
    for join, empty, slow in ((add, 0, sum), (max, float("-inf"), max), (min, float("inf"), min)):
        for n in (1, 2, 7, 8, 13):
            a = [r.randint(-9, 9) for _ in range(n)]
            tree = SegmentTree(a, join, empty)
            for _ in range(200):
                i, x = r.randrange(n), r.randint(-9, 9)
                a[i] = x
                tree.set(i, x)
                s = r.randrange(n)
                e = r.randint(s + 1, n)
                assert tree.ask(s, e) == slow(a[s:e])


if __name__ == "__main__":
    a = [3, 1, 2, 5, 9, 1, 4, 2]
    total = SegmentTree(a, lambda x, y: x + y, 0)
    print("2~5번의 합:", total.ask(2, 6))
    total.set(3, 0)
    print("3번을 0으로 바꾼 뒤:", total.ask(2, 6))
    print("2~5번의 최댓값:", SegmentTree(a, max, float("-inf")).ask(2, 6))
    check()
