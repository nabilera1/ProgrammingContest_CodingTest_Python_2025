import sys
from heapq import heapify, heappop, heapreplace
input = sys.stdin.readline

input()
chains = list(map(int, input().split()))
heapify(chains)
total = 0
while len(chains) > 1:
    joined = heappop(chains) + chains[0]    # 가장 짧은 두 개
    total += joined
    heapreplace(chains, joined)             # 두 번째로 짧은 것을 빼고 이은 것을 넣는다
print(total)
