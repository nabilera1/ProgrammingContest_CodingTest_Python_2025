r"""이진 탐색 트리

[생각]
왼쪽에는 나보다 작은 값, 오른쪽에는 큰 값만 둡니다. 찾을 때마다 한쪽을 통째로 버릴 수 있어 이분 탐색과 같은 속도가 납니다.
값을 뺄 때 자식이 둘이면, 오른쪽에서 가장 작은 값을 데려와 빈자리를 채웁니다. 그래도 왼쪽 < 나 < 오른쪽이 지켜지기 때문입니다.

[그림]
  before          remove 8           after
        8           find min of         10
       / \          right side: 10     /  \
      3   12        (10 -> top)       3    12
     / \  / \                        / \     \
    1  6 10  14                     1   6     14

[시간]
찾기, 넣기, 빼기 | O(높이). 고르면 O(log N), 한 줄로 늘어지면 O(N)

[언제]
값이 계속 들어오고 나가면서 "정렬된 순서"도 필요할 때의 기본 구조입니다. AVL 트리와 데이터베이스 색인의 바탕입니다.

[주의]
이미 정렬된 순서로 넣으면 한 줄로 늘어져 연결 리스트와 같아집니다. 이 문제를 고친 것이 AVL 트리입니다.
"""


class Node:
    def __init__(self, key):
        self.key = key
        self.left = self.right = None


def insert(root, key):
    """key를 넣고 새 뿌리를 돌려준다"""
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    return root                                 # 같은 값이면 아무 일도 하지 않는다


def contains(root, key):
    while root and root.key != key:
        root = root.left if key < root.key else root.right      # 절반을 버린다
    return root is not None


def remove(root, key):
    if root is None:
        return None
    if key < root.key:
        root.left = remove(root.left, key)
    elif key > root.key:
        root.right = remove(root.right, key)
    elif root.left is None:
        return root.right                       # 자식이 하나 이하면 그 자식이 올라온다
    elif root.right is None:
        return root.left
    else:
        small = root.right                      # 오른쪽에서 가장 작은 값
        while small.left:
            small = small.left
        root.key = small.key
        root.right = remove(root.right, small.key)
    return root


def inorder(root):
    """왼쪽 → 나 → 오른쪽 순서로 읽으면 정렬된 순서가 된다"""
    return inorder(root.left) + [root.key] + inorder(root.right) if root else []


def height(root):
    return 1 + max(height(root.left), height(root.right)) if root else 0


def check():
    from random import Random
    r = Random(6)
    root, real = None, set()
    for _ in range(4000):
        x = r.randrange(80)
        if r.random() < 0.5:
            root = insert(root, x)
            real.add(x)
        else:
            root = remove(root, x)
            real.discard(x)
        q = r.randrange(80)
        assert contains(root, q) == (q in real)
    assert inorder(root) == sorted(real)


if __name__ == "__main__":
    tree = None
    for x in (8, 3, 12, 1, 6, 10, 14):
        tree = insert(tree, x)
    print("정렬된 순서:", inorder(tree), " 높이:", height(tree))
    tree = remove(tree, 8)
    print("8을 뺀 뒤 뿌리:", tree.key, " 순서:", inorder(tree))
    line = None
    for x in range(1, 8):
        line = insert(line, x)
    print("1~7을 순서대로 넣으면 높이가", height(line))
    check()
