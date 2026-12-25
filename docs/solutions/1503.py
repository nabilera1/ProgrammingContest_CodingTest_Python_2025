import sys
input = sys.stdin.readline
MOD = 1_000_000_007
TOP = 200_000

fact = [1] * (TOP + 1)
for i in range(1, TOP + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (TOP + 1)                       # inv[i] = i!의 역원
inv[TOP] = pow(fact[TOP], MOD - 2, MOD)
for i in range(TOP, 0, -1):
    inv[i - 1] = inv[i] * i % MOD

out = []
for _ in range(int(input())):
    n, r = map(int, input().split())
    out.append(fact[n] * inv[r] % MOD * inv[n - r] % MOD)
print("\n".join(map(str, out)))
