"""완전수: 자기 자신을 뺀 약수의 합이 자기 자신인 수. 6 = 1 + 2 + 3, 28 = 1 + 2 + 4 + 7 + 14

약수는 짝을 이룹니다. 28이면 (1, 28) (2, 14) (4, 7). 그래서 √n까지만 보면 됩니다.
"""


def divisor_sum(n):
    """n을 뺀 약수의 합"""
    total, d = 0, 1
    while d * d <= n:
        if n % d == 0:
            total += d
            if d != n // d:                         # 36의 6처럼 짝이 자기 자신이면 한 번만 더한다
                total += n // d
        d += 1
    return total - n


print([n for n in range(2, 10000) if divisor_sum(n) == n])

# 여러 수를 한꺼번에 구할 때는 거꾸로 생각한다: d는 d의 모든 배수의 약수다
limit = 10000
table = [0] * limit
for d in range(1, limit):
    for m in range(2 * d, limit, d):
        table[m] += d
assert all(table[n] == divisor_sum(n) for n in range(1, 2000))
print([n for n in range(2, limit) if table[n] == n])
