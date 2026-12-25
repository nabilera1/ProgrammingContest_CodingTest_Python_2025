r"""가장 긴 증가 수열과 공통 수열

[생각]
증가 수열(LIS)은 "길이가 k인 증가 수열의 마지막 값 가운데 가장 작은 것"만 기억합니다. 마지막 값이 작을수록 뒤에 이어 붙이기 쉽기 때문입니다.
공통 수열(LCS)은 두 문자열의 앞부분끼리 견준 표를 만듭니다. 글자가 같으면 대각선에서 1을 더하고, 다르면 위와 왼쪽 가운데 큰 쪽을 가져옵니다.

[그림]
  LCS          ""  C  A  B          LIS of 3 1 4 1 5 2
         ""    0  0  0  0             tails [3]
         A     0  0  1  1             tails [1]
         B     0  0  1  2             tails [1, 4] -> [1, 4, 5] -> [1, 2, 5]
         C     0  1  1  2             length 3

[시간]
LIS | O(N log N)
LCS | O(N × M)

[언제]
전깃줄 교차, 상자 쌓기는 LIS로, 두 파일의 차이와 유전자 견주기는 LCS로 풉니다.

[주의]
tails는 실제 증가 수열이 아닙니다. 위의 [1, 2, 5]도 원래 순서에는 없습니다. 수열 자체가 필요하면 바로 앞 원소의 위치를 따로 적어야 합니다.
"""

from bisect import bisect_left


def lis(a):
    """가장 긴 증가 수열 하나"""
    tails, where, before = [], [], [None] * len(a)      # where[k]: tails[k]의 위치
    for i, x in enumerate(a):
        k = bisect_left(tails, x)               # x를 끝에 붙일 수 있는 가장 긴 길이
        if k == len(tails):
            tails.append(x)
            where.append(i)
        else:
            tails[k], where[k] = x, i           # 같은 길이면 더 작은 끝값이 유리하다
        before[i] = where[k - 1] if k else None
    out, i = [], where[-1] if where else None
    while i is not None:                        # 마지막 값에서 거꾸로 따라간다
        out.append(a[i])
        i = before[i]
    return out[::-1]


def lcs(a, b):
    """가장 긴 공통 수열 하나"""
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            dp[i + 1][j + 1] = dp[i][j] + 1 if x == y else max(dp[i][j + 1], dp[i + 1][j])
    out, i, j = [], len(a), len(b)
    while i and j:                              # 오른쪽 아래에서 거꾸로 따라간다
        if a[i - 1] == b[j - 1]:
            out.append(a[i - 1])
            i, j = i - 1, j - 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(out))


def check():
    from itertools import combinations
    from random import Random
    r = Random(62)

    def inside(s, t):                           # s가 t에서 차례로 나오는가
        it = iter(t)
        return all(x in it for x in s)
    for _ in range(300):
        a = [r.randrange(9) for _ in range(r.randint(0, 9))]
        best = max(k for k in range(len(a) + 1) for c in combinations(a, k) if all(x < y for x, y in zip(c, c[1:])))
        got = lis(a)
        assert len(got) == best and inside(got, a) and got == sorted(set(got))
        s, t = ("".join(r.choice("abc") for _ in range(r.randint(0, 7))) for _ in range(2))
        best = max(k for k in range(len(s) + 1) for c in combinations(s, k) if inside(c, t))
        got = lcs(s, t)
        assert len(got) == best and inside(got, s) and inside(got, t)


if __name__ == "__main__":
    print("증가 수열:", lis([3, 1, 4, 1, 5, 2, 6]))
    print("공통 수열:", lcs("ACAYKP", "CAPCAK"))
    check()
