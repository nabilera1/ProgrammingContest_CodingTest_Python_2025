r"""누적합 (한 줄과 표)

[생각]
맨 앞에서부터의 합을 미리 적어 두면, 어떤 구간의 합이든 뺄셈 한 번입니다. 표에서는 큰 직사각형에서 두 조각을 빼고, 두 번 뺀 모퉁이를 한 번 더해 줍니다.
나머지가 같은 두 누적합을 빼면 나누어떨어집니다. 이 사실로 "합이 M의 배수인 구간"을 한 번에 셉니다.

[그림]
  value    2  5  1  4  3           +-------+-----+
  sum    0  2  7  8 12 15          |   A   |  B  |   D = whole
  [1, 4) = sum[4] - sum[1]         +-------+-----+       - (A + B)
         = 12 - 2 = 10             |   C   |  D  |       - (A + C)
                                   +-------+-----+       + A

[시간]
준비 | O(칸의 수)
질문 하나 | O(1)

[언제]
값이 바뀌지 않는 구간 합 질문이 많을 때 씁니다. 값이 바뀌면 펜윅 트리를 쓰세요.

[주의]
맨 앞에 0을 하나 넣어 두면 첫 칸부터 시작하는 구간을 따로 처리하지 않아도 됩니다.
"""

from itertools import accumulate


def line_sums(a):
    return [0] + list(accumulate(a))


def table_sums(t):
    h, w = len(t), len(t[0])
    s = [[0] * (w + 1) for _ in range(h + 1)]
    for r in range(h):
        for c in range(w):
            s[r + 1][c + 1] = t[r][c] + s[r][c + 1] + s[r + 1][c] - s[r][c]
    return s


def table_ask(s, r1, c1, r2, c2):
    """[r1, r2) × [c1, c2) 직사각형의 합"""
    return s[r2][c2] - s[r1][c2] - s[r2][c1] + s[r1][c1]


def count_multiples(a, m):
    """합이 m의 배수인 이어진 구간의 수"""
    seen = [0] * m                              # seen[나머지] = 그런 누적합이 나온 횟수
    count = 0
    for s in line_sums(a):
        count += seen[s % m]                    # 나머지가 같은 앞의 것과 짝지으면 배수가 된다
        seen[s % m] += 1
    return count


def check():
    from random import Random
    r = Random(51)
    for _ in range(200):
        a = [r.randint(-5, 9) for _ in range(r.randint(1, 9))]
        s, n, m = line_sums(a), len(a), r.randint(1, 6)
        part = [(i, j) for i in range(n) for j in range(i + 1, n + 1)]
        assert all(s[j] - s[i] == sum(a[i:j]) for i, j in part)
        assert count_multiples(a, m) == sum(sum(a[i:j]) % m == 0 for i, j in part)
        h, w = r.randint(1, 4), r.randint(1, 4)
        t = [[r.randint(-5, 9) for _ in range(w)] for _ in range(h)]
        q = table_sums(t)
        for r1 in range(h):
            for r2 in range(r1 + 1, h + 1):
                for c1 in range(w):
                    for c2 in range(c1 + 1, w + 1):
                        assert table_ask(q, r1, c1, r2, c2) == sum(sum(x[c1:c2]) for x in t[r1:r2])


if __name__ == "__main__":
    s = line_sums([2, 5, 1, 4, 3])
    print("누적합:", s, " 1~3번의 합:", s[4] - s[1])
    print("표의 합:", table_ask(table_sums([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), 1, 1, 3, 3))
    print("합이 3의 배수인 구간:", count_multiples([1, 2, 3, 1, 2], 3))
    check()
