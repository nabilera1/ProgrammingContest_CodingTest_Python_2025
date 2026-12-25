import sys
input = sys.stdin.readline

n = int(input())
tree = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b, w = map(int, input().split())
    tree[a].append((b, w))
    tree[b].append((a, w))

def farthest(start):
    """start에서 가장 먼 교실과 그 거리"""
    dist = [-1] * (n + 1)
    dist[start] = 0
    stack = [start]
    while stack:
        now = stack.pop()
        for nxt, w in tree[now]:
            if dist[nxt] < 0:
                dist[nxt] = dist[now] + w
                stack.append(nxt)
    far = max(range(1, n + 1), key=lambda x: dist[x])
    return far, dist[far]

print(farthest(farthest(1)[0])[1])
