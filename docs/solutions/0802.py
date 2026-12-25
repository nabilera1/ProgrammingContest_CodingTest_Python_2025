import sys
input = sys.stdin.readline

n, c = map(int, input().split())
lockers = sorted(map(int, input().split()))

def can_pick(gap):
    """간격을 gap 이상으로 하면서 c개를 고를 수 있는가"""
    count, last = 1, lockers[0]
    for x in lockers:
        if x - last >= gap:
            count += 1
            last = x
    return count >= c

lo, hi = 1, lockers[-1] - lockers[0] + 1    # lo는 항상 가능, hi는 항상 불가능
while hi - lo > 1:
    mid = (lo + hi) // 2
    if can_pick(mid):
        lo = mid
    else:
        hi = mid
print(lo)
