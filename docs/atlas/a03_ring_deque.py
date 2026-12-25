r"""원형 버퍼로 만든 덱

[생각]
배열의 끝과 처음이 이어져 있다고 생각합니다. 앞에서 빼도 값을 옮기지 않고 "시작 위치"만 한 칸 움직입니다.
자리가 모자라면 두 배 크기의 새 배열로 옮깁니다. 가끔만 옮기므로 평균은 O(1)입니다.

[그림]
  index   0   1   2   3   4   5
        [ E | F |   |   | C | D ]
                          ^
                          start = 4, size = 4
  order: C D E F          (4 -> 5 -> 0 -> 1)

[시간]
앞뒤에서 넣고 빼기 | 평균 O(1)
i번째 값 읽기 | O(1)

[언제]
collections.deque가 하는 일을 이해할 때, 크기가 정해진 최근 기록(센서 값, 로그)을 보관할 때 씁니다.

[주의]
위치 계산에는 항상 % 를 씁니다. 파이썬은 (-1) % 6 이 5라서 앞으로 가는 계산도 그대로 됩니다. 다른 언어에서는 음수가 나올 수 있습니다.
"""


class RingDeque:
    def __init__(self):
        self.box = [None] * 4
        self.start = 0                          # 첫 값이 있는 칸
        self.size = 0

    def _grow(self):
        """가득 차면 두 배로 늘리고 순서대로 다시 담는다"""
        old = [self[i] for i in range(self.size)]
        self.box = old + [None] * len(old)
        self.start = 0

    def __getitem__(self, i):
        if not 0 <= i < self.size:
            raise IndexError(i)
        return self.box[(self.start + i) % len(self.box)]

    def push_back(self, value):
        if self.size == len(self.box):
            self._grow()
        self.box[(self.start + self.size) % len(self.box)] = value
        self.size += 1

    def push_front(self, value):
        if self.size == len(self.box):
            self._grow()
        self.start = (self.start - 1) % len(self.box)
        self.box[self.start] = value
        self.size += 1

    def pop_front(self):
        value = self[0]
        self.box[self.start] = None             # 더 쓰지 않는 값을 놓아준다
        self.start = (self.start + 1) % len(self.box)
        self.size -= 1
        return value

    def pop_back(self):
        value = self[self.size - 1]
        self.size -= 1
        return value


def check():
    from collections import deque
    from random import Random
    r = Random(3)
    mine, real = RingDeque(), deque()
    for x in range(8000):
        job = r.randrange(5)
        if job < 2:
            mine.push_back(x), real.append(x)
        elif job == 2:
            mine.push_front(x), real.appendleft(x)
        elif real:
            assert (mine.pop_front() == real.popleft()) if job == 3 else (mine.pop_back() == real.pop())
        assert mine.size == len(real) and (not real or mine[mine.size // 2] == real[len(real) // 2])


if __name__ == "__main__":
    d = RingDeque()
    for x in "ABCD":
        d.push_back(x)
    d.pop_front(), d.pop_front()
    d.push_back("E"), d.push_back("F")
    print("배열 속 모습:", d.box, " 시작 위치:", d.start)
    print("실제 순서:", *(d[i] for i in range(d.size)))
    check()
