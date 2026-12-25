import sys
from heapq import heappush, heappushpop
input = sys.stdin.readline

input()
low, high = [], []                      # low: 작은 쪽 절반(부호를 바꾼 최대 힙), high: 큰 쪽 절반
total = 0
for x in map(int, input().split()):
    moved = -heappushpop(low, -x)       # x를 넣고, 작은 쪽에서 가장 큰 것을 꺼낸다
    if len(low) == len(high):
        heappush(low, -heappushpop(high, moved))
    else:
        heappush(high, moved)
    total += -low[0]
print(total)
