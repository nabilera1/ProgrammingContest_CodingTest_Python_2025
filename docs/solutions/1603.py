import sys
input = sys.stdin.readline

n, q = map(int, input().split())
up = [[0, 1] + list(map(int, input().split()))]     # up[0][v] = 바로 위 상사 (1번의 위는 자기 자신)
depth = [0] * (n + 1)
for v in range(2, n + 1):
    depth[v] = depth[up[0][v]] + 1                  # 상사의 번호가 더 작아 이미 계산되어 있다
LOG = max(1, max(depth).bit_length())
for _ in range(LOG - 1):
    last = up[-1]
    up.append([last[p] for p in last])              # 2배 위의 상사

def lca(a, b):
    if depth[a] < depth[b]:
        a, b = b, a
    gap = depth[a] - depth[b]
    for j in range(LOG):                            # a를 b와 같은 깊이까지 올린다
        if gap >> j & 1:
            a = up[j][a]
    if a == b:
        return a
    for j in range(LOG - 1, -1, -1):
        if up[j][a] != up[j][b]:                    # 아직 만나지 않을 만큼만 올라간다
            a, b = up[j][a], up[j][b]
    return up[0][a]

print("\n".join(str(lca(*map(int, input().split()))) for _ in range(q)))
