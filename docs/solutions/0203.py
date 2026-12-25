import sys
from bisect import bisect_left, bisect_right
input = sys.stdin.readline

n, q = map(int, input().split())
a = sorted(map(int, input().split()))
out = []
for _ in range(q):
    l, r = map(int, input().split())
    out.append(bisect_right(a, r) - bisect_left(a, l))
print("\n".join(map(str, out)))
