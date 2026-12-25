import sys
from collections import Counter
input = sys.stdin.readline

n, k = map(int, input().split())
count = Counter(input().strip() for _ in range(n))
for name, c in sorted(count.items(), key=lambda x: (-x[1], x[0]))[:k]:
    print(name, c)
