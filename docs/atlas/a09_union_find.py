r"""유니온 파인드 (서로소 집합)

[생각]
묶음마다 대표를 한 명 둡니다. 각자 "내 위"를 가리키고, 끝까지 올라가면 대표가 나옵니다. 대표가 같으면 같은 묶음입니다.
올라가는 길에 만난 점을 대표 가까이로 옮기고(경로 압축), 작은 묶음을 큰 묶음 아래에 붙이면 길이 거의 늘어나지 않습니다.

[그림]
  before find(5)        after (path compression)
      1                       1
      |                    / / | \
      2                   2 3  4  5
      |
      3 - 4 - 5   (5 -> 4 -> 3 -> 2 -> 1)

[시간]
대표 찾기, 합치기 | 거의 O(1)

[언제]
친구 관계, 네트워크 연결, 최소 신장 트리에서 순환 확인에 씁니다. 묶는 일만 있고 떼는 일이 없을 때 씁니다.

[주의]
parent[a] = b 로 바로 잇지 말고, 두 대표를 찾아서 이어야 합니다.
"""


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))            # 처음에는 모두 자기 자신이 대표
        self.size = [1] * n
        self.groups = n                         # 남은 묶음의 수

    def find(self, x):
        root = x
        while self.parent[root] != root:        # 대표까지 올라간다
            root = self.parent[root]
        while self.parent[x] != root:           # 지나온 점을 모두 대표에 바로 붙인다
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        """합쳤으면 True, 이미 같은 묶음이면 False"""
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a                      # 작은 묶음을 큰 묶음 아래로
        self.size[a] += self.size[b]
        self.groups -= 1
        return True


def check():
    from random import Random
    r = Random(9)
    n = 40
    mine, label = UnionFind(n), list(range(n))
    for _ in range(100):
        a, b = r.randrange(n), r.randrange(n)
        assert mine.union(a, b) == (label[a] != label[b])
        old, new = label[a], label[b]
        label = [new if x == old else x for x in label]     # 느리지만 확실한 방법
        assert mine.groups == len(set(label))
        assert all((mine.find(i) == mine.find(j)) == (label[i] == label[j]) for i in range(0, n, 7) for j in range(n))


if __name__ == "__main__":
    u = UnionFind(6)
    for a, b in ((0, 1), (2, 3), (1, 3), (0, 2)):
        print(f"합치기({a}, {b}):", u.union(a, b), " 남은 묶음", u.groups)
    print("0과 3은 같은 묶음?", u.find(0) == u.find(3), " 0과 5는?", u.find(0) == u.find(5))
    check()
