r"""연결 리스트로 만든 스택과 큐

[생각]
스택은 맨 앞에서만 넣고 뺍니다. 큐는 뒤에 넣고 앞에서 뺍니다. 큐는 "마지막 칸"도 기억해 두어야 뒤에 넣는 일이 O(1)이 됩니다.

[그림]
  stack            queue
  top              front             back
   |                 |                 |
  [C]->[B]->[A]     [A]-->[B]-->[C]-->None
  push/pop here     pop here   push here

[시간]
넣기, 빼기, 맨 앞 보기 | 모두 O(1)

[언제]
되돌리기, 괄호 검사, 깊이 우선 탐색은 스택입니다. 줄 서기, 너비 우선 탐색은 큐입니다.

[주의]
큐에서 마지막 하나를 빼면 back도 함께 비워야 합니다. 잊으면 다음에 넣은 값이 사라진 것처럼 보입니다.
"""


class Node:
    def __init__(self, value, next=None):
        self.value, self.next = value, next


class Stack:
    def __init__(self):
        self.top = None

    def push(self, value):
        self.top = Node(value, self.top)        # 새 칸이 맨 위가 된다

    def pop(self):
        if self.top is None:
            raise IndexError("빈 스택입니다")
        value, self.top = self.top.value, self.top.next
        return value

    def __bool__(self):                         # while stack: 처럼 쓸 수 있게 한다
        return self.top is not None


class Queue:
    def __init__(self):
        self.front = self.back = None

    def push(self, value):
        node = Node(value)
        if self.back is None:
            self.front = node                   # 첫 손님이면 앞이자 뒤
        else:
            self.back.next = node
        self.back = node

    def pop(self):
        if self.front is None:
            raise IndexError("빈 큐입니다")
        value, self.front = self.front.value, self.front.next
        if self.front is None:
            self.back = None                    # 비었으면 뒤도 함께 비운다
        return value

    def __bool__(self):
        return self.front is not None


def check():
    from collections import deque
    from random import Random
    r = Random(2)
    s, q, rs, rq = Stack(), Queue(), [], deque()
    for x in range(5000):
        if r.random() < 0.55:
            s.push(x), q.push(x), rs.append(x), rq.append(x)
        elif rs:
            assert s.pop() == rs.pop() and q.pop() == rq.popleft()
        assert bool(s) == bool(rs) and bool(q) == bool(rq)


if __name__ == "__main__":
    s, q = Stack(), Queue()
    for x in "ABC":
        s.push(x)
        q.push(x)
    print("스택에서 나오는 순서:", s.pop(), s.pop(), s.pop())
    print("큐에서 나오는 순서:", q.pop(), q.pop(), q.pop())
    check()
