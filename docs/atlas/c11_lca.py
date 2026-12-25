r"""가장 가까운 공통 조상 (LCA)

[생각]
위로 1칸, 2칸, 4칸, 8칸… 올라간 조상을 미리 적어 둡니다. 그러면 13칸도 8 + 4 + 1로 세 번 만에 올라갑니다.
먼저 깊은 쪽을 올려 높이를 맞추고, 그다음 "조상이 서로 다른 동안만" 함께 크게 뛰어오르면 공통 조상 바로 아래에 멈춥니다.

[그림]
           0                up[0] : parent (1 step)
         /   \              up[1] : 2 steps
        1     2             up[2] : 4 steps
       / \     \
      3   4     5           lca(6, 4) : 6 and 4 differ in depth
     /                        lift 6 -> 3, then parents of 3 and 4
    6                         are both 1 -> answer 1

[시간]
준비 | O(N log N)
질문 하나 | O(log N)

[언제]
트리에서 두 점 사이의 거리를 여러 번 물을 때 씁니다. 거리 = 깊이(a) + 깊이(b) - 2 × 깊이(공통 조상)입니다.

[주의]
질문이 적으면 부모를 하나씩 따라가는 방법으로도 충분합니다. 트리가 한 줄로 늘어진 경우에만 느립니다.
"""


class LCA:
    def __init__(self, parent):
        """parent[v]는 v의 부모, 뿌리는 자기 자신. 부모의 번호가 항상 더 작다고 가정한다"""
        n = len(parent)
        self.depth = [0] * n
        for v in range(1, n):
            self.depth[v] = self.depth[parent[v]] + 1
        self.up = [parent[:]]                   # up[k][v]: v에서 2^k칸 위
        while 1 << len(self.up) < n:
            last = self.up[-1]
            self.up.append([last[last[v]] for v in range(n)])   # 2^k칸을 두 번 오르면 2^(k+1)칸

    def find(self, a, b):
        if self.depth[a] < self.depth[b]:
            a, b = b, a
        gap = self.depth[a] - self.depth[b]
        for k, row in enumerate(self.up):       # 깊이 차이를 2진수로 나누어 올라간다
            if gap >> k & 1:
                a = row[a]
        if a == b:
            return a
        for row in reversed(self.up):           # 큰 걸음부터, 서로 다를 때만 함께 오른다
            if row[a] != row[b]:
                a, b = row[a], row[b]
        return self.up[0][a]

    def distance(self, a, b):
        return self.depth[a] + self.depth[b] - 2 * self.depth[self.find(a, b)]


def check():
    from random import Random
    r = Random(41)
    for _ in range(200):
        n = r.randint(1, 20)
        parent = [0] + [r.randrange(max(0, i - 3), i) for i in range(1, n)]
        t = LCA(parent)

        def line(v):                            # 뿌리까지의 길
            return [v] + (line(parent[v]) if v else [])
        for a in range(n):
            for b in range(n):
                other = set(line(b))
                assert t.find(a, b) == next(v for v in line(a) if v in other)


if __name__ == "__main__":
    t = LCA([0, 0, 0, 1, 1, 2, 3])
    print("6과 4의 공통 조상:", t.find(6, 4))
    print("6과 5의 공통 조상:", t.find(6, 5), " 거리:", t.distance(6, 5))
    check()
