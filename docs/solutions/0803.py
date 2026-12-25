n, k = map(int, input().split())

def count(x):
    """곱셈표에서 x 이하인 수의 개수"""
    full = min(n, x // n)               # 이 행까지는 n개 모두 x 이하
    return full * n + sum(x // i for i in range(full + 1, min(n, x) + 1))

lo, hi = 0, n * n                       # lo는 항상 모자람, hi는 항상 충분
while hi - lo > 1:
    mid = (lo + hi) // 2
    if count(mid) >= k:
        hi = mid
    else:
        lo = mid
print(hi)
