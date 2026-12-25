import sys
from itertools import accumulate
input = sys.stdin.readline

n, q = map(int, input().split())
s = [0, *accumulate(map(int, input().split()))]
out = []
for _ in range(q):
    a, b = map(int, input().split())
    out.append(s[b] - s[a - 1])
print("\n".join(map(str, out)))
