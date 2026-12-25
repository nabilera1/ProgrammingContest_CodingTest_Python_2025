import sys
from heapq import heappush, heapreplace
input = sys.stdin.readline

n = int(input())
groups = sorted(tuple(map(int, input().split())) for _ in range(n))
rooms = []                              # 자습실마다 끝나는 시각
for start, end in groups:
    if rooms and rooms[0] <= start:
        heapreplace(rooms, end)         # 가장 먼저 비는 자습실을 이어서 쓴다
    else:
        heappush(rooms, end)
print(len(rooms))
