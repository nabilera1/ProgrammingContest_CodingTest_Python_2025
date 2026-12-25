r"""AVL 트리

[생각]
이진 탐색 트리가 한쪽으로 기울면 그때그때 돌려서(회전) 바로잡습니다. 모든 점에서 왼쪽과 오른쪽의 높이 차이가 1 이하가 되게 합니다.
꺾인 모양(왼쪽-오른쪽)은 먼저 자식을 한 번 돌려 곧게 편 다음, 나를 돌립니다.

[그림]
  LL: one rotation            LR: two rotations
        30          20              30          30         20
       /           /  \            /           /          /  \
     20    -->   10    30        10    -->   20    -->  10    30
     /                             \         /
   10                               20     10

[시간]
찾기, 넣기 | 항상 O(log N)
회전 한 번 | O(1)

[언제]
균형 잡힌 트리의 원리를 배울 때 씁니다. 파이썬 표준 라이브러리에는 균형 트리가 없어서, 대회에서는 bisect나 펜윅 트리로 돌려 푸는 경우가 많습니다.

[주의]
회전한 뒤에는 아래로 내려간 점의 높이를 먼저, 위로 올라온 점의 높이를 나중에 다시 계산해야 합니다.
"""


class Node:
    def __init__(self, key):
        self.key, self.left, self.right, self.height = key, None, None, 1


def tall(node):
    return node.height if node else 0


def lean(node):
    """양수면 왼쪽으로, 음수면 오른쪽으로 기울었다"""
    return tall(node.left) - tall(node.right)


def refresh(node):
    node.height = 1 + max(tall(node.left), tall(node.right))


def turn_right(top):
    """왼쪽 자식이 위로 올라온다"""
    up = top.left
    top.left, up.right = up.right, top          # up의 오른쪽 가지는 top의 왼쪽으로 옮겨 붙는다
    refresh(top)                                # 내려간 점 먼저
    refresh(up)
    return up


def turn_left(top):
    up = top.right
    top.right, up.left = up.left, top
    refresh(top)
    refresh(up)
    return up


def insert(node, key):
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    refresh(node)
    if lean(node) > 1:                          # 왼쪽이 무겁다
        if lean(node.left) < 0:                 # 꺾인 모양이면 먼저 곧게 편다
            node.left = turn_left(node.left)
        return turn_right(node)
    if lean(node) < -1:                         # 오른쪽이 무겁다
        if lean(node.right) > 0:
            node.right = turn_right(node.right)
        return turn_left(node)
    return node


def inorder(node):
    return inorder(node.left) + [node.key] + inorder(node.right) if node else []


def balanced(node):
    return node is None or (abs(lean(node)) <= 1 and balanced(node.left) and balanced(node.right))


def check():
    from math import log2
    from random import Random
    r = Random(7)
    for n in (1, 2, 3, 10, 100, 1000):
        for keys in (list(range(n)), list(range(n, 0, -1)), [r.randrange(n * 3) for _ in range(n)]):
            root = None
            for k in keys:
                root = insert(root, k)
            assert inorder(root) == sorted(set(keys)) and balanced(root)
            assert root.height <= 1.45 * log2(len(set(keys)) + 2)


if __name__ == "__main__":
    for name, keys in (("LL", (30, 20, 10)), ("LR", (30, 10, 20)), ("RR", (10, 20, 30)), ("RL", (10, 30, 20))):
        root = None
        for k in keys:
            root = insert(root, k)
        print(name, keys, "→ 뿌리", root.key, "왼쪽", root.left.key, "오른쪽", root.right.key)
    root = None
    for k in range(1, 1001):
        root = insert(root, k)
    print("1~1000을 순서대로 넣어도 높이는", root.height)
    check()
