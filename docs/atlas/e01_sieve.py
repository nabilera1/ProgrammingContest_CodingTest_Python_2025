r"""소수 구하기 (에라토스테네스의 체)

[생각]
2부터 차례로 보면서, 남아 있는 수(소수)의 배수를 모두 지웁니다. p의 배수는 p×p부터 지우면 됩니다. 그보다 작은 배수는 더 작은 소수가 이미 지웠기 때문입니다.
지우는 대신 "가장 작은 소수 약수"를 적어 두면 소인수분해가 나눗셈 몇 번으로 끝납니다.

[그림]
   2  3  x  5  x  7  x  x  x 11  x 13  x  x  x 17
        2     2     2  3  2     2     2  3  2
   (the number below shows which prime crossed it out)

[시간]
체 만들기 | O(N log log N), 거의 O(N)
수 하나가 소수인지 | O(√N)

[언제]
범위 안의 소수가 많이 필요하면 체를, 수 하나만 확인하면 √N까지 나누어 봅니다.

[주의]
1은 소수가 아닙니다. 큰 구간 [A, B]의 소수는 √B까지의 소수만 구한 뒤 그 구간만 지우면 됩니다.
"""


def sieve(n):
    """n 이하의 소수"""
    alive = bytearray([1]) * (n + 1)
    alive[:2] = bytes(min(2, n + 1))            # 0과 1은 소수가 아니다
    p = 2
    while p * p <= n:
        if alive[p]:
            alive[p * p::p] = bytes(len(range(p * p, n + 1, p)))    # p의 배수를 한꺼번에 지운다
        p += 1
    return [i for i in range(n + 1) if alive[i]]


def segment_primes(a, b):
    """a 이상 b 이하의 소수. b는 커도 되지만 b-a는 작아야 한다"""
    alive = bytearray([1]) * (b - a + 1)
    for p in sieve(int(b ** 0.5) + 1):
        first = max(p * p, (a + p - 1) // p * p)        # a 이상인 첫 배수
        for x in range(first, b + 1, p):
            alive[x - a] = 0
    return [a + i for i, ok in enumerate(alive) if ok and a + i > 1]


def factorize(n):
    """{소수: 횟수}"""
    out, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:                                   # 남은 수는 소수다
        out[n] = out.get(n, 0) + 1
    return out


def check():
    from math import prod
    slow = [n for n in range(1000) if n > 1 and all(n % d for d in range(2, n))]
    for n in range(1000):
        assert n > 200 and n % 97 or sieve(n) == [p for p in slow if p <= n]
    for a in range(1, 60):
        assert segment_primes(a, a + 200) == [p for p in slow if a <= p <= a + 200]
    for n in range(1, 1000):
        f = factorize(n)
        assert prod(p ** e for p, e in f.items()) == n and all(p in slow for p in f)


if __name__ == "__main__":
    print("30 이하의 소수:", sieve(30))
    print("10^12 근처의 소수:", segment_primes(10 ** 12, 10 ** 12 + 100))
    print("360 =", " × ".join(f"{p}^{e}" for p, e in factorize(360).items()))
    check()
