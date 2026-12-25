# 제목: 1번에서 가장 먼 곳
# 귀띔: 1번 교실이 한가운데에 있다면 어떻게 될까요?
# 이 코드에는 틀리는 입력이 있습니다. 반례 찾기 화면에서 찾아보세요.
n = int(input())
tree = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b, w = map(int, input().split())
    tree[a].append((b, w))
    tree[b].append((a, w))
dist = [-1] * (n + 1)
dist[1] = 0
stack = [1]
while stack:
    now = stack.pop()
    for nxt, w in tree[now]:
        if dist[nxt] < 0:
            dist[nxt] = dist[now] + w
            stack.append(nxt)
print(max(dist))
