MOD = 1_000_007

n, m = map(int, input().split())
broken = set(map(int, input().split())) if m else set()
ways = [0] * (n + 1)
ways[0] = 1                             # 바닥에 서 있는 방법은 한 가지
for i in range(1, n + 1):
    if i not in broken:
        ways[i] = sum(ways[max(0, i - 3):i]) % MOD
print(ways[n])
