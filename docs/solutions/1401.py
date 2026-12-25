import sys
input = sys.stdin.readline

n, q = map(int, input().split())
parent = list(range(n + 1))
size = [1] * (n + 1)

def find(x):
    """x가 속한 모임의 대표"""
    while parent[x] != x:
        parent[x] = parent[parent[x]]       # 할아버지에게 붙여 길을 줄인다
        x = parent[x]
    return x

out = []
for _ in range(q):
    order = list(map(int, input().split()))
    if order[0] == 1:
        a, b = find(order[1]), find(order[2])
        if a != b:
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a                   # 작은 모임을 큰 모임에 붙인다
            size[a] += size[b]
    else:
        out.append(size[find(order[1])])
print("\n".join(map(str, out)))
