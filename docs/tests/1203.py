from kit import *

def w(r, n, s):
    return "".join(r.choice(s) for _ in range(n))
def small(r):
    return J([w(r, r.randint(1, 5), "abc"), w(r, r.randint(1, 5), "abc")])
def cases():
    r = Random(1203)
    yield 0, "a\na"
    yield 0, "abcdefg\nbcdefga"
    yield 0, "aaaaaaa\nb"
    yield 1, J([w(r, 1000, "ab"), w(r, 1000, "ab")])
    yield 1, J([w(r, 1000, "abcdefghij"), w(r, 900, "abcdefghij")])
    s = w(r, 1000, "abcd"); yield 1, J([s, s[500:] + s[:500]])
def brute(t):
    a, b = t.split()
    def f(i, j):
        if i == len(a) or j == len(b): return len(a) - i + len(b) - j
        return min(f(i + 1, j + 1) + (a[i] != b[j]), f(i + 1, j) + 1, f(i, j + 1) + 1)
    return str(f(0, 0))
