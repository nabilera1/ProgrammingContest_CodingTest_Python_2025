n, m = map(int, input().split())
bad = [[False] * (n + 1) for _ in range(n + 1)]
for _ in range(m):
    a, b = map(int, input().split())
    bad[a][b] = bad[b][a] = True

used = [False] * (n + 1)

def sit(count, last):
    """count명이 앉았고 마지막에 앉은 사람이 last일 때, 나머지를 앉히는 방법의 수"""
    if count == n:
        return 1
    ways = 0
    for x in range(1, n + 1):
        if not used[x] and not bad[last][x]:    # 규칙을 어기면 아예 들어가지 않는다
            used[x] = True
            ways += sit(count + 1, x)
            used[x] = False                     # 되돌리기
    return ways

print(sit(0, 0))                                # 0번은 아무와도 다투지 않는 가상의 학생
