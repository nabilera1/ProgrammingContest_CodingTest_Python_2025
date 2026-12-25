import sys
from heapq import heappop, heappush
input = sys.stdin.readline

n = int(input())
tasks = sorted(tuple(map(int, input().split())) for _ in range(n))
chosen = []                             # 하기로 한 과제의 점수
for deadline, point in tasks:
    heappush(chosen, point)
    if len(chosen) > deadline:          # 날짜가 모자라면 점수가 가장 작은 과제를 포기
        heappop(chosen)
print(sum(chosen))
