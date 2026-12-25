from kit import *

def small(r):
    return J([[r.randint(1, 30), r.randint(1, 8), r.randint(1, 8)]])
def cases():
    yield 0, "10 3 5"
    yield 0, "1 2 3"
    yield 0, "1000000 6 4"
    yield 1, "1000000000000 999 1000"
    yield 1, "999999999999 1 1000"
    yield 1, "987654321012 36 48"
def brute(t):
    n, a, b = map(int, t.split())
    return str(sum(d for d in range(1, n + 1) if d % a == 0 or d % b == 0))
