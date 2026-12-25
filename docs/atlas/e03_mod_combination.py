r"""큰 거듭제곱과 조합

[생각]
지수를 2진수로 보면 곱셈 몇 번으로 큰 거듭제곱을 구합니다. 13 = 8 + 4 + 1이므로 a^13 = a^8 × a^4 × a^1입니다.
조합 nCr은 파스칼의 삼각형으로 더해서 만들거나, 소수로 나눈 나머지가 필요하면 나눗셈을 "역원을 곱하는 일"로 바꿉니다.

[그림]
           1
          1 1             nCr = (n-1)C(r-1) + (n-1)Cr
         1 2 1                   pick #n      skip #n
        1 3 3 1
       1 4 6 4 1

[시간]
거듭제곱 | O(log 지수)
파스칼의 삼각형 | O(N²)
팩토리얼 준비 뒤 nCr 하나 | O(1)

[언제]
경우의 수를 1,000,000,007 같은 소수로 나눈 나머지로 구하라고 할 때 씁니다.

[주의]
나머지를 구한 수끼리 바로 나누면 안 됩니다. p가 소수일 때 a의 역원은 a^(p-2)입니다. n이 p 이상이면 이 방법도 쓸 수 없습니다.
"""

MOD = 1_000_000_007


def power(a, e, m):
    """a^e % m. 파이썬의 pow(a, e, m)과 같다"""
    out = 1 % m
    a %= m
    while e:
        if e & 1:                               # 지수의 이 자리가 1이면 곱한다
            out = out * a % m
        a = a * a % m                           # a, a^2, a^4, a^8, ...
        e >>= 1
    return out


def pascal(n):
    rows = [[1]]
    for _ in range(n):
        last = rows[-1]
        rows.append([1] + [x + y for x, y in zip(last, last[1:])] + [1])
    return rows


class Combination:
    """n이 limit 이하인 nCr % MOD를 바로 답한다"""

    def __init__(self, limit):
        self.fact = [1] * (limit + 1)
        for i in range(1, limit + 1):
            self.fact[i] = self.fact[i - 1] * i % MOD
        self.inv = [1] * (limit + 1)
        self.inv[limit] = power(self.fact[limit], MOD - 2, MOD)     # 역원은 한 번만 구하고
        for i in range(limit, 0, -1):
            self.inv[i - 1] = self.inv[i] * i % MOD                 # 나머지는 곱셈으로 내려온다

    def __call__(self, n, r):
        if not 0 <= r <= n:
            return 0
        return self.fact[n] * self.inv[r] % MOD * self.inv[n - r] % MOD


def check():
    from math import comb
    rows, c = pascal(60), Combination(300)
    for n in range(61):
        assert rows[n] == [comb(n, r) for r in range(n + 1)]
    for n in range(0, 301, 7):
        assert all(c(n, r) == comb(n, r) % MOD for r in range(-1, n + 2) if r >= 0)
    for a in range(12):
        for e in range(12):
            for m in range(1, 12):
                assert power(a, e, m) == a ** e % m


if __name__ == "__main__":
    for row in pascal(4):
        print(" ".join(map(str, row)).center(12))
    print("7^222 % 1000 =", power(7, 222, 1000))
    print("100000명 가운데 50000명을 고르는 수의 나머지:", Combination(100000)(100000, 50000))
    check()
