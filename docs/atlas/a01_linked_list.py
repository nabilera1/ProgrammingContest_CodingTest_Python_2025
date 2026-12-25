r"""연결 리스트

[생각]
값을 담은 칸(노드)마다 "다음 칸이 어디인지"를 함께 적어 둡니다. 칸들이 메모리에 흩어져 있어도 화살표만 따라가면 됩니다.
가운데에 끼워 넣거나 뺄 때 뒤의 값을 옮기지 않고 화살표 두 개만 바꾸면 되는 것이 장점입니다.

[그림]
  head
   |
  [3] --> [7] --> [9] --> None

  insert 5 after 3:
  [3] -+        +-> [7] --> [9]
       +-> [5] -+

[시간]
맨 앞에 넣기, 빼기 | O(1)
i번째 값 읽기 | O(N), 앞에서부터 따라가야 합니다
찾은 자리 바로 뒤에 넣기 | O(1)

[언제]
자료구조의 원리를 배울 때, 그리고 LRU 캐시처럼 가운데를 자주 떼어 내는 구조를 만들 때 씁니다. 파이썬으로 문제를 풀 때는 리스트나 deque가 더 빠르고 편합니다.

[주의]
화살표를 바꾸는 순서가 중요합니다. 앞 칸의 화살표를 먼저 바꾸면 뒤쪽을 잃어버립니다. 새 칸의 화살표부터 이으세요.
"""


class Node:
    """값 하나와 다음 칸을 가리키는 화살표"""

    __slots__ = ("value", "next")               # 쓸 이름을 정해 두면 메모리를 덜 쓴다

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self, values=()):
        self.head = None
        self.size = 0
        for v in reversed(list(values)):        # 뒤에서부터 맨 앞에 넣으면 순서가 맞는다
            self.push_front(v)

    def push_front(self, value):
        self.head = Node(value, self.head)      # 새 칸이 옛 첫 칸을 가리키게 한다
        self.size += 1

    def node_at(self, index):
        """index번째 칸. 화살표를 index번 따라간다"""
        node = self.head
        for _ in range(index):
            node = node.next
        return node

    def insert(self, index, value):
        if index == 0:
            self.push_front(value)
            return
        before = self.node_at(index - 1)
        before.next = Node(value, before.next)  # 오른쪽(새 칸 → 뒤)이 먼저 이어진다
        self.size += 1

    def remove(self, value):
        """처음 나오는 value를 뺀다. 있었으면 True"""
        before, node = None, self.head
        while node and node.value != value:
            before, node = node, node.next
        if node is None:
            return False
        if before is None:
            self.head = node.next               # 첫 칸을 빼는 경우
        else:
            before.next = node.next             # 건너뛰도록 화살표를 바꾼다
        self.size -= 1
        return True

    def reverse(self):
        """화살표를 하나씩 거꾸로 돌린다"""
        before, node = None, self.head
        while node:
            node.next, before, node = before, node, node.next
        self.head = before

    def __iter__(self):
        node = self.head
        while node:
            yield node.value
            node = node.next


def check():
    from random import Random
    r = Random(1)
    mine, real = LinkedList(), []
    for _ in range(3000):                       # 파이썬 리스트와 똑같이 움직이는지 견준다
        job, x = r.randrange(4), r.randrange(10)
        if job < 2:
            i = r.randint(0, len(real))
            mine.insert(i, x), real.insert(i, x)
        elif job == 2:
            assert mine.remove(x) == (x in real)
            if x in real:
                real.remove(x)
        else:
            mine.reverse(), real.reverse()
        assert list(mine) == real and mine.size == len(real)


if __name__ == "__main__":
    a = LinkedList([3, 7, 9])
    a.insert(1, 5)
    print("5를 끼워 넣기:", *a)
    a.remove(7)
    print("7을 빼기:", *a)
    a.reverse()
    print("뒤집기:", *a)
    check()
