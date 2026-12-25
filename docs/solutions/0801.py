import sys
input = sys.stdin.readline

n, k = map(int, input().split())
bars = list(map(int, input().split()))
lo, hi = 0, max(bars) + 1               # lo는 항상 가능, hi는 항상 불가능
while hi - lo > 1:
    mid = (lo + hi) // 2
    if sum(b // mid for b in bars) >= k:
        lo = mid
    else:
        hi = mid
print(lo)
