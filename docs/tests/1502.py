from kit import *

def small(r):
    n = r.randint(1, 3)
    return J([n, [r.randint(1, 12) for _ in range(n)]])
def cases():
    r = Random(1502)
    yield 0, "1\n1"
    yield 0, "4\n8 12 18 30"
    yield 0, "3\n7 7 7"
    yield 1, J([1000, list(range(1, 1001))])
    yield 1, J([1000, [r.randint(1, 1000) for _ in range(1000)]])
    yield 1, J([10, [997, 991, 983, 977, 971, 967, 953, 947, 941, 937]])
def brute(t):
    a = list(map(int, t.split()))[1:]; m = 1
    while any(m % x for x in a): m += 1
    return f"{m} {max(m // x for x in a)}"
