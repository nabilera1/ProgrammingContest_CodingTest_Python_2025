r"""희소 배열 (바뀌지 않는 배열의 구간 최솟값)

[생각]
길이가 1, 2, 4, 8…인 모든 구간의 최솟값을 미리 구해 둡니다. 길이 2^k 구간은 길이 2^(k-1) 구간 두 개를 이어 만듭니다.
물어본 구간은 길이 2^k인 두 구간을 겹쳐서 덮습니다. 최솟값은 겹쳐 세어도 답이 같습니다.

[그림]
  index    0  1  2  3  4  5  6
  value    5  2  4  7  1  3  6
  ask 1..5 (length 5, k = 2)
              [-- 4 cells --]
                 [-- 4 cells --]
           min(row2[1], row2[2]) = min(1, 1) = 1

[시간]
만들기 | O(N log N)
구간 묻기 | O(1)

[언제]
배열이 바뀌지 않고 질문이 아주 많을 때 씁니다. 최댓값, 최대공약수에도 됩니다.

[주의]
겹쳐 세면 안 되는 합에는 이 방법을 쓸 수 없습니다. 합은 누적합을 쓰세요.
"""


class SparseMin:
    def __init__(self, a):
        self.rows = [list(a)]                   # rows[k][i] = i부터 2^k칸의 최솟값
        half = 1
        while 2 * half <= len(a):
            last = self.rows[-1]
            self.rows.append([min(last[i], last[i + half]) for i in range(len(a) - 2 * half + 1)])
            half *= 2

    def ask(self, left, right):
        """[left, right) 구간의 최솟값"""
        k = (right - left).bit_length() - 1     # 구간에 들어가는 가장 큰 2의 거듭제곱
        return min(self.rows[k][left], self.rows[k][right - (1 << k)])


def check():
    from random import Random
    r = Random(12)
    for n in range(1, 40):
        a = [r.randrange(100) for _ in range(n)]
        t = SparseMin(a)
        assert all(t.ask(i, j) == min(a[i:j]) for i in range(n) for j in range(i + 1, n + 1))


if __name__ == "__main__":
    t = SparseMin([5, 2, 4, 7, 1, 3, 6])
    for k, row in enumerate(t.rows):
        print(f"길이 {1 << k}:", row)
    print("1~5번의 최솟값:", t.ask(1, 6), " 1~3번:", t.ask(1, 4))
    check()
