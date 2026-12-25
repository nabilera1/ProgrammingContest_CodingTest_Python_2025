r"""트리의 부모와 지름

[생각]
트리에서 아무 점이나 뿌리로 정하고 한 번 훑으면 모든 점의 부모와 거리가 나옵니다.
가장 먼 두 점(지름)은 두 번 훑어 찾습니다. 아무 점에서 가장 먼 점 A를 찾고, A에서 가장 먼 점 B를 찾으면 A와 B 사이가 지름입니다.

[그림]
         3       2       4
   (1)------(2)------(3)------(5)
             |
            6|               from 1 : farthest is 4 or 5 (9)
             |               from 4 : farthest is 5 (12) -> diameter 12
            (4)

[시간]
전체 | O(N)

[언제]
네트워크에서 가장 오래 걸리는 두 지점, 트리의 가운데 찾기에 씁니다.

[주의]
비용이 음수인 트리나 고리가 있는 그래프에서는 두 번 훑는 방법을 쓸 수 없습니다.
"""


def walk(tree, root):
    """(부모, 뿌리에서의 거리). tree[a] = [(b, 길이), ...]"""
    parent, dist = {root: None}, {root: 0}
    stack = [root]
    while stack:
        a = stack.pop()
        for b, w in tree[a]:
            if b != parent[a]:                  # 트리에서는 부모만 피하면 다시 만나지 않는다
                parent[b], dist[b] = a, dist[a] + w
                stack.append(b)
    return parent, dist


def diameter(tree):
    """(길이, 한쪽 끝, 다른 쪽 끝)"""
    _, d = walk(tree, next(iter(tree)))
    a = max(d, key=d.get)                       # 아무 곳에서나 가장 먼 점
    _, d = walk(tree, a)
    b = max(d, key=d.get)                       # 거기에서 다시 가장 먼 점
    return d[b], a, b


def check():
    from random import Random
    r = Random(40)
    for _ in range(300):
        n = r.randint(1, 9)
        t = {i: [] for i in range(n)}
        for i in range(1, n):
            p, w = r.randrange(i), r.randint(1, 9)
            t[i].append((p, w)), t[p].append((i, w))
        assert diameter(t)[0] == max(max(walk(t, s)[1].values()) for s in t)


if __name__ == "__main__":
    t = {i: [] for i in range(1, 6)}
    for a, b, w in ((1, 2, 3), (2, 3, 2), (3, 5, 4), (2, 4, 6)):
        t[a].append((b, w))
        t[b].append((a, w))
    print("1을 뿌리로 한 부모:", walk(t, 1)[0])
    print("지름과 양 끝:", diameter(t))
    check()
