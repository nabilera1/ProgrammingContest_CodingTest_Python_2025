from math import lcm

def total(m):
    """1~n 중 m의 배수의 합"""
    c = n // m
    return m * c * (c + 1) // 2

n, a, b = map(int, input().split())
print(total(a) + total(b) - total(lcm(a, b)))
