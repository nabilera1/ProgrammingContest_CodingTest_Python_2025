import sys
from collections import OrderedDict
input = sys.stdin.readline

n, k = map(int, input().split())
recent = OrderedDict()              # 앞: 오래된 것, 뒤: 최근 것
hit = 0
for x in input().split():
    if x in recent:
        hit += 1
        recent.move_to_end(x)
    else:
        recent[x] = True
        if len(recent) > k:
            recent.popitem(last=False)
print(hit)
print(*reversed(recent))
