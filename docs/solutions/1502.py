from math import lcm

n = int(input())
bells = list(map(int, input().split()))
together = lcm(*bells)
print(together, together // min(bells))
