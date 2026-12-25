r"""깊이 우선 탐색을 스택으로

[생각]
갈 수 있는 데까지 가 보고, 막히면 되돌아옵니다. 재귀 함수 대신 스택에 "지금 점과 다음에 볼 이웃의 순서"를 담으면 깊이 제한을 걱정하지 않아도 됩니다.
들어갈 때의 순서와 나올 때의 순서를 모두 얻을 수 있습니다.

[그림]
        1               enter : 1 2 4 5 3
       / \              leave : 4 5 2 3 1
      2   3
     / \                stack while at 5 : [1, 2, 5]
    4   5

[시간]
한 번 탐색 | O(점 + 선)

[언제]
연결된 덩어리 세기, 트리에서 아래쪽 답을 모아 올라오기, 순환 찾기에 씁니다.

[주의]
파이썬의 재귀 깊이는 보통 1,000으로 제한됩니다. 한도를 크게 늘리면 프로그램이 그냥 꺼질 수도 있어서, 점이 10만 개라면 스택이 안전합니다.
"""


def dfs(graph, start):
    """(들어간 순서, 나온 순서)"""
    enter, leave, seen = [start], [], {start}
    stack = [(start, iter(graph[start]))]       # iter: 어디까지 보았는지를 기억한다
    while stack:
        node, rest = stack[-1]
        for near in rest:
            if near not in seen:
                seen.add(near)
                enter.append(near)
                stack.append((near, iter(graph[near])))
                break                           # 새로 간 곳부터 본다
        else:                                   # 더 볼 이웃이 없으면 되돌아온다
            stack.pop()
            leave.append(node)
    return enter, leave


def components(graph):
    """연결된 덩어리들"""
    seen, groups = set(), []
    for node in graph:
        if node not in seen:
            group = dfs(graph, node)[0]
            seen.update(group)
            groups.append(sorted(group))
    return groups


def check():
    from random import Random
    r = Random(32)
    for _ in range(300):
        n = r.randint(1, 8)
        g = {i: [] for i in range(n)}
        for a in range(n):
            for b in range(a + 1, n):
                if r.random() < 0.25:
                    g[a].append(b), g[b].append(a)
        enter, leave, seen = [], [], set()

        def rec(v):                             # 재귀로 쓴 것과 순서까지 같아야 한다
            seen.add(v), enter.append(v)
            for u in g[v]:
                if u not in seen:
                    rec(u)
            leave.append(v)
        rec(0)
        assert dfs(g, 0) == (enter, leave)
        assert sorted(x for c in components(g) for x in c) == list(range(n))


if __name__ == "__main__":
    tree = {1: [2, 3], 2: [1, 4, 5], 3: [1], 4: [2], 5: [2]}
    enter, leave = dfs(tree, 1)
    print("들어간 순서:", *enter)
    print("나온 순서:", *leave)
    print("덩어리:", components({1: [2], 2: [1], 3: [], 4: [5], 5: [4]}))
    line = {i: [i + 1] for i in range(100000)} | {100000: []}
    print("한 줄로 이어진 점 100001개도:", len(dfs(line, 0)[0]))
    check()
